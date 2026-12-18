# BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw-v2

## Resumen

Qwen4-35B-A3B-EXL3-4bpw-v2 es una cuantizacion EXL3 de 4 bits por peso (4.00 bpw, codebook `mul1`) del modelo oficial Qwen/Qwen4-35B-A3B, un transformer MoE multimodal de Qwen con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. La publica el usuario BobClawblaw y esta pensada para servir el modelo nativamente en TensorFold sobre Apple Silicon con Metal 4 NAX (macOS arm64, 64 GB o mas de memoria unificada).

La ficha es relevante porque demuestra una via practica de ejecutar un MoE de 35B con vision y contexto de hasta 1.048.576 tokens en un Mac, reduciendo los pesos de GPU de 105,87 GiB en BF16 a 19,47 GiB en EXL3 4bpw, manteniendo la tabla PLE en BF16 sin coste de VRAM (mmap desde RAM del host) y aplicando tecnicas de calibracion y curacion selectiva de capas para limitar la perdida de calidad frente al modelo original.

La arquitectura combina atencion QSA, capas Gated DeltaNet, hyper-connections y un router MoE de 256 expertos por capa en 40 capas, con una torre de vision de 27 capas y un modulo MTP embebido para decodificacion especulativa. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion QSA + Gated DeltaNet, hyper-connections, torre de vision de 27 capas y MTP embebido |
| Parametros totales | ~35.000 millones (denominacion del modelo base Qwen4-35B-A3B; recuento no verificado) |
| Parametros activos | ~3.000 millones (denominacion del modelo base; no verificado) |
| Longitud de contexto | Hasta 1.048.576 tokens en BF16 KV (segun la model card, en TensorFold) |
| Tipos de cuantizacion | EXL3 4.00 bpw (`mul1`) en expertos enrutados; BF16/F32 en backbone, vision, MTP y PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards `experts-L00..L39`, `backbone-bf16`, `ple-bf16-01..11`) |

Datos adicionales de la model card: tamano en disco de 61,03 GiB, pesos de texto en GPU de 19,47 GiB, 30.720 matrices de expertos enrutados (40 capas x 256 expertos x 3), 128 shards de tabla PLE (38,15 GiB en BF16, mmap desde RAM del host). El repo ocupa 65,5 GB.

## Arquitectura y entrenamiento

El modelo base es un MoE de 40 capas con 256 expertos enrutados por capa, atencion QSA (con GQA-8 sparse FlashAttention en el kernel de TensorFold), capas Gated DeltaNet con chunkwise WY paralelo, hyper-connections y un router por capa. La torre de vision tiene 27 capas. Se incluye un modulo MTP (multi-token prediction) embebido en BF16 dentro de `backbone-bf16.safetensors` para decodificacion especulativa sin drafter externo.

Esta version v2 aplica tres cambios sobre la v1: (1) calibracion de Hessian con Empirical Bayes shrinkage (`lam_mean=0.70`, `lam_eye=0.20` en `H_down`; `lam_gu_eye=0.10` en `H_gu`), que eleva el SQNR de `down_proj` en 40 capas de 20,87 a 22,61 dB (+1,74 dB) y el de `gate_up_proj` de 22,18 a 22,47 dB (+0,29 dB) a igual velocidad de decodificacion; (2) "BF16 Sponge Healing" en capas L24..L39, que entrena solo 324,32 millones de parametros BF16 del backbone (`shared_expert`, `hyper_connection`, `out_proj`/`o_proj`, norms) contra la distribucion Top-64 del profesor BF16 con un ancla L2 proximal de 2e-2, dejando congelados L00..L23, routers y `lm_head`; (3) PLE BF16 verbatim con mmap del host y MTP BF16 verbatim embebido. No se detalla en la informacion disponible el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y matematicas (la model card referencia una "10-Question Logic Gate" y un benchmark `gsm8k_1024`).
- Generacion de codigo (benchmark `code_1024` en la evaluacion de la cuantizacion).
- Vision: pipeline `image-text-to-text`, torre de vision de 27 capas y flag `--vision` en TensorFold.
- Salidas estructuradas y tool calling / function calling (soportado por TensorFold, segun la model card).
- Decodificacion especulativa con DFlash2 y con MTP BF16 embebido (`--drafter mtp`).
- Contexto largo de hasta 1.048.576 tokens en BF16 KV.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible.

