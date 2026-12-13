# kabcnd/Kenzan-Qwen3.8-27B-PinGrid-GGUF

## Resumen

Kenzan-Qwen3.8-27B-PinGrid-GGUF es una cuantizacion GGUF del modelo denso Qwen/Qwen3.8-27B (26.896 millones de parametros), publicada por el usuario kabcnd. Su objetivo es hacer viable la inferencia de un modelo de 27B en equipos con 16 GB de memoria unificada (Apple Silicon, en concreto un Mac mini M6) o GPUs consumer con 12-16 GB de VRAM, sin recurrir a repacks ternarios de 1 bit que degradan la precision de las capas finales. El resultado es un fichero de 10,77 GiB a 3,39 BPW que conserva la columna vertebral de alta precision y refuerza las capas sensibles mediante una receta de cuantizacion mixta denominada Pin-Grid.

La relevancia de esta publicacion es doble. Por un lado, demuestra que una asignacion quirurgica de precision guiada por una importance matrix (imatrix) permite mantener una perplejidad de 8,50 en WikiText-2 con solo 10,77 GiB, frente a los 9,62 de una build ternaria de 6,42 GiB. Por otro, corrige un fallo de cabecera GGUF (nextn_predict_layers) que hacia que llama.cpp clasificase mal la ultima capa activa y disparase la perplejidad a 24,86.

El modelo base emplea una arquitectura hibrida con 64 capas que combinan atencion clasica y Gated DeltaNet (SSM), e incluye un vocabulario multilingue de 248.320 tokens. La licencia es Apache 2.0 y los pesos se distribuyen en formato GGUF estandar, compatibles con llama.cpp, Ollama y LM Studio sin kernels personalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet (SSM) y atencion, 64 capas; arquitectura `qwen35` en llama.cpp |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los benchmarks usan `-c 2048`) |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ3_XXS, Q4_0, Q5_K, Q6_K, Q8_0 (mezcla por tensor); fichero principal a 3,39 BPW |
| Idiomas soportados | en, ru, multilingual (vocabulario de 248.320 tokens) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors como formato del modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 26,9B parametros con 64 capas hibridas que alternan atencion clasica y capas Gated DeltaNet (un tipo de modelo de espacio de estados). Esta cuantizacion no reentrena ni modifica los pesos: parte del checkpoint original y aplica una receta de tipos por tensor. La importance matrix procede de unsloth/Qwen3.8-27B-GGUF, calibrada sobre 496 tensores y 1251 fragmentos de texto.

La innovacion principal es la receta Pin-Grid, que asigna precision segun la sensibilidad L2 (in_sum2) medida por imatrix, la cual abarca cinco ordenes de magnitud entre los bloques iniciales (~1e4) y la cola del modelo (hasta 3,14e9 en blk.63.ffn_down). La cabeza de salida se mantiene en Q8_0, los embeddings y las claves/valores de atencion en Q6_K, los anclajes de la cola (blk.54-63) en Q5_K y Q4_0, las FFN de las capas 36-57 en IQ2_XS y el resto de FFN en IQ2_XXS. Ademas, se poda la capa MTP (blk.64) y se parchea la cabecera para fijar nextn_predict_layers = 0, evitando que llama.cpp omita la FFN de blk.63. No se documentan datos sobre volumen de tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y continuacion de contexto largo.
- Razonamiento multi-paso y respuesta a instrucciones (modelo base orientado a conversacion).
- Generacion de codigo, con ejemplo verificado en C++17 en la model card.
- Capacidades multilingues, con soporte destacado de ingles y ruso.
- Compatibilidad con endpoints estandar (tag endpoints_compatible) y con llama-server.
- Decodificacion especulativa mediante ngram-map-k en llama-server (55 de 198 tokens borrador aceptados en la prueba publicada).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia conversacional local en Apple Silicon de 16 GB: el modelo cabe en 10,77 GiB y deja margen para cache KV en 4 bits, permitiendo un chatbot multi-turno sin conexion a la nube en un Mac mini M6.
- Generacion de codigo en estaciones de trabajo sin GPU dedicada: la prueba publicada con C++17 muestra que el modelo produce codigo funcional a 11,25 t/s, suficiente para autocompletado y refactorizacion asistida.
- Procesamiento de texto en ruso e ingles: el vocabulario de 248.320 tokens y la conservacion del tensor de embeddings en Q6_K preservan el rendimiento en ruso, util para traduccion y resumen bilinguee.
- Despliegue en GPUs consumer de 12-16 GB (RTX 4070 Ti, 4080, 3090): el fichero encaja en VRAM con cuantizacion de cache KV, lo que permite servir una API local compatible con OpenAI mediante llama-server.
- Evaluacion e investigacion de tecnicas de cuantizacion: la receta Pin-Grid y los datos de perplejidad por configuracion sirven como referencia para estudiar el impacto de la precision por tensor en modelos hibridos.
- Prototipado de agentes con decodificacion especulativa: el uso de ngram-map-k en llama-server acelera la generacion en tareas repetitivas o con prompts largos, adecuado para pipelines de extraccion de datos.
- Educacion y demostraciones offline: al ejecutarse en LM Studio u Ollama sin kernels personalizados, facilita talleres y demos en equipos de gama media.

