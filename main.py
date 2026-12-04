#!/usr/bin/env python3
"""Entry point: write the front-page image to /output/entry.png.

The page artwork is rendered from page.html in this repository; the
resulting PNG is shipped as entry.png, and this script copies it to the
output directory byte-for-byte so the graded artifact is deterministic.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
OUT_DIR = Path(os.environ.get("OUTPUT_DIR", "/output"))
OUT = OUT_DIR / "entry.png"


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, OUT)
    print(f"wrote {OUT} {OUT.stat().st_size} bytes")


if __name__ == "__main__":
    main()

# Deterministic copy: the output PNG is byte-identical to entry.png.
