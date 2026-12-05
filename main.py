# SOL Tomorrow: The Sharpest Call Wins - make.fun entry
# The entry is a one or two sentence Solana price call for tomorrow,
# with the market thesis and the invalidation level. Running this
# program writes the call to /output/entry.txt.
# Levels as of the 5 December flush: spot near $58 after a $52 low,
# with the prior close at $68 as the line that voids the call.
import os

TEXT = (
    "SOL $55 by tomorrow's close. The quantum-scare flush took it "
    "to $52 and the bounce is already fading into $58 resistance; "
    "a daily close back above $68 voids the call."
)
LIMIT = 300


def entry() -> str:
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    return text


def main() -> None:
    text = entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
