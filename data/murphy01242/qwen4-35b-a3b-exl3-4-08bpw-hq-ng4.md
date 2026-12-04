# murphy01242/Qwen4-35B-A3B-EXL3-4.08bpw-hq-ng4

## Resumen

Qwen4-35B-A3B-EXL3-4.08bpw-hq-ng4 es una cuantizacion EXL3 de alta precision del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario murphy01242. Se trata de una version comprimida del checkpoint original en BF16 (113,7 GB) que reduce el peso del tronco del modelo a unos 19,3 GiB, manteniendo una tabla N-gram adicional de 9,84 GiB que se transmite desde SSD sin ocupar VRAM. La cuantizacion se realizo directamente desde el checkpoint BF16 original, evitando la doble cuantizacion FP8 y preservando la calidad del modelo base.

El modelo base es un transformer MoE (mixture of experts) con vision nativa, contexto de 1.048.576 tokens y un cabezal MTP (multi-token prediction) para decodificacion especulativa. La cuantizacion emplea 4,08 bits por peso en promedio, promoviendo a 6,0 bpw las capas sensibles a la precision: atencion completa QSA, atencion lineal GatedDeltaNet, expertos compartidos, lm_head y la torre de vision de 27 capas.

Es relevante porque demuestra que un modelo MoE de gran contexto y con vision puede ejecutarse en una unica GPU de 32 GB (RTX 5090) con contexto completo de 1M tokens, o en GPUs de 24 GB con contextos de hasta 256K, manteniendo velocidades de decodificacion de 45,5 tok/s incluso a 1M de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (QSA full attention + GatedDeltaNet linear attention), vision tower nativa de 27 capas, cabezal MTP |
| Parametros totales | 10.265.124.480 (segun safetensors del repo cuantizado); el checkpoint BF16 original pesa 113,7 GB |
| Parametros activos | No disponible (el nombre indica 3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | 1.048.576 tokens (1M) nativo, con cache KV K8V4 |
| Tipos de cuantizacion | EXL3 4,08 bpw promedio; expertos MoE enrutados a 4,0 bpw; capas sensibles a 6,0 bpw; tabla N-gram a 4 bits (trellis K=4, dim=128) |
| Idiomas soportados | Bilingue: chino (zh) e ingles (en); calibracion equilibrada 50% EN/codigo/tecnico + 50% CN |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas que combina atencion completa QSA con atencion lineal GatedDeltaNet (GDN), lo que permite manejar contextos de hasta 1M tokens con un coste de cache KV reducido (formato K8V4). Incorpora un indice QSAIndexer con budget de 2048 y una torre de vision nativa de 27 capas, ademas de un cabezal MTP para decodificacion especulativa.

La cuantizacion EXL3 se realizo directamente desde el checkpoint BF16 original, con un SQNR de 41,7 a 58,1 dB en las 40 capas. La calibracion de afinidad de enrutamiento MoE (--moe_affinity_eps 0.01) se hizo sobre un dataset bilingue balanceado que incluye ChatML y razonamiento con etiquetas think, de modo que tanto los expertos enrutados para ingles/codigo como los de chino reciben cobertura Hessiana dedicada. La tabla N-gram/PLE de 20B se cuantizo a 4 bits con trellis tail-biting y se transmite desde NVMe en modo trellis_disk. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si hubo RLHF/DPO.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Razonamiento multi-paso con modo thinking (etiquetas think).
- Generacion de codigo en Python, Rust y otros lenguajes.
- Razonamiento matematico.
- Vision: procesamiento image-text-to-text con torre de vision de 27 capas (OCR de graficos, lectura de colores y valores maximos verificados).
- Tool calling / function calling (tareas EN_Tool y CN_Tool evaluadas).
- Capacidades de agente y razonamiento multi-paso.
- Contexto largo nativo de 1M tokens con recuperacion NIAH verificada 6/6.
- Decodificacion especulativa mediante cabezal MTP nativo incluido en el repo.
- Capacidades bilingues calibradas (chino e ingles).

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar hasta 1M tokens de contexto en una sola GPU de 32 GB, lo que permite analizar libros completos, expedientes o bases de codigo sin fragmentacion, con recuperacion NIAH verificada al 100%.
- Generacion de codigo en produccion: soporta tool calling y decodificacion especulativa via MTP, con velocidades de 62-78 tok/s en tareas de codigo y herramientas, adecuado para integrarse en pipelines de CI/CD o asistentes de IDE.
- Atencion al cliente bilingue: gestiona conversaciones multi-turno en chino e ingles con contexto largo, manteniendo coherencia gracias a la calibracion bilingue de los expertos enrutados.
- Procesamiento de documentos con vision: la torre de vision de 6 bpw permite OCR de graficos, tablas y verificacion de valores, util para digitalizacion de informes financieros o tecnicos.
- Razonamiento matematico y tecnico: el modo thinking y las velocidades de 68 tok/s en matematicas lo hacen apto para resolver problemas paso a paso en entornos educativos o de investigacion.
- Despliegue en hardware de consumo: cabe en una RTX 4090 (24 GB) con contextos de hasta 256K, o en una RTX 5090 (32 GB) con 1M completo, lo que permite prototipado local sin infraestructura de datacenter.
- Agentes autonomos con contexto largo: la combinacion de tool calling, contexto de 1M y decodificacion especulativa permite construir agentes que mantienen estado prolongado y ejecutan multiples pasos con latencia controlada.

## Benchmarks y rendimiento

| Metrica | Dataset / Test | Resultado |
|---|---|---|
| Perplejidad en ingles | WikiText-2 (131.072 tokens) | 7,1609 |
| Perplejidad en chino | Universal CN held-out (98.304 tokens) | 12,7146 |
| Vision tower 6 bpw | OCR de graficos multi-barra + color + valor maximo | PASS (100%), VRAM pico 18,27 GiB |
| NIAH 16K-1M | Passkey al 35% de profundidad | 6/6 PASS (100%) |
| Tiempo de carga en frio | Carga completa desde NVMe | ~5,0 s |

Rendimiento de decodificacion (NVIDIA GB10, 16K K8V4, T=0.0):

| Modo | VRAM | Decode medio (tok/s) | EN/Code/Math (tok/s) | CN (tok/s) | AL medio | TTFT medio |
|---|---:|---:|---:|---:|---:|---:|
| Baseline sin especulacion | 17,91 GiB | 55,70 | 55,27 | 56,12 | 1,00 | 104,3 ms |
| MTP nativo 4bpw (incluido) | 18,48 GiB | 62,41 | 64,52 | 60,30 | 2,29 | 126,9 ms |
| DFlash2 BF16 | 18,68 GiB | 57,02 | 63,20 | 50,85 | 2,11 | 130,8 ms |
| DFlash2 EXL3-4bpw | 18,42 GiB | 59,45 | 65,53 | 53,37 | 2,06 | 174,1 ms |

Escalado de contexto largo (K8V4, VRAM total 29,49 GiB):

| Contexto | Prefill (tok/s) | Decode baseline (tok/s) | Decode especulativo (tok/s) | NIAH |
|---|---:|---:|---:|---|
| 16K | 2339 | 36,86 | 31,50 | PASS |
| 64K | 2802 | 38,70 | 33,88 | PASS |
| 128K | 2719 | 42,54 | 34,48 | PASS |
| 256K | 2628 | 43,06 | 28,63 | PASS |
| 512K | 2459 | 41,34 | 25,27 | PASS |
| 1M | 2223 | 45,46 | 38,90 | PASS |

## Requisitos de hardware

- VRAM estimada: 17,9-21,5 GiB para contextos de 16K-256K en GPU de 24 GB; ~29,1-29,5 GiB para 1M completo en GPU de 32 GB. La tabla N-gram (9,84 GiB) se transmite desde NVMe y no ocupa VRAM.
- GPU recomendadas: RTX 5090 (32 GB) para 1M completo; RTX 3090/4090 (24 GB) para hasta 256K; DGX Spark GB10 (128 GB unificada) o Mac para 1M sin swap; RTX 5080 Laptop (16 GB) con split de capas y 32 GB de RAM del sistema para 16K-64K.
- Cabe en GPU de consumo: si, en RTX 3090, 4090, 5090 y portatiles con 16 GB mediante gpu_split.
- Opciones de despliegue: ExLlamaV3 (libreria nativa, con trellis_disk para la tabla N-gram); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato EXL3.
- Latencia y throughput: 55,70 tok/s de decode medio en baseline y 62,41 tok/s con MTP nativo en GB10; TTFT de 104-127 ms a 16K; prefill de 2223-2802 tok/s segun contexto; carga en frio de ~5,0 s desde NVMe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4.08bpw-hq-ng4 (este) | 10,27B (safetensors cuantizado) | 1M | Si | Apache 2.0 | safetensors EXL3 | Cuantizacion 4,08 bpw con MTP y tabla N-gram |
| Qwen/Qwen4-35B-A3B (base BF16) | 113,7 GB en disco | 1M | Si | Apache 2.0 | safetensors BF16 | Checkpoint original sin cuantizar |
| DFlash2 BF16 (RadixArk) | No disponible | No disponible | No disponible | No disponible | BF16 | Decodificacion especulativa alternativa; 57,02 tok/s vs 62,41 del MTP nativo |
| DFlash2 EXL3-4bpw (RadixArk) | No disponible | No disponible | No disponible | No disponible | EXL3 | 59,45 tok/s; TTFT mas alto (174,1 ms) |

## Limitaciones y advertencias

- Modelo bilingue: la calibracion y los idiomas declarados son chino e ingles; el rendimiento en castellano u otros idiomas no esta verificado y puede degradarse.
- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido incorrecto, especialmente en contextos muy largos donde la recuperacion NIAH es buena pero la sintesis puede fallar.
- Dependencia de ExLlamaV3: el formato EXL3 solo es compatible con la libreria exllamav3; no es portable a vLLM, llama.cpp u otros runners sin conversion.
- Requiere NVMe para la tabla N-gram: el modo trellis_disk necesita almacenamiento NVMe rapido; sin el, la tabla de 9,84 GiB debe residir en VRAM o RAM, alterando los requisitos.
- Cuantizacion de 4 bits: aunque se preservan capas sensibles a 6 bpw, la perdida de precision frente al BF16 original existe (SQNR 41,7-58,1 dB); para tareas de altisima precision conviene validar contra el modelo base.
- Repo con 0 descargas y 0 likes: no hay validacion comunitaria independiente de esta cuantizacion concreta.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener terminos adicionales que deben revisarse.
- El numero de parametros activos (3B segun el nombre) no se confirma en la informacion disponible; el dato de safetensors (10,27B) corresponde al checkpoint cuantizado, no al total del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/murphy01242/Qwen4-35B-A3B-EXL3-4.08bpw-hq-ng4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- ExLlamaV3 (GitHub): https://github.com/turboderp-org/exllamav3
