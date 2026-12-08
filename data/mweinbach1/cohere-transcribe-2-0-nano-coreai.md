# mweinbach1/cohere-transcribe-2.0-nano-coreai

## Resumen

Cohere Transcribe 2.0 Nano — Apple Core AI (FP16) es una conversión del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano (450M de parámetros) al formato nativo `.aimodel` de Apple Core AI, realizada por el desarrollador mweinbach1. El objetivo no es entrenar un nuevo modelo, sino empaquetar el ASR original para ejecución nativa sobre GPU de Apple Silicon mediante el runtime Swift 6 + Core AI + Metal `cohere-whisper-coreai`, sin dependencias de Python ni PyTorch en tiempo de inferencia.

El modelo resuelve transcripción de audio a texto multilingüe (14 idiomas) con marcas de tiempo a nivel de palabra de 10 ms, modos `verbatim` y `clean`, y streaming de tokens en tiempo real. Su relevancia radica en que ofrece una alternativa de despliegue local en Mac, iPad o iPhone con aceleración Metal, algo poco habitual en el ecosistema ASR, que suele depender de CUDA o de backends Python.

La arquitectura subyacente es un encoder FastConformer (fusión de proyecciones QKV, SwiGLU fusionado, BatchNorm plegado en convoluciones depthwise) con decoder autorregresivo que emplea KV-cache en sitio y atención GQA causal más cross-attention, y una cabeza de alineamiento CTC para timestamps. El bundle completo ocupa 939 MB en FP16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer + decoder autorregresivo con KV-cache y cross-attention; cabeza de alineamiento CTC |
| Parámetros totales | 450M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP16 fusionado (con cabezas de alineamiento en FP32); no se documentan otras cuantizaciones |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14) más detección automática de idioma |
| Licencia | Apache-2.0 |
| Formato de pesos | `.aimodel` (Apple Core AI); bundle de 939 MB (encoder 734,14 MB, decoder 151,07 MB, alignment 53,81 MB) |

## Arquitectura y entrenamiento

El modelo base es CohereLabs/cohere-transcribe-2.0-nano, un ASR de 450M de parámetros. La conversión a Core AI aplica varias optimizaciones de grafo: proyecciones QKV fusionadas, `gate_up_proj` SwiGLU fusionado, `BatchNorm1d` plegado en `Conv1d` depthwise, `Conv1d(k=1)` puntual convertido a `nn.Linear`, `cross_kv_proj` de todas las capas en un único GEMM y normalización RMS y RoPE externalizados (`coreai.rms_norm`, `coreai.rope`). El decoder mantiene un KV-cache en sitio mediante `coreai.slice_update` y emplea FlashAttention compuesto (`scaled_dot_product_attention`) para self-attention causal GQA y cross-attention, con LM head limitada al último token (`[1, 1, 16384]`).

La cabeza de alineamiento (`alignment.aimodel`) combina un CTC de 80 ms con una CNN de fronteras de palabra de 10 ms en float32, lo que permite timestamps de palabra de 10 ms y alineamiento forzado independiente. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO; esos datos corresponden al modelo base y no se detallan en la model card de esta conversión.

## Capacidades

- Reconocimiento automático del habla (ASR) en 14 idiomas con detección automática de idioma.
- Marcas de tiempo a nivel de palabra con resolución de 10 ms.
- Modos de transcripción `verbatim` (literal) y `clean` (limpieza de muletillas y puntuación).
- Alineamiento forzado independiente (forced alignment) sobre transcripciones existentes.
- Streaming de tokens en tiempo real durante la decodificación.
- Ejecución nativa en GPU de Apple Silicon mediante Metal, sin Python ni PyTorch en runtime.
- Integración como Swift Package (`CohereTranscribeCoreAI`) y CLI de línea de comandos.
- No se documentan capacidades de tool calling, agentes, visión ni audio generativo.

## Casos de uso

