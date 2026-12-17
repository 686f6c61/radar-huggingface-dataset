# Jugan1996/Qwen4-35B-A3B-WarpBit-T1.5

## Resumen

`Qwen4-35B-A3B-WarpBit-T1.5` es una cuantizacion extrema del modelo MoE `Qwen/Qwen4-35B-A3B` de Alibaba (56,8B parametros totales, 35B activos, 256 expertos enrutados por capa y un drafter MTP nativo de una capa) realizada por el usuario Jugan1996 con el codec WarpBit v0.6. El objetivo es reducir el peso en disco y en VRAM hasta el punto de que un modelo de 56,8B quepa, sin offload, en una unica GPU consumer de 12 GB (RTX 3060), manteniendo una perplexity utilizable.

La cuantizacion es 100% data-free: no usa conjunto de calibracion ni destilacion posterior. Los 256 expertos MoE enrutados se comprimen a 1,50 b/w nominales (3 bits, tabla de 1024 estados `F2-FastReg-v3`), las proyecciones densas GDN/QSA y `lm_head` se mantienen a 4,125 b/w (`H4-Chirp`), y los embeddings PLE en 128 shards se sirven por mmap desde NVMe/RAM con 0,00 GiB de VRAM. El resultado son 8,84 GiB residentes y 9,32 GiB pico en una RTX 3060.

Es relevante porque demuestra una via practica para desplegar modelos MoE grandes en hardware de gama media mediante cuantizacion agresiva combinada con decodificacion especulativa MTP sin perdida (bit-exact) y un mecanismo de contexto extendido por niveles (GPU + NVMe).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida: 30 de 40 capas GDN lineal O(1) y 10 capas de atencion completa indexada, mas 1 capa MTP drafter nativa y PLE de 128 shards |
| Parametros totales | 56,8B (modelo base; el identificador comercial es 35B-A3B) |
| Parametros activos | 35B (A3B, segun el modelo base) |
| Longitud de contexto | No especificada en la model card; con WarpInf-F2 se reportan 418K+ tokens residentes en GPU y 1M-10M+ con spillover a NVMe |
| Tipos de cuantizacion | WarpBit v0.6: 1,50 b/w nominales (1,75 b/w efectivos) en expertos MoE enrutados; 4,125 b/w en proyecciones densas; 4-bit mmap en PLE; KV 2-bit (7,11x) con WarpInf-F2 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 para los pesos; runtime WarpBit bajo AGPL-3.0 / licencia comercial |
| Formato de pesos | safetensors (repo de 20,4 GB) |

## Arquitectura y entrenamiento

El modelo base `Qwen4-35B-A3B` es un transformer MoE con 40 capas, 256 expertos enrutados por capa y un drafter MTP (multi-token prediction) nativo de una capa. La atencion es hibrida: 30 capas usan GDN (gated delta network) de coste lineal O(1) y solo 10 capas emplean atencion completa indexada, lo que reduce el coste de contexto largo. Ademas incorpora PLE (probablemente positional/lookup embeddings) repartidos en 128 shards.

La cuantizacion WarpBit v0.6 aplica un codec Viterbi de 1024 estados (`F2-FastReg-v3`) con un codebook de 384 bytes ofuscado mediante una clave de 384 bytes (denominada 384B VaultKey, no es DRM independiente), mas una pre-rotacion ortogonal `F2-Chirp`. Los expertos MoE enrutados pasan a 1,50 b/w (3 bits) con una tabla de 32 KB en SMEM; las proyecciones densas GDN/QSA, el experto compartido y `lm_head` se mantienen a 4,125 b/w. El proceso es 100% data-free: sin calibracion ni destilacion. No se detalla el dataset de entrenamiento del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y generacion de codigo (se reportan pruebas con `quicksort` en Python).
- Contenido tecnico y cientifico (se evalua con textos tecnicos en ingles y ciencia en chino).
- Decodificacion especulativa nativa mediante la capa MTP, con aceptacion reportada del 88,5% en codigo, 70,0% en ingles tecnico y 62,8% en ciencia en chino, y paridad bit-exact respecto a la decodificacion sin especulacion.
- Contexto extendido mediante WarpInf-F2: 418K+ tokens en GPU y hasta 1M-10M+ con spillover a NVMe.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Despliegue en GPU consumer de 12 GB: el modelo cabe con 8,84 GiB residentes y 9,32 GiB pico en una RTX 3060, lo que permite servir un MoE de 56,8B en estaciones de trabajo o equipos de desarrollo sin GPU de datacenter.
- Generacion de codigo en local: con la capa MTP y K=3 se alcanzan 60,27 tok/s en Python (`quicksort`) en una RTX 3060, adecuado para asistentes de codigo interactivos en entornos sin conexion.
- Documentos tecnicos largos en ingles: el contexto extendido WarpInf-F2 (418K+ tokens en GPU) permite analizar manuales, informes o repositorios completos sin truncar.
- Procesamiento de documentacion cientifica en chino: se reportan 40,35 tok/s con MTP K=2 en ciencia en chino, util para resumenes y extraccion en corpus zh.
- Analisis de repositorios y logs extensos: el spillover a NVMe hasta 1M-10M+ tokens permite indexar y consultar grandes volumenes de texto con VRAM acotada.
- Prototipado de investigacion en cuantizacion: el modelo sirve como referencia reproducible de cuantizacion data-free a 1,5 b/w para comparar codecs (Viterbi de 1024 estados, pre-rotacion ortogonal) frente a metodos con calibracion.
- Inferencia en edge con presupuesto de VRAM fijo: la combinacion de PLE por mmap (0,00 GiB GPU) y KV 2-bit (7,11x) permite ajustar el uso de memoria a un limite estricto.

