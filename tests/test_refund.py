import pytest
import fullstack.refund as mod

CASES = [
    ("rfd_amount_split", (1,)),
    ("rfd_coupon_prorate", (1,)),
    ("rfd_callback_idempotent", (1,)),
    ("rfd_item_summary", (1,)),
    ("rfd_gift_separate", (1,)),
    ("rfd_refund_channel", (1,)),
    ("load_refund", (1,)),
    ("build_refund", (1,)),
    ("render_refund", (1,)),
    ("validate_refund", (1,)),
    ("metrics_refund", (1,)),
    ("audit_refund", (1,)),
    ("fallback_refund", (1,)),
    ("determinism_refund", (1,)),
    ("replay_refund", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
