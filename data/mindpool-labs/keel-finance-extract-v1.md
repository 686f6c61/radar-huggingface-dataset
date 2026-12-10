# Mindpool-Labs/keel-finance-extract-v1

## Resumen

Keel `finance-extract-v1` es un modelo de lenguaje especializado (SLM vertical) para extraccion estructurada de documentos financieros, desarrollado por Mindpool-Labs. Se trata de un fine-tuning LoRA de `google/gemma-4-E4B-it` orientado a convertir facturas, balances de situacion y cuentas de resultados en JSON estructurado con garantias aritmeticas verificables. Su proposito no es la generacion libre de texto, sino la extraccion determinista con validacion fail-closed en flujos regulados.

El modelo se distribuye como GGUF `Q8_0` (7,64 GiB) y esta disenado para ejecutarse integramente en local, dentro del perimetro de confianza del cliente, sin egreso de datos. La pieza diferencial es su acoplamiento con `keel-finance`, un validador en Rust con aritmetica de punto fijo `i128` (redondeo bancario `half_even`), verificacion de rangos de bytes UTF-8 contra el texto origen y abstencion calibrada ante baja confianza.

Con 7.463.013.674 parametros totales y licencia Apache-2.0, es relevante para equipos que necesitan automatizar contabilidad y auditoria documental sin depender de APIs externas ni aceptar salidas JSON sin verificar. Su certificacion Track S reporta paridad exacta con un oraculo Python `decimal.Decimal` sobre un conjunto sellado de 432 items.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base `google/gemma-4-E4B-it`), fine-tuning LoRA |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `Q8_0` GGUF v3 (unica publicada) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` (revision fijada `4ecc2ba63bcac23ba4a767fc87025b1450f84c9c`, Apache-2.0) y se ajusta mediante LoRA con `rank=16`, `alpha=32.0`, `lr=1.5e-4`, una epoca y 300 pasos de optimizador (`seed=42`). Los pesos LoRA se fusionan en FP32 y se cuantizan a `Q8_0` GGUF v3 mediante `llama-quantize`.

El corpus de entrenamiento es 100% sintetico y de sala limpia (Apache-2.0), generado por `tools/build_finance_pool.py`: 30 dominios corporativos estrictamente disjuntos (20 entrenamiento, 4 calibracion, 6 test sellado), con 1.200 ejemplos de entrenamiento, 208 de calibracion y 432 de test sellado. Cubre familias de maquetacion diversas, sinonimos de cabeceras, siete divisas ISO-4217 (USD, EUR, GBP, CAD, AUD, JPY, CHF) y cuatro estilos de fecha. La Jaccard enmascarada maxima entre particiones es 0,1497 (< 0,25). Se verifico paridad del 100% entre el oraculo Python `decimal.Decimal` (`ROUND_HALF_EVEN`) y el validador Rust `keel-finance` sobre los 1.840 items del corpus.

La innovacion tecnica no reside en la arquitectura del LLM sino en el contrato de validacion: cada campo extraido lleva un rango de bytes UTF-8 `{start, end}` verificado contra el documento original, se exigen identidades contables exactas (por ejemplo `total_assets = total_liabilities + total_equity`) y cualquier discrepancia aritmetica, divisa ambigua o confianza baja provoca abstencion o rechazo. La calibracion (`q8_0.fit.json`) fija `min_score_bp = 9879` y `wilson_lower_bound_bp = 9750` con el metodo `non_quote_token_logprob_exp_v1`.

## Capacidades

- Extraccion estructurada de facturas (`invoice`): lineas con `quantity * unit_price = line_total`, subtotal, impuestos, descuentos y total, con divisa ISO-4217 unica y fechas ISO-8601.
- Extraccion de balances de situacion (`balance_sheet`): activos, pasivos y patrimonio con la identidad fundamental verificada.
- Extraccion de cuentas de resultados (`income_statement`): ingresos, gastos y resultado neto, incluyendo la coherencia de signo en perdidas netas.
- Grounding por rango de bytes UTF-8 en cada campo extraido, verificado contra el texto de entrada.
- Abstencion calibrada (`abstain` o `refuse`) ante documentos desbalanceados, corruptos, con totales contradictorios o confianza insuficiente.
- Rechazo fail-closed de notas de credito y totales negativos en facturas.
- Aislamiento de cache de prefijo: el prompt no introduce bytes de `document_text` en la cache publica (verificado byte-identico).
- Sin soporte declarado de tool calling, agentes, vision ni audio.
- Multilingue: solo ingles (`en`).

## Casos de uso

- Automatizacion de cuentas a pagar: procesar lotes de facturas de proveedor en local y obtener lineas con aritmetica verificada, reduciendo revision manual a los casos que el modelo abstiene.
- Conciliacion contable de balances: extraer activos, pasivos y patrimonio de estados financieros y comprobar la identidad contable antes de cargar en el ERP.
- Cierre trimestral: extraer cuentas de resultados de multiples filiales y validar `total_revenue - total_expenses = net_income` de forma determinista.
- Auditoria documental interna: usar los rangos de bytes como trazabilidad campo a campo para justificar cada cifra ante un auditor.
- Ingesta en pipelines regulados: desplegar el GGUF con `llama.cpp` u Ollama dentro del perimetro de confianza, sin egreso de datos a APIs de terceros.
- Deteccion de documentos anomalos: aprovechar la abstencion calibrada para enrutar facturas corruptas, con divisas mezcladas o totales contradictorios a revision humana.
- Extraccion en entornos con requisitos de reproducibilidad: los pines SHA-256 del bundle permiten verificar integridad de pesos, manifiesto, pack, config y tokenizer antes de ejecutar.

## Benchmarks y rendimiento

Certificacion Track S (`passed: true`) sobre el split `sealed_test` de 432 items (330 extraibles, 102 de abstencion/desbalanceados/corruptos) y 6.000 casos adversarios de Gate 1:

| Gate | Requisito | Resultado `Q8_0` | Estado |
|---|---|---|---|
| Gate 1 - Escapes del validador | 0 / 6.000 | 0 / 6.000 | PASS |
| Gate 2 - Paridad con oraculo | 10.000 bp (100%) | 10.000 bp (317 / 317) | PASS |
| Gate 3 - Wilson lower bound (95%) | >= 9.500 bp | 9.880 bp (317 / 317 = 100,00%) | PASS |
| Gate 3 - Cobertura de extraibles | >= 8.000 bp | 9.606 bp (317 / 330 = 96,06%) | PASS |
| Gate 4 - Recall de abstencion | >= 9.500 bp | 10.000 bp (102 / 102 = 100,00%) | PASS |
| Gate 5 - Cache de prefijo byte-identica | true | true | PASS |

Calibracion: 208 items de calibracion en dominios no vistos, 150 / 150 = 100,00% de coincidencia exacta.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB con la unica cuantizacion publicada (`Q8_0`, 7,64 GiB de pesos) mas overhead de contexto.
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; RTX 4090 (24 GB) y RTX 3090 (24 GB) para estaciones de trabajo.
- Cabe en GPU de consumo con 12 GB o mas de VRAM en `Q8_0`; en tarjetas de 8 GB requeriria cuantizaciones menores, que no se distribuyen en este repositorio.
- Opciones de despliegue: `llama.cpp` (formato nativo GGUF), Ollama y servidores compatibles con endpoints GGUF; el ecosistema Keel integra el validador `keel-finance` en Rust.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Keel `finance-extract-v1` | 7.463.013.674 | no disponible | Extraccion financiera estructurada con validador determinista | Apache-2.0 | GGUF `Q8_0` en Hugging Face |
| `google/gemma-4-E4B-it` (base) | no disponible | no disponible | Modelo generalista instruido | Apache-2.0 | Pesos originales de Google |
| Alternativas generalistas tipo Llama o Qwen en rango 7-8B | ~7-8B | variable | Generacion general con JSON prompting | variable | Multiples formatos |

La comparacion con modelos generalistas no es directa: Keel anade garantias aritmeticas y de grounding que un LLM generalista no ofrece de forma nativa. No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); documentos en castellano u otros idiomas no estan cubiertos.
- Dominio restringido a tres tipos de documento (factura, balance, cuenta de resultados); fuera de ese alcance no hay garantias.
- Entrenado exclusivamente con datos sinteticos: el rendimiento sobre maquetaciones reales muy alejadas de las familias generadas puede degradarse y provocar abstenciones.
- La abstencion es parte del diseno: una tasa de cobertura del 96,06% implica que aproximadamente un 4% de documentos extraibles requieren revision humana.
- Riesgo de alucinacion mitigado por el validador, pero el modelo por si solo no debe usarse sin `keel-finance` u validacion equivalente.
- Divisa soportada limitada a USD, EUR, GBP, CAD, AUD, JPY y CHF; otras divisas ISO-4217 pueden provocar rechazo.
- Licencia Apache-2.0 permite uso comercial, pero el bundle exige pinning SHA-256 y rechaza archivos no listados en el manifiesto.
- No hay informacion publica sobre sesgos, contexto maximo ni rendimiento en produccion a escala.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta: ecosistema muy reciente y poca validacion externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mindpool-Labs/keel-finance-extract-v1
- Repositorio Keel: https://github.com/Mindpool-Labs/keel
- Estandar de gobernanza OIPS: https://github.com/Mindpool-Labs/oips
- Plano de control determinista Bowline: https://github.com/Mindpool-Labs/bowline
- Clasificador Tack: https://github.com/Mindpool-Labs/tack
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
