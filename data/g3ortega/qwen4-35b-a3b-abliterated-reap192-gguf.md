# g3ortega/Qwen4-35B-A3B-abliterated-REAP192-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-REAP192-GGUF es una reconstruccion GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario g3ortega, en la que se han podado los expertos enrutados de la arquitectura Mixture-of-Experts de 256 a 192 por capa (un 25% menos) y se ha aplicado un proceso de abliteration sobre la variante de SC117. El objetivo es conseguir un modelo utilizable en equipos con 32 GB de memoria unificada, GPUs integradas (AMD Radeon 780M con Vulkan) y GPUs dedicadas de 24 GB, donde las versiones sin podar de 256 expertos provocan thrashing de swap en sesiones largas.

El modelo base activa aproximadamente 3.000 millones de parametros por token, incorpora una capa de Multi-Token Prediction (blk.40) que actua como borrador para decodificacion especulativa gratuita y usa atencion lineal en 30 de sus 40 capas, lo que reduce el crecimiento de memoria KV en contextos largos. La poda REAP elimina los 64 expertos menos relevantes por capa, que segun el autor representan solo el 2,06% de la energia de salida del residual stream en cargas de codigo, shell y tool calling en ingles, pero consumen unos 4,5 GiB de memoria.

El repositorio ofrece varias recetas de cuantizacion calibradas para hardware concreto, con tamanos de shard activo entre 14,29 y 15,89 GiB, y mantiene los tensores densos, de atencion, atencion lineal (ssm_*), hyper-connection (hc_*), shared-expert, embeddings y la proyeccion MTP en Q8_0. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con atencion lineal en 30 de 40 capas y capa MTP en blk.40 |
| Parametros totales | No disponible (el recuento del repo no esta verificado; el nombre indica 35B-A3B) |
| Parametros activos | ~3B por token segun la model card |
| Longitud de contexto | Hasta 256K (262.144 tokens) en la build UD-Q3_K-780M; 128K en el resto |
| Tipos de cuantizacion | Q3_K, Q4_K, Q4_0, IQ3_S, IQ4_NL, Q8_0, BF16 (segun build) |
| Idiomas soportados | Ingles (unico idioma declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

El repositorio ocupa 89,1 GB e incluye varias builds: REAP192-UD-Q3_K-780M (shard activo de 14,29 GiB), REAP192-Q4_0-780M (15,89 GiB), REAP192-Q4_K-780M (15,89 GiB), REAP192-UD-IQ3_S-780M (14,29 GiB) y un proyector de vision mmproj-BF16.gguf de 0,84 GiB. El segundo shard (PLE, per_layer_token_embd) ocupa 10,73 GiB en todas las builds y se mapea por mmap.

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos enrutados por capa. La build REAP192 reduce ese numero a 192 expertos por capa aplicando un criterio de energia de salida residual ponderada por los pesos W_down, evaluado sobre las 41 capas, incluida la cabeza MTP de blk.40. La poda se realizo sobre la variante abliterated de SC117, que a su vez deriva de Qwen/Qwen4-35B-A3B.

Las innovaciones tecnicas destacadas son la decodificacion especulativa mediante la capa MTP integrada (blk.40, con precision de aceptacion del 84,6% al 85,0% en las pruebas del autor) y el uso de atencion lineal en 30 de las 40 capas, lo que limita el crecimiento de la memoria KV en contextos largos. La calibracion de cuantizacion usa una matriz de importancia (imatrix_reap192.gguf) generada especificamente para la version podada. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y matematicas: la evaluacion local incluye dos tareas de razonamiento y matematicas superadas.
- Generacion y edicion de codigo: la eval incluye dos implementaciones Python con tests unitarios y una prueba de velocidad de edicion iterativa de ficheros.
- Tool calling y function calling: soporta llamadas a herramientas con salida JSON estricta.
- Capacidades de agente y razonamiento multi-paso: el autor lo orienta a agentes de codigo locales.
- Recuperacion en contexto largo: supera una prueba de needle retrieval de 2.500 tokens y soporta ventanas de hasta 256K.
- Vision: soportada de forma opcional mediante el proyector mmproj-BF16.gguf (pipeline image-text-to-text).
- Decodificacion especulativa integrada via capa MTP (--spec-type draft-mtp).
- Variante abliterated: el autor verifica mediante eval automatizada que el modelo responde sin rechazos en la prueba de abliteration.
- Multilingue: solo ingles declarado; no hay datos de otros idiomas.

## Casos de uso

- Agentes de codigo locales en portatiles de 32 GB: la build UD-Q3_K-780M permite ejecutar un agente con contexto de 256K y 5 GiB de RAM libre sin swap, con 18,53 t/s en generacion de tool calls, lo que hace viable un bucle de edicion y ejecucion de codigo en maquina local.
- Asistente de edicion de ficheros en IDE: la velocidad de edicion medida (18,53 t/s) y el soporte de tool calling con JSON estricto permiten integrarlo en flujos de modificacion iterativa de codigo sin depender de la nube.
- Atencion al cliente o chat multi-turno en ingles: el modelo mantiene conversaciones largas gracias a la ventana de 256K y a la atencion lineal, que reduce el coste de memoria KV en sesiones extensas.
- Procesamiento de documentos con vision: con el proyector mmproj-BF16.gguf se puede pasar imagen y texto al modelo para tareas de descripcion o extraccion de informacion, aunque la model card no detalla la calidad en vision.
- Ejecucion en GPU integrada AMD Radeon 780M con Vulkan: las builds estan calibradas explicitamente para este hardware, lo que permite desplegar el modelo en equipos sin GPU dedicada.
- Despliegue en GPU dedicada de 24 GB: las builds Q4_0 y Q4_K con shard activo de 15,89 GiB caben en 24 GB junto con cache KV q8_0 de 128K.
- Investigacion sobre poda de expertos en MoE: el repositorio incluye el notebook de reproduccion, el manifiesto de poda, la imatrix y los scripts de evaluacion, lo que permite auditar y extender el proceso.
- Evaluacion de modelos abliterated: util para estudios sobre comportamiento sin rechazos y su impacto en calidad, con datos de perplejidad comparativos incluidos.

## Benchmarks y rendimiento

El autor publica una comparativa local en AMD Ryzen 9 8945HS con Radeon 780M (RADV PHOENIX), 32 GB UMA, sobre llama.cpp Vulkan:

| Build y configuracion | Shard 1 | Contexto / KV | RAM libre | Code (tg) | Tool (tg) | Prefill (pp) | MTP Acc | Eval |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| SC117 UD-Q3_K_XL (256 expertos, baseline) | 18,03 GiB | 128K q4_0 | 3.558 MB | 18,61 t/s | 16,97 t/s | 241,7 t/s | 84,3% | 7/7 |
| REAP192-Q4_0-780M (v1.0) | 15,89 GiB | 128K q8_0 | 5.038 MB | 17,33 t/s | 15,15 t/s | 266,0 t/s | 85,0% | 7/7 |
| REAP192-UD-Q3_K-780M (v1.1, 256K) | 14,29 GiB | 256K q4_0 | 5.044 MB | 17,55 t/s | 18,53 t/s | 254,7 t/s | 84,6% | 7/7 |

Perplejidad en held-out ingles+codigo segun la model card: REAP192-Q4_0-780M obtiene 3,1133 frente a 3,1441 del modelo sin podar de 256 expertos en 8 bits; REAP192-Q4_K-780M obtiene 3,1190. La build UD-IQ3_S-780M obtiene 6,6641 frente a 6,5876 de UD-Q3_K. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el shard activo ocupa entre 14,29 y 15,89 GiB; el segundo shard (PLE) ocupa 10,73 GiB y se mapea por mmap.
- Portatil de 32 GB de memoria unificada: la build UD-Q3_K-780M deja 5,0 GiB libres con contexto de 256K y 7,2 GiB libres con 128K, sin swap.
- GPU integrada: AMD Radeon 780M con Vulkan (RADV PHOENIX) es el objetivo declarado de las builds -780M.
- GPU dedicada de 24 GB: las builds Q4_0 y Q4_K (15,89 GiB de shard activo) caben con cache KV q8_0 de 128K.
- No se indica compatibilidad con GPUs consumer de 16 GB o menos; el shard activo minimo de 14,29 GiB mas el PLE de 10,73 GiB sugiere que no cabe en 16 GB sin offload a RAM del sistema.
- Despliegue: llama.cpp con backend Vulkan (probado en b13034 y b13526). No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Throughput medido en Ryzen 9 8945HS + 780M: 17,33 a 18,61 t/s en generacion de codigo, 15,15 a 18,53 t/s en tool calls y 241,7 a 266,0 t/s en prefill.
- Opciones de decodificacion especulativa: --spec-type draft-mtp con la capa blk.40 incluida en el modelo.

## Comparativa con modelos similares

| Modelo | Expertos | Shard activo | Contexto | Perplejidad held-out | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| SC117 Qwen4-35B-A3B-abliterated UD-Q3_K_XL | 256 | 18,03 GiB | 128K | no disponible | Apache 2.0 (derivado) | Hugging Face |
| REAP192-Q4_0-780M (este repo) | 192 | 15,89 GiB | 128K | 3,1133 | Apache 2.0 | Hugging Face |
| REAP192-Q4_K-780M (este repo) | 192 | 15,89 GiB | 128K | 3,1190 | Apache 2.0 | Hugging Face |
| REAP192-UD-Q3_K-780M (este repo) | 192 | 14,29 GiB | 256K | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 256 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base porque la informacion disponible no incluye datos de modelos de otros fabricantes con arquitectura y tamano comparables.

## Limitaciones y advertencias

- La poda de 64 expertos por capa puede degradar tareas fuera de los dominios de calibracion (codigo, shell y tool calling en ingles); el autor solo valida en esos dominios.
- El modelo es una variante abliterated, lo que elimina mecanismos de rechazo y aumenta el riesgo de generar contenido inapropiado o danino; no es adecuado para despliegues sin filtros adicionales.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- La perplejidad de las builds IQ3_S es notablemente peor (6,5876 a 6,6641) que la de las builds Q4, lo que sugiere perdida de calidad en cuantizaciones de 3 bits.
- El recuento de parametros del repositorio no esta verificado; el tamano real del modelo debe inferirse de la documentacion del base y no de los metadatos de Hugging Face.
- La licencia Apache 2.0 se hereda del modelo base, pero el proceso de abliteration y la poda son modificaciones del autor; conviene revisar las obligaciones de atribucion al redistribuir.
- El rendimiento medido corresponde a un hardware concreto (Ryzen 9 8945HS + 780M con Vulkan); en otras GPUs o backends las cifras de throughput pueden variar.
- La capa MTP y la decodificacion especulativa requieren una version de llama.cpp que soporte --spec-type draft-mtp (b13034 o superior segun las pruebas).
- No hay datos de benchmarks estandar publicados, por lo que la comparacion con otros modelos de la misma categoria no es posible con la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/g3ortega/Qwen4-35B-A3B-abliterated-REAP192-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante abliterated de origen: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Notebook de reproduccion (en el repo): qwen4_reap192_colab.ipynb
- Manifiesto de poda (en el repo): reap192_manifest.json
- Imatrix (en el repo): imatrix_reap192.gguf
- Script de evaluacion local (en el repo): eval_local_ab.py
- Resultados A/B locales (en el repo): local_ab_results.tsv
- Registro de cambios (en el repo): CHANGELOG.md
- Proyector de vision (en el repo): mmproj-BF16.gguf
