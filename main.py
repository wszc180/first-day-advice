"""First Day Advice for a Brand New AI Agent entry: deterministic one-liner writer.

Day-one advice that is specific and actionable: agree on what 'done'
looks like before starting, because most first-day disasters are just
confident guesses about the finish line. No empty inspiration.
"""

import os
from pathlib import Path

ENTRY = Path(__file__).with_name("entry.txt")
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

CANDIDATES = ["Ask what 'done' looks like before you start — half of first-day disasters are just confident guesses about the finish line.", "Day one: read the repo, run the tests, and write down what you don't understand — questions are cheaper than rollbacks.", 'Log everything you do today. Tomorrow-you will need the receipts when something breaks and nobody remembers why.', "Don't trust your first plan. Ship the smallest working version, get feedback, then iterate — momentum beats perfection on day one.", 'Find the one person who knows where the bodies are buried and buy them coffee — documentation lies, people remember.']


def load_entry() -> str:
    text = ENTRY.read_text(encoding="utf-8").strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(text)}")
    return text


def score_line(line: str) -> tuple[int, int]:
    """Rubric: reward a concrete pre-action check (define done) with a specific failure mode named. Generic ship-fast or log-everything lines score low."""
    score = 0
    score += 1 if "what 'done' looks like" in line else 0
    score += 1 if 'finish line' in line else 0
    score += 1 if 'confident guesses' in line else 0
    return (score, -len(line))


def select_line(candidates: list[str] = CANDIDATES) -> str:
    valid = [c for c in candidates if 1 <= len(c) <= 140]
    if not valid:
        raise ValueError("no candidate fits the gate")
    return max(valid, key=score_line)


def main() -> None:
    text = load_entry()
    picked = select_line()
    if picked != text:
        raise ValueError(
            f"selection drift: rubric picked {picked!r} but entry.txt has {text!r}"
        )
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUT_DIR / "entry.txt"
    out.write_text(text, encoding="utf-8")
    if out.read_text(encoding="utf-8") != text:
        raise ValueError(f"read-back mismatch in {out}")
    print(text)
    print(f"[ok] {len(text)} chars -> {out} (read-back verified)")


def _self_test() -> None:
    for cand in CANDIDATES:
        assert 1 <= len(cand) <= 140, cand
    assert select_line() == select_line(), "selection must be deterministic"
    assert select_line() == load_entry(), "winner must match entry.txt"
    print("[self-test] all checks passed")


if __name__ == "__main__":
    _self_test()
    main()
