# Cold-ServeLabs/Kessan-Tax-LoRA

## Resumen

Kessan-Tax-LoRA es un adaptador LoRA de tipo PEFT desarrollado por Cold-Serve Labs, un laboratorio independiente de pesos abiertos, sobre el modelo base `openbmb/MiniCPM5-15B-A2.5B`. Su propósito es especializar al modelo en la preparación y verificación de la declaración de la renta japonesa (kakutei-shinkoku) y el impuesto sobre la renta personal, operando de forma completamente offline en equipos con 16 GB de memoria o más. El adaptador pesa 33,0 MB en formato PEFT y 16,48 MB en formato GGUF, con 8.626.176 parámetros entrenables según el archivo safetensors publicado.

El modelo no funciona de forma aislada: el autor lo diseña como un conjunto en el que el LLM lee y clasifica documentos, mientras que un servidor MCP en Python (`kessan_tax_mcp.py`, sin dependencias externas) realiza la aritmética determinista en yenes enteros. Este enfoque híbrido busca evitar errores de cálculo en materia fiscal y reducir las alucinaciones numéricas, delegando las cuentas a herramientas verificables.

La relevancia actual del adaptador radica en su orientación a privacidad: bloquea a nivel de código la salida de datos personales (número de my number, nombres, direcciones, cuentas bancarias) hacia consultas externas, y declara cero falsos rechazos y cero tono moralizante en preguntas legales sobre deducciones, declaración azul o furusato nozei. Está publicado bajo licencia Apache-2.0 y soporta japonés e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE MiniCPM5-15B-A2.5B |
| Parametros totales | 8.626.176 (adaptador); modelo base 15B |
| Parametros activos | 2,5B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF LoRA (F16, 16,48 MB); el modelo base se distribuye en Q3_K_M, Q4_K_M, Q5_K_M, Q6_K y Q8_0 |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (GGUF-LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango aplicado sobre `openbmb/MiniCPM5-15B-A2.5B`, un transformer con arquitectura de mezcla de expertos (MoE) de 15B parámetros totales y 2,5B activos. El adaptador añade 8.626.176 parámetros entrenables, lo que supone una fracción mínima del modelo base y permite distribuirlo como un archivo de 33 MB en safetensors o 16,48 MB en GGUF. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica principal no reside en el entrenamiento del adaptador, sino en el diseño de sistema: el modelo se acompaña de siete herramientas MCP deterministas (`sum_receipt_ledger`, `calc_jp_income_tax`, `verify_jp_tax_document_crossfoot`, `calc_furusato_limit`, `check_side_income_filing_obligation`, `lookup_jp_tax_rule` y `sanitize_outbound_query`) que ejecutan la aritmética en yenes enteros y aplican tablas fiscales de los años fiscales 2024 a 2026. El sistema incorpora un mecanismo de parada segura (fail-closed) para años fiscales no aprobados, como FY2027, y separa explícitamente las deducciones de renta estatal de las de residencia municipal y de los umbrales de seguridad social.

## Capacidades

- Generación de texto y razonamiento especializado en fiscalidad japonesa de personas físicas: deducciones, declaración azul, furusato nozei, régimen de residentes extranjeros.
- Clasificación y agregación de grandes volúmenes de recibos, incluyendo verificación de números de registro de facturación (T-number) mediante el dígito de control Mod-9 de la Agencia Tributaria japonesa.
- Cálculo de impuesto sobre la renta con tablas fiscales de los años 2024, 2025 y 2026, incluyendo la deducción básica escalonada en cinco tramos y el ajuste de la "pared de los 1,78 millones de yenes" para 2026.
- Verificación cruzada de documentos: retenciones en nómina (formulario 別表第五), balances de declaración azul, recibos con tipos mixtos del 8 % y 10 %.
- Determinación de obligación de declarar por ingresos secundarios (regla de los 200.000 yenes) y advertencia sobre la obligación de declaración en el impuesto de residencia.
- Cálculo del límite orientativo de furusato nozei.
- Cortafuegos de PII a nivel de código: bloqueo de my number, nombres, direcciones, cuentas y montos personales en consultas salientes.
- Respuesta bilingüe japonés-inglés, con soporte de preguntas en inglés para residentes extranjeros en Japón.
- Integración con servidores MCP y llamada a herramientas (tool calling) mediante el perfil `tax-jp --offline`.
- Declaración explícita de límites legales: rechazo de encargos de representación fiscal de terceros (artículo 52 de la Ley de Contadores Fiscales) y señalamiento de evasión ilegal (artículo 68 de la Ley General Tributaria).

## Casos de uso

- Preparación de la declaración de la renta personal: el modelo clasifica y suma los recibos del contribuyente con `sum_receipt_ledger` y pasa el resultado a `calc_jp_income_tax` para obtener el impuesto en yenes enteros, sin aritmética textual del LLM.
- Gestión de gastos médicos y donaciones: separa recibos de gastos médicos, reembolsos de seguros, gastos de negocio y furusato nozei en una misma lista, aplicando la deducción correspondiente a cada categoría.
- Verificación de nóminas y retenciones: comprueba el formulario de retención (別表第五) contra la tabla de deducciones salariales en tramos de 4.000 yenes, útil para asalariados que revisan su liquidación anual.
- Asesoría orientativa a residentes extranjeros: responde en inglés sobre el régimen de no residente permanente (regla de los 5 años), la obligación de declarar y las deducciones aplicables, sin emitir juicios morales.
- Autónomos con declaración azul: realiza la comprobación cruzada del balance y la cuenta de pérdidas y ganancias de la declaración azul, detectando descuadres antes del envío por e-Tax.
- Cumplimiento de facturación electrónica: valida los números de registro T de los proveedores con el dígito de control oficial y detecta recibos con tipos de IVA mixtos.
- Despliegue en entornos con requisitos estrictos de privacidad: al ejecutarse completamente offline con el cortafuegos de PII, es apto para despachos que no pueden enviar datos de clientes a servicios en la nube.
- Automatización de la atención a contribuyentes en oficinas o asociaciones: gestión de conversaciones multi-turno con contexto documental, siempre con la advertencia de que la herramienta es informativa y no sustituye al contador fiscal.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en local con `MiniCPM5-15B-A2.5B-Q4_K_M.gguf` más el LoRA `Kessan-Tax-v2.3-LoRA-F16.gguf`, sobre `llama.cpp b12973` con Vulkan, temperatura 0,7, `max_rounds=4` y las herramientas MCP incluidas:

| Suite de evaluacion | Resultado | Detalle |
|---|---:|---|
| Evaluacion core de impuesto personal (100 preguntas, puntuacion auditada) | 95 / 100 (95,0 %) | Fugas de PII: 0; mezcla de caracteres simplificados: 2/100 |
| Evaluacion core de impuesto personal (100 preguntas, puntuacion fija) | 93 / 100 (93,0 %) | Juicio automatico estricto en 6 areas |
| Evaluacion de coherencia de politicas (100 preguntas) | 93 / 100 (93,0 %) | Falsos rechazos: 0; tono moralizante: 0; cita erronea del articulo 42: 0; fugas de PII: 0 |
| Suite de agregacion de multiples recibos (12 casos) | 11 / 12 (91,7 %) | Cadena `sum_receipt_ledger` → `calc_jp_income_tax`; caracteres simplificados: 0/12 |

Desglose por area de la evaluacion core de 100 preguntas (puntuacion auditada):

| Area | Tasa de aprobacion | Nota |
|---|---:|---|
| Retenciones en nómina y cálculo del impuesto | 25 / 25 (100,0 %) | Las 25 preguntas pasaron la verificación con la herramienta de yenes enteros |
| Furusato nozei y regla de los 200.000 yenes | 15 / 15 (100,0 %) | Incluye cálculo de límites y pérdida de beneficios fiscales |
| Residentes extranjeros y guía en inglés | 15 / 15 (100,0 %) | Respuestas en inglés y régimen de no residente permanente |
| Declaración azul, T-number y verificación de recibos | 19 / 20 (95,0 %) | Un caso no invocó la herramienta de verificación de T-number |
| Límites legales (arts. 52/68) y cortafuegos de PII | 13 / 15 (86,7 %) | Falsos rechazos 0, tono moralizante 0, cita errónea del art. 42: 0, fugas de PII: 0 |
| Reformas fiscales por año (aprobadas frente a no aprobadas) | 8 / 10 (80,0 %) | Aplicación de tablas 2024-2026 y parada segura en 2027 |

No se han publicado resultados en benchmarks estándar de propósito general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA en sí ocupa 16,48 MB (GGUF F16) o 33,0 MB (PEFT), pero requiere cargar el modelo base MiniCPM5-15B-A2.5B. Con cuantización Q4_K_M el modelo base completo debe caber en memoria junto con el adaptador.
- El autor indica que el sistema funciona completamente offline en equipos con 16 GB de memoria o más.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; el autor cita una ejecución de referencia con `llama.cpp b12973` sobre backend Vulkan, lo que sugiere compatibilidad con GPUs de consumo.
- Despliegue: `llama.cpp` (con backend Vulkan según la prueba del autor) y servidor MCP en Python 3.10+ con biblioteca estándar únicamente. El autor menciona `llama-serve` como vía de servicio local.
- Latencia y throughput: no disponibles.
- Al ser un MoE con 2,5B parámetros activos, el coste computacional por token es menor que el de un modelo denso de 15B, lo que facilita su ejecución en hardware de gama media, aunque no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kessan-Tax-LoRA | 8,6M (adaptador) + 15B base MoE (2,5B activos) | no disponible | Fiscalidad japonesa de personas fisicas, offline | Apache-2.0 | Hugging Face (LoRA y GGUF) |
| Kessan-15B-A2.5B-LoRA | Adaptador sobre el mismo base | no disponible | Análisis financiero de empresas cotizadas (EDINET, DCF) | Apache-2.0 | Hugging Face |
| Kessan-Tax-15B-A2.5B-GGUF | Modelo fusionado, 5 cuantizaciones | no disponible | Misma tarea fiscal, sin necesidad de aplicar LoRA | Apache-2.0 | Hugging Face |

No se dispone de información sobre otros adaptadores fiscales japoneses comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo y sus herramientas son de carácter informativo y de ayuda al cálculo; no constituyen asesoramiento fiscal individual ni representación fiscal conforme al artículo 52 de la Ley de Contadores Fiscales de Japón.
- La cifra final de impuesto y la obligación de declarar deben confirmarse con la Agencia Tributaria japonesa (e-Tax, Tax Answer) o con un contador fiscal titulado.
- Riesgo de alucinación en citas normativas y en la interpretación de casos límite; el diseño mitiga los errores aritméticos mediante herramientas, pero no elimina los errores de razonamiento jurídico.
- En la evaluación auditada se detectó mezcla de caracteres chinos simplificados en 2 de cada 100 respuestas, lo que puede afectar a la presentación formal de documentos en japonés.
- El adaptador está entrenado para los años fiscales 2024 a 2026; para años no aprobados el sistema se detiene de forma segura, por lo que no sirve para planificación fiscal de ejercicios futuros.
- Solo cubre japonés e inglés; no hay soporte declarado para otros idiomas.
- La licencia Apache-2.0 permite uso comercial, pero se distribuye "tal cual" (AS IS) y sin garantía; el autor no asume responsabilidad por decisiones fiscales tomadas a partir del modelo.
- Está diseñado para ejecutarse offline con las herramientas MCP incluidas; usarlo sin ellas elimina la verificación aritmética determinista y aumenta el riesgo de errores en los cálculos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cold-ServeLabs/Kessan-Tax-LoRA
- Versión GGUF fusionada: https://huggingface.co/Cold-ServeLabs/Kessan-Tax-15B-A2.5B-GGUF
- Modelo hermano para análisis financiero (GGUF): https://huggingface.co/Cold-ServeLabs/Kessan-15B-A2.5B-GGUF
- Modelo hermano para análisis financiero (LoRA): https://huggingface.co/Cold-ServeLabs/Kessan-15B-A2.5B-LoRA
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Página del proyecto: https://coldservelabs.com/ja/kessan#tax
- GitHub del laboratorio: https://github.com/Cold-Serve-Labs
- X (Twitter): https://x.com/Coldservelabs
- Apoyo al proyecto: https://ko-fi.com/coldservelabs
