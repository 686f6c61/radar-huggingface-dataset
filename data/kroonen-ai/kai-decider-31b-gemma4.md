# kroonen-ai/kai-decider-31b-gemma4

## Resumen

kai-decider-31b-gemma4 es un modelo de decisión construido por kroonen-ai sobre google/gemma-4-31B-it (revisión `842da37`) mediante un fine-tuning con LoRA que después se fusionó en los pesos base. No es un modelo generativo al uso: lee un estado (texto o JSON) y una o varias preguntas tipadas (`choice`, `noul`, `score`) y devuelve, leyendo la distribución del siguiente token sobre las etiquetas de las opciones, una probabilidad para cada opción. No escribe texto.

El modelo resuelve el problema de convertir un LLM grande en un clasificador y estimador de probabilidades calibrado con una interfaz declarativa (el formato "Typed Decisions" y el endpoint `/v1/systemone`). Las probabilidades están calibradas con una temperatura por tipo de pregunta ajustada sobre un split de calibración reservado. Su relevancia actual radica en que permite usar un modelo de 31 000 millones de parámetros como motor de decisión estructurado dentro de pipelines, en lugar de parsear texto libre.

Se distribuye bajo la licencia propietaria muse-spark-open, está pensado para la White Circle Halo Competition y solo declara soporte de inglés. El repositorio ocupa 62,6 GB y acumula 128 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (Gemma 4), fine-tuning LoRA fusionado |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | 32768 tokens (valor usado en los comandos de vLLM y SGLang) |
| Tipos de cuantizacion | GGUF (repo rob-x-ai), MLX 4-bit y 8-bit, NVFP4 (repo rob-x-ai), bfloat16 en el repo principal |
| Idiomas soportados | en |
| Licencia | muse-spark-open (licencia "other", enlace en el repo) |
| Formato de pesos | safetensors (transformers); GGUF, MLX y NVFP4 en repos derivados |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 31B-it, un transformer multimodal de tipo image-text-to-text, y se ha adaptado mediante LoRA con la herramienta Halo (whitecircle/halo) y posterior fusión de los adaptadores. La innovación principal no está en la arquitectura sino en la cabeza de decisión: el modelo no genera texto, sino que lee la distribución del siguiente token sobre las etiquetas de las opciones (A a Z, luego AA a ZZ, hasta 255 opciones por pregunta) y devuelve probabilidades. El repositorio incluye `decision.json` y `decision_template.jinja`, que transformers 5.26 o superior interpreta.

Los datos de entrenamiento son 117 870 filas en seis familias, publicadas como kroonen-ai/kai-decider-data. Todas las etiquetas proceden de anotaciones gold de datasets públicos o de construcción (el código que genera una fila fija su etiqueta); ninguna es un juicio de un modelo. El profesor Muse Spark Open (en Baseten) redacta el texto de los escenarios sintéticos según una especificación, y una segunda llamada del profesor descarta los escenarios cuyo texto no coincide con su especificación. La familia `typed_public` recastrea decisiones tipadas a partir de anotaciones de datasets públicos, solo con filas de uso comercial, sobre texto y JSON. Las temperaturas de calibración por tipo de pregunta son 1.02 para `choice`, 0.938 para `noul` y 0.88 para `score`.

## Capacidades

- Clasificación de decisión tipada con tres tipos de pregunta: `choice` (probabilidad por criterio), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel y valor esperado).
- Lectura de estados en texto libre o JSON estructurado.
- Salida de probabilidades calibradas por temperatura, sin generación de texto.
- Hasta 255 opciones por pregunta (etiquetas A-Z y AA-ZZ).
- Endpoint HTTP `/v1/systemone` en transformers serve, vLLM 0.35.0 y SGLang 1.0.0.
- Despliegue en CPU, Apple silicon y GPU NVIDIA mediante Ollama, llama.cpp, MLX, vLLM y SGLang.
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque la model card no documenta su uso en el modo decisión.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Modo thinking: el despliegue en vLLM recomienda desactivarlo (`enable_thinking: false`); no se documenta su comportamiento en el modo decisión.

## Casos de uso

