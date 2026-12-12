# d-s-b/cohere-nano-redux-1.58bit

## Resumen

Cohere-Nano-Redux es una adaptación cuantizada del modelo de reconocimiento automático del habla (ASR) `CohereLabs/cohere-transcribe-2.0-nano`, desarrollada por el usuario d-s-b. Se trata de un sistema de transcripción de voz a texto completamente offline que soporta 14 idiomas y que ha sido destilado desde los pesos BF16 originales (~450M parámetros, Apache 2.0) a una representación ternaria de 1.58 bits (esquema `T2B128` con valores `{-1, 0, +1}`), ejecutada mediante un motor de inferencia en C11 con instrucciones ARM NEON de solo 119 KB y sin dependencias externas.

El modelo resuelve el problema del despliegue de STT en dispositivos con recursos limitados: reduce el peso de los pesos de ~884 MB en BF16 a 167,07 MiB, mantiene la carga en memoria en 4,5–11 ms mediante `mmap()` sin copia y alcanza una latencia de 349–394 ms para 10,02 s de audio en CPU de Mac (25,4–28,7 veces tiempo real). Incluye soporte integrado de micrófono en vivo y streaming en tiempo real sobre macOS mediante `AudioToolbox`.

La relevancia actual radica en que demuestra que un modelo ASR encoder-decoder de tamaño medio puede comprimirse agresivamente con cuantización ternaria manteniendo una degradación controlada (WER/CER medio del 12 % frente a BF16, con 8 de 14 idiomas en un dígito) y ejecutarse en hardware de consumo sin GPU dedicada, lo que lo sitúa como candidato para transcripción en dispositivos y aplicaciones de privacidad estricta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder ASR (Conformer FastConformer + Transformer decoder) con cuantización ternaria |
| Parametros totales | ~450M (modelo base); pesos cuantizados: 167,07 MiB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio procesada por STFT de 512 puntos, hop 160; longitud máxima de audio no especificada) |
| Tipos de cuantizacion | Ternaria 1.58-bit `T2B128` (encoder, 2,125 bits/peso efectivos) y `Q4_128` simétrica de 4 bits (decoder) |
| Idiomas soportados | en, es, fr, de, it, pt, nl, pl, el, zh, ja, ko, vi, ar (+ `auto`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos ternarios empaquetados en `uint8_t` (4 trits por byte) con escalas FP16; motor C11 propietario, no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base `CohereAsrV2ForConditionalGeneration` es un encoder-decoder de ~450M parámetros. El frontend de audio procesa PCM mono a 16 kHz con pre-énfasis de 0,97, STFT centrada de 512 puntos, ventana Hann simétrica de 400 puntos, hop de 160 (10 ms) y 128 bins mel Slaney, aplicando normalización Bessel por bin. El encoder consta de un submuestreo de 8 capas Conv2D y 24 capas Macaron FastConformer con `hidden=768`, `ffn=2304`, 8 cabezas de 96 dimensiones, kernel convolucional de 9, RMSNorm con epsilon 2,44140625e-10, RoPE con theta 10000 y escala de residuo FFN de 0,5. Cada capa combina SwiGLU FFN pre-RMSNorm, autoatención bidireccional con QK-RMSNorm por cabeza y un módulo convolucional Conformer. El decoder tiene 4 capas Transformer con `hidden=1024`, `ffn=3072`, 8 cabezas, GQA con 4 cabezas KV en autoatención y 8 en atención cruzada, vocabulario de 16.384 tokens y tokenizador BPE estilo SentencePiece con marcador de espacio `▁` y fallback de bytes `<0xXX>`.

Las optimizaciones previas a la cuantización incluyen la eliminación de la cabeza de alineación (13,45M parámetros, usada solo para timestamps forzados), la reescritura de 48 convoluciones puntuales `Conv1d(k=1)` como capas `nn.Linear` matemáticamente idénticas (42,5M parámetros) y el precálculo en una sola pasada de las K/V de atención cruzada del decoder, ya que los estados del encoder son estáticos durante la decodificación autorregresiva. La cuantización ternaria `T2B128` agrupa cada fila de pesos en grupos de 128, aplica un umbral `Δ = 0.7 · mean(|w_g|)` y empaqueta 4 trits por byte con escalas FP16 por grupo. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el proceso original.

## Capacidades

- Transcripción de voz a texto en 14 idiomas: inglés, español, francés, alemán, italiano, portugués, neerlandés, polaco, griego, chino, japonés, coreano, vietnamita y árabe, con detección automática de idioma (`auto`).
- Reconocimiento de habla en modo offline completo, sin conexión a red ni servicios externos.
- Streaming en tiempo real y captura de micrófono en vivo integrada en macOS mediante `AudioToolbox` (flags `--mic` y `--stream`).
- Inferencia en CPU con aceleración ARM NEON (kernel `ARM-NEON-SDOT` con hasta 455,4 GOPS de rendimiento pico).
- Decodificación autorregresiva con throughput de ~485 tokens/s en CPU de Mac con esquema `Q4_128`.
- Carga de pesos mediante `mmap()` sin copia, con tiempos de carga de 4,5–11 ms.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio de entrada más allá del propio ASR ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el motor procesa audio de 10 s en 349–394 ms en CPU de Mac, lo que permite transcribir grabaciones completas sin enviar datos a la nube y con tiempos de espera bajos para el usuario.
- Subtitulado y accesibilidad en tiempo real: el modo `--stream` con micrófono integrado permite generar subtítulos en vivo en macOS para vídeos, clases o eventos, manteniendo el audio en el dispositivo.
- Asistentes de voz embebidos en aplicaciones de escritorio: el binario de 119 KB y los 167 MiB de pesos permiten integrar STT en aplicaciones C11 sin dependencias de Python ni PyTorch, reduciendo el tamaño de distribución.
- Transcripción multilingüe en atención al cliente: con 14 idiomas y detección automática, se puede transcribir llamadas o mensajes de voz de usuarios en distintos mercados y derivar el texto a un sistema de ticketing.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en CPU con ARM NEON y sin dependencias, se puede desplegar en instancias ARM de bajo coste para transcribir archivos de audio en pipelines ETL.
- Aplicaciones de privacidad estricta (sanidad, legal, banca): al ser 100 % offline y no requerir conexión, el audio sensible no abandona el dispositivo, lo que facilita el cumplimiento de requisitos de protección de datos.
- Investigación en cuantización extrema: el esquema `T2B128` y el motor C11 sirven como referencia reproducible para estudiar el impacto de pesos ternarios en tareas ASR y comparar WER/CER frente a BF16.

## Benchmarks y rendimiento

| Metrica | BF16 (upstream) | ONNX Q4 | Cohere-Nano-Redux (1.58-bit C11) |
|---|---:|---:|---:|
| Tamano de pesos | ~884 MB | 244,3 MB | 167,07 MiB |
| Binario de runtime | ~1,5 GB (PyTorch) | ~40 MB (ONNX Runtime) | 119 KB (C11 puro) |
| Huella total en dispositivo | ~2,4 GB | ~284 MB | 167,2 MiB |
| Tiempo de carga (Mac) | ~2–4 s | ~400 ms | 4,5–11 ms |
| Latencia audio 10,02 s (CPU Mac) | No disponible | 640 ms (15,8× RT) | 349–394 ms (25,4–28,7× RT) |
| Throughput pico kernel ternario | No disponible | No disponible | 455,4 GOPS |
| Throughput decoder (CPU Mac) | No disponible | No disponible | ~485 tokens/s |
| WER/CER medio 14 idiomas vs. BF16 | 0,00 % (ref.) | Paridad exacta | 12,00 % (8/14 idiomas en un dígito) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, LibriSpeech, Common Voice) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecución en CPU. La huella de pesos es de 167,07 MiB y la huella total en dispositivo de 167,2 MiB.
- GPU recomendadas: no se documenta soporte de GPU; el motor es C11 con kernels ARM NEON, por lo que el hardware objetivo son CPUs ARM (Apple Silicon, servidores ARM).
- Compatibilidad con GPU de consumo: no aplica en la implementación actual; no se menciona soporte CUDA, ROCm ni Metal.
- Opciones de despliegue: binario C11 autocontenido con `mmap()`, sin dependencias; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 349–394 ms para 10,02 s de audio en CPU de Mac (25,4–28,7× tiempo real), ~485 tokens/s en decoder y 455,4 GOPS en el kernel ternario `ARM-NEON-SDOT`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere-Nano-Redux 1.58-bit | ~450M (base) | No disponible | WER/CER medio 12 % vs. BF16; 25,4–28,7× RT en CPU Mac | Apache 2.0 | Hugging Face (d-s-b) |
| CohereLabs/cohere-transcribe-2.0-nano (BF16) | ~450M | No disponible | Referencia (0 % degradación) | Apache 2.0 | Hugging Face (CohereLabs) |
| Exportación Q4 ONNX del mismo modelo | ~450M | No disponible | Paridad exacta vs. BF16; 15,8× RT en CPU Mac | Apache 2.0 (heredada) | No disponible como artefacto público |

