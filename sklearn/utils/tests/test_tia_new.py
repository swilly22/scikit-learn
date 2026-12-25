# Authors: The scikit-learn developers
# SPDX-License-Identifier: BSD-3-Clause

from sklearn.utils._arpack import _init_arpack_v0


def test_tia_new_module():
    v0 = _init_arpack_v0(10, 0)
    assert v0.shape == (10,)
    assert ((-1 <= v0) & (v0 <= 1)).all()