## Casos de uso

- Asistente local en Mac con contexto largo: con hasta 1.048.576 tokens de ventana en BF16 KV y 19,47 GiB de pesos en GPU, permite mantener conversaciones o analizar documentos extensos (libros, expedientes, logs) en un equipo Apple Silicon de 64 GB o mas sin depender de la nube.
- Analisis de imagenes y documentos escaneados: la torre de vision de 27 capas y el pipeline image-text-to-text permiten extraer informacion de capturas, diagramas o PDF renderizados dentro de un flujo conversacional.
- Generacion de codigo asistida con tool calling: el soporte de salidas estructuradas y function calling permite integrar el modelo en un IDE o pipeline de CI/CD para generar parches, tests o llamadas a herramientas del entorno.
- Agentes multi-paso: la combinacion de tool calling, contexto largo y decodificacion especulativa (DFlash2 o MTP) reduce la latencia en bucles de razonamiento con muchas llamadas a herramientas.
- Evaluacion de cuantizaciones y recetas en investigacion: la model card publica recetas reproducibles, recibos de `recipe-harness` y metricas KL en FP64 sobre vocabulario completo (248.320 clases), lo que sirve como banco de pruebas para estudiar el impacto de EXL3 y del Sponge Healing.
- Servicio de inferencia privado en Apple Silicon: despliegue con TensorFold en macOS arm64 con Metal 4 NAX para cargas sensibles que no pueden salir del equipo, con PLE en mmap de RAM del host y sin consumir VRAM adicional.
- Razonamiento matematico y logico de uso general: los benchmarks `gsm8k_1024` y la logic gate de 10 preguntas indican uso viable en tareas de razonamiento estructurado, aunque sin garantias de calidad frente al BF16 original.

## Benchmarks y rendimiento

La model card proporciona una evaluacion de calidad de la cuantizacion frente al BF16 original, con KL exacta en FP64 sobre vocabulario completo (248.320 clases) en Metal, sobre 6.144 tokens en cuatro conjuntos disjuntos sin solapamiento de 16-gramas con los corpus de calibracion o curacion:

| Checkpoint | Pesos GPU | Tamano disco | AvgKL | AvgTop1 | multi_2048 | wiki_2048 | code_1024 | gsm8k_1024 | dPPL vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| EXL3 4bpw v2 healed + BF16 PLE (este repo) | 19,47 GiB | 61,03 GiB | 0,02933 | 95,04% | 0,04579 | 0,03879 | 0,01909 | 0,01367 | -0,0589 |
| EXL3 4bpw v2 shrunk + BF16 PLE (pre-heal) | 19,47 GiB | 61,03 GiB | 0,02956 | 95,07% | 0,04787 | 0,03936 | 0,01909 | 0,01191 | -0,0149 |
| EXL3 4bpw v1 + BF16 PLE | 19,47 GiB | 60,5 GiB | 0,03133 | 95,25% | 0,04798 | 0,04401 | 0,01 (truncado en la fuente) | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K completos) del modelo base Qwen4-35B-A3B ni de esta cuantizacion.

## Requisitos de hardware