No se dispone de datos de benchmarks comparables con otros modelos ASR de la misma categoría (por ejemplo, Whisper small/medium o variantes cuantizadas) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización ternaria introduce una degradación media del 12 % en WER/CER frente a BF16; 6 de 14 idiomas superan el umbral de un dígito, por lo que la precisión no es uniforme entre lenguas.
- El modelo está orientado a CPU ARM; no se documenta soporte para GPU, CUDA, ROCm ni Metal, lo que limita su despliegue en infraestructura x86 convencional sin NEON.
- El motor de inferencia es C11 propietario del autor y no sigue formatos estándar (safetensors, GGUF), lo que dificulta la integración con ecosistemas existentes como llama.cpp, vLLM u Ollama.
- El soporte de micrófono en vivo y streaming está implementado específicamente para macOS (`AudioToolbox`); en otras plataformas no se garantiza su funcionamiento.
- No se documentan datos sobre sesgos lingüísticos, acentos, ruido de fondo ni calidad del audio de entrada; el rendimiento en condiciones reales puede diferir del reportado.
- Riesgo de alucinación en la transcripción: como todo modelo generativo, puede producir texto no presente en el audio, especialmente en segmentos ruidosos o en idiomas con menor representación.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre la estabilidad del motor C11.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d-s-b/cohere-nano-redux-1.58bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
