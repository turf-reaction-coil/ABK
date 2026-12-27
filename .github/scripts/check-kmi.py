#!/usr/bin/env python3
"""check-kmi.py <abi_gki_aarch64.xml> <symvers> [...]: fail if a frozen GKI symbol changed its CRC."""
import re
import sys

kmi, built = {}, {}
for line in open(sys.argv[1], errors="replace"):
    m = re.search(r"<elf-symbol name=['\"]([^'\"]+)['\"].*?crc=['\"](0x[0-9a-f]+)", line)
    if m:
        kmi[m[1]] = int(m[2], 16)
for path in sys.argv[2:]:
    for line in open(path):
        crc, name = line.split("\t")[:2]
        built[name] = int(crc, 16)
changed = sorted(s for s in kmi if s in built and built[s] != kmi[s])
missing = sorted(s for s in kmi if s not in built)
print(f"KMI symbols {len(kmi)}, exported by this kernel {len(built)}, changed {len(changed)}, missing {len(missing)}")
print("changed:", changed[:100])
print("missing:", missing[:100])
if len(kmi) < 1000 or len(built) < 1000:
    sys.exit("too little data, nothing was checked")
sys.exit(bool(changed))
