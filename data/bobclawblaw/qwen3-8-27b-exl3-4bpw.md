# BobClawblaw/Qwen3.8-27B-EXL3-4bpw

## Resumen

Qwen3.8-27B-EXL3-4bpw es una cuantización EXL3 de 4 bits por peso (bpw) del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario BobClawblaw bajo licencia Apache-2.0. No es un modelo entrenado desde cero, sino un checkpoint cuantizado de forma nativa sobre Apple Silicon con el cuantizador Metal EXL3 de TensorFold, y es bit-compatible con el formato estándar de ExLlamaV3 (2.426 tensores que coinciden uno a uno con la build de referencia en CUDA). El objetivo es servir el modelo base de 27B en hardware de consumo —Apple Silicon y GPUs NVIDIA— reduciendo el peso en disco de unos 52 GiB en BF16 a 15,72 GiB sin degradar de forma apreciable la perplejidad.

El modelo base es multimodal (image-text-to-text), con arquitectura híbrida de 64 capas que combina 48 capas Gated DeltaNet con 16 capas de atención completa, más un módulo MTP (multi-token prediction) y una torre de visión de 27 capas. Aunque la etiqueta del repo indica 27B, el recuento real de parámetros en safetensors es de 8.430.253.296, dato que conviene tener en cuenta al planificar el despliegue.

La relevancia de esta ficha está en su enfoque de ingeniería: cuantización calibrada con Hessian en FP64 sobre un corpus ExLlamaV3 de 250 x 2048, preservación en BF16/F32 de embeddings, normas y torre de visión, y verificación cruzada de 29 pruebas funcionales en Metal y CUDA, incluyendo decodificación especulativa con un drafter DFlash2 externo que multiplica por 5 el throughput en Apple Silicon.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 48 capas Gated DeltaNet + 16 capas de atención completa, módulo MTP, torre de visión de 27 capas (tag `qwen3_5`) |
| Parámetros totales | 8.430.253.296 (recuento real en safetensors); el nombre del repo indica 27B |
| Parámetros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | EXL3 4.00 bpw `mul1` en proyecciones lineales; LM head en EXL3 6.00 bpw; `in_proj_a`/`in_proj_b` en FP16; embeddings, normas y torre de visión en BF16/F32 |
| Idiomas soportados | no disponible (el corpus de calibración incluye `multilingual`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato EXL3 compatible con ExLlamaV3) |

## Arquitectura y entrenamiento

El checkpoint no entrena pesos nuevos: cuantiza el modelo base Qwen/Qwen3.8-27B (revisión `37561816e66b`). La arquitectura del base es híbrida, con 64 capas en total distribuidas en 48 capas Gated DeltaNet (atención lineal con estado recurrente) y 16 capas de atención completa, más una capa MTP para predicción multi-token. La torre de visión tiene 27 capas y se mantiene intacta en el proceso de cuantización.

El proceso de cuantización se ejecutó en 44,8 minutos sobre Apple Silicon con calibración Hessiana secuencial con propagación de error, usando 250 muestras de 2048 tokens del corpus estándar de ExLlamaV3 (mezcla de `c4`, `code`, `multilingual`, `technical`, `wiki`, `tiny` y `random`), con la matriz `H = X^T X` acumulada en FP64. Se cuantizaron 408 matrices lineales del decodificador y del MTP a 4,00 bpw con `out_scales=always` y `refit_svh`; el `lm_head` (248.320 x 5.120) se mantuvo a 6,00 bpw con 32,24 dB de SNR. Las proyecciones pequeñas de GDN (`in_proj_a`, `in_proj_b`) quedan en FP16 literal, y embeddings, RMSNorms y visión se preservan sin pérdida en BF16/F32. El resultado son 2.426 tensores, 15,72 GiB en disco.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas (el harness incluye una puerta de lógica de 10 preguntas y un benchmark de Python con algoritmo de Dijkstra de 256 tokens en modo greedy).
- Generación de código (el corpus de calibración incluye datos de código y se validó con un test de Python).
- Visión multimodal: entrada image-text-to-text con soporte de PNG, JPEG y WebP, conteo de objetos, razonamiento espacial, lectura de gráficos de barras y múltiples imágenes por prompt.
- Tool calling / function calling con la API de OpenAI: modos auto, no-call, required, named, paralelo, multi-turno y streaming.
- Salidas estructuradas con gramáticas: `json_schema`, `json_object`, regex, choice y manejo de regex inválida con error 400.
- Soporte de agentes y razonamiento multi-paso (pruebas de tool calling multi-turno y paralelo).
- Decodificación especulativa con drafter externo DFlash2 (z-lab/Qwen3.8-27B-DFlash2), con paridad exacta frente a decodificación plana.
- Modo thinking con toggle activable.
- Caché de prompt en caliente y ejecución concurrente con `--parallel 2`.
- Endpoint compatible con Anthropic `/v1/messages` con `tool_use`.
- Penalizaciones de presencia y frecuencia.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo acepta imágenes y texto en el mismo prompt, por lo que puede responder preguntas sobre capturas, gráficos o fotografías en un portátil con Apple Silicon, sin depender de la nube.
- Automatización de atención al cliente con tool calling: los modos `auto`, `required` y `parallel` permiten encadenar consultas a un CRM o a una base de datos y devolver respuestas multi-turno con contexto persistente.
- Extracción de datos estructurados: la gramática `json_schema` y el modo regex permiten forzar salidas válidas para pipelines de ingestión, por ejemplo extraer campos de facturas o tickets a partir de una imagen.
- Análisis de documentos e informes con visión: lectura de gráficos de barras y razonamiento espacial para resumir paneles o comparar series en capturas de dashboards.
- Generación de código asistida en estación de trabajo: el checkpoint se sirve con TensorFold en Metal o CUDA y responde en modo greedy para tareas de algoritmia, con la opción de activar DFlash2 para reducir latencia en bucles de edición.
- Despliegue en producción con throughput alto: en Apple Silicon M5 Ultra con DFlash2 alcanza 184,5 tok/s de media (hasta 384,2 tok/s de pico) y 280,5 tok/s en salidas estructuradas, suficiente para servir a varios usuarios concurrentes con `--parallel 2`.
- Investigación y evaluación de cuantizaciones: al ser bit-compatible con ExLlamaV3 y ofrecer métricas A/B frente a BF16 y a la build CUDA de referencia, sirve como banco de pruebas para estudiar el impacto de la cuantización en perplejidad y KLD.
- Prototipado de agentes con API compatible con OpenAI y Anthropic: permite integrar el modelo en frameworks existentes sin adaptadores propios.

