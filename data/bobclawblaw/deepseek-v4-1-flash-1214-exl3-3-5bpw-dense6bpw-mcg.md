# BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-3.5bpw-dense6bpw-mcg

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-3.5bpw-dense6bpw-mcg es una cuantización de precisión mixta en formato EXL3 del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario BobClawblaw. El objetivo declarado es ejecutar el modelo base en equipos Apple Silicon de 512 GB (M3 Ultra / M5 Ultra) con una ventana de contexto de 1M de tokens (1.048.576) bajo el runtime TensorFold `dsv41_metal` (NAX v6, Metal 4 NAX). No es un modelo entrenado desde cero, sino una redistribución cuantizada de los pesos upstream.

La cuantización usa un esquema mixto: los expertos MoE enrutados (384 expertos, top-6) se cuantizan a 3,5 bpw con codebook `mcg` (`halves=7`), las proyecciones densas (`attn.*`, `shared_experts.*`, `engram.wkv`) a 6,0 bpw (`halves=12`), el `lm_head` a 8,0 bpw (`halves=16`, `mul1_16`, 42,99 dB SNR) y se dejan sin modificar embeddings, norms, routers, el vision tower y los módulos `mtp.0..2` DSpark. El resultado declarado es un tamaño de pesos de 239,0 GiB frente a los 475,3 GiB nativos, con un ΔPPL global del +0,239% y un KL FP64 de 0,0348.

Su relevancia es acotada: se trata de un artefacto de cuantización de un modelo base de DeepSeek (no publicado en la información disponible con más detalle), orientado exclusivamente a despliegue local en Apple Silicon mediante un runtime experimental (TensorFold), con calibración Hessiana completa sobre 256 muestras mixtas de prosa, código, matemáticas y razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base DeepSeek-V4.1-Flash-1214; 384 expertos enrutados, top-6; incluye vision tower y módulos MTP DSpark) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top-6 de 384 expertos enrutados, según model card) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | EXL3 mixta: 3,5 bpw `mcg_7` en expertos MoE, 6,0 bpw `mcg_12` en proyecciones densas, 8,0 bpw `mul1_16` en `lm_head`; resto en precisión nativa BF16/FP8+FP4 |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3), con tablas Engram externas empaquetadas para SSD |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 384 expertos y enrutamiento top-6, complementado con un tower de visión (259 tensores consolidados en el shard 1), módulos de predicción multi-token DSpark (`mtp.0..2`) y tablas Engram externas (`L1`, `L14`) almacenadas en SSD (aproximadamente 188 GiB en los ficheros `model-00047/00048` del modelo base, 0 GiB en RAM cableada). El modelo base upstream emplea nativamente FP4 en los expertos enrutados y FP8 (escala `32×32` UE8M0) en las proyecciones densas.

