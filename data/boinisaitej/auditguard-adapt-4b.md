# boinisaitej/auditguard-adapt-4b

## Resumen

AuditGuard-Adapt-4B es un modelo de lenguaje especializado en auditoría de cumplimiento normativo, desarrollado por el usuario boinisaitej sobre el modelo base Qwen/Qwen3.5-4B. Su función concreta es recibir una cláusula contractual de proveedor o un registro de incidentes de producción y devolver un informe JSON estrictamente válido que incluye el texto con todos los datos personales y credenciales redactados, las reglas de política exactas que se incumplen, una cita de evidencia literal por cada violación y una propuesta de redacción conforme.

El modelo resuelve dos problemas simultáneos: la detección de cláusulas de riesgo (transferencias offshore, consentimiento presunto, notificación tardía de brechas) y la fuga de datos personales durante el propio proceso de revisión, ya que permite ejecutar la auditoría de forma local sin enviar información sensible a un LLM alojado. Está afinado mediante SFT con LoRA sobre el modelo base y se distribuye también en formato GGUF de 4 bits para inferencia offline.

La relevancia actual del modelo radica en su enfoque de salida estructurada y verificable: cada bandera de incumplimiento incluye una cita que es subcadena exacta del texto redactado, lo que permite auditar cada decisión del modelo. El rulebook interno se deriva de la DPDP Act india de 2023, las DPDP Rules de 2025 y prácticas habituales de SLA empresarial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B), fine-tuning LoRA |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF de 4 bits (mencionado en la model card); otros no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal con torre de visión (el pipeline declarado es image-text-to-text). El fine-tuning se realizó mediante SFT con LoRA de rango 32 y alpha 64 aplicado a todas las proyecciones de atención y MLP del modelo de lenguaje, dejando la torre de visión sin tocar y con `train_on_inputs=false`. El entrenamiento consistió en 4 épocas y 136 pasos de optimizador sobre 2.928 filas, con una pérdida de entrenamiento que bajó de 0,281 a 0,011 y una pérdida de evaluación en held-out de 0,054.

El conjunto de datos se construyó en varias etapas sobre la plataforma Adaption: 100 semillas generadas por plantilla con etiquetas construidas por inserción (registrando cada valor PII en el momento de la inserción, incluidas formas ofuscadas), una expansión a 2.000 filas mediante Adaption Expand, y un filtro de calidad estricto que rechazó 407 de las 2.100 filas por duplicados, fugas de PII, citas de evidencia no fieles, entradas de reglas duplicadas, etiquetas inconsistentes con el rulebook y errores de esquema. Posteriormente se añadieron 500 contratos de plantilla para reequilibrar reglas infrarrepresentadas y 735 filas específicas para corregir la regresión de la regla SLA-03 (de 72 a 254 ejemplos). El conjunto final de SFT contiene 2.928 filas y está publicado como `train_sft.jsonl`.

La innovación técnica principal es el contrato de salida estricto: el modelo debe devolver un JSON con campos fijos (`doc_type`, `redacted_text`, `violations[].rule_id`, `violations[].evidence_quote`, `violations[].suggested_redline`, `is_compliant`) y el rulebook interno consta de 10 reglas (DPDP-01 a DPDP-03, SLA-01 a SLA-04, SEC-01 a SEC-03). El control de contaminación se realiza dividiendo cada familia de plantillas por paridad de índice, de modo que semillas y holdout nunca comparten plantilla de redacción.

## Capacidades

