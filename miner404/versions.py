from .pipeline import Draft, StagePlan, Step

_A = StagePlan(
    drafts=(
        Draft(start='plain', model='gpt-6.2-sol', effort='high'),
    ),
    steps=(
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), focus=('materials', 'shape'), fallback=('gpt-6.2-sol', 'high'), info=('gate',)),
        Step(rewrites=(('gpt-6.2-astra', 'high'),), focus=('materials', 'shape'), fallback=('gpt-6.2-sol', 'xhigh'), info=('gate',)),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',)),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',)),
        Step(rewrites=(('gpt-6.2-astra', 'high'),), fallback=('gpt-6.2-sol', 'xhigh'), info=('gate',)),
        Step(rewrites=(('gpt-6.2-sol', 'max'),), fallback=('gpt-6.2-sol', 'xhigh'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-astra', 'high'),), fallback=('gpt-6.2-sol', 'xhigh'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), gate_views=1, nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), gate_views=1, nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), gate_views=1, nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), gate_views=1, nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
    ),
    draft_keep=1,
    fill=0.999,
    render_cap=76,
    keep_dark=True,
)

PLANS = {"a": _A}
ACTIVE = "a"
ACTIVE_PLAN = PLANS[ACTIVE]


# g62e: 1 draft(s), Sol max -> xhigh, first 9 steps only (official 3 USD cap in budget.py)
from dataclasses import replace as _replace
_SOLX = (("gpt-6.2-sol", "xhigh"),)
_DR = tuple(Draft(start=_s, model="gpt-6.2-sol", effort="high") for _s in ('plain',))
ACTIVE_PLAN = _replace(ACTIVE_PLAN, drafts=_DR, draft_keep=1, steps=tuple(
    _replace(_s, rewrites=_SOLX) if _s.rewrites == (("gpt-6.2-sol", "max"),) else _s
    for _s in ACTIVE_PLAN.steps)[:9])

# a1m: step 1 at Astra high (fallback Sol xhigh); earlier 30-prompt test +0.07
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=(_replace(ACTIVE_PLAN.steps[0], rewrites=(("gpt-6.2-astra", "high"),),
                                                    fallback=("gpt-6.2-sol", "xhigh")),) + tuple(ACTIVE_PLAN.steps[1:]))

# sm (77 12-08): stage-mapped levers; step 1 Astra, steps 2-10 Sol xhigh; step 10 = one more detail step
_SM_ST = (" Also make every raised decoration the photo shows (sculpted figures, reliefs, embossing, carved patterns, feathers"
          " and other attached pieces) as real 3D geometry, not a texture, with its size and height as in the photo, and give every"
          " board, plate, band, ring, strap and cushion the thickness the photo shows relative to its width.")
_SM_CK = (" Also check that raised decorations stand out as real geometry and that boards, plates, bands and cushions have the"
          " photo's thickness.")
_SM_GL = (" Also make glass, clear plastic, mesh and other see-through parts look as they do in the photo: visible edges and rims,"
          " the right tint and reflections, and enough opacity that they do not fade into the background.")
_SM_TX = (" Also reproduce every piece of text, number, scale mark and engraving the photo shows, legibly, at the photo's size"
          " and place.")
_SM = list(ACTIVE_PLAN.steps)
assert len(_SM) == 9 and not any(_x.patch for _x in _SM), "sm expects the 9-step a1m plan"
assert _SM[0].rewrites == (("gpt-6.2-astra", "high"),)
_SMX = (("gpt-6.2-sol", "xhigh"),); _SMH = ("gpt-6.2-sol", "high")
_SM[0] = _replace(_SM[0], focus=("shape",), nudge=_SM_ST)
_SM[1] = _replace(_SM[1], rewrites=_SMX, fallback=_SMH, focus=("shape",), nudge=_SM_CK)
_SM[2] = _replace(_SM[2], rewrites=_SMX, fallback=_SMH, focus=())
_SM[3] = _replace(_SM[3], rewrites=_SMX, fallback=_SMH, focus=("materials",), nudge=_SM_GL)
_SM[4] = _replace(_SM[4], rewrites=_SMX, fallback=_SMH, focus=("texture",), nudge=_SM_TX)
for _i in (5, 6, 7, 8):
    assert _SM[_i].nudge and not _SM[_i].focus
    _SM[_i] = _replace(_SM[_i], rewrites=_SMX, fallback=_SMH)
_SM.append(_SM[8])
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_SM))

# d3 (77 12-08): step 3 works on checklist item 3 (signature details, exact text, counts)
_D3 = list(ACTIVE_PLAN.steps)
assert _D3[2].focus == () and _D3[0].focus == ("shape",) and _D3[3].focus == ("materials",)
_D3[2] = _replace(_D3[2], focus=("details",))
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_D3))

# rh5 (77 12-08): Sol rewrite steps 2..5 at Sol high (high beat xhigh at the same step: draft -0.133/30, step 3 -0.15/40)
_RH = list(ACTIVE_PLAN.steps)
for _i in range(2 - 1, min(5, len(_RH))):
    if _RH[_i].rewrites and _RH[_i].rewrites[0][0] == "gpt-6.2-sol":
        _RH[_i] = _replace(_RH[_i], rewrites=(("gpt-6.2-sol", "high"),), fallback=None)
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_RH))