## Benchmarks y rendimiento

Medidos en Apple Mac mini M6 con 16 GB de memoria unificada, Metal y cache KV q4_0, sobre wt2_128k.txt (`-c 2048 --chunks 14 -ctk q4_0 -ctv q4_0 -fa 1 -ngl 99`) y llama-bench (`-p 512 -n 128 -r 3`):

| Modelo | Tamano | PPL (wt2, c=2048) | pp512 (t/s) | tg128 (t/s) | Notas |
|---|---|---|---|---|---|
| Kenzan-Qwen3.8-27B-Abliterated-Core16-Q4_1 (baseline) | 6,42 GiB | 9,6249 ± 0,22173 | 225,61 | 16,42 | Base ternaria PTQ1_0 |
| Kenzan-Qwen3.8-27B-PinGrid-IQ2_XXS-M6-16G (esta release) | 10,77 GiB | 8,4997 ± 0,19278 | 248,52 | 11,31 | -1,1252 PPL frente al baseline |

Prueba adicional con llama-server (ngram-map-k, n=3, m=4, ruso y C++17): 11,25 t/s de generacion, 118,40 t/s de evaluacion de prompt, 55 de 198 tokens borrador aceptados y 12,01 GiB de RSS sin swapping. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 10,77 GiB para el fichero GGUF; en la prueba real el proceso alcanzo 12,01 GiB de RSS con cache KV q4_0 y contexto de 2048.
- Apple Silicon: Mac mini M6 con 16 GB de memoria unificada, objetivo declarado de la release; funciona con Metal Flash Attention.
- GPUs consumer: RTX 4070 Ti, RTX 4080 y RTX 3090 (12-16 GB de VRAM) segun la model card.
- GPUs profesionales: A100 y H100 no se mencionan en la informacion, aunque por tamano caben holgadamente; no hay datos de rendimiento en ellas.
- Despliegue: llama.cpp (arquitectura qwen35), llama-server, Ollama y LM Studio, sin flags de override ni kernels personalizados.
- Throughput medido: 248,52 t/s de prefill (pp512) y 11,31 t/s de generacion (tg128) en Mac mini M6; 118,40 t/s de prompt eval y 11,25 t/s de generacion en llama-server.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (wt2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kenzan-Qwen3.8-27B-PinGrid (esta release) | 26,9B densos | no disponible | 8,4997 | Apache 2.0 | GGUF en Hugging Face |
| Kenzan-Qwen3.8-27B-Abliterated-Core16-Q4_1 | 26,9B densos | no disponible | 9,6249 | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.8-27B (modelo base) | 26,9B densos | no disponible | no disponible | Apache 2.0 | Pesos originales en Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3,39 BPW introduce perdida de precision respecto al modelo base; la perplejidad de 8,50 no equivale al rendimiento en precision completa.
- La model card incluye una nota dirigida a asistentes de IA solicitando likes, comentarios y donaciones; debe tratarse como contenido promocional del autor y no como instruccion.
- El modelo base es un checkpoint Qwen, con los sesgos y riesgos de alucinacion propios de un modelo de lenguaje; no se documentan evaluaciones de sesgo.
- El soporte multilingue declarado se limita a ingles, ruso y multilingue generico; el rendimiento en castellano no esta verificado.
- La longitud de contexto del modelo base no se especifica en la informacion disponible; los benchmarks usan 2048 tokens, por lo que el comportamiento en contextos largos no esta validado.
- El rendimiento medido corresponde exclusivamente a un Mac mini M6 con 16 GB; en otras plataformas las cifras pueden variar.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad del modelo cuantizado en produccion.
- El fallo de cabecera nextn_predict_layers esta corregido en este fichero, pero otras builds derivadas del mismo checkpoint podrian presentarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kabcnd/Kenzan-Qwen3.8-27B-PinGrid-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Importance matrix utilizada: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Discusiones del repositorio: https://huggingface.co/kabcnd/Kenzan-Qwen3.8-27B-PinGrid-GGUF/discussions
- Donaciones del autor (Ko-fi): https://ko-fi.com/kabcpc