- Enrutamiento de tickets de soporte: con un estado en texto ("el cliente fue cobrado dos veces") y preguntas `choice` sobre el equipo responsable (billing, shipping, tech) y `noul` sobre si se pide reembolso, el modelo devuelve probabilidades que se pueden umbrar para asignar automáticamente.
- Validación de facturas y cuentas por pagar: dado un JSON con proveedor, importe, estado de pago y fecha de vencimiento, preguntas `choice` (paid, overdue, draft) y `score` de urgencia permiten priorizar la cola de finanzas sin parsear texto libre.
- Triaje de alertas en producción: un estado con métricas o logs y una pregunta `score` sobre severidad devuelve el valor esperado, que se puede usar como señal continua para escalado.
- Moderación y clasificación de contenido: preguntas `noul` sobre si un texto cumple una política concreta, con la probabilidad calibrada como umbral configurable.
- Extracción de decisiones en pipelines de datos: recastrar anotaciones existentes a formato de decisión tipada para construir datasets etiquetados de forma consistente.
- Sistemas de recomendación con criterios múltiples: preguntas `choice` sobre categorías y `score` sobre preferencia, combinando probabilidades en una función de puntuación.
- Automatización de back office con estados JSON: cualquier proceso que reciba registros estructurados y requiera una decisión discreta (aprobar, rechazar, revisar) con probabilidad asociada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 62 GB de pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 80 GB para contexto largo.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX PRO 6000 (usada por el autor para verificar vLLM y SGLang) y GPUs Blackwell para el export NVFP4.
- Consumer GPU: no cabe en bfloat16 en tarjetas de 24 GB; las versiones GGUF y MLX 4-bit/8-bit están pensadas para CPU, Apple silicon y GPUs NVIDIA de gama consumer, aunque no se detallan requisitos exactos.
- Opciones de despliegue: transformers 5.26+ (`pipeline("decision")` y `transformers serve`), vLLM 0.35.0 (`--logprobs-mode raw_logprobs`), SGLang 1.0.0, Ollama, llama.cpp y MLX.
- Configuración de servicio documentada: `--max-model-len 32768`, `--max-num-seqs 256` en vLLM; `--context-length 32768`, `--mem-fraction-static 0.85`, `--max-running-requests 256` en SGLang.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de alternativas comparables documentadas en la información proporcionada. Como referencia estructural, el modelo se apoya en google/gemma-4-31B-it (mismo tamaño, licencia Gemma) pero lo transforma en un clasificador de decisión con licencia muse-spark-open, por lo que la comparación directa con el modelo base no es equivalente en tarea.

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| kai-decider-31b-gemma4 | 31,27 B | 32768 | Decisión tipada con probabilidades | muse-spark-open |
| google/gemma-4-31B-it | 31 B (aprox.) | no disponible | Generación image-text-to-text | Gemma |
| Alternativas de clasificación calibrada | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se documenta rendimiento en castellano ni en otros idiomas.
- No genera texto: cualquier caso de uso que requiera explicaciones o salidas libres necesita un modelo generativo adicional.
- Riesgo de alucinación: aunque las etiquetas de entrenamiento son gold o construidas, el modelo puede asignar probabilidades altas a opciones incorrectas en estados fuera de distribución.
- En vLLM y SGLang, el prompt de decisión se construye desde la plantilla de chat y no desde `decision_template.jinja`, por lo que en aproximadamente una de cada diez preguntas de Typed Decisions la respuesta principal difiere de la del repo (verificado en una RTX PRO 6000).
- El pipeline `decision` de transformers requiere cargar primero el modelo y pasarlo manualmente; `pipeline("decision", model="...")` construiría una cabeza sin entrenar.
- La licencia muse-spark-open es propietaria y debe revisarse antes de uso comercial; no es una licencia de código abierto.
- El modelo está asociado a la White Circle Halo Competition, lo que puede condicionar su mantenimiento y soporte a largo plazo.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/kroonen-ai/kai-decider-31b-gemma4
- Licencia: https://huggingface.co/kroonen-ai/kai-decider-31b-gemma4/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/kroonen-ai/kai-decider-data
- Repositorio Halo: https://github.com/whitecircle/halo
- GGUF: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-GGUF
- MLX 4-bit: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-MLX-4bit
- MLX 8-bit: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-MLX-8bit
- NVFP4: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-NVFP4
- Ollama: https://ollama.com/kroonen-ai/kai-decider-31b-gemma4