## Benchmarks y rendimiento

Calidad medida sobre WikiText-2 (32 x 2048 = 65.504 tokens evaluados):

| Checkpoint | Cuantizador | Tamaño | PPL WikiText-2 | vs BF16 | KLD vs BF16 (nats/tok) | Acuerdo Top-1 vs BF16 |
|---|---|---:|---:|---:|---:|---:|
| Qwen/Qwen3.8-27B | BF16 referencia | 52 GiB | 6,9380 | baseline | 0,00000 | 100,00% |
| turboderp/Qwen3.8-27B-exl3 | ExLlamaV3 CUDA | 15,70 GiB | 6,9745 | +0,526% | 0,01320 | 95,31% |
| BobClawblaw/Qwen3.8-27B-EXL3-4bpw | TensorFold Metal | 15,70 GiB | 6,9770 | +0,562% | 0,01363 | 95,24% |

Rendimiento de serving (29 pruebas funcionales y de paridad):

| Plataforma | Checkpoint | Modo | Suite | Paridad plano == DFlash2 | Decodificación 256 tok |
|---|---|---|---|---|---|
| NVIDIA GB10 CUDA (sm_121) | TensorFold Metal EXL3 | Plano | 29/29 | baseline | 15,71 tok/s (16,30 s) |
| NVIDIA GB10 CUDA (sm_121) | TensorFold Metal EXL3 | DFlash2 | 29/29 | 29/29 exacto | 77,9 tok/s (75,76 tok/s wall, 4,96x, 6,24 tok/ronda) |
| NVIDIA GB10 CUDA (sm_121) | turboderp CUDA EXL3 | Plano | 29/29 | baseline | 15,65 tok/s (16,36 s) |
| NVIDIA GB10 CUDA (sm_121) | turboderp CUDA EXL3 | DFlash2 | 29/29 | 29/29 exacto | 68,9 tok/s (67,24 tok/s wall, 4,39x, 5,69 tok/ronda) |
| Apple Silicon Metal 4 NAX (M5 Ultra) | TensorFold Metal EXL3 | Plano | 29/29 + 6/6 gate | baseline | 36,1-37,5 tok/s (0,05 s TTFT) |
| Apple Silicon Metal 4 NAX (M5 Ultra) | TensorFold Metal EXL3 | DFlash2 | 29/29 + 6/6 gate | 100% exacto | 184,5 tok/s media (5,11x); 280,5 tok/s estructurado (7,77x); 237,2 tok/s lógica; pico 384,2 tok/s |
| Apple Silicon Metal 3 (no-NAX) | TensorFold Metal EXL3 | Plano / DFlash2 | 29/29 + 6/6 gate | 100% exacto | 5,6 tok/s plano / 11,4-18,1 tok/s DFlash2 (2,04x, fallback automático en M1-M4) |

La paridad entre Metal y CUDA coincidió carácter a carácter en 27 de 29 prompts.

## Requisitos de hardware

