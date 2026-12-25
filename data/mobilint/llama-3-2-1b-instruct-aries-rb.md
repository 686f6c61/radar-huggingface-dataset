# mobilint/Llama-3.2-1B-Instruct-aries-rb

## Resumen

`mobilint/Llama-3.2-1B-Instruct-aries-rb` es una compilación del modelo `meta-llama/Llama-3.2-1B-Instruct` de Meta preparada por Mobilint para ejecutarse sobre su NPU aries-rb. No se trata de un modelo nuevo ni de un fine-tuning: es el mismo checkpoint de Llama 3.2 1B Instruct, cuantizado a 8 bits y compilado con un runtime propietario (`transformers-mblt` y `vllm-mblt`) para el acelerador de Mobilint.

El repositorio incluye tanto los pesos en `safetensors` como el artefacto compilado `decoder.mxq` (1,3 GB) que carga el runtime de la NPU, además de un manifiesto de runtime y un proxy en Python. La variante publicada es `w8-s1024-c16k-cut3-all`, con pesos en 8 bits en todas las proyecciones y activaciones en 8 o 16 bits según la capa.

Su relevancia es acotada pero concreta: permite desplegar un modelo conversacional de 1B parámetros en hardware NPU de Mobilint con una pérdida de precisión mínima frente al modelo en coma flotante (98,82 % de retención en MMLU 5-shot). Está pensado para integradores de ese hardware, no para uso general en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), compilado para NPU aries-rb |
| Parametros totales | 262.668.288 (metadatos del Hub); ~1,24B nominales del modelo base Llama 3.2 1B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens de secuencia (`maxSequenceLength`); caché de hasta 16384 (`maxCacheLength`); longitudes de caché de prefill 4096, 8192 y 12288 |
| Tipos de cuantizacion | Pesos en 8 bits en todas las proyecciones; activaciones en 8 bits (head, key, query, router, value) y 16 bits (ffn.down, ffn.gate, ffn.up, output). Sin sobrescritura de bits por capa |
| Idiomas soportados | no disponible en la información del repositorio (heredados del modelo base) |
| Licencia | llama3.2 (la del modelo base; el repositorio no concede derechos adicionales) |
| Formato de pesos | `safetensors` (1,05 GB) y artefacto compilado `decoder.mxq` (1,33 GB); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 1B Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU en el bloque feed-forward. El repositorio no aporta detalles adicionales sobre el entrenamiento del modelo base; toda la información de entrenamiento corresponde a Meta y no se reproduce aquí.

Lo específico de esta release es el proceso de compilación para la NPU aries-rb. La variante `w8-s1024-c16k-cut3-all` fija una secuencia máxima de 1024 tokens, una caché de hasta 16384 y longitudes de prefill de 4096, 8192 y 12288. El runtime admite tres modos de núcleo (`single`, `global4`, `global8`), todos compilados en el mismo artefacto, con tamaños de chunk de prefill de 128, 256 y 512 tokens respectivamente; `config.json` selecciona uno al cargar, por defecto `global8`. El batch size del runtime es 1. La calibración se realizó con el dataset `mobilint/Llama-3.2-1B-Instruct_CalibrationDataset`.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Llama 3.2 1B Instruct.
- Razonamiento básico y respuesta a instrucciones en formato chat (checkpoint Instruct).
- Generación de código y matemáticas elementales, limitada por el tamaño de 1B parámetros.
- Soporte de tool calling y function calling según el modelo base (no verificado en esta compilación).
- Capacidades multilingües según el modelo base; el repositorio no declara lista de idiomas.
- No incluye visión, audio ni modo de razonamiento extendido (etiquetas think): Llama 3.2 1B es solo texto.
- Ejecución en NPU aries-rb con modos de núcleo configurables y salida bit-exacta entre las celdas de despliegue y de evaluación.

## Casos de uso

