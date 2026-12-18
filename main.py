#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Writes the single entry line to /output/entry.txt.
When /output cannot be created (local test run), falls back to
./output/entry.txt next to the current working directory.
"""

import os

ENTRY = (
    "Five More Minutes is the alarm app that snoozes itself, hides your keys, "
    "and texts your boss 'traffic' — sorry I'm late; download it, get fired too."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} characters, written to {path})")


if __name__ == "__main__":
    main()