Esta ficha no describe un entrenamiento nuevo: la model card documenta únicamente el proceso de cuantización. La calibración se realizó con Hessianas en cascada completas sobre 256 muestras mixtas de prosa, código, matemáticas y razonamiento. La cuantización emplea el formato EXL3 con codebook `mcg` y distintos niveles de `halves` según el componente (7, 12 y 16). No se dispone de datos sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en modo abierto y en modo técnico, con soporte de modo de razonamiento (etiquetas think activables y desactivables).
- Generación de código, incluyendo código ensamblador (ASM) y tareas de razonamiento encadenado.
- Razonamiento matemático (GSM8K).
- Capacidades de visión integradas (evaluadas con 6/6 aciertos en la model card).
- Soporte de tool calling / function calling (evaluado con 1/1 en el harness del autor).
- Comportamiento agéntico multi-paso (prueba Hermes de 12K a 22K con 4/4 módulos y 88,8% de caché caliente).
- Decodificación especulativa mediante DSpark (2,00× de aceleración declarada, 61% de aceptación).
- Ventana de contexto de 1M de tokens con KV cache completo en 8×1M.
- Capacidades multilingües: no disponibles (no se documentan idiomas soportados).

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: el modelo está calibrado para caber en 512 GB de memoria unificada (M3 Ultra / M5 Ultra), con 230,6 GiB de pesos, 5,4 GiB de NAX, 27,1 GiB de KV y 8,1 GiB de DSpark. Es el caso de uso principal y el único validado por el autor.
- Análisis de repositorios y documentos extensos: la ventana de 1M de tokens permite cargar bases de código o corpus documentales completos sin troceado, con prefill frío de 2.599 tok/s a 51,5K tokens y 105,8 tok/s de decodificación posterior.
- Generación de código en pipelines locales: con 123,3 tok/s en modo código (c=1) y 272,7 tok/s agregados con paralelismo 8 (34,1 tok/s por stream, 491 ms de TTFT máximo), es viable para autocompletado y revisión de código en estaciones de trabajo con Metal.
- Asistentes agénticos con tool calling: el modelo supera la prueba agéntica Hermes (12K a 22K) con 4/4 módulos y 88,8% de aciertos de caché, lo que lo hace adecuado para flujos de varios pasos con llamadas a herramientas.
- Razonamiento matemático y técnico asistido: GSM8K-50 con 50/50 (100%) y MMLU-57 estratificado con 48/57 (84,2%) en modo sin razonamiento, útil para resolución de problemas y consultas técnicas.
- Procesamiento multimodal local: el tower de visión integrado (6/6 aciertos, 31,1 tok/s) permite describir imágenes y extraer información de capturas o diagramas sin salir del equipo.
- Evaluación y benchmarking de cuantizaciones: el artefacto incluye recetas reproducibles y telemetría (recipes.c21r.com) para comparar tasas de bits (2,5 / 3,0 / 3,5 bpw) frente a los pesos nativos FP8+FP4.

## Benchmarks y rendimiento

Evaluación de logits en FP64 sobre 65.472 tokens y el vocabulario completo de 129.280 tokens, comparando `3.5 bpw mcg` frente al modelo nativo `1214` FP8+FP4:

| Split | PPL nativo | PPL 3.5 bpw | ΔPPL | KL FP64 | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| Global | 7,196 | 7,213 | +0,239% | 0,0348 | 93,64% | 99,70% |
| Código | 2,230 | 2,227 | -0,138% | 0,0271 | 96,97% | 99,76% |
| Técnico | 12,538 | 12,542 | +0,025% | 0,0339 | 92,55% | 99,73% |
| Wiki | 7,120 | 7,130 | +0,144% | 0,0390 | 93,05% | 99,71% |
| C4 | 13,469 | 13,594 | +0,930% | 0,0392 | 92,00% | 99,60% |

Pruebas cualitativas y de rendimiento declaradas por el autor (Apple M5 Ultra 512 GB, contexto 1M, DSpark activado):

| Prueba | Resultado |
|---|---|
| Logic Gate 10 preguntas (thinking off) | 10/10, 53,0 tok/s |
| Logic Gate 10 preguntas (thinking on) | 10/10, 41,5 tok/s |
| GSM8K-50 (thinking off) | 50/50 (100,0%), 49,0 tok/s |
| MMLU-57 estratificado (thinking off) | 48/57 (84,2%) |
| Visión integrada | 6/6 (100,0%), 31,1 tok/s |
| Hermes agéntico (12K → 22K) | PASS, 4/4 módulos, 88,8% caché caliente, 14,3 s |
| ASM / chain / story / sampling / tools / urls | 4/4, 4/4, PASS, 9/9, 1/1, PASS |
| Decodificación especulativa (DSpark + copies) | 99,0 vs 49,4 tok/s (2,00×), 2,92 tok/ronda, 61% aceptación |
| `bench_dsv41.py` c=1 | 65,3–70,0 tok/s prosa narrativa; 79,1 tok/s ensayo técnico; 123,3 tok/s código; 180,7 tok/s JSON; 119,4 tok/s código con razonamiento |
| `bench_dsv41.py` c=4 / c=8 (código) | 241,8 tok/s (60,5/stream, 466 ms TTFT máx.) / 272,7 tok/s (34,1/stream, 491 ms TTFT máx.) |
| Prefill frío | 2.163 (4K) / 2.567 (8K) / 2.762 (16K) / 2.859 tok/s (32K); 2.599 tok/s a 51,5K |

## Requisitos de hardware