- Asistente conversacional embebido en dispositivos con NPU aries-rb: el modelo cabe en el acelerador con pesos de 8 bits y ofrece respuestas en tiempo real con batch 1, adecuado para interfaces de voz o chat local sin conexión a la nube.
- Clasificación y enrutado de intenciones en pipelines de atención al cliente: con 1024 tokens de secuencia es suficiente para turnos cortos y permite decidir a qué servicio derivar cada consulta.
- Generación de resúmenes cortos y extracción de campos en documentos de hasta 1024 tokens: útil en flujos de digitalización en el borde donde no se quiere enviar datos a un servidor.
- Autocompletado y asistencia de redacción en aplicaciones de escritorio o móviles con NPU: la ventana de 1024 tokens cubre párrafos individuales y la latencia del acelerador es baja al ser un modelo de 1B.
- Prototipado de agentes simples con tool calling en entornos de laboratorio sobre hardware Mobilint: permite validar el runtime `transformers-mblt` y `vllm-mblt` antes de escalar a modelos mayores.
- Evaluación comparativa de cuantización en NPU: al publicar la retención frente al modelo en coma flotante (98,82 % en MMLU), sirve como referencia para medir el impacto de otras variantes de compilación.
- Filtrado y moderación de contenido en el dispositivo: clasificación de textos cortos con un modelo instructivo pequeño y sin dependencia de servicios externos.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Acc | 0,4363 | 0,4415 | 98,82 % |

La evaluación se realizó sobre el conjunto completo con el mismo protocolo y selección de muestras para el modelo en coma flotante. Las celdas `w8-s1024-c16k-cut3-all` (despliegue) y `w8-b16-s1024-c4k-cut3-global8` (evaluación con batch) se compilaron desde el mismo NDE y producen salidas bit-exactas, por lo que comparten la puntuación. No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb; el modelo no está pensado para ejecutarse en GPU convencional mediante este repositorio.
- Tamaño en disco: 14,2 GB de repositorio, con `decoder.mxq` de 1,33 GB y `model.safetensors` de 1,05 GB.
- VRAM estimada para inferencia en GPU: no disponible; la cuantización a 8 bits con activaciones de 8/16 bits sugiere del orden de 1,5-2 GB, pero no está documentado.
- GPU recomendadas: no disponible; el runtime `vllm-mblt` está orientado a la NPU aries-rb.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada.
- Opciones de despliegue: `transformers-mblt` (con `trust_remote_code=True`) y `vllm-mblt` 0.11.0, que fue el runtime usado en la evaluación.
- Latencia y throughput: no disponibles; el runtime usa batch size 1 y chunk de prefill de 512 tokens en modo `global8`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU 5-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Llama-3.2-1B-Instruct-aries-rb | ~1,24B (262,7M en metadatos) | 1024 (seq), 16384 (caché) | 0,4363 (NPU) / 0,4415 (float) | llama3.2 | Hugging Face, requiere runtime Mobilint |
| meta-llama/Llama-3.2-1B-Instruct | ~1,24B | 128K nominales en el modelo base | no disponible en esta ficha | llama3.2 | Hugging Face, uso general en GPU |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32K | no disponible en esta ficha | Apache 2.0 | Hugging Face, uso general |
| Gemma 2 2B Instruct | ~2,6B | 8K | no disponible en esta ficha | Gemma Terms | Hugging Face, uso general |

La comparación relevante es con el propio modelo base: esta release sacrifica contexto (1024 tokens de secuencia frente a los 128K del original) a cambio de ejecución en NPU con cuantización de 8 bits y una retención del 98,82 % en MMLU. Frente a alternativas de tamaño similar como Qwen2.5-1.5B o Gemma 2 2B, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0 o Gemma Terms) y el hardware objetivo.

## Limitaciones y advertencias

- El modelo está compilado específicamente para la NPU aries-rb; no es portable a GPU sin recurrir al checkpoint original de Meta.
- La longitud de secuencia está limitada a 1024 tokens en la compilación, muy por debajo del contexto nominal del modelo base.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución; el repositorio no concede derechos adicionales.
- El repositorio requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar `proxy_llama.py` antes de usarlo en producción.
- Al ser un modelo de 1B parámetros, el riesgo de alucinación es alto en tareas de conocimiento factual y razonamiento complejo.
- No se declara lista de idiomas soportados en el repositorio; el comportamiento multilingüe depende del modelo base y no está verificado en esta compilación.
- El batch size del runtime es 1, lo que limita el throughput en escenarios de alta concurrencia.
- Los sesgos conocidos son los del modelo base Llama 3.2 1B Instruct y no se han caracterizado de forma específica en esta release.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/Llama-3.2-1B-Instruct-aries-rb
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Checkpoint upstream referenciado: `meta-llama/Llama-3.2-1B-Instruct@9213176726f574b556790deb65791e0c5aa438b6`
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Llama-3.2-1B-Instruct_CalibrationDataset/tree/0f06cf88c26b1fd546eaa46cfd0e1e2697c363f1
- Licencia Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