- Transcripción local en Mac: procesar reuniones y notas de voz con el CLI `cohere-transcribe` sobre Metal, sin enviar audio a la nube; adecuado por su velocidad de 198,7× RT en M3 Ultra.
- Subtitulado con timestamps: generar subtítulos con marcas de palabra de 10 ms para vídeo o podcasts, usando `--timestamps` para alinear cada palabra con el audio.
- Aplicaciones iOS/iPadOS nativas: integrar el Swift Package en apps de dictado o accesibilidad, aprovechando que el runtime es Swift 6 + Core AI sin dependencias Python.
- Análisis de llamadas y atención al cliente: transcribir conversaciones multilingües con detección automática de idioma y modo `clean` para obtener texto legible.
- Investigación en ASR: usar el bundle como referencia de despliegue de un FastConformer en Core AI, con alineamiento forzado para evaluar precisiones de timestamps.
- Pipelines de accesibilidad: transcripción en tiempo real con streaming de tokens para subtitulado en vivo en dispositivos Apple.
- Preprocesado de corpus de audio: alineamiento forzado masivo de transcripciones existentes para construir datasets con timestamps a nivel de palabra.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas de velocidad del bundle en M3 Ultra:

| Métrica | Valor |
|---|---|
| Velocidad (sin timestamps) | 198,7× RT (50,4 ms sobre 10,02 s de audio) |
| Velocidad (con timestamps de 10 ms) | 185,4× RT (54,1 ms) |
| Throughput de decodificación | 1.036 tok/s |
| Tiempo de carga (en caché) | 0,27 s |

No se han publicado resultados de benchmarks de calidad (WER, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/espacio: bundle de 939 MB en FP16; requiere memoria unificada de Apple Silicon (no se especifica mínimo, pero el encoder de 734 MB más el decoder de 151 MB caben holgadamente en equipos con 16 GB o más).
- GPU: Apple Silicon con Metal (M1 o posterior); las métricas publicadas corresponden a M3 Ultra.
- No está pensado para GPU NVIDIA/AMD: el formato `.aimodel` es específico de Apple Core AI.
- Sistema operativo: macOS 27+ o iOS 27+ con Apple Core AI.
- Despliegue: CLI nativo y Swift Package Manager del repositorio `cohere-whisper-coreai`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 50,4 ms por cada 10,02 s de audio (198,7× RT) en M3 Ultra; 1.036 tok/s de decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Timestamps | Licencia | Despliegue |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (Core AI) | 450M | 14 | 10 ms palabra | Apache-2.0 | Apple Silicon (Core AI/Metal) |
| Whisper large-v3 | ~1.550M | ~99 | nivel de segmento | MIT | CPU/GPU (PyTorch, whisper.cpp) |
| Whisper small | ~244M | ~99 | nivel de segmento | MIT | CPU/GPU (PyTorch, whisper.cpp) |
| CohereLabs/cohere-transcribe-2.0-nano (original) | 450M | 14 | 10 ms palabra | Apache-2.0 | PyTorch/CUDA |

No se dispone de datos de calidad (WER) para comparar rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con macOS 27+/iOS 27+ y Apple Core AI; no es portable a otros backends.
- El formato `.aimodel` no es compatible con frameworks estándar (PyTorch, ONNX, GGUF); requiere el runtime `cohere-whisper-coreai`.
- No se documentan datos de sesgos, WER por idioma ni robustez ante ruido o acentos; deben validarse antes de producción.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR, especialmente en audio con ruido o idiomas de bajos recursos.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base CohereLabs.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; es una conversión reciente sin validación comunitaria amplia.
- No se especifican límites de duración de audio ni de contexto; el rendimiento puede degradarse en audios muy largos.

## Enlaces

- Hugging Face: https://huggingface.co/mweinbach1/cohere-transcribe-2.0-nano-coreai
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio del runtime: https://github.com/mweinbach/cohere-whisper-coreai
