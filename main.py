#!/usr/bin/env python3
"""Write a one-line entry about deploying code on a Friday."""

import os


def build_entry():
    """Return the original funny one-liner."""
    line = (
        "I deployed on Friday so my weekend could have a plot twist, "
        "a rollback, and a very educational 3 a.m. phone call."
    )
    return line


def main():
    entry = build_entry()
    assert len(entry) <= 140, "Entry exceeds 140 characters"
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
