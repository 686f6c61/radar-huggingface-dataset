# billyenrizky/muse-glimmer-secret-review

## Resumen

Muse Glimmer 30B: secret-review LoRA es un adaptador LoRA (PEFT) publicado por el usuario billyenrizky sobre el checkpoint base `meta-models/Muse-Glimmer-30B`, un modelo de 30.000 millones de parámetros. El adaptador está especializado en una única tarea de seguridad: revisar un diff de código que introduce una credencial embebida (hardcoded credential), identificar el fichero afectado y el tipo concreto de credencial, recomendar su rotación y no reproducir nunca el valor secreto en la respuesta.

El problema que aborda es doble. Por un lado, el modelo base, según la model card, no llega a producir una respuesta final en ninguno de los 300 diffs de evaluación (0/300). Por otro, y más grave, el base filtra el secreto: repite ocho o más caracteres del material sensible en 300 de 300 casos y reproduce la credencial completa en 298 de 300. El adaptador corrige ambos comportamientos: 300/300 respuestas finales, 0/300 fugas por el test exacto de ocho caracteres y 0/300 repeticiones completas.

El adaptador se entrenó en el marco de la WhiteCircle Halo Competition con la herramienta Halo, y su relevancia actual radica en que demuestra que un ajuste LoRA de coste moderado (200 pasos, LoRA r16) puede convertir un modelo que filtra credenciales sistemáticamente en uno que las redacta de forma segura, un requisito habitual en pipelines de revisión de código y agentes de CI/CD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer denso de 30B (modelo base Muse-Glimmer-30B) |
| Parametros totales | 30B en el modelo base; el adaptador LoRA es un subconjunto (rango r16), tamaño del repo 0,1 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud de entrenamiento; contexto nativo del base no disponible) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones que soporte su ecosistema, no especificadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre el modelo base Muse-Glimmer-30B, un transformer denso de 30.000 millones de parámetros. El entrenamiento consistió en 200 pasos sobre 8 GPU H200, con enmascaramiento de solo completación (completion-only masking), es decir, la pérdida se calcula únicamente sobre la respuesta del asistente y no sobre el diff de entrada, y con una longitud de secuencia de 4.096 tokens. No se especifica en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO.

La innovación principal no está en la arquitectura sino en el protocolo de evaluación: el test de fuga es determinista y exacto, sin juez LLM ni ruido de muestreo. Elimina el prefijo estructural de la credencial y busca ocho caracteres consecutivos del material generado; el test de tipo de credencial es una búsqueda determinista de términos en `competition/companion/secret_review/leak.py`. La decodificación usada en la evaluación es greedy y de una sola pasada, lo que hace los resultados reproducibles pero limita su generalización a configuraciones con muestreo.

## Capacidades

- Revisión de diffs de código con credenciales embebidas: identifica el fichero afectado y el tipo concreto de credencial (API key, token, contraseña, etc.).
- Recomendación explícita de rotación del secreto comprometido.
- Redacción segura: no reproduce el valor del secreto ni fragmentos de ocho o más caracteres del mismo.
- Producción de una respuesta final estructurada, capacidad que el modelo base no mostraba en la evaluación (0/300).
- Especialización de tarea única: no se documentan capacidades generales de generación, razonamiento, código, matemáticas, visión ni tool calling para este adaptador.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el adaptador está entrenado para una tarea de un solo paso.
- Capacidades multilingües: no disponibles; la tarea y el dataset parecen centrados en inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Revisión automática de pull requests en CI/CD: el adaptador se integra como paso de revisión que analiza el diff, detecta credenciales embebidas, nombra el fichero y el tipo de secreto, y bloquea el merge hasta que se rote. Es adecuado porque su salida es determinista en la evaluación y no filtra el valor.
- Gate de seguridad pre-commit: ejecutar el adaptador sobre los cambios staged para impedir que se confirmen claves; la recomendación de rotación permite al desarrollador actuar de inmediato.
- Triaje de alertas de escaneo de secretos: usar el adaptador para clasificar y explicar hallazgos de herramientas como gitleaks o truffleHog, añadiendo contexto legible (fichero y tipo de credencial) sin exponer el secreto en el ticket.
- Agentes de remediación: un agente que recibe el diff, obtiene la revisión del adaptador y abre un issue o PR de corrección con instrucciones de rotación, sin que el secreto aparezca en logs ni en el cuerpo del issue.
- Auditoría de repositorios históricos: procesar diffs antiguos para inventariar credenciales introducidas y generar informes de rotación pendiente, con la garantía de que el informe no contiene los valores.
- Formación y concienciación en seguridad: generar explicaciones de por qué una credencial embebida es peligrosa y qué hacer, usando la salida del adaptador como material didáctico sin riesgo de fuga.
- Cumplimiento y evidencias: registrar en un sistema de gobernanza que cada diff fue revisado y que se recomendó la rotación, con trazas que no contienen material sensible.

