#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence -- v1 entry.

Writes the chosen one-sentence store review to /output/entry.txt
and prints the same line to stdout. Pure standard library only.
"""

import os

ENTRY = "I waited twenty minutes in line to save forty cents with a loyalty card I forgot at home in the other coat."

def main():
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
