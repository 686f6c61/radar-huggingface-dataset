# Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.9bpw

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.9bpw es una cuantización EXL3 de 2,9 bits por peso del modelo multimodal DeepSeek-V4.1-Flash-1214-DERISKED-FP8, publicada por Mia-AiLab. Se trata de una arquitectura MoE (mixture of experts) de aproximadamente 106.400 millones de parámetros totales, con capacidad image-text-to-text y soporte para inglés y chino. La cuantización se ha construido con ExLlamaV3 (codebook `mul1`, calibración coherente `cal_v3.1` de 4K) y está dimensionada para ejecutarse en 2× NVIDIA DGX Spark con 256 GB de memoria unificada.

El modelo base procede de Blackfrost-Research, que a su vez deriva de la familia DeepSeek-V4.1-Flash-1214. La cuantización reduce el peso de los pesos principales a unos 199 GiB en RAM (41 shards, 2,92 bpw de media), dejando las tablas Engram FP8 (~189 GiB) como ficheros externos que deben enlazarse desde el repositorio base. La evaluación publicada por el autor muestra una KL global de 0,01042 nats frente a los pesos originales y una concordancia Top-1 del 97,12% sobre 123 conversaciones held-out de 4K.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de más de 100.000 millones de parámetros en hardware de memoria unificada relativamente modesto, manteniendo una fidelidad alta respecto a los pesos originales, lo que lo hace útil para despliegues locales de agentes, código y razonamiento con contexto largo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con atención MLA dispersa (sparse) y torre de visión; MTP drafter DSpark de 3 capas |
| Parámetros totales | 106.379.293.010 (~106,4 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (evaluado con `max_len=4096`) |
| Tipos de cuantización | EXL3 `mul1` a 2,9 bpw (receta por componente: 2,5–6,0 bpw; torre de visión en BF16 sin cuantizar) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3 / exllamav3) |
| Tamaño del repositorio | 212,9 GB (41 shards de pesos principales + shards externos Engram) |
| Modelo base | Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8 |
| Librería | exllamav3 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con atención MLA (multi-head latent attention) dispersa y un componente multimodal de visión compuesto por 32 bloques más un aligner. Incluye un drafter MTP (multi-token prediction) DSpark de 3 capas, pensado para decodificación especulativa. La cuantización EXL3 aplica bitrates diferenciados por componente: 3,0 bpw en los expertos MoE enrutados de las capas 0–17 y 26–39, 2,5 bpw en las capas centrales 18–25, 5,0 bpw en la atención MLA densa y en los expertos compartidos, 6,0 bpw en los indexadores dispersos sensibles (`indexer.wq_b`) y en `lm_head`, 4,0 bpw en el drafter MTP y 16,0 bpw (BF16 sin cuantizar) en la torre de visión.

Las tablas Engram (capas 1 y 14) se mantienen externas en FP8 (~189 GiB) para no duplicarlas; los shards 47 y 48 del repositorio base deben enlazarse mediante `EXL3_ENGRAM_DIR` o symlinks y `mmap` sobre SSD. La calibración `cal_v3.1` usa 283 secuencias de 4096 tokens (452.299 tokens válidos), sin empaquetado entre conversaciones, con formato nativo de `1214` e incluyendo bloques de herramientas DSML, trazas de razonamiento (etiquetas think), trayectorias SWE, `repo_prompts`, `CommitPackFT` y 70 secuencias largas (>2048 tokens). No se dispone de datos sobre el número total de tokens de entrenamiento del modelo base ni sobre el uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y matemáticas (evaluado en el dominio Mathematics con KL 0,00383).
- Generación y edición de código (Code Generation, Code Editing, Agentic Coding).
- Capacidad multimodal image-text-to-text mediante torre de visión BF16.
- Tool calling: llamadas simples, paralelas, abstención de herramientas y flujos multi-paso.
- Razonamiento agéntico multi-paso y trayectorias de tipo SWE.
- Modo de razonamiento con etiquetas think (la calibración incluye spans de thinking con `effort=50` y `effort=100`).
- Decodificación especulativa mediante drafter MTP DSpark.

## Casos de uso

- Agentes de código en local: el modelo soporta Agentic Coding y Code Editing con alta fidelidad Top-1 (98,36% y 99,00% respectivamente), por lo que puede integrarse en pipelines de edición automática de repositorios sin depender de API externa.
- Asistentes con tool calling en producción: los dominios Single Tool Calls y Parallel Tool Calls mantienen Top-1 de 98,70% y 99,01%, adecuados para orquestación de funciones y APIs.
- Atención al cliente multi-turno: el dominio Multi-Turn Chat muestra Top-1 del 95,35% con contexto de hasta 4096 tokens, suficiente para conversaciones largas en inglés o chino.
- Razonamiento matemático asistido: el dominio Mathematics alcanza Top-1 del 98,23%, útil para tutores o verificación de cálculos.
- Análisis de documentos con imagen: al ser image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con texto.
- Despliegue en hardware de memoria unificada: dimensionado para 2× DGX Spark (256 GB), permite servir el modelo en infraestructura local sin GPU de centro de datos.
- Investigación sobre cuantización: la receta por componente y las métricas KL por dominio sirven como referencia para estudios de compresión de MoE.

