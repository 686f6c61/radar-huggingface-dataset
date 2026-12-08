# distil-labs/distil-qwen3.5-4b-invoice-decision

## Resumen

Distil-Qwen3.5-4B-Invoice-Decision es un modelo de lenguaje especializado desarrollado por distil labs, obtenido mediante destilación y ajuste fino supervisado de Qwen3.5-4B. Su tarea es muy concreta: recibe una factura de proveedor, la orden de compra (PO) y el albarán de recepción de mercancías, ejecuta cuatro comprobaciones en orden y emite una decisión de pago codificada en una de cinco etiquetas (approve, hold_no_po, hold_quantity, hold_price, hold_total).

El modelo forma parte de una canalización de procesamiento de facturas publicada en abierto y representa la variante "solo decisión", diseñada para comparar un modelo que razona explícitamente con un sistema determinista (Jev) sobre una salida que ambos pueden producir. La relevancia práctica está en que un modelo de 4.200 millones de parámetros alcanza 98 decisiones correctas sobre 100 facturas de prueba, frente a 79 de media del sistema determinista y 76-81 de varios modelos generalistas de referencia en modo sin razonamiento.

Arquitectura transformer densa (familia Qwen3.5), 4.205.751.296 parámetros totales y licencia Apache 2.0. El modelo está entrenado exclusivamente en inglés, con importes en una única divisa, sobre datos sintéticos generados por un modelo profesor (GLM 5.3 con razonamiento alto) a partir de 40 ejemplos semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5), ajuste fino con LoRA rango 64 fusionado |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado; safetensors en precision completa; otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en distil-labs/distil-qwen3.5-4b-invoice-decision-gguf |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso de 4,2 mil millones de parámetros, sobre el que se aplica un ajuste fino LoRA de rango 64 durante 4 épocas, fusionando los pesos al final. La tarea se formula como respuesta a pregunta con salida JSON: el modelo razona primero en un formato fijo y corto (comprobaciones en orden de política, una línea por línea de factura, suma acumulada y parada en el primer fallo) y después emite `{"decision": "<label>"}`. La mediana de tokens de razonamiento en el conjunto de prueba es de 272,5.

Los datos de entrenamiento son completamente sintéticos: 40 ejemplos semilla escritos por el equipo y 4.156 ejemplos generados por el profesor GLM 5.3 con esfuerzo de razonamiento alto. No se documenta en la información disponible el uso de RLHF o DPO; el método descrito es destilación supervisada sobre salidas del profesor. La innovación principal no es arquitectónica sino de formato: el razonamiento estructurado y determinista permite al modelo detectar errores de suma acumulada en totales de línea que los modelos de un solo paso pasan por alto.

## Capacidades

- Razonamiento estructurado previo a la respuesta, con formato fijo entrenado y parada en el primer fallo de política.
- Clasificación de decisiones de cuentas a pagar en cinco etiquetas: approve, hold_no_po, hold_quantity, hold_price, hold_total.
- Emparejamiento de líneas de factura con líneas de orden de compra por artículo, tolerando orden distinto y nombres o abreviaturas propias del proveedor.
- Comprobación de cantidades facturadas frente a cantidades recibidas.
- Comprobación de precio unitario con tolerancia del 2 % sobre el precio de la orden de compra.
- Verificación de totales con suma acumulada de líneas y reglas de flete condicionadas a la orden de compra.
- Salida JSON estricta y consumible por máquina.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multilingües según la información disponible.

## Casos de uso

- Automatización de la aprobación de facturas en cuentas a pagar: el modelo recibe factura, orden de compra y albarán, y devuelve una etiqueta de decisión que el ERP puede consumir directamente para pagar o retener, con la traza de razonamiento como justificación auditable.
- Detección de discrepancias de precio: al comparar cada línea con la orden de compra y aplicar la tolerancia del 2 %, captura sobreprecios sutiles (por ejemplo, un 1,8 % por encima) que un humano o un sistema de un solo paso tiende a dejar pasar.
- Control de sobrefacturación de cantidades: compara cantidad facturada con cantidad recibida por artículo, útil en recepciones parciales o entregas fragmentadas.
- Validación de totales y fletes: recalcula la suma de líneas y aplica la regla de flete permitido o no permitido según la orden de compra, detectando errores aritméticos del proveedor.
- Triaje previo a revisión humana: las facturas que el modelo marca como hold se enrutan a un revisor con la etiqueta concreta del fallo, reduciendo el tiempo de revisión y estandarizando el criterio de política.
- Evaluación comparativa de sistemas deterministas: sirve como referencia para medir si un motor de reglas (tipo Jev) pierde casos que un modelo que razona sí captura, dentro de un proceso de selección de proveedor de software financiero.
- Prototipado rápido de políticas de aprobación: al ser un modelo pequeño y con licencia permisiva, permite experimentar con variantes de política y formatos de entrada en entornos de desarrollo antes de fijar reglas de producción.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 100 facturas de prueba (32 aprobables, 20 de ellas casi límite; 60 con un fallo; 8 con dos fallos):

