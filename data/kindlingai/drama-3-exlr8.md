# kindlingai/drama-3-exlr8

## Resumen

Drama 3 EXLR8 (`kindlingai/drama-3-exlr8`) es una versión cuantizada del modelo de texto a voz `fishaudio/drama-3` de Fish Audio, publicada por el usuario kindlingai. El modelo base es un `FishOmniModel` de arquitectura Mixture of Experts con 35.900 millones de parámetros totales y aproximadamente 3.000 millones activos por paso, orientado a síntesis de voz de alta calidad con códec de audio a 44,1 kHz.

La relevancia de esta ficha está en la cuantización: el autor aplica un esquema propio denominado EXLR8 basado en trellis de pares (`pmcgx`) sobre los expertos enrutados y trellis `mcg` K4 sobre el backbone denso y la torre de audio, reduciendo el peso de los expertos de 16 bits a entre 2 y 4 bits por peso según la variante. El repositorio ofrece tres manifiestos (`bit400`, `bit300` y `bit200`) que comparten los mismos pesos densos y permiten descargar solo el rango de anchura necesario.

El resultado es un modelo de TTS de 35,9B parámetros que cabe en una única GPU con 9,56 GiB de VRAM en su variante de 2 bits y 17,06 GiB en la de 4 bits, con métricas de calidad (WER en inglés, CER en chino, similitud de hablante) prácticamente idénticas al modelo de referencia en FP8/BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (`FishOmniModel`), 40 capas con 256 expertos enrutados + 1 compartido por capa, más torre de audio con codebook MTP |
| Parámetros totales | 35,9B |
| Parámetros activos | ~3,0B por paso |
| Longitud de contexto | No disponible (el runtime declara `CAP=4096` como capacidad de estado, no como contexto de texto) |
| Tipos de cuantización | EXLR8 `pmcgx` pair-trellis K2/K3/K4 en expertos enrutados; `mcg` K4 trellis en backbone denso (204 matrices); 4 matrices `int4 g32` con sensibilidad; `FP8_ROW` en proyecciones no alineadas a 128 y en vocab/LM head; BF16 en normas, convoluciones y embeddings; códec en FP32 |
| Idiomas soportados | No disponibles en la model card; la evaluación cubre inglés (`seedtts-en`) y chino (`seedtts-zh`) |
| Licencia | `fish-audio-community-license` (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (219 archivos con checksums XXH64 por bloque y sidecars SHA-256) |
| Tamaño del repositorio | 41,1 GB |
| Pipeline | text-to-speech |
| Librería | `exlr8` (runtime `gr8`) |
| Revisión upstream fijada | `78e5ab79e49aa9a25abe8799eff2c4d73a1c3216` |

## Arquitectura y entrenamiento

El modelo base `fishaudio/drama-3` es un `FishOmniModel` con 40 capas de MoE, cada una con 256 expertos enrutados y un experto compartido, lo que da 35,9B parámetros totales con ~3,0B activos por paso. La cuantización EXLR8 actúa en tres frentes: los expertos enrutados usan cuantización trellis de pares `pmcgx` con anchuras configurables (K2 = 2,0 bpw, K3 = 3,0 bpw, K4 = 4,0 bpw); los expertos compartidos se mantienen siempre en K4; y el backbone denso junto con la torre de audio usan trellis `mcg` K4 en 204 matrices, complementado con 4 matrices `int4 g32` seleccionadas por sensibilidad, `FP8_ROW` en proyecciones no alineadas a 128 y en el vocabulario/LM head, y BF16 sin tocar en normas, convoluciones y embeddings.

El códec de audio es el `modded_dac` de Fish Audio a 44,1 kHz (`codec.pth`, SHA-256 `74fc41c5a7151c6f350af8bd7e5d6e3accfcc7f3dfbfac23afd35af07052bb2f`), convertido a FP32 contiguo en `codec/exlr8-codec.safetensors` con la normalización de pesos de PyTorch plegada y `quantizer.projected_codes` precalculado. El autor no documenta el proceso de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO), solo la evaluación de la cuantización frente a la referencia FP8/BF16. Los componentes compartidos suman 2,77 GB (2,58 GiB, 2,58× de compresión frente a BF16; 1,96 GiB en memoria GPU), el códec ~1,7 GB y el estado de runtime (SESS=8, CAP=4096, KV en FP8 y estado GDN en BF16) 1,12 GiB.

## Capacidades

