# mweinbach1/cohere-transcribe-2.0-coreai

## Resumen

Cohere Transcribe 2.0 Core AI es una conversión nativa para Apple Silicon del modelo de reconocimiento automático del habla (ASR) CohereLabs/cohere-transcribe-2.0, un modelo de 2B parámetros desarrollado originalmente por Cohere Labs. Esta versión, publicada por el usuario mweinbach1, empaqueta los pesos en formato `.aimodel` de Apple Core AI en FP16 fusionado, con el objetivo de ejecutar la inferencia directamente sobre la GPU de los chips Apple (Metal) sin dependencia de Python ni PyTorch en tiempo de ejecución.

El modelo resuelve el problema de la transcripción de voz multilingüe con marcas de tiempo a nivel de palabra (10 ms) y modos de salida `verbatim` y `clean`, sobre 14 idiomas con detección automática de lengua. La conversión incluye optimizaciones de grafo específicas: encoder FastConformer fusionado, decoder con KV-cache en sitio y una cabeza de alineamiento forzado independiente en float32.

Es relevante para desarrolladores que quieran integrar ASR de alta precisión en aplicaciones macOS/iOS nativas con latencia muy baja: el autor reporta 68,0× tiempo real en un M3 Ultra y 511 tok/s de decodificación. El bundle ocupa 4.337 MB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer + decoder autorregresivo con atención cruzada (GQA) y cabeza de alineamiento CTC/CNN |
| Parametros totales | 2B (según model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 fusionado con cabezas de alineamiento en FP32 (no se documentan otras cuantizaciones) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14) + detección automática |
| Licencia | Apache-2.0 |
| Formato de pesos | `.aimodel` (Apple Core AI): encoder.aimodel 3983,53 MB, decoder.aimodel 268,56 MB, alignment.aimodel 84,98 MB |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño del modelo base Cohere Transcribe 2.0: un encoder FastConformer (variante convolucional de Conformer) que procesa el audio y un decoder autorregresivo con atención propia causal con GQA y atención cruzada sobre las representaciones del encoder. La conversión a Core AI aplica fusiones de operadores: proyecciones QKV fusionadas, SwiGLU `gate_up_proj` fusionado, `BatchNorm1d` plegado en `Conv1d` depthwise, `Conv1d(k=1)` convertido a `nn.Linear`, una única GEMM para `cross_kv_proj` de todas las capas y externalización de `rms_norm` y `rope`. El decoder usa KV-cache en sitio mediante `slice_update` y una FlashAttention compuesta externalizada.

La cabeza de alineamiento (`alignment.aimodel`) combina un cabezal CTC de marcas de tiempo a 80 ms con una CNN de fronteras de palabra a 10 ms en float32, lo que permite timestamps precisos y alineamiento forzado independiente. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla multilingüe en 14 idiomas con detección automática de lengua.
- Marcas de tiempo a nivel de palabra con resolución de 10 ms.
- Dos modos de salida: `verbatim` (transcripción literal) y `clean` (texto normalizado).
- Alineamiento forzado independiente mediante la cabeza `alignment.aimodel`.
- Streaming de tokens en tiempo real.
- Ejecución nativa en GPU Apple Silicon mediante Swift 6, Core AI y Metal, sin Python ni PyTorch en runtime.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones en macOS: la app puede procesar audio en streaming con timestamps de 10 ms para generar actas con marcas temporales por intervención, aprovechando el rendimiento de 68× tiempo real en M3 Ultra.
- Subtitulado automático de vídeo: el modo `verbatim` y los timestamps por palabra permiten generar ficheros de subtítulos con sincronización fina directamente en un Mac, sin servicios en la nube.
- Dictado por voz en apps iOS/macOS: integración vía Swift Package Manager con `CohereTranscriber` para capturar y transcribir en tiempo real con detección automática de idioma.
- Análisis de llamadas de atención al cliente: transcripción por lotes de grabaciones multilingües (es, en, de, fr, etc.) con marcas de tiempo para auditoría y búsqueda.
- Investigación lingüística: alineamiento forzado independiente para estudiar fonética y fronteras de palabra en corpus de 14 idiomas.
- Herramientas de accesibilidad: subtitulado en vivo de conversaciones presenciales en un Mac o iPad, con latencia baja gracias a la decodificación a 511 tok/s.
- Archivado y búsqueda de audio: transcripción offline de grandes volúmenes de audio en un parque de equipos Apple Silicon, sin coste de API.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Velocidad M3 Ultra (Swift + Metal) | 68,0× tiempo real (147,4 ms sobre 10,02 s de audio) |
| Velocidad con timestamps de 10 ms | 66,2× tiempo real (151,4 ms sobre 10,02 s de audio) |
| Throughput de decodificación | 511 tok/s |
| Tiempo de carga (caché) | 0,90 s |

No se han publicado resultados de benchmarks de calidad (WER, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el bundle ocupa 4.337 MB en FP16, por lo que se recomienda al menos 6-8 GB de memoria unificada libre para el modelo y los buffers de inferencia.
- GPU recomendadas: chips Apple Silicon con GPU Metal; el rendimiento reportado corresponde a un M3 Ultra. No se documentan cifras para M1, M2, M3 base, M4 o A-series.
- Cabe en equipos consumer Apple Silicon con memoria suficiente (Mac con 8 GB o más, sujeto a verificación empírica).
- Opciones de despliegue: exclusivamente el runtime `cohere-whisper-coreai` (Swift 6 + Core AI + Metal) y el CLI incluido; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de sistema: macOS 27+ o iOS 27+ con Apple Core AI.
- Latencia y throughput: 147,4 ms por cada 10,02 s de audio y 511 tok/s de decodificación en M3 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Timestamps | Licencia | Plataforma |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Core AI (este) | 2B | 14 | 10 ms por palabra | Apache-2.0 | Apple Silicon (Core AI) |
| CohereLabs/cohere-transcribe-2.0 (base) | 2B | 14 | según model card original | Apache-2.0 | PyTorch / GPU genérica |
| Whisper large-v3 | ~1,55B | ~99 | por segmento | MIT | PyTorch, llama.cpp, etc. |
| Whisper large-v3-turbo | ~809M | ~99 | por segmento | MIT | PyTorch, llama.cpp, etc. |

No se dispone de datos de calidad (WER) que permitan comparar rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en macOS 27+ / iOS 27+ con Apple Core AI; no es portable a Linux, Windows ni GPU NVIDIA/AMD.
- Depende de un runtime de terceros (`cohere-whisper-coreai`) mantenido por el autor de la conversión, no por Cohere Labs.
- No se documentan métricas de calidad (WER por idioma) en esta conversión; el rendimiento puede diferir del modelo base en PyTorch.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o solapamiento de hablantes, habitual en sistemas ASR.
- Sesgos lingüísticos y culturales heredados del modelo base y de su dataset de entrenamiento, no documentados aquí.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias del runtime Swift.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una conversión reciente y poco validada por la comunidad.
- El bundle de 4,3 GB requiere descarga completa antes de la primera ejecución; el tiempo de carga en frío no se documenta (solo 0,90 s en caché).

## Enlaces

- Hugging Face: https://huggingface.co/mweinbach1/cohere-transcribe-2.0-coreai
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio del runtime: https://github.com/mweinbach/cohere-whisper-coreai
