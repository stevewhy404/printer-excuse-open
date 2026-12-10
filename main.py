#!/usr/bin/env python3
"""Write the one-line printer excuse to /output/entry.txt.

The entry is a single spoken line: the printer, given a motive, waits
for the worst possible moment and then jams on the one page that
matters. No trailing newline, so every character counts.
"""

import os

ENTRY = "The printer read the deadline, ate the only page that mattered, and flashed PC LOAD LETTER like it was laughing at me."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
