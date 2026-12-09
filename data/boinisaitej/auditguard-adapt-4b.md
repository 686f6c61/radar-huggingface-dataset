# boinisaitej/auditguard-adapt-4b

## Resumen

AuditGuard-Adapt-4B es un modelo de lenguaje especializado en auditoría de cumplimiento normativo, desarrollado por el usuario boinisaitej y publicado en Hugging Face. Se construye mediante ajuste fino supervisado (SFT con LoRA) sobre el modelo base Qwen/Qwen3.5-4B, y su función es recibir una cláusula contractual de proveedor o un registro de incidentes de producción y devolver un único informe JSON estrictamente válido. Ese informe incluye el texto original con todos los datos personales (PII) y credenciales redactados, las reglas de política exactas que se incumplen, una cita textual de evidencia por cada violación y una propuesta de redacción conforme (redline).

El modelo aborda dos problemas concretos en el contexto empresarial indio bajo la DPDP Act de 2023: por un lado, la fuga de cláusulas de riesgo (transferencias transfronterizas, consentimiento presunto, notificación tardía de brechas); por otro, la propia fuga de datos personales durante el proceso de revisión, ya que enviar registros con números de Aadhaar o claves de API activas a un LLM alojado constituye en sí mismo una brecha. AuditGuard-Adapt realiza ambas tareas de forma local, en una sola pasada y con salida verificable por máquina.

Con 4.539.265.536 parámetros, el modelo está pensado para ejecutarse offline como GGUF de 4 bits. Su relevancia actual radica en que ofrece una alternativa de triaje de primera pasada para revisores humanos, sin depender de servicios en la nube, y con un contrato de salida estructurado que facilita la integración en pipelines de cumplimiento. La licencia es Apache 2.0 y el único idioma declarado es el inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-4B, con torre de visión intacta) |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF de 4 bits (mencionado en la model card); otras no disponibles |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 9.1 GB); GGUF mencionado en los tags |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal (image-text-to-text) cuya torre de visión se deja intacta durante el ajuste. El entrenamiento es un SFT con LoRA de r=32 y alpha=64 aplicado sobre todas las proyecciones de atención y MLP del modelo de lenguaje (k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj), con `train_on_inputs=false`. La programación es de 4 épocas y 96 pasos de optimizador sobre 2.193 filas, con learning rate 0.0002, scheduler coseno, warmup ratio 0.08, weight decay 0.02 y LoRA dropout 0.05. La pérdida de entrenamiento bajó de 0.275 a 0.018, y la pérdida de evaluación en held-out quedó en 0.059.

El conjunto de datos se construyó con un pipeline denominado Adaption (Adaptive Data, Blueprint, Expand, Visualize, AutoScientist). Se partió de 100 semillas con etiquetas construidas por inserción (cada valor PII registrado al insertarse, incluidas formas ofuscadas que las regex no detectan) y se expandió a 2.000 filas. Una puerta de calidad estricta (esquema, cero PII residual, redacción fiel verbatim, grounding de evidencia, consistencia con el rulebook, deduplicación y decontaminación 8-gram Jaccard contra el holdout) descartó 1.747 documentos duplicados, corrigió 763 citas con PII filtrada, colapsó 179 entradas de regla duplicadas, descartó 146 etiquetas inconsistentes y 88 errores de esquema, y detectó 87 fugas de PII. Tras rebalancear con 500 contratos de plantilla, el set final de SFT quedó en 2.193 filas. El holdout de evaluación (250 filas, nunca subido para entrenamiento) incluye 125 contratos y 125 logs, con 79 casos limpios, 99 con trampas sutiles, 35 con multi-PII, 16 con PII ofuscada y 60 con varias violaciones. El rulebook interno consta de 10 reglas (DPDP-01..03, SLA-01..04, SEC-01..03) definidas en `schema.py`.

## Capacidades

- Generación de informes JSON estrictamente válidos con campos fijos: `doc_type`, `redacted_text`, `violations[].rule_id`, `violations[].evidence_quote`, `violations[].suggested_redline` e `is_compliant`.
- Redacción de PII y credenciales: Aadhaar, PAN, UPI, correo electrónico, teléfono, IP, claves de API y contraseñas, sustituidas por `[KIND_REDACTED]`, incluidas formas ofuscadas.
- Detección de violaciones de política contra un rulebook fijo derivado de la DPDP Act de 2023, las DPDP Rules de 2025 y prácticas habituales de SLA empresarial.
- Grounding de evidencia: cada violación incluye una cita que es subcadena exacta del `redacted_text`, lo que permite auditar cada marca.
- Propuesta de redline conforme para cada violación detectada.
- Clasificación de tipo de documento: `contract_clause` o `incident_log`.
- Consistencia lógica: `is_compliant` es verdadero si y solo si `violations` está vacío.
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque la torre de visión no se ajustó.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explícito.