- VRAM de GPU: 19,47 GiB de pesos de texto en GPU (EXL3 4bpw); la tabla PLE (38,15 GiB en BF16) se sirve por mmap desde RAM del host con 0 GiB de VRAM adicional.
- Memoria unificada recomendada: 64 GB o mas en Apple Silicon, segun la model card (macOS arm64).
- GPU recomendadas: Apple Silicon con Metal 4 NAX (la receta apunta a una maquina "m5" en los recibos de `recipe-harness`); no se indica soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada de 64 GB o superior; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: TensorFold (rama `feat/qwen4-metal4-unified`) con Metal 4 NAX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numerica; la model card indica que la decodificacion EXL3 4.00 bpw `mul1` mantiene la misma velocidad que la version pre-heal y que el kernel de prefill usa filas de 2048 con GEMM BF16, `down+inject` fusionado, MoE EXL3 agrupado de 64 filas (`p64`, `BK=32`), GDN-v3 chunkwise WY y FlashAttention QSA denso + GQA-8 sparse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4bpw-v2 (este repo) | ~35B totales / ~3B activos (no verificado) | hasta 1.048.576 tokens (BF16 KV) | EXL3 4.00 bpw + BF16 en backbone, vision, MTP y PLE | Apache 2.0 | Hugging Face, 99 descargas |
| Qwen4-35B-A3B-EXL3-4bpw (v1) | ~35B totales / ~3B activos (no verificado) | no disponible | EXL3 4.00 bpw + PLE FP8 compacto | Apache 2.0 | Hugging Face (repo hermano) |
| Qwen4-35B-A3B-EXL3-8bpw | ~35B totales / ~3B activos (no verificado) | no disponible | EXL3 8 bpw | Apache 2.0 | Hugging Face (repo hermano) |
| Qwen/Qwen4-35B-A3B (BF16 original) | ~35B totales / ~3B activos (no verificado) | no disponible en la informacion | BF16 | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparativas con modelos de otros desarrolladores de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion EXL3 4bpw introduce perdida frente al BF16 original; la propia model card reporta AvgKL de 0,02933 y un dPPL de -0,0589 en sus conjuntos de evaluacion, con degradacion notable en `multi_2048` (0,04579) y `wiki_2048` (0,03879).
- El alcance del recuento de parametros no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de la denominacion "35B-A3B".
- El soporte de despliegue documentado es exclusivamente TensorFold sobre Apple Silicon con Metal 4 NAX; no hay evidencia de funcionamiento en vLLM, llama.cpp, Ollama, TGI ni GPUs NVIDIA.
- Requiere macOS arm64 y 64 GB o mas de memoria unificada; el PLE BF16 de 38,15 GiB se sirve por mmap desde RAM del host, por lo que la memoria del sistema es un cuello de botella real.
- El modelo tiene solo 99 descargas y 0 likes, con fecha de creacion en diciembre de 2026; es un artefacto reciente y poco validado por la comunidad.
- Los benchmarks publicados son evaluaciones de fidelidad de la cuantizacion (KL, top-1, dPPL) y una prueba logica de 10 preguntas, no evaluaciones estandar de capacidades; no hay datos de MMLU, HumanEval ni GSM8K completos.
- No se han publicado datos sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de esta cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las recetas de terceros deben verificarse por separado antes de produccion.
- Las etiquetas de razonamiento (etiquetas think) no se mencionan en la informacion disponible; no hay confirmacion de modo thinking.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo hermano v1 (PLE FP8 compacto): https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw
- Repo hermano 8bpw: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-8bpw
- Receta Apple Silicon Metal 4 NAX (GitHub): https://github.com/BobClawblaw/qwen4-35b-a3b-exl3-metal
- Receta (mirror): https://recipes.c21r.com/recipe/qwen4-35b-a3b-exl3-metal/
- Recibos `recipe-harness` (run 20261208-083844-logic): https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-a3b-exl3-m5/20261208-083844-logic/
- Recibos (mirror): https://recipes.c21r.com/target/qwen4-35b-a3b-exl3-m5/20261208-083844-logic/
- Logic Gate de 10 preguntas: https://bobclawblaw.github.io/recipe-harness/logic/qwen4-35b-a3b-exl3-m5/
- Logic Gate (mirror): https://recipes.c21r.com/logic/qwen4-35b-a3b-exl3-m5/
- Ledger de estadisticas: https://github.com/BobClawblaw/recipe-harness/blob/main/stats/qwen4-35b-a3b-exl3-m5.md
- Ledger (mirror): https://recipes.c21r.com/raw/recipe-harness/stats/qwen4-35b-a3b-exl3-m5.md
- TensorFold, rama `feat/qwen4-metal4-unified`: https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- TensorFold (mirror): https://recipes.c21r.com/BobClawblaw/TensorFold/
- Portal de recetas: https://recipes.c21r.com/