- Peso en disco del checkpoint: 15,72 GiB (16,9 GB de repo), frente a los ~52 GiB del BF16.
- VRAM/RAM unificada estimada: al menos 16-18 GiB libres para el modelo más overhead de contexto y caché KV; el modelo base en BF16 requiere unos 52 GiB.
- Apple Silicon: verificado en M5 Ultra (Metal 4 NAX) con 36-37 tok/s en plano y hasta 384 tok/s de pico con DFlash2; en M1-M4 (Metal 3, sin NAX) cae a 5,6 tok/s en plano y 11,4-18,1 tok/s con DFlash2, con fallback automático.
- NVIDIA: verificado en GB10 (sm_121) con 15,71 tok/s en plano y 77,9 tok/s con DFlash2.
- GPU de consumo: la información no detalla pruebas en RTX 4090, RTX 3090 u otras; el tamaño de 15,72 GiB encaja en GPUs con 24 GiB de VRAM, pero no hay mediciones publicadas para esas tarjetas.
- Opciones de despliegue: TensorFold (Metal y CUDA) es el runtime verificado; el formato es bit-compatible con ExLlamaV3, por lo que se puede servir con el stack de ExLlamaV3 en CUDA. No se mencionan llama.cpp, Ollama ni TGI.
- Decodificación especulativa: requiere el drafter z-lab/Qwen3.8-27B-DFlash2; sin él, el throughput es el de la columna "plano".
- Latencia: TTFT de 0,05 s en M5 Ultra; en GB10 el benchmark de 256 tokens tarda 16,30 s en plano y 6,24 rondas de media con DFlash2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BobClawblaw/Qwen3.8-27B-EXL3-4bpw | 8.430.253.296 (repo: 27B) | no disponible | 6,9770 | Apache-2.0 | Hugging Face, 0 descargas |
| turboderp/Qwen3.8-27B-exl3 | mismo base | no disponible | 6,9745 | Apache-2.0 (heredada) | Hugging Face |
| Qwen/Qwen3.8-27B (BF16) | mismo base | no disponible | 6,9380 | Apache-2.0 | Hugging Face |

Las tres variantes comparten pesos de origen y licencia; la diferencia está en el cuantizador y el tamaño (15,70 GiB las cuantizadas frente a 52 GiB en BF16). La build de Turboderp obtiene una perplejidad marginalmente mejor (+0,526% frente a +0,562%), mientras que la de BobClawblaw está optimizada para Metal y ofrece paridad verificada con DFlash2 en Apple Silicon. No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) para ninguna de las tres en la información proporcionada.

## Limitaciones y advertencias

- El recuento real de parámetros (8.430.253.296) no coincide con el "27B" del nombre del repo; conviene verificar el tamaño antes de dimensionar infraestructura.
- Es una cuantización de 4 bpw: la perplejidad sube un 0,562% y el acuerdo Top-1 con BF16 es del 95,24%, por lo que puede haber divergencias en tareas sensibles a la precisión numérica.
- El `lm_head` se cuantiza a 6 bpw y las proyecciones GDN pequeñas quedan en FP16; no es una cuantización uniforme y el comportamiento puede diferir del esperado en un 4-bit homogéneo.
- En Apple Silicon M1-M4 (Metal 3 sin NAX) el rendimiento cae a 5,6 tok/s en plano; el modelo es funcional pero poco práctico para uso interactivo sin DFlash2.
- El throughput alto depende del drafter DFlash2 externo; sin él, el rendimiento es de 15-37 tok/s según plataforma.
- La model card no documenta sesgos, idiomas soportados ni longitud de contexto; no hay información sobre alucinación ni sobre evaluación en tareas de seguridad.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un particular; no hay garantía de mantenimiento ni de soporte.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base Qwen y conviene revisar las condiciones de este último.
- El despliegue verificado se limita a TensorFold (Metal/CUDA) y ExLlamaV3; no hay soporte documentado para llama.cpp, Ollama o TGI.
- Las pruebas de paridad cubren 29 casos funcionales, no una evaluación exhaustiva de calidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Qwen3.8-27B-EXL3-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build EXL3 de referencia en CUDA: https://huggingface.co/turboderp/Qwen3.8-27B-exl3
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Guía de serving en Metal: https://github.com/BobClawblaw/qwen38-27b-exl3-4bpw-metal
- Script de conversión: https://github.com/BobClawblaw/TensorFold/blob/qwen4-35b-metal-exl3/tools/exl3_quant/convert_qwen35_27b.py
- Rama del motor TensorFold: https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- Telemetría del harness: https://bobclawblaw.github.io/recipe-harness/target/qwen38-27b-exl3-4bpw-m5/20261207-142258-logic/
- Puerta de lógica de 10 preguntas: https://bobclawblaw.github.io/recipe-harness/logic/qwen38-27b-exl3-4bpw-m5/
