# -*- coding: utf-8 -*-
from email.policy import default

from odoo import models, fields, api


class basic_features(models.Model):
    _name = 'basic_features.basic_features'
    _description = 'basic_features.basic_features'

    name = fields.Char()
    value = fields.Integer()
    value2 = fields.Char(compute="_value_pc", store=True)
    description = fields.Text()
    value3=fields.Reference([
        ('payment.provider','payment'),
        ('mail.blacklist','mail'),
        ])
    currency_id=fields.Many2one("res.currency","currency",default='INR',invisible="1")
    value5=fields.Monetary('Amount')

    @api.depends('value')
    @api.onchange('value')
    def _value_pc(self):
        for record in self:
            # print(self.env['basic_features.basic_features'].search([]))
            # res=self.search([('value','>',0)])
            # print(res.mapped('name'))
            # print(res['name'])
            # print(self.env['basic_features.basic_features'].search([]).filtered(lambda he:he.value<0))\
            # print(float(record.value))
            # self.env['basic_features.basic_features'].create({'name':'papai'})
            # print(record.read(["name"]))

            record.value2 = self.env['basic_features.basic_features'].search([]).mapped('name')

