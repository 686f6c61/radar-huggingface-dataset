# Jugan1996/Qwen4-35B-A3B-WarpBit-T1.5

## Resumen

Qwen4-35B-A3B-WarpBit-T1.5 es una cuantización extrema del modelo MoE Qwen/Qwen4-35B-A3B (Alibaba), publicada por el usuario Jugan1996 mediante la herramienta WarpBit v0.6 de Lishu-Technologies. El objetivo es reducir un modelo de aproximadamente 56,8 mil millones de parámetros totales (35B activos) a un peso residente de 8,84 GiB, de modo que quepa y funcione íntegramente en una única GPU de consumo de 12 GB como la RTX 3060, sin offload a CPU.

La compresión se realiza de forma 100% data-free: no emplea datos de calibración, ni GPTQ/LDLQ, ni destilación. Los 256 expertos enrutados por capa se codifican a 1,50 bits por peso (codec Viterbi de 1024 estados, F2-FastReg-v3), mientras que las proyecciones densas (GDN/QSA, experto compartido y lm_head) se mantienen a 4,125 bits con H4-Chirp. Los embeddings n-grama PLE (128 shards) se sirven vía mmap sobre NVMe/RAM con 0,00 GiB de VRAM.

Es relevante porque demuestra que un MoE de esta escala puede desplegarse en hardware de gama media manteniendo una perplejidad verificada de 9,8967 en WikiText-2 y velocidades de hasta 60,27 tok/s con decodificación especulativa MTP nativa sin pérdida. La licencia del repositorio figura como apache-2.0, aunque los badges de la model card remiten a AGPL 3.0 / comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con 256 expertos enrutados por capa, MTP nativo de 1 capa y PLE de 128 shards |
| Parametros totales | 56,8B (según model card) |
| Parametros activos | 35B (denominación A3B del modelo base) |
| Longitud de contexto | 418K+ tokens (GPU + NVMe, según badge "Infinite Ctx") |
| Tipos de cuantizacion | Expertos MoE a 1,50 b/w (bits=3); densas a 4,125 b/w H4-Chirp; PLE a 4 bits en mmap |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 (repositorio); badges apuntan a AGPL 3.0 / comercial |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados por capa, un experto compartido y proyecciones densas GDN/QSA. Incluye un drafter MTP (multi-token prediction) nativo de una capa y un subsistema PLE de embeddings n-grama distribuido en 128 shards. WarpBit T1.5 no reentrena ni ajusta el modelo: aplica un códec de cuantización post-entrenamiento.

La innovación técnica principal es el códec F2-FastReg-v3, un Viterbi de 1024 estados con tabla de 32 KB en memoria compartida y pre-rotación ortogonal F2-Chirp, aplicado sin datos de calibración ni destilación. Las proyecciones densas usan H4-Chirp a 4,125 b/w. Los PLE se mantienen fuera de la GPU mediante mmap POSIX con `POSIX_FADV_RANDOM`. El runtime incorpora kernels SMEM 3D MoE, Triton Fused GDN, CUDA Graphs con KV/GDN estático y decodificación especulativa MTP sin recomputación, descrita como bit-exacta y sin pérdida.

## Capacidades

