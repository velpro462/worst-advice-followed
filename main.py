import os

ENTRY = '"WD-40 fixes everything," Dad said — I lubed my bike brakes and met a hedge at speed.'

assert ENTRY.strip(), "entry must not be only whitespace"
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 characters, got {len(ENTRY)}"
ENTRY.encode("utf-8")  # gate requires UTF-8 text; fail here rather than at write time

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