| Modelo | Decisiones correctas (de 100) |
|---|---|
| Distil-Qwen3.5-4B-Invoice-Decision (este modelo) | 98 |
| GPT-5.6 Luna, reasoning high | 100 |
| GLM 5.3, reasoning high (profesor) | 96 |
| GPT-5.6 Luna, reasoning off | 81 |
| Jev, media de tres configuraciones (84, 77, 75) | 79 |
| Gemini 3.5 Flash Lite | 76 |
| Qwen3.5-4B sin ajustar, thinking on, mismo prompt | 0,41 (evaluación LLM-as-a-judge) |

El modelo captura los 16 totales erróneos del conjunto de prueba; sus dos errores son fallos en la suma acumulada de totales de línea en el rango de miles. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): en torno a 8,5-9 GB solo para pesos, más overhead de contexto y caché KV.
- VRAM estimada en cuantización GGUF de 8 bits: aproximadamente 4,5-5 GB; en 4 bits, aproximadamente 2,5-3 GB (estimaciones a partir del número de parámetros; no publicadas por el autor).
- GPU recomendadas para producción: A100, H100 o L40S para servicio concurrente con vLLM; una RTX 4090 (24 GB) es suficiente para una instancia en BF16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 4-8 bits y en 12-16 GB en BF16.
- Opciones de despliegue: vLLM (comando documentado por el autor con `vllm serve`), llama.cpp mediante el repositorio GGUF, y cualquier runtime compatible con endpoints OpenAI; Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles. La mediana de 272,5 tokens de razonamiento por petición condiciona la latencia, que en un 4B es del orden de décimas de segundo a pocos segundos según hardware y cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decisiones correctas (100 facturas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Distil-Qwen3.5-4B-Invoice-Decision | 4,2 B (denso) | No disponible | 98 | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen3.5-4B sin ajustar | 4,2 B (denso) | No disponible | 0,41 (LLM-as-a-judge) | Segun modelo base | Hugging Face |
| GPT-5.6 Luna, reasoning high | No disponible | No disponible | 100 | Propietaria | API |
| GLM 5.3, reasoning high (profesor) | No disponible | No disponible | 96 | Propietaria | API |
| Gemini 3.5 Flash Lite | No disponible | No disponible | 76 | Propietaria | API |

La comparación relevante es frente a los modelos generalistas de API: el modelo ajustado de 4,2 B supera a Gemini 3.5 Flash Lite y a GPT-5.6 Luna sin razonamiento, y se queda a dos puntos del mejor resultado absoluto, con la ventaja de ser desplegable en local y con licencia Apache 2.0.

## Limitaciones y advertencias

- Entrenado para una única tarea y una única política de aprobación; no es un asistente general y su rendimiento fuera de ese dominio no está garantizado.
- Degrada si se modifica el system prompt de entrenamiento; el autor exige mantenerlo exactamente igual y usar temperatura 0.
- Requiere razonamiento activado (`enable_thinking: true`); sin él, el comportamiento no está documentado y previsiblemente empeora.
- Datos de entrenamiento sintéticos, en inglés, con una sola divisa y una empresa ficticia (Northwind); la transferencia a facturas reales, otros idiomas o múltiples divisas no está validada.
- Riesgo de alucinación en la traza de razonamiento y en sumas acumuladas: los dos errores documentados son precisamente fallos de suma en totales de miles.
- El conjunto de prueba es de 100 facturas; la métrica tiene alta varianza y no sustituye a una validación con datos propios.
- No soporta tool calling, agentes, visión ni multilingüismo según la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el modelo; conviene mantener revisión humana en decisiones de pago de alto importe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/distil-labs/distil-qwen3.5-4b-invoice-decision
- Version GGUF: https://huggingface.co/distil-labs/distil-qwen3.5-4b-invoice-decision-gguf
- Repositorio de la canalizacion (datos, test set y configuracion): https://github.com/distil-labs/invoice-processing-pipeline
- Directorio de entrenamiento del decisor: https://github.com/distil-labs/invoice-processing-pipeline/tree/main/training/decider
- Modelo de decision con grounding: https://huggingface.co/distil-labs/distil-qwen3.5-4b-invoice-grounded-decision
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Web de distil labs: https://www.distillabs.ai
- GitHub de distil labs: https://github.com/distil-labs
- Hugging Face de distil labs: https://huggingface.co/distil-labs
- LinkedIn: https://www.linkedin.com/company/distil-labs/
- Slack de la comunidad: https://distil-labs-community.slack.com/join/shared_invite/zt-36zqj87le-i3quWUn2bjErRq22xoE58g
- X: https://x.com/distil_labs
