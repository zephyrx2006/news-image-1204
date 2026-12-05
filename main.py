#!/usr/bin/env python3
"""News Image 12/4 entry (Python 3.13, standard library only).

Copies the bundled entry.png -- a newspaper-style summary of world news of
Friday 4 December 2026, rendered at build time -- to /output/entry.png.
No network, no randomness: the bytes written are identical on every run.
After copying, the output is validated against the competition gate limits
(whole PNG, <=1 MiB, <=1024x1024) and the run fails loudly (non-zero exit)
if it is out of spec, so a bad image can never be submitted silently.
Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def validate(path):
    """Gate-limit validation: whole PNG, <=1 MiB, <=1024x1024.

    Returns a list of violations. Empty means the output is in spec.
    """
    errors = []
    size = os.path.getsize(path)
    if size > 1048576:
        errors.append(f"picture cap: entry.png is {size} bytes (max 1048576)")
    with open(path, "rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        errors.append("picture: entry.png is not a PNG")
    else:
        w, h = struct.unpack(">II", head[16:24])
        if w > 1024 or h > 1024:
            errors.append(f"picture cap: entry.png is {w}x{h} pixels (max 1024x1024)")
    return errors


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    errors = validate(dst)
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        print("entry.png failed gate validation, refusing to pass", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
