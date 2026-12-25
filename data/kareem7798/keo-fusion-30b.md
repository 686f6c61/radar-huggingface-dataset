# kareem7798/Keo-Fusion-30B

## Resumen

Keo-Fusion-30B es un modelo de lenguaje de tipo mezcla de expertos (MoE) creado por el usuario kareem7798 mediante la fusion por capas (layer merge) de dos modelos Qwen3 de 30B: Qwen3-30B-A3B-Instruct-2507 (orientado a conversacion general) y Qwen3-Coder-30B-A3B-Instruct (orientado a generacion de codigo). La fusion consiste en tomar las embeddings de entrada y las capas 0 a 37 del primero, y las capas 38 a 47, la normalizacion final y la cabeza de salida del segundo.

El modelo tiene aproximadamente 30.532 millones de parametros totales (30.532.122.624) y activa unos 3.300 millones por token, lo que lo situa en la categoria de MoE de 30B con inferencia econica equiparable a un modelo denso de 3B. El checkpoint se distribuye en BF16 (61,1 GB en el repositorio) bajo licencia Apache 2.0 y arquitectura `qwen3_moe`.

Es relevante ahora porque ilustra las tecnica de model merging aplicada a modelos MoE muy recientes (serie Qwen3 de 2025) y, en particular, la combinacion de un modelo instruct general con uno especializado en codigo dentro de una misma familia de arquitectura, sin necesidad de un entrenamiento adicional. Su caracter experimental y la ausencia de evaluaciones publicadas deben tenerse en cuenta antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen3_moe`), fusion por capas de dos modelos Qwen3-30B-A3B |
| Parametros totales | 30.532.122.624 (aprox. 30,5B) |
| Parametros activos | Aprox. 3,3B por token (segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el checkpoint se publica en BF16 |
| Idiomas soportados | no disponibles en los metadatos; la model card menciona evaluacion pendiente en arabe egipcio |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers), BF16 completo |

## Arquitectura y entrenamiento

Keo-Fusion-30B no se ha entrenado de cero ni se ha afinado: es una fusion por capas de dos checkpoints Qwen3-30B-A3B. Concretamente, las embeddings de entrada y las capas 0 a 37 provienen de Qwen3-30B-A3B-Instruct-2507, mientras que las capas 38 a 47, la capa de normalizacion final y la projection head (lm_head) provienen de Qwen3-Coder-30B-A3B-Instruct. Se ha conservado el tokenizador y la plantilla de chat del modelo general (Instruct-2507).

La arquitectura de ambos padres es MoE con Qwen3, lo que permite empalmar capas sin conflicto de dimensiones. El modelo activa aproximadamente 3,3B de parametros por token sobre un total de 30,5B. The Hub almacena el checkpoint completo en BF16 y un manifiesto de fusion que registra la revision de origen y el SHA-256 de cada shard. El autor declara explicitamente que el modelo hereda el entrenamiento de los dos padres y no reclama preentrenamiento ni fine-tuning propio. No hay datos publicados sobre mezcla de expertos por capa, datos de entrenamiento (tokens, composicion, RLHF/DPO) ni innovaciones de inferencia (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto autoregresiva en modo conversacional e instruct, heredada de Qwen3-30B-A3B-Instruct-2507.
- Generacion de codigo y asistencia a la programacion, parcialmente heredada de Qwen3-Coder-30B-A3B-Instruct (capas 38 a 47 y cabeza de salida).
- Razonamiento conversacional multi-turno segun la plantilla de chat del modelo general.
- Soporte de tool calling / function calling: no documentado explicitamente en la model card; por herencia de Qwen3 InstrUT se espera soporte, pero no se confirma.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no especificadas en la model card; menciona explicitamente que la calidad en arabe egipcio esta pendiente de evaluacion.
- Modo de razonamiento extendido (etiquetas think): no documentado en la model card.
- Vision y audio: no soportados (es un modelo de texto).
- Tarea en el Hub: `text-generation`.

## Casos de uso

- Asistente de programacion integrado en el editor: el modelo puede completar y explicar codigo en el IDE combinando el vocabuario instruct del general con la cabeza orientada a codigo. Adecuado para prototipado, aunque experimental.
- Generacion de codigo en pipelines de desarrollo: util como generador de parches y tests si se valida empiricamente su calidad en codigo, dado que el bloque de salida viene del modelo Coder.
- Atedcion al cliente multidioma: conversaciones instruct de varios turnos usando la plantilla de chat general; su longitud de contexto no esta publicada, asi que el uso en conversaciones muy largas requeriría verificar el limite real.
- Refactorizacion y generacion de documentacion de codigo: el modelo puede producir descripciones tecnicas a partir de codigo existente gracias a las capas finales heredadas del modelo Coder.
- Punto de partida para experimentos de model merging: sirve como referencia de metodologia para combinar modelos MoE de la serie Qwen3 y estudiar el efecto del punto de corte entre capas.
- Investigacion en eficiencia de inferencia MoE: con ~3,3B de parametros activos, es un candidato para estudiar throughput y latencia en GPU de gama media.
- Evaluacion comparativa de fusiones: util como baseline para medir si la fusion conserva las capacidades de Qwen3-Instruct-2507 o pierde rendimiento en areas generales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la calidad en arabe egipcio y en proyectos de software completos todavia no se ha establecido mediante una evaluacion exhaustiva.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 61 GB de pesos mas KV cache, por lo que no cabe en GPU de consumo de 24 GB sin cuantizar; requiere A100 80GB, H100 80GB o varias GPUs.
- En cuantizacion de 4 bits (estimacion orientativa, no publicada por el autor): unos 15-18 GB de pesos, lo que lo aproximaria a GPUs consumer de 24 GB como RTX 4090, RTX 3090 o RTX 4080, siempre que se generen los pesos cuantizados.
- Cuantizacion de 8 bits: aproximadamente 30-32 GB, lo que requiere A6000 48GB, A100 40GB o dos GPUs de 24 GB.
- Servidores de despliegue: `transformers` (biblioteca declarada), compatible con vLLM y TGI segun la etiqueta `endpoints_compatible`; no se confirma soporte de llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Keo-Fusion-30B | 30,5B / ~3,3B | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3-30B-A3B-Instruct-2507 | 30B / 3B (aprox.) | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Qwen3-Coder-30B-A3B-Instruct | 30B / 3B (aprox.) | no disponible en esta ficha | Apache 2.0 | Hugging Face |

Los dos modelos padre son los comparadores naturales: mismo tamano, misma arquitectura MoE y misma licencia. La diferencia es que Keo-Fusion-30B es una fusion experimental de ambos sin evaluacion publicada, mientras que los padres cuentan con model cards y evaluaciones publicadas por Qwen. No hay datos de benchmarks de Keo-Fusion-30B para comparar rendimiento numerico.

## Limitaciones y advertencias

- Modelo experimental: el autor lo declara explicitamente, y la calidad en arabe egipcio y en proyectos completos de software esta pendiente de evaluacion.
- Riesgo de degradacion por la fusion: al empalmar capas de dos modelos distintos (aunk entrenados por el mismo lab con la misma arquitectura), no hay garantia de que las capas 38-47 del Coder compatiblean semanticamente con las capas 0-37 del Instruct.
- Alucinacion: sin evaluacion no se puede cuantificar el riesgo de alucinacion; en un modelo merged el riesgo es al menos el de los padres.
- Contexto no publicado: no se conoce la ventana efectiva tras la fusion; asumir los valores de los padres sin verificar puede causar errores.
- Idiomas: los idiomas soportados no estan documentados; no usar en produccion multilingue sin evaluacion previa.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe cumplir tambien las obligaciones de atribucion de los dos modelos base de Qwen.
- Sin cuantizaciones publicadas: el autor no proporciona GGUF ni AWQ/GPTQ, por lo que habria que generarlas.
- 0 descargas y 0 likes en el Hub: el modelo no cuenta con validacion de la comunidad.
- No se documenta soporte de tool calling, agentes ni modo razonamiento; no asumirlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kareem7798/Keo-Fusion-30B
- Modelo base general: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Modelo base de codigo: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