## Benchmarks y rendimiento

Los datos publicados en la model card son de perplexity y throughput, no de benchmarks estandar tipo MMLU o HumanEval.

| Metrica | WarpBit-1Bit (8 GB) | WarpBit-T1.5 (12 GB) |
|---|---|---|
| WikiText-2 Test PPL (no estandar: 16.352 tokens, ctx=512) | 11,1704 | 9,8967 |
| VRAM residente / pico (RTX 3060 12 GB) | 7,20 / 7,51 GiB | 8,84 / 9,32 GiB |

Throughput en una RTX 3060 12 GB (B=1, CUDA Graphs, con MTP):

| Carga | Sin MTP | MTP K=1 | MTP K=2 | MTP K=3 | MTP K=4 | Mejor speedup |
|---|---|---|---|---|---|---|
| Codigo Python (`quicksort`) | 36,93 tok/s | 47,92 tok/s | 53,61 tok/s | 60,27 tok/s | 56,11 tok/s | 1,63x (aceptacion 88,5%, tau=3,65) |
| Ingles tecnico | 37,02 tok/s | 43,77 tok/s | 44,89 tok/s | 44,79 tok/s | 42,92 tok/s | 1,21x (aceptacion 70,0%, tau=2,40) |
| Ciencia en chino | 25,90 tok/s | 34,36 tok/s | 40,35 tok/s | 36,52 tok/s | 33,57 tok/s | 1,56x (aceptacion 62,8%, tau=2,26) |

La model card indica que la decodificacion con MTP es 100% bit-exact y sin perdida respecto a la decodificacion sin especulacion.

## Requisitos de hardware

- VRAM estimada: 8,84 GiB residentes y 9,32 GiB pico con CUDA Graphs y MTP en una RTX 3060 de 12 GB; quedan unos 2,7 GiB libres.
- GPU recomendadas: NVIDIA con sm_80, sm_86, sm_89 o sm_90 (A100, H100, RTX 3090, RTX 4090, RTX 3060). La model card valida explicitamente la RTX 3060 de 12 GB.
- Cabe en GPU consumer de 12 GB; no cabe en GPUs de 8 GB con esta configuracion (la variante WarpBit-1Bit ocupa 7,20/7,51 GiB).
- Sistema: Linux o WSL2, CUDA Toolkit (`nvcc`), PyTorch + Triton + Transformers (`qwen4_exp`).
- Despliegue: runtime WarpBit v0.6 con kernels CUDA propios (SMEM 3D MoE v5, Triton Fused GDN, Static-KV/GDN CUDA Graphs, MTP especulativo). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 25,9-37,0 tok/s sin especulacion en B=1; hasta 60,27 tok/s con MTP K=3 en codigo Python.
- Almacenamiento: repo de 20,4 GB; los PLE se sirven por mmap desde NVMe/RAM, por lo que se recomienda SSD NVMe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-WarpBit-T1.5 | 56,8B totales / 35B activos | 418K+ GPU con WarpInf-F2 | PPL WikiText-2 9,8967; hasta 60,27 tok/s en RTX 3060 | Apache-2.0 (pesos); runtime AGPL-3.0/comercial | Hugging Face y ModelScope |
| Qwen4-35B-A3B (BF16) | 56,8B totales / 35B activos | No disponible | No disponible; requiere ~113 GiB | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-WarpBit-1Bit | 56,8B totales / 35B activos | No disponible | PPL WikiText-2 11,1704; 7,20/7,51 GiB VRAM | Apache-2.0 (pesos); runtime AGPL-3.0/comercial | Hugging Face |

No se dispone de datos de benchmarks estandar ni de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La perplexity publicada usa una evaluacion no estandar (16.352 tokens, contexto 512), por lo que no es directamente comparable con cifras de WikiText-2 de la literatura.
- La cuantizacion a 1,50 b/w en los expertos MoE y 4,125 b/w en las capas densas implica perdida de precision; la model card no reporta degradacion en benchmarks de tareas (MMLU, HumanEval, GSM8K).
- La cuantizacion es data-free, sin calibracion ni destilacion; no se documenta el impacto en dominios especificos.
- Solo se declaran idiomas ingles y chino; el rendimiento en castellano no esta documentado.
- La licencia Apache-2.0 cubre los pesos, pero el runtime WarpBit se distribuye bajo AGPL-3.0 o licencia comercial: el uso en produccion puede requerir licencia comercial del runtime.
- El codebook esta ofuscado con una clave de 384 bytes; la model card aclara que no es DRM independiente.
- Requiere Linux o WSL2 y compilacion de kernels CUDA (`warpbit build`); no hay soporte documentado para Windows nativo ni para runtimes estandar como llama.cpp u Ollama.
- El contexto extendido (418K+ en GPU, 1M-10M+ en NVMe) depende de WarpInf-F2 y del espacio libre de VRAM; el rendimiento con spillover a NVMe no se cuantifica.
- Riesgo de alucinacion: no se documenta en la informacion disponible; es un riesgo general de los modelos de lenguaje.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Qwen4-35B-A3B-WarpBit-T1.5
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial del runtime: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Telemetria y resultados v0.6: https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/README.md
- Mirror en ModelScope: https://modelscope.cn/models/jugan96/Qwen4-35B-A3B-WarpBit-T1.5