- Generación de texto en inglés y chino, incluyendo texto técnico y científico.
- Generación de código, con rendimiento medido en tareas como quicksort en Python.
- Razonamiento multi-paso heredado del modelo base (no verificado de forma independiente en esta ficha).
- Decodificación especulativa MTP nativa con K configurable (1 a 4), con aceptación medida del 88,5% en código Python a K=3.
- Contexto extenso (418K+ tokens) mediante combinación de GPU y NVMe.
- Despliegue en GPU de consumo con 0,00 GiB de VRAM dedicada a PLE.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Inferencia local en estaciones de trabajo con RTX 3060 12 GB: el modelo cabe con 8,84 GiB residentes y 9,32 GiB de pico, dejando margen para el resto del sistema; útil para prototipado sin acceso a clúster.
- Generación de código asistida en el editor: la mayor velocidad medida (60,27 tok/s con MTP K=3) se obtiene en código Python, lo que lo hace adecuado para autocompletado y generación de funciones en local.
- Despliegue en entornos con VRAM limitada y almacenamiento NVMe rápido: los PLE se sirven por mmap, permitiendo ejecutar el modelo sin cargar los embeddings en GPU.
- Procesamiento de documentos largos en inglés o chino: el contexto de 418K+ tokens permite resumir o extraer información de manuales y corpus extensos.
- Evaluación de técnicas de cuantización extrema: sirve como referencia reproducible para comparar códecs data-free frente a GPTQ/AWQ en modelos MoE.
- Servicio de generación de texto de bajo coste en hardware de gama media: con CUDA Graphs y MTP se obtienen 37 tok/s en texto técnico en inglés a B=1.
- Experimentación con decodificación especulativa: permite medir tasas de aceptación y ganancias de throughput con distintos valores de K en cargas reales.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| WikiText-2 Test PPL (16.352 tokens) | 9,8967 |
| WikiText-2 PPL del build 1Bit (referencia) | 11,1704 |
| Throughput código Python, B=1 | 36,93 tok/s |
| Throughput código Python, MTP K=3 | 60,27 tok/s (1,63×, 88,5% aceptación, τ=3,65) |
| Throughput texto técnico inglés, B=1 | 37,02 tok/s |
| Throughput texto técnico inglés, MTP K=2 | 44,89 tok/s (1,21×, 70,0% aceptación, τ=2,40) |
| Throughput ciencia en chino, B=1 | 25,90 tok/s |
| Throughput ciencia en chino, MTP K=2 | 40,35 tok/s (1,56×, 62,8% aceptación, τ=2,26) |
| VRAM residente / pico | 8,839 / 9,315 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 8,84 GiB residentes y 9,32 GiB de pico con CUDA Graphs y MTP.
- GPU verificada: NVIDIA RTX 3060 de 12 GB (8,84 GiB residentes, 2,7 GiB libres).
- Cabe en GPU de consumo de 12 GB; no se documenta funcionamiento en GPUs de 8 GB con este build (el build 1Bit ocupa 7,20/7,51 GiB).
- Opciones de despliegue: runtime WarpBit v0.6 (GitHub de Lishu-Technologies); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: requiere NVMe para los PLE vía mmap; el tamaño del repositorio es de 20,4 GB.
- Latencia y throughput: 37,02 tok/s (B=1, inglés técnico), 60,27 tok/s (código Python con MTP K=3), 40,35 tok/s (chino científico con MTP K=2).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-WarpBit-T1.5 | 56,8B totales / 35B activos | 418K+ | 9,8967 | apache-2.0 / AGPL 3.0 según badge | Hugging Face, ModelScope |
| Qwen4-35B-A3B-WarpBit-1Bit | 56,8B totales / 35B activos | no disponible | 11,1704 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B totales / 35B activos | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo se documentan los idiomas inglés y chino; el rendimiento en castellano no está verificado.
- La cuantización a 1,50 b/w en los expertos puede degradar tareas de razonamiento o matemáticas no cubiertas por la PPL de WikiText-2; no hay benchmarks de tarea publicados.
- El modelo es una cuantización data-free sin calibración, por lo que no se garantiza paridad con el BF16 en todos los dominios.
- Requiere el runtime WarpBit v0.6 y NVMe para los PLE; no es compatible con stacks estándar como vLLM o llama.cpp según la información disponible.
- El contexto de 418K+ depende de GPU más NVMe; el rendimiento puede caer con contextos muy largos por latencia de mmap.
- Ambigüedad de licencia: el repositorio declara apache-2.0, pero los badges remiten a AGPL 3.0 y a una licencia comercial; conviene verificar antes de uso comercial.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas.
- No hay datos sobre sesgos conocidos ni sobre tool calling o capacidades multimodales.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Qwen4-35B-A3B-WarpBit-T1.5
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GitHub del runtime WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Documentación de arquitectura v6: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/ARCHITECTURE_V6.md
- Licencia comercial: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Mirror en ModelScope: https://modelscope.cn/models/jugan96/Qwen4-35B-A3B-WarpBit-T1.5