- Síntesis de voz (text-to-speech) de alta fidelidad con códec a 44,1 kHz.
- Clonación de voz por prompt: la evaluación mide similitud de hablante con `microsoft/wavlm-base-plus-sv` frente a un WAV de prompt.
- Multilingüe en inglés y chino, con métricas separadas de WER (inglés) y CER (chino) mediante `openai/whisper-large-v3`.
- Generación controlada por muestreo: la evaluación usa `temperature=0.7`, `top_p=0.7`, `top_k=30`, `max_new_tokens=1024` y semillas fijas.
- Ejecución con grafos CUDA y paridad verificada frente a referencia en CPU (Gate E3: 15/15 PASS en grafos CUDA vs. eager).
- Códec nativo CUDA con paridad exacta de codificación (`1.0000`) y SNR de decodificación de 60,07 dB mínimo / 62,55 dB medio.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Atención al cliente automatizada: el modelo sintetiza respuestas de voz con clonación de hablante a partir de un prompt WAV, lo que permite mantener una voz de marca consistente en conversaciones multi-turno. La variante `bit300` ocupa 13,31 GiB de VRAM y carga en 3,93 s, adecuada para servicios con varias sesiones concurrentes (`SESS=8`).
- Audiolibros y narración: con 35,9B parámetros totales y ~3,0B activos, el modelo mantiene calidad de prosodia y timbre en pasajes largos; la tasa de runaway es 0,00% en inglés y chino en las variantes `bit400` y `bit300`, lo que evita cortes o bucles en producción.
- Doblaje y localización: la evaluación cubre inglés y chino con WER de 0,89% y CER de 6,30% en `bit300`, frente a 0,91% y 6,18% de la referencia, lo que permite doblar contenido entre ambos idiomas con degradación despreciable.
- Asistentes de voz embebidos: la variante `bit200` ocupa 9,56 GiB de VRAM y alcanza 12,59 aud-s/s con `SESS=8`, lo que la hace viable en GPUs de consumo alto o en dispositivos con memoria unificada como el DGX Spark GB10 (128 GB LPDDR5X).
- Generación de contenido para accesibilidad: síntesis de voz para lectores de pantalla o interfaces de accesibilidad con voces personalizadas mediante clonación por prompt, manteniendo similitud de hablante de 0,93 en inglés y 0,95 en chino.
- Prototipado de agentes conversacionales: el runtime `gr8` con `g6tts` y `g6front-rs` permite servir el modelo con TP=1 y grafos CUDA, útil para integrar TTS en pipelines de agentes de voz sin infraestructura multi-GPU.
- Evaluación de cuantización en producción: el repositorio incluye tres manifiestos con la misma arquitectura y distintos bpw, lo que permite comparar latencia, VRAM y calidad en el mismo despliegue antes de fijar una variante.

## Benchmarks y rendimiento

Evaluación Gate Q frente a la referencia FP8/BF16 (`ref`, `fishaudio/drama-3` @ `78e5ab79`), con `seed=0`, `temperature=0.7`, `top_p=0.7`, `top_k=30`, `max_new_tokens=1024`. Umbrales de aprobación: ΔWER(en) ≤ +0,30 pp, ΔCER(zh) ≤ +0,30 pp, ΔSIM ≥ -0,010, Δrunaway ≤ +0,50 pp.

| Variante | `seedtts-en` WER | ΔWER(en) | `seedtts-zh` CER | ΔCER(zh) | SIM (EN / ZH) | ΔSIM (mín) | Runaway (EN / ZH) | TF Hidden Cos | TF Main KL | Veredicto |
|---|---:|---:|---:|---:|---|---:|---|---:|---:|---|
| `ref` | 0,91% | - | 6,18% | - | 0,9332 / 0,9517 | - | 0,00% / 0,00% | 1,0000 | 0,0000 | Referencia |
| `bit400` | 0,90% | -0,017 pp | 5,88% | -0,306 pp | 0,9320 / 0,9518 | -0,0012 | 0,00% / 0,00% | 0,9981 | 0,0146 | PASS |
| `bit300` | 0,89% | -0,025 pp | 6,30% | +0,112 pp | 0,9306 / 0,9522 | -0,0026 | 0,00% / 0,00% | 0,9970 | 0,0206 | PASS (por defecto) |
| `bit200` | 0,88% | -0,034 pp | 6,49% | +0,306 pp | 0,9324 / 0,9511 | -0,0008 | 0,00% / 0,20% | 0,9926 | 0,0467 | Opción 2-bit rápida |

`bit200` supera a la referencia en WER inglés, similitud de hablante y runaway, pero queda +0,006 pp por encima del umbral de CER chino.

Contraste cruzado en PyTorch con 100 ítems de `seedtts-en` (`seed=0`, `--verify` activado): `ref` 0,55% WER / 0,9252 SIM (p10 0,8717) / 0,00% runaway frente a `bit300` 0,64% WER / 0,9265 SIM (p10 0,8611) / 0,00% runaway (ΔWER +0,091 pp, ΔSIM +0,0013, Δrunaway 0,00 pp).

