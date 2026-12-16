# janghaneul/Qwen4-35B-A3B-MACaQ-R-EXL3

## Resumen

Qwen4-35B-A3B-MACaQ-R-EXL3 es una cuantizacion mixta en formato EXL3 (MUL1, 4,68 bpw nominales) del checkpoint BF16 Qwen/Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario janghaneul. El modelo base es un MoE multimodal de 35.000 millones de parametros totales con 3.000 millones activos (segun el nombre A3B) y torre de vision, orientado a tareas image-text-to-text. La cuantizacion se genero directamente desde el BF16 original, usando la asignacion de bits del GGUF MACaQ-R-Q4 como referencia.

El checkpoint se distribuye en 11 shards safetensors: el cuerpo del modelo (lenguaje, MTP y torre de vision) ocupa 22,00 GiB en EXL3 MUL1, mientras que la tabla de embeddings N-gram (PLE, 128 tensores) se mantiene en BF16 sin perdida y suma 38,15 GiB, para un total de 60,15 GiB. La actualizacion del 13 de diciembre de 2026 sustituyo la torre de vision y el PLE cuantizados por versiones BF16 sin perdida, reduciendo el Max KLD un 35 % y el delta de perplejidad un 42 % en evaluacion de 32K.

Es relevante porque demuestra que una cuantizacion agresiva de 4,68 bpw puede acercarse al BF16 en KLD y perplejidad (delta PPL de +0,000138 frente a 1,06176 en 32K) manteniendo el modelo en una GPU de consumo de 24 GiB, a cambio de requerir un runtime con soporte de MUL1 mixto (ExLlamaV3 adaptado o Nefon) y de gestionar el PLE en RAM del host o por streaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con MTP y torre de vision |
| Parametros totales | 35B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | 3B (segun nombre A3B; no verificado) |
| Longitud de contexto | no disponible (evaluado a 32K en la model card) |
| Tipos de cuantizacion | EXL3 MUL1 mixto nominal 4,68 bpw; LM head 8-bit EXL3 MUL1; MTP 5-bit EXL3 MUL1; torre de vision BF16; PLE BF16 sin perdida |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (11 shards, 60,15 GiB en total) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidad de vision, etiquetado como qwen4_moe en el repositorio. La cuantizacion conserva la estructura completa: red de lenguaje, cabeza LM, modulo MTP (multi-token prediction) y torre de vision. La asignacion de bits por capa y tensor es mixta y sigue la distribucion del GGUF MACaQ-R-Q4; los tensores EXL3 se generaron directamente desde el checkpoint BF16 de Qwen, sin fusionar LoRA ni aplicar modificaciones adicionales a los pesos base.

La innovacion tecnica principal es el tratamiento diferenciado de componentes: el cuerpo del modelo se comprime a EXL3 MUL1 (22,00 GiB), pero la torre de vision y la tabla de embeddings N-gram (PLE, 128 tensores) se mantienen en BF16 sin perdida. El PLE se reparte en 8 shards de 4,77 GiB y se indexa en model.safetensors.index.json, lo que permite cargarlo directamente en RAM del host y evitar su descompresion durante el decode. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base recibio RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de vision en BF16.
- Prediccion multi-token (MTP) para decodificacion especulativa integrada en el checkpoint.
- Soporte de cuantizacion mixta MUL1 en EXL3, con tensores de distinto bit-width conviviendo en el mismo checkpoint.
- Ejecucion en GPU AMD (ROCm) y NVIDIA mediante ExLlamaV3 y Nefon.
- Capacidades de tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles.

## Casos de uso

- Inferencia multimodal en GPU de consumo: el cuerpo de 22,00 GiB cabe en una Radeon RX 7900 XTX de 24 GiB (configuracion probada por el autor), permitiendo describir imagenes, responder preguntas sobre capturas o extraer informacion de documentos escaneados sin servidor dedicado.
- Despliegue local con PLE en RAM del host: en equipos con 96 GiB o mas de RAM, mantener el PLE BF16 residente en memoria host ofrece el mayor throughput de decode, adecuado para asistentes personales con contexto largo.
- Servicio con streaming de PLE desde NVMe: en sistemas de 64 GiB o menos, la opcion --mmap-ngram de Nefon permite servir el modelo cargando shards bajo demanda, util para estaciones de trabajo con VRAM limitada.
- Evaluacion de calidad de cuantizaciones: el checkpoint incluye datos de KLD y perplejidad frente al BF16 que sirven como referencia para comparar tecnicas de cuantizacion (EXL3, GGUF Q8_K_XL, Q4_K_M, IQ3_XXS) en tareas de compresion de modelos MoE.
- Prototipado de pipelines image-text-to-text: la torre de vision sin perdida permite experimentar con tareas de vision-lenguaje sin la degradacion que introduciria una torre cuantizada.
- Investigacion en decodificacion especulativa: el modulo MTP en 5-bit EXL3 incluido en el checkpoint permite medir ganancias de velocidad frente a decodificacion autoregresiva estandar.

## Benchmarks y rendimiento

Evaluacion de KLD a 32K frente al BF16 de referencia (32.752 predicciones, Nefon v0.4.0, KV INT8 por grupo de 32):