- Generación de informes JSON estrictamente válidos con esquema fijo y verificable.
- Redacción de PII y credenciales: Aadhaar, PAN, UPI, correo electrónico, teléfono, IP, claves de API y contraseñas, incluidas formas ofuscadas, sustituidas por `[KIND_REDACTED]`.
- Detección de violaciones de política con identificador de regla (10 reglas del rulebook interno).
- Cita de evidencia literal: cada violación incluye una subcadena exacta del texto redactado, lo que permite auditar la decisión.
- Propuesta de redacción conforme (`suggested_redline`) para cada violación detectada.
- Clasificación del tipo de documento (`contract_clause` o `incident_log`).
- Determinación de cumplimiento global (`is_compliant`) coherente con la lista de violaciones.
- Capacidad multimodal heredada del modelo base (pipeline image-text-to-text), aunque el fine-tuning no entrena la torre de visión.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Triaje de contratos de proveedor: el modelo recibe una cláusula contractual y devuelve las reglas incumplidas con cita literal y redacción propuesta, lo que permite a un revisor humano validar rápidamente las cláusulas de riesgo antes de la firma.
- Revisión de registros de incidentes de producción: a partir de un log con datos personales, el modelo redacta Aadhaar, PAN, UPI, correo, teléfono, IP, claves de API y contraseñas, y señala violaciones de las reglas SEC y SLA, todo en una sola pasada y de forma local.
- Cumplimiento de la DPDP Act en entornos con requisito de residencia de datos: al ejecutarse como GGUF de 4 bits offline, evita enviar información personal a un LLM alojado, lo que reduce el riesgo de brecha durante la propia revisión.
- Automatización de la primera pasada en flujos de aprobación legal: el JSON estructurado se puede integrar en un pipeline que enrute automáticamente los contratos con violaciones a revisión humana y archive los conformes.
- Auditoría de notificaciones de brecha: el modelo detecta plazos de notificación lentos (reglas SLA) y propone una redacción conforme con el plazo exigido.
- Verificación de transferencias internacionales de datos: identifica cláusulas de transferencia offshore (reglas DPDP) y sugiere texto alternativo que cumple con el rulebook.
- Generación de informes de cumplimiento machine-checkable: al incluir citas de evidencia como subcadenas exactas, el resultado se puede validar programáticamente antes de incorporarlo a un sistema de gestión de cumplimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de entrenamiento: pérdida de entrenamiento de 0,281 a 0,011 y pérdida de evaluación en held-out de 0,054. El holdout consta de 250 filas (125 contratos y 125 logs) con 79 casos limpios, 99 con trampas sutiles, 35 con múltiples PII, 16 con PII ofuscada y 60 con varias violaciones, pero no se presentan cifras de precisión, recall ni F1 sobre él.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4.539 millones de parámetros, en FP16 requiere aproximadamente 9 GB de VRAM solo para pesos; en cuantización de 4 bits (GGUF) se estima en torno a 3-4 GB para pesos, más overhead de contexto.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en GPUs de consumo con suficiente VRAM, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: probablemente sí en cuantización de 4 bits, pero no se confirma en la documentación.
- Opciones de despliegue: transformers (librería declarada), GGUF para inferencia offline. No se mencionan vLLM, llama.cpp, Ollama ni TGI de forma explícita.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (auditoría de cumplimiento con salida JSON estructurada) ni datos de rendimiento que permitan una comparación rigurosa con alternativas.

## Limitaciones y advertencias

- No es asesoramiento legal: el modelo aplica un rulebook interno fijo derivado de la DPDP Act india de 2023, las DPDP Rules de 2025 y prácticas de SLA, y su salida debe tratarse como triaje de primera pasada para un revisor humano.
- El rulebook es fijo (10 reglas) y no cubre normativas de otras jurisdicciones ni cambios legislativos posteriores.
- Solo soporta inglés; no se declaran capacidades multilingües.
- Riesgo de alucinación en la generación de citas de evidencia o redlines, aunque el diseño exige que la cita sea subcadena exacta del texto redactado para permitir su verificación.
- La regla SLA-03 sufrió una regresión en la versión v1 y se corrigió en v2 con datos específicos; conviene validar el comportamiento en esa regla antes de producción.
- El fine-tuning no entrena la torre de visión, por lo que las capacidades multimodales heredadas del modelo base no están adaptadas a la tarea de auditoría.
- Licencia Apache 2.0: permite uso comercial, pero no se ofrecen garantías sobre la exactitud del cumplimiento normativo.
- El modelo tiene 141 descargas y 0 likes en el momento de la ficha, lo que indica una validación externa muy limitada.
- No se han publicado resultados de benchmarks en el holdout, por lo que el rendimiento real en producción es desconocido.

## Enlaces

- Hugging Face: https://huggingface.co/boinisaitej/auditguard-adapt-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/boinisaitej/auditguard-adapt-data
- Plataforma Adaption: https://adaptionlabs.ai
- Gráfico de Visualize: https://adaptionlabs.ai/app/chat/visualize/a6009544-1b35-43a8-859c-73f16a090085
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
