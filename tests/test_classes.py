# -*- coding: utf-8 -*-
import unittest

from hutils import TupleEnum


class TupleEnumTests(unittest.TestCase):
    def test_member_items(self):
        class Status(TupleEnum):
            DRAFT = "draft", "草稿"
            PUBLISHED = "published", "已发布"

        members = Status.member_items()
        self.assertEqual(members, {"draft": Status.DRAFT, "published": Status.PUBLISHED})

        # Changing the result must not affect enum lookup or subsequent calls.
        members.clear()
        self.assertIs(Status("draft"), Status.DRAFT)
        self.assertIs(Status.member_items()["draft"], Status.DRAFT)

    def test_member_items_preserves_numeric_values(self):
        class Flag(TupleEnum):
            OFF = 0, "关闭"
            ON = 1, "开启"

        self.assertEqual(Flag.member_items(), {0: Flag.OFF, 1: Flag.ON})