## Casos de uso

- Triaje de contratos de proveedor: el modelo recibe una cláusula contractual y devuelve las violaciones con cita y redline, lo que permite a un revisor humano priorizar las cláusulas de riesgo antes de la revisión legal completa.
- Revisión de registros de incidentes de producción: procesa logs con datos personales y credenciales, los redacta y señala incumplimientos de las reglas SEC y SLA, todo de forma local para evitar enviar datos sensibles a servicios en la nube.
- Redacción previa a compartición: dado que el modelo sustituye PII y claves por etiquetas `[KIND_REDACTED]`, puede usarse como paso de saneamiento antes de que un documento se comparta con terceros o se introduzca en otro sistema.
- Cumplimiento de la DPDP Act en empresas indias: el rulebook fijo (DPDP-01..03) permite detectar de forma automática cláusulas de transferencia transfronteriza, consentimiento presunto y notificación tardía de brechas, alineadas con la normativa.
- Integración en pipelines de CI/CD de cumplimiento: al devolver JSON estrictamente válido, la salida puede validarse contra un esquema y usarse para bloquear despliegues o aprobaciones que incumplan políticas.
- Auditoría de contratos a gran escala: el modelo puede procesar lotes de cláusulas y logs en modo offline (GGUF de 4 bits), lo que reduce costes frente a APIs alojadas y mantiene la confidencialidad.
- Generación de redlines para negociación: la propuesta `suggested_redline` sirve como borrador de texto conforme que el equipo legal puede revisar y adaptar.

## Benchmarks y rendimiento

La model card menciona una evaluación en held-out de 250 documentos con decodificación greedy (temperatura 0) y el mismo prompt para todos los modelos, comparando contra un baseline de regex y contra `ollama:qw...` (referencia truncada en la información disponible). Sin embargo, no se proporcionan los resultados numéricos de esa comparación en la información disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.539 millones de parámetros, una cuantización de 4 bits requiere aproximadamente 2,5-3 GB solo para los pesos, más overhead de contexto y KV cache.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, es viable en GPUs de consumo con al menos 8 GB de VRAM en cuantización de 4 bits.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más en 4 bits (dato estimado, no confirmado en la model card).
- Opciones de despliegue: el modelo se distribuye en safetensors (compatible con transformers) y se menciona GGUF, lo que permite su uso con llama.cpp y Ollama. No se documentan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas numéricas en la información proporcionada. Como referencia estructural, se puede comparar con el modelo base del que deriva:

| Modelo | Parámetros | Contexto | Especialización | Licencia |
|---|---|---|---|---|
| AuditGuard-Adapt-4B | 4.539.265.536 | no disponible | Auditoría de cumplimiento DPDP, redacción de PII, salida JSON | apache-2.0 |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | Modelo generalista multimodal | no disponible en esta ficha |

No se dispone de información sobre otros modelos comparables de la misma categoría (auditoría de cumplimiento) en la documentación proporcionada.

## Limitaciones y advertencias

- No es asesoramiento legal: la model card indica explícitamente que la salida debe tratarse como triaje de primera pasada para un revisor humano.
- El rulebook es fijo e interno (10 reglas: DPDP-01..03, SLA-01..04, SEC-01..03); no cubre normativas distintas de la DPDP india ni políticas empresariales personalizadas.
- Idioma limitado al inglés; no se declara soporte multilingüe.
- Riesgo de alucinación inherente a los modelos de lenguaje, aunque el contrato de salida exige que la evidencia sea subcadena exacta del texto redactado, lo que permite verificar cada marca.
- Desbalanceo de reglas en el entrenamiento: las reglas de seguridad dominan (SEC-02 con 767 filas, SEC-01 con 543, SEC-03 con 371) frente a las reglas DPDP y SLA (145 o menos), y SLA-03 tiene solo 72 ejemplos, siendo la regla que empeoró tras el ajuste.
- La torre de visión no se ajustó; las capacidades multimodales no están validadas para la tarea de cumplimiento.
- No se documentan soporte de tool calling ni de agentes, lo que limita su integración en flujos que requieran llamadas a herramientas.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026, por lo que no hay evidencia de uso en producción ni validación independiente.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre las decisiones de cumplimiento recae en el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/boinisaitej/auditguard-adapt-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/boinisaitej/auditguard-adapt-data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma Adaption: https://adaptionlabs.ai