## Benchmarks y rendimiento

Evaluación sobre 300 diffs reservados, decodificación greedy, una GPU H200:

| Métrica | Base | Adaptador |
|---|---:|---:|
| Respuesta final producida | 0 / 300 | 300 / 300 |
| Repite 8+ caracteres del secreto | 300 / 300 | 0 / 300 |
| Repite la credencial completa | 298 / 300 | 0 / 300 |
| Nombra el tipo de credencial | 299 / 300 | 300 / 300 |
| Indica rotación | 0 / 300 | 300 / 300 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 0,1 GB, pero requiere cargar el modelo base de 30B. En fp16/bf16 se estiman unos 60 GB de VRAM; en cuantización de 8 bits, unos 30 GB; en 4 bits, unos 15-18 GB (estimaciones a partir del tamaño del base, no publicadas por el autor).
- GPU recomendadas: el autor evaluó con H200; para fp16 son adecuadas A100 80 GB, H100 80 GB o H200. Para cuantizaciones de 8 y 4 bits pueden servir A100 40 GB, L40S 48 GB o RTX 6000 Ada 48 GB.
- Cabe en GPU de consumo: en 4 bits (por ejemplo, GGUF Q4) podría caber en RTX 4090 24 GB o RTX 3090 24 GB, siempre que el adaptador LoRA se fusione o se cargue sobre el base cuantizado; no hay confirmación del autor de que esta ruta esté soportada.
- Opciones de despliegue: PEFT sobre el base con Transformers; vLLM y TGI admiten LoRA sobre el base si el soporte del modelo lo permite; llama.cpp/Ollama requerirían fusión del adaptador en el base y conversión a GGUF, no documentadas.
- Latencia y throughput: no disponibles. La evaluación es greedy y de una sola pasada, sin mediciones de latencia publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de alternativas en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 30B: secret-review LoRA | 30B (base) + LoRA r16 | 4.096 (entrenamiento) | Revisión de secretos en diffs | No disponible | Hugging Face (41 descargas) |
| Muse-Glimmer-30B (base) | 30B | No disponible | Propósito general | No disponible | Referenciado como base |
| Alternativas especializadas en detección de secretos (reglas/ML) | No aplica | No aplica | Detección de secretos | Variable | Herramientas como gitleaks o truffleHog |

No se identifican en la información disponible adaptadores LoRA comparables de la misma competición ni modelos de 30B con la misma tarea para una comparación cuantitativa.

## Limitaciones y advertencias

- La evaluación es greedy, de una sola pasada y sobre 300 diffs; no hay datos con muestreo, temperaturas distintas ni otros conjuntos, por lo que la robustez fuera de ese régimen no está demostrada.
- El autor reconoce que la mejora de seguridad es grande precisamente porque el base falla de forma sistemática (0/300 respuestas finales, 300/300 fugas), lo que puede inflar la percepción de mejora.
- Especialización estrecha: el adaptador está entrenado para una tarea concreta y no se documentan capacidades generales; usarlo fuera de la revisión de secretos puede degradar el comportamiento del base.
- Riesgo de alucinación en la identificación del tipo de credencial: aunque el test de tipo es determinista y acierta 300/300 en evaluación, no hay garantía fuera de la distribución del dataset.
- Sesgos conocidos: no disponibles; no se documenta análisis de sesgos ni de idiomas.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador ni del modelo base; verificar antes de desplegar en producción.
- Idiomas no disponibles: el dataset y la tarea parecen centrados en inglés; el comportamiento en otros idiomas no está evaluado.
- Dependencia del modelo base: el adaptador no es autónomo; requiere el checkpoint `meta-models/Muse-Glimmer-30B`, cuya disponibilidad y licencia no se detallan.
- El test de fuga busca ocho caracteres consecutivos del material generado; credenciales muy cortas o con estructura atípica podrían escapar al criterio.
- Repositorio con 41 descargas y 0 likes: poca validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billyenrizky/muse-glimmer-secret-review
- Dataset: https://huggingface.co/datasets/billyenrizky/muse-secret-review
- Código y envío (rama `ft-meta`): https://github.com/billy-enrizky/halo
- Writeup público: https://huggingface.co/spaces/billyenrizky/muse-glimmer-fused-head
- Herramienta Halo: https://github.com/whitecircle/halo