## Benchmarks y rendimiento

Evaluación de fidelidad de la cuantización frente a los pesos originales FP8 (123 conversaciones held-out, 268.575 tokens totales, 128.774 tokens puntuados, `max_len=4096`, `stride=4`):

| Métrica | EXL3 2,9 bpw (INT8) | EXL3 2,9 bpw (FP16) |
|---|---:|---:|
| KL global vs fuente (nats) | 0,01042 | 0,01007 |
| Concordancia Top-1 global | 97,12% | 97,17% |
| PPL cuantizado (fuente 2,3278) | 2,3160 (−0,51%) | 2,3172 (−0,46%) |
| KL contexto largo (pos 2049–4096) | 0,00609 (97,23% Top-1) | 0,00582 (97,29% Top-1) |

Por dominio (INT8 / FP16 KL, Top-1):

| Dominio | Tokens | KL INT8 | KL FP16 | Top-1 INT8 | Top-1 FP16 |
|---|---:|---:|---:|---:|---:|
| Code Generation | 22.724 | 0,00370 | 0,00353 | 97,89% | 97,99% |
| Mathematics | 25.883 | 0,00383 | 0,00371 | 98,23% | 98,30% |
| Parallel Tool Calls | 6.797 | 0,00623 | 0,00712 | 99,01% | 99,00% |
| Single Tool Calls | 5.610 | 0,00800 | 0,00714 | 98,70% | 98,59% |
| Tool Abstention | 18.475 | 0,01369 | 0,01382 | 96,04% | 96,12% |
| General Chat | 10.943 | 0,01373 | 0,01387 | 96,34% | 96,27% |
| Short Chat | 6.690 | 0,01422 | 0,01457 | 96,17% | 96,17% |
| Agentic Coding | 5.602 | 0,01526 | 0,01466 | 98,36% | 98,43% |
| Multi-Step Tools | 14.387 | 0,01683 | 0,01619 | 95,08% | 95,09% |
| Code Editing | 2.703 | 0,01724 | 0,01310 | 99,00% | 98,67% |
| Multi-Turn Chat | 8.960 | 0,02219 | 0,01979 | 95,35% | 95,61% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores miden fidelidad de cuantización, no rendimiento absoluto de la tarea.

## Requisitos de hardware

- Memoria: ~199 GiB de pesos principales en RAM (41 shards) más ~189 GiB de tablas Engram FP8 externas en SSD con `mmap`.
- Hardware de referencia: 2× NVIDIA DGX Spark con 256 GB de memoria unificada.
- GPU de centro de datos: no disponible como objetivo declarado; el tamaño excede GPUs consumer convencionales.
- Opciones de despliegue: runtime ExLlamaV3 (v1.7.1) con codebook `mul1`; kernels INT8 por defecto o FP16.
- Variables de entorno relevantes: `EXL3_SKIP_ENGRAM_COPY=1`, `EXL3_ENGRAM_DIR` / `engram_table_dir`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DERISKED-EXL3 2,9 bpw | ~106,4 B (MoE) | no disponible (evaluado a 4K) | MIT | Hugging Face (Mia-AiLab) |
| Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8 | ~106,4 B (MoE) | no disponible | no disponible | Hugging Face (FP8, pesos fuente) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | Hugging Face (modelo original) |

Los tres comparten arquitectura base; la versión EXL3 reduce el tamaño de los pesos principales a 2,9 bpw frente al FP8 del base, a costa de requerir las tablas Engram externas. No se dispone de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización EXL3 requiere el runtime ExLlamaV3; no es directamente compatible con llama.cpp, Ollama ni TGI.
- Dependencia obligatoria de los shards 47 y 48 del repositorio base (tablas Engram FP8, ~189 GiB) en SSD; sin ellos el modelo no funciona correctamente.
- Idiomas limitados a inglés y chino; no hay soporte declarado de otros idiomas.
- La evaluación de fidelidad se realizó a 4096 tokens; el comportamiento en contextos más largos no está verificado.
- Riesgo de alucinación inherente al modelo base; no se han publicado tasas de alucinación.
- El dominio Multi-Turn Chat muestra la mayor divergencia respecto a la fuente (KL 0,02219 INT8), por lo que puede degradarse más que otros dominios.
- No se dispone de información sobre sesgos, datos de entrenamiento ni restricciones adicionales más allá de la licencia MIT.
- El modelo base es una variante "DERISKED" de terceros (Blackfrost-Research), no la publicación oficial de DeepSeek; conviene verificar la procedencia antes de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.9bpw
- Modelo base (FP8): https://huggingface.co/Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
