# mrsirg97-rgb/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview (GGUF for `libosmos`) es una conversión a GGUF v3 sin pérdida del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario `mrsirg97-rgb`. El modelo base es un transformer MoE de Mistral AI con arquitectura declarada `mistral5`, 95B de parámetros totales y 7B activos por token (según el identificador), con ventana de contexto de 1M de tokens y capacidad de visión mediante un proyector Pixtral de 30 capas. La ficha se centra en el paquete GGUF y sus overlays de cuantización, no en el modelo original.

La relevancia de esta publicación radica en que permite ejecutar un modelo MoE de 95B con 1M de contexto de forma íntegra en memoria en una GPU de consumo de gama alta con memoria unificada (AMD Strix Halo de 128 GB), incluyendo decodificación especulativa con un drafter MTP integrado. El autor publica métricas detalladas de KLD, HumanEval-164, GSM8K-100 y throughput de prefill y decode para tres variantes (lossless, overlay Q8_0 y overlay Q5_K), lo que facilita la evaluación rápida de compromisos entre calidad y VRAM.

El paquete está pensado para `libosmos` v0.32.0+ (v0.32.1+ para el overlay Q5_KR) y no para llama.cpp, Ollama o vLLM, lo que restringe su adopción fuera de ese runtime.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE, `general.architecture = "mistral5"`; expertos enrutados en MXFP4, atención y capas compartidas en MXFP8, GDP/dense/latent/lm_head en BF16; drafter MTP MoE inline |
| Parámetros totales | 95B (según el identificador del modelo; recuento no verificado) |
| Parámetros activos | 7B (según el identificador del modelo; recuento no verificado) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantización | Lossless GGUF v3 (MXFP4/MXFP8/BF16 nativos), overlay Q8_0 (denso), overlay Q5_K / Q5_KR (GPU) |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (licencia "other") |
| Formato de pesos | GGUF v3 (4 shards de 54,50 GiB en total) + `mmproj` BF16 para visión |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE de tipo `mistral5` con expertos enrutados cuantizados en MXFP4, capas de atención y compartidas en MXFP8 y tensores GDP, dense, latent y `lm_head` en BF16. Incluye un drafter MTP (multi-token prediction) MoE embebido que habilita decodificación especulativa nativa, y utiliza el tokenizador Tekken v15 con un vocabulario de 131.072 tokens. La visión se resuelve con un proyector Pixtral de 30 capas en BF16 (`mmproj-m5-nano-bf16.gguf`, 3,11 GiB).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La conversión GGUF se generó con `tools/convert/m5_gguf.py` de `libosmos` (`--overlay-q8` / `--overlay-q5k`) y conserva los pesos upstream sin pérdida en la variante base; los overlays Q8_0 y Q5_K sustituyen únicamente tensores densos, GDP, latent y `lm_head`, manteniendo routers, indexadores DSA, convoluciones GDP y todas las normas, sesgos y gates en precisión original.

## Capacidades

- Generación de texto y razonamiento en modo "effort=high" (parámetro de esfuerzo de razonamiento expuesto en la evaluación de benchmarks).
- Generación de código: 160/164 en HumanEval-164 con el overlay Q8_0 recomendado.
- Razonamiento matemático: 97/100 en GSM8K-100 con overlay Q8_0 y 98/100 con Q5_K.
- Visión: soporte nativo mediante el proyector Pixtral 30L (`--vision` en `libosmos`).
- Contexto largo de hasta 1.048.576 tokens con residencia completa en memoria.
- Decodificación especulativa con drafter MTP integrado (sesiones drafted y plain).
- Determinismo 0-ULP declarado por el autor: 0 diferencias de tokens entre decodificación plain y drafted y entre distintos números de streams (1..8).
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Análisis de repositorios completos en una sola pasada: con 1M de tokens de contexto y residencia íntegra en 59,81 GiB (overlay Q8_0), el modelo puede ingerir un monorepo mediano y responder preguntas de arquitectura sin recuperación externa.
- Generación de código asistida en local: HumanEval-164 de 97,6% con overlay Q8_0 y 64,8 tok/s en sesión drafted permiten un bucle de edición interactivo en una estación de trabajo con GPU de 128 GB de memoria unificada.
- Procesamiento de documentos largos con visión: el proyector Pixtral 30L permite combinar OCR implícito de PDFs escaneados con razonamiento sobre el texto extraído en la misma ventana de 1M.
- Evaluación de calidad de cuantizaciones: los datos de KLD (0,0033 para Q8_0, 0,0127 para Q5_K) y de benchmarks permiten elegir el overlay según la restricción de VRAM (62,35 GiB lossless, 59,81 GiB Q8_0, 58,84 GiB Q5_K a 1M de contexto).
- Servicio de inferencia en hardware AMD Strix Halo: con prefill de 2.018 tok/s a 4K y 707 tok/s a 1M, es viable como backend de un asistente interno para un equipo pequeño.
- Investigación en decodificación especulativa: el drafter MTP embebido y las métricas de decode con S=1/2/4/8 facilitan experimentar con paralelismo de streams y comparar drafted frente a plain (48,1 vs 34,4 tok/s a S=1 en Q8_0).
- Razonamiento matemático de nivel escolar y competición básica: 97-98% en GSM8K-100 lo hace adecuado para tutores automáticos con verificación paso a paso.

## Benchmarks y rendimiento

Métricas publicadas por el autor en AMD Strix Halo 128 GB (`gfx1151`, `libosmos v0.32.1`), con residencia completa a 1M de contexto. KLD medida sobre 512 tokens contra logits BF16 de referencia; HumanEval-164 y GSM8K-100 con `effort=high, T=1.0, top_p=1.0, min_p=0.005`.