Paridad de motor y códec (`gr8`): Gate E3 de 40 capas con coseno mínimo de backbone 0,99998384 (`bit200`) / 0,99998635 (`bit300`) / 0,99998648 (`bit400`), coseno mínimo de operaciones de torre 0,99999961, paridad CUDA graph vs. eager 15/15 PASS. Gate E2 de códec nativo CUDA: SNR de decodificación 60,07 dB mínimo / 62,55 dB medio, coincidencia exacta de codificación 1,0000, roundtrip 120,0 dB.

## Requisitos de hardware

- VRAM estimada en inferencia con `gr8` y TP=1: 9,56 GiB (`bit200`), 13,31 GiB (`bit300`), 17,06 GiB (`bit400`).
- Descarga por variante: ~12,7 GB (`bit200`), ~16,8 GB (`bit300`), ~20,8 GB (`bit400`); el repositorio completo multi-anchura ocupa ~39 GiB en disco.
- Componentes compartidos en memoria: dense + vocab 2,77 GB (2,58 GiB, 1,96 GiB en GPU), códec ~1,7 GB, estado de runtime (SESS=8, CAP=4096, KV FP8 + GDN BF16) 1,12 GiB.
- GPU medidas: 1× NVIDIA DGX Spark GB10 (128 GB LPDDR5X unificada, ARM64) con `gr8` v1.7.0, `g6tts` + `g6front-rs`, TP=1, `SESS=8`, `GR8_TTS_GRAPH=1`, `GR8_TTS_VOC_STRIDES=1,1,2,4`.
- Cabe en GPU de consumo: `bit200` (9,56 GiB) entra en GPUs de 12 GB o superiores; `bit300` (13,31 GiB) requiere 16 GB o más; `bit400` (17,06 GiB) requiere 24 GB o más.
- Tiempos de carga en caliente con `verify=1`: 3,19 s (`bit200`), 3,93 s (`bit300`), 4,81 s (`bit400`).
- Throughput declarado: 12,59 aud-s/s con `SESS=8` para `bit200`.
- Opciones de despliegue: runtime propio `gr8` / `exlr8` con `g6tts` y `g6front-rs`; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad TTS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kindlingai/drama-3-exlr8` (`bit300`) | 35,9B totales / ~3,0B activos | No disponible | WER EN 0,89%, CER ZH 6,30%, SIM 0,9306 / 0,9522 | `fish-audio-community-license` | Hugging Face, runtime `gr8` |
| `fishaudio/drama-3` (referencia FP8/BF16) | 35,9B totales / ~3,0B activos | No disponible | WER EN 0,91%, CER ZH 6,18%, SIM 0,9332 / 0,9517 | `fish-audio-community-license` | Hugging Face |
| `kindlingai/drama-3-exlr8` (`bit200`) | 35,9B totales / ~3,0B activos | No disponible | WER EN 0,88%, CER ZH 6,49%, SIM 0,9324 / 0,9511 | `fish-audio-community-license` | Hugging Face, runtime `gr8` |

No se dispone de datos de benchmarks de otros modelos de TTS comparables en la información proporcionada, por lo que la comparativa se limita a las variantes del propio modelo y su referencia.

## Limitaciones y advertencias

- La licencia `fish-audio-community-license` no es una licencia open source estándar; deben revisarse sus términos antes de cualquier uso comercial.
- El modelo base no documenta el dataset de entrenamiento, por lo que no se pueden evaluar sesgos de datos ni cobertura lingüística más allá de inglés y chino.
- Los idiomas soportados no están declarados en la model card; la evaluación solo cubre inglés y chino.
- La variante `bit200` supera el umbral de CER en chino (+0,306 pp frente al límite de +0,300 pp) y presenta una tasa de runaway del 0,20% en chino, frente al 0,00% de las variantes superiores.
- El despliegue depende del runtime propietario `gr8`/`exlr8`; no hay soporte documentado para ecosistemas estándar como vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- La longitud de contexto no está especificada; `CAP=4096` se refiere a capacidad de estado del runtime, no a contexto de texto.
- El repositorio completo ocupa 41,1 GB, aunque `gr8` descarga solo el rango de anchura del manifiesto seleccionado.
- La cuantización trellis requiere kernels específicos (`Tr3Lane<K, true, TR3_PMCGX>`); la paridad se verificó en DGX Spark GB10 y en CPU Rust, pero no se documentan pruebas en otras GPU.
- Riesgo de alucinación no evaluado en la información disponible; las métricas se centran en WER, CER, similitud de hablante y runaway.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kindlingai/drama-3-exlr8
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Revisión upstream fijada: `78e5ab79e49aa9a25abe8799eff2c4d73a1c3216`
- Licencia: archivo `LICENSE` en el repositorio del modelo
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
