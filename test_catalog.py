import unittest
from catalog import first_page


class TestCatalog(unittest.TestCase):

    def test_first_page(self):
        resources = list(range(12))
        self.assertEqual(first_page(resources), resources[:10])


if __name__ == "__main__":
    unittest.main()