| PLE | KLD medio (nats) | P95 KLD | Max KLD | PPL (BF16: 1,06176) | Delta PPL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 PLE (version actual) | 0,000991 | 0,000488 | 0,7985 | 1,06190 | +0,000138 | 99,737 % |
| EXL3 PLE 8-bit (anterior) | 0,000979 | 0,000473 | 1,2301 | 1,06199 | +0,000236 | 99,747 % |

Comparativa EXL3 frente a GGUF (2.044 predicciones, ventanas de 512 tokens, MTP desactivado):

| Modelo | bpw | KLD medio | P95 KLD | PPL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Unsloth UD-Q8_K_XL | 9,03 | 0,04042 | 0,08807 | 3,6668 | 95,89 % |
| MACaQ-R EXL3 MUL1 | 5,12 | 0,04569 | 0,13946 | 3,6790 | 95,16 % |
| Mia AI EXL3 24GB | 4,60 | 0,05456 | 0,16507 | 3,6774 | 94,52 % |
| Huawei MACaQ-R Q4_K_M | 5,27 | 0,06540 | 0,17123 | 3,6579 | 93,79 % |
| DeAlign UNCENSORED Q8_0 + BF16 PLE | 8,60 | 0,07541 | 0,21542 | 3,6519 | 93,40 % |
| ISTA-DASLab GSQ-RCO IQ3_XXS | 3,46 | 0,13197 | 0,49703 | 3,5253 | 90,46 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 22,00 GiB para el cuerpo EXL3 (lenguaje, MTP y torre de vision) mas overhead de KV cache; el PLE BF16 de 38,15 GiB se carga en RAM del host o por streaming.
- GPU recomendadas: Radeon RX 7900 XTX (24 GiB) es la configuracion probada por el autor con Nefon y ExLlamaV3 adaptado; no hay datos publicados para A100, H100 o RTX 4090.
- RAM del host: 96 GiB o mas para mantener el PLE BF16 residente y maximizar el throughput de decode; 64 GiB o menos requiere --mmap-ngram con streaming desde NVMe.
- Despliegue: ExLlamaV3 adaptado y Nefon; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI (el formato EXL3 MUL1 mixto no es compatible con esos runtimes).
- Latencia y throughput: no disponibles; la model card solo indica cualitativamente que el PLE en RAM ofrece la mayor velocidad de decode.

## Comparativa con modelos similares

| Modelo | Formato | bpw | Tamano | KLD medio | Top-1 | Licencia |
|---|---|---:|---|---:|---:|---|
| Este modelo (MACaQ-R EXL3) | EXL3 MUL1 + PLE BF16 | 4,68 nominal (5,12 evaluado) | 60,15 GiB | 0,04569 | 95,16 % | apache-2.0 |
| Mia AI EXL3 24GB | EXL3 | 4,60 | no disponible | 0,05456 | 94,52 % | no disponible |
| Huawei MACaQ-R Q4_K_M | GGUF | 5,27 | no disponible | 0,06540 | 93,79 % | no disponible |
| Unsloth UD-Q8_K_XL | GGUF | 9,03 | no disponible | 0,04042 | 95,89 % | no disponible |
| ISTA-DASLab GSQ-RCO IQ3_XXS | GGUF | 3,46 | no disponible | 0,13197 | 90,46 % | no disponible |

Frente a Mia AI EXL3 24GB, este modelo logra menor KLD y mayor coincidencia Top-1 con un bpw ligeramente superior. Frente a Q4_K_M, mejora tanto KLD como Top-1 con bpw menor. Unsloth UD-Q8_K_XL obtiene mejor fidelidad pero a 9,03 bpw, casi el doble de bits por peso.

## Limitaciones y advertencias

- Requiere un runtime con soporte de tensores EXL3 MUL1 mixtos (ExLlamaV3 adaptado o Nefon); los runtimes estandar no cargaran el checkpoint.
- El PLE BF16 de 38,15 GiB exige 96 GiB de RAM para residir en memoria; con menos RAM el streaming desde NVMe puede degradar la latencia.
- El recuento de parametros (35B totales, 3B activos) procede del nombre del modelo y no esta verificado; no debe usarse para inferir VRAM.
- Los datos de evaluacion provienen de una muestra fija de texto (2.044 y 32.752 predicciones); no cubren tareas multimodales ni benchmarks estandar.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni capacidades de tool calling o agentes.
- La licencia apache-2.0 permite uso comercial, pero deben verificarse las condiciones del modelo base Qwen4-35B-A3B.
- El checkpoint se publica sin LoRA fusionado y con la asignacion de bits heredada de un GGUF Q4, lo que puede no ser optima para todas las capas.

## Enlaces

- Hugging Face: https://huggingface.co/janghaneul/Qwen4-35B-A3B-MACaQ-R-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Nefon: https://github.com/catonooka/nefon
- Unsloth UD-Q8_K_XL: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Mia AI EXL3 24GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-24GB
- Huawei MACaQ-R Q4_K_M: https://huggingface.co/huawei-csl/Qwen4-35B-A3B-MACaQ-R-Q4-GGUF
- DeAlign UNCENSORED: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- ISTA-DASLab GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