| Variante | KLD vs BF16 | HumanEval-164 | GSM8K-100 | Sesión coding (drafted / plain) | Decode 2K S=1/2/4/8 drafted | Decode 2K S=1/2/4/8 plain | Prefill 4K / 128K / 512K / 1M |
|---|---:|---:|---:|---:|---:|---:|---:|
| Lossless + Q8_0 (recomendado) | 0,0033 | 160/164 (97,6%) | 97/100 (97,0%) | 64,8 / 35,6 tok/s (20,4 s) | 48,1 / 77,0 / 99,1 / 130,0 tok/s | 34,4 / 58,2 / 91,3 / 121,4 tok/s | 2.018 / 1.751 / 1.093 / 707 tok/s |
| Lossless | 0,0000 | 158/164 (96,3%) | 97/100 (97,0%) | 48,8 / 25,3 tok/s (24,5 s) | 39,3 / 61,9 / 87,1 / 110,6 tok/s | 24,6 / 43,6 / 72,3 / 104,6 tok/s | 1.916 / 1.691 / 1.075 / no disponible |
| Lossless + Q5_K (Q5_KR) | 0,0127 | 155/164 (94,5%) | 98/100 (98,0%) | 64,7 / 40,7 tok/s (19,0 s) | 55,7 / 82,2 / 100,2 / 124,9 tok/s | 39,6 / 65,3 / 100,2 / 122,0 tok/s | 1.962 / no disponible / no disponible / no disponible |

VRAM a 1M de contexto: 62,35 GiB (lossless), 59,81 GiB (Q8_0), 58,84 GiB (Q5_K). El overlay Q8_0 reduce 2,54 GiB frente a lossless con KLD de 0,0033 y 96,7% de acuerdo top-1.

## Requisitos de hardware

- VRAM a 1M de contexto: 62,35 GiB (lossless), 59,81 GiB (overlay Q8_0), 58,84 GiB (overlay Q5_K); más 3,11 GiB si se habilita visión.
- Tamaño en disco del repo: 67,0 GB (4 shards de 54,50 GiB + overlays de 2,88 y 1,87 GiB + mmproj de 3,11 GiB).
- GPU recomendadas: AMD Strix Halo 128 GB (gfx1151) es la plataforma validada por el autor. Para NVIDIA H100 80 GB o A100 80 GB no hay datos publicados de este runtime.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs con menos de 64 GB de VRAM a 1M de contexto. Con contextos reducidos el requisito baja, pero no se publican cifras para ventanas menores.
- Opciones de despliegue: exclusivamente `libosmos` v0.32.0+ (v0.32.1+ para Q5_KR). No se menciona compatibilidad con llama.cpp, Ollama, vLLM, TGI ni otros runtimes GGUF.
- Throughput: hasta 130,0 tok/s en decode 2K con S=8 y overlay Q8_0; prefill de 2.018 tok/s a 4K y 707 tok/s a 1M. Latencia de sesión coding de 20,4 s (drafted, Q8_0).

## Comparativa con modelos similares

No hay datos publicados en la información disponible que permitan comparar este paquete con modelos MoE de tamaño comparable (por ejemplo, variantes de 90-100B con ~7B activos). La comparativa interna entre las tres variantes del propio paquete es la siguiente:

| Variante | VRAM 1M | KLD | HumanEval-164 | GSM8K-100 | Decode 2K S=1 drafted |
|---|---:|---:|---:|---:|---:|
| Lossless + Q8_0 | 59,81 GiB | 0,0033 | 97,6% | 97,0% | 48,1 tok/s |
| Lossless | 62,35 GiB | 0,0000 | 96,3% | 97,0% | 39,3 tok/s |
| Lossless + Q5_K | 58,84 GiB | 0,0127 | 94,5% | 98,0% | 55,7 tok/s |

Frente al modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` en BF16, el paquete GGUF añade overlays de cuantización opcionales, el proyector de visión en GGUF y la integración con `libosmos`; no se dispone de métricas del modelo base en BF16 para comparar rendimiento absoluto.

## Limitaciones y advertencias

- Dependencia de un runtime propio: el paquete solo está validado con `libosmos`, lo que limita la portabilidad y el soporte de la comunidad.
- Licencia `mistral-5-ecosystem-open-weight-license` (categoría "other"): es necesario revisar `LICENSE.md` antes de cualquier uso comercial; las condiciones no están detalladas en la información disponible.
- Idiomas soportados no disponibles: no se puede asumir un rendimiento multilingüe sin evaluación previa.
- El recuento de parámetros (95B totales / 7B activos) procede del identificador y está marcado como no verificado; no debe usarse para dimensionar VRAM sin medir.
- Los benchmarks publicados (HumanEval-164, GSM8K-100) son conjuntos pequeños y con una única configuración de muestreo (`T=1.0, top_p=1.0, min_p=0.005`), por lo que no sustituyen a una evaluación propia.
- Las métricas de rendimiento corresponden a una única plataforma (AMD Strix Halo, gfx1151); no hay datos para NVIDIA u otras GPUs.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que puede limitar su uso en pipelines automatizados.
- Riesgo de alucinación y sesgos: no se publica información al respecto.
- El determinismo 0-ULP declarado aplica a la configuración del autor (mismo hardware, mismo runtime y mismas condiciones de muestreo), no necesariamente a otros entornos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mrsirg97-rgb/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime `libosmos`: https://github.com/mrsirg97-rgb/libosmos
- Script de conversión: https://github.com/mrsirg97-rgb/libosmos/blob/main/tools/convert/m5_gguf.py
- Licencia: `LICENSE.md` en el repositorio de Hugging Face
