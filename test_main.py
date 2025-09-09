import unittest
from unittest.mock import patch, MagicMock
from calculator import Calculator
from calculator_ui import CalculatorUI

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_functionality(self):
        result = self.calculator.add(5, 3)
        self.assertEqual(result, 8)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_subtract_functionality(self):
        result = self.calculator.subtract(10, 4)
        self.assertEqual(result, 6)
        self.assertEqual(self.calculator.getResult(), 6)

    def test_multiply_functionality(self):
        result = self.calculator.multiply(2, 6)
        self.assertEqual(result, 12)
        self.assertEqual(self.calculator.getResult(), 12)

    def test_divide_functionality(self):
        result = self.calculator.divide(10, 2)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            self.calculator.divide(10, 0)

    def test_get_result(self):
        self.calculator.result = 42.0
        self.assertEqual(self.calculator.getResult(), 42.0)

    def test_clear(self):
        self.calculator.result = 10.0
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_initial_result_value(self):
        calculator = Calculator(5.0)
        self.assertEqual(calculator.getResult(), 5.0)

    def test_add_negative_numbers(self):
        result = self.calculator.add(-5, -3)
        self.assertEqual(result, -8)
        self.assertEqual(self.calculator.getResult(), -8)

    def test_subtract_negative_numbers(self):
        result = self.calculator.subtract(-5, -3)
        self.assertEqual(result, -2)
        self.assertEqual(self.calculator.getResult(), -2)

    def test_multiply_negative_numbers(self):
        result = self.calculator.multiply(-5, -3)
        self.assertEqual(result, 15)
        self.assertEqual(self.calculator.getResult(), 15)

    def test_divide_negative_numbers(self):
        result = self.calculator.divide(-10, 2)
        self.assertEqual(result, -5)
        self.assertEqual(self.calculator.getResult(), -5)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    @patch('builtins.print')
    def test_start_addition(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Thank you for using Calculator!")

    @patch('builtins.input', side_effect=['2', '10', '4', '6'])
    @patch('builtins.print')
    def test_start_subtraction(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Thank you for using Calculator!")

    @patch('builtins.input', side_effect=['3', '2', '6', '6'])
    @patch('builtins.print')
    def test_start_multiplication(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Thank you for using Calculator!")

    @patch('builtins.input', side_effect=['4', '10', '2', '6'])
    @patch('builtins.print')
    def test_start_division(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Thank you for using Calculator!")

    @patch('builtins.input', side_effect=['4', '10', '0', '6'])
    @patch('builtins.print')
    def test_start_division_by_zero(self, mock_print, mock_input):
        self.ui.start()
        self.assertIn("Error: Cannot divide by zero", [str(call[0][0]) for call in mock_print.call_args_list])
        mock_print.assert_called_with("Thank you for using Calculator!")

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('builtins.print')
    def test_start_clear(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Thank you for using Calculator!")

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('builtins.print')
    def test_start_invalid_choice(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Thank you for using Calculator!")

    @patch('builtins.input', side_effect=['a', '6'])
    @patch('builtins.print')
    def test_get_number_input_invalid(self, mock_print, mock_input):
        with self.assertRaises(Exception):
          self.ui.start()

    @patch('builtins.input', side_effect=['6'])
    @patch('builtins.print')
    def test_start_exit(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Thank you for using Calculator!")

if __name__ == '__main__':
    unittest.main()