- VRAM/memoria unificada: 230,6 GiB de pesos + 5,4 GiB de NAX + 27,1 GiB de KV cache (8×1M) + 8,1 GiB de DSpark; el autor indica 512 GB de memoria unificada como objetivo (M3 Ultra / M5 Ultra). El hermano de 2,5 bpw está pensado para 256 GB.
- GPU recomendadas: Apple Silicon de 512 GB (M3 Ultra, M5 Ultra) con Metal 4 NAX. No se documenta soporte para GPU NVIDIA en la información disponible.
- GPU de consumo: no cabe en GPUs de consumo convencionales; el objetivo son equipos Apple Silicon de gama alta con memoria unificada de 256–512 GB.
- Opciones de despliegue: exclusivamente TensorFold `dsv41-metal-serve` (con variables `TF_EXPERIMENTAL=deepseek`, `TF_DSV41_ENGRAM_DIR`, `TF_EXL3_FAST=1`, `TF_DSV41_CSA2_SGMM=1`, `TF_DSV41_DRAFT_PLAIN_STREAMS=9`, `TF_DSV41_CALIB=measure`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 53 ms en saludo y 4 ms en caché caliente; 65,3–180,7 tok/s en c=1 según tarea; 241,8 tok/s (c=4) y 272,7 tok/s (c=8) en código; prefill frío de 2.163 a 2.859 tok/s. La decodificación especulativa DSpark duplica el throughput declarado (2,00×).

## Comparativa con modelos similares

| Modelo | Tamaño en disco | Contexto | Licencia | Runtime | ΔPPL vs nativo |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-3.5bpw (esta ficha) | 239,0 GiB | 1.048.576 | MIT | TensorFold (Apple Silicon) | +0,239% global |
| DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw | no disponible (objetivo 512 GB) | 1.048.576 | MIT | TensorFold (Apple Silicon) | no disponible |
| DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw | no disponible (objetivo 256 GB) | 1.048.576 | MIT | TensorFold (Apple Silicon) | no disponible |
| DeepSeek-V4.1-Flash-1214 nativo (FP8+FP4) | 475,3 GiB | 1.048.576 | MIT (según base) | no disponible | referencia |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de un runtime experimental: el despliegue requiere TensorFold `dsv41-metal-serve` con flags experimentales (`TF_EXPERIMENTAL=deepseek`) y Metal 4 NAX; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Restricción de hardware severa: 512 GB de memoria unificada en Apple Silicon; no es desplegable en GPUs de consumo ni en servidores x86 convencionales.
- Las tablas Engram externas (`model-00047/00048`, ~188 GiB) deben residir en SSD y mapearse mediante `TF_DSV41_ENGRAM_DIR`; sin ellas el modelo no funciona correctamente.
- Sesgos conocidos: no disponibles (la model card no documenta sesgos).
- Riesgo de alucinación: no evaluado de forma específica; los benchmarks miden PPL, KL y tareas cerradas, no factualidad en producción.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe.
- Licencia MIT declarada en el repo de cuantización; el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` tiene su propia licencia que debe verificarse antes de uso comercial.
- Precisión: la degradación es pequeña en global (+0,239% ΔPPL) y código (-0,138%), pero alcanza +0,930% en C4, el peor split documentado.
- El modelo base tiene 384 expertos con top-6; la cuantización a 3,5 bpw en expertos enrutados puede afectar a tareas de razonamiento largo no cubiertas por las pruebas del autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; la validación es la telemetría del propio autor, no una evaluación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-3.5bpw-dense6bpw-mcg
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Hermano 3.0 bpw: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-dense6bpw-mcg
- Hermano 2.5 bpw: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-dense6bpw-mcg
- Receta reproducible: https://recipes.c21r.com/recipe/deepseek-v41-flash-1214-exl3-m5-ultra/
- Dossier de telemetría: https://recipes.c21r.com/target/dsv41-1214-exl3-3p5bpw-mcg-m5-ultra/20261215-060945-quick/
- Logic Gate: https://recipes.c21r.com/logic/dsv41-1214-exl3-3p5bpw-mcg-m5-ultra/
- Repositorio de recetas en GitHub: https://github.com/BobClawblaw/deepseek-v41-flash-1214-exl3-m5-ultra
- TensorFold PR #7717: https://github.com/ashhart/TensorFold/pull/7717
