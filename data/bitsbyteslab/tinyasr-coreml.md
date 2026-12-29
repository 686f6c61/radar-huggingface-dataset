# bitsbyteslab/TinyASR-CoreML

## Resumen

TinyASR-CoreML es la conversión a Core ML de TelegramMessenger/TinyASR, un modelo de reconocimiento automático del habla (ASR) en streaming basado en Zipformer2. Lo publica el usuario bitsbyteslab y está orientado a la ejecución local en dispositivos Apple con iOS 18+ y macOS 15+, aprovechando el Apple Neural Engine (ANE) y `Accelerate.BNNSGraph`. El modelo resuelve la necesidad de transcripción en tiempo real y de baja latencia en el propio dispositivo, sin depender de la nube, para cuatro idiomas: chino, inglés, ruso y ucraniano.

El paquete se distribuye en dos variantes de precisión completas (fp16-w8-fp16 y fp16 pura) y una carpeta de modelos auxiliares (TinyLID para detección de idioma, TinyPar para puntuación y párrafos, y Silero VAD). La arquitectura del codificador es un Zipformer2 U-Net de 15 capas organizado en 6 stacks y dividido en tres bloques (4L / 6L / 5L) para caber en los límites de compilación del ANE. El repositorio ocupa unos 0,4 GB y ofrece modos de inferencia de contexto completo y streaming de baja latencia.

Su relevancia actual radica en que demuestra una inferencia 100 % residente en el ANE (residencia del 100 %, sin fallbacks a CPU) con latencias de milisegundos por chunk, lo que habilita ASR en tiempo real en iPhone y Mac sin coste de servidor, con tamaños de pack de entre 92,6 MiB y 130,4 MiB según idioma y variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 U-Net (15 capas, 6 stacks, 3 chunks: 4L/6L/5L) con decoder/joiner TDT |
| Parametros totales | no disponible (peso de pack: 92,6–130,4 MiB según variante e idioma) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de entrada: full_t656, full_t1504, stream_chunk de 640 ms zh / 320 ms en) |
| Tipos de cuantizacion | FP16, W8A16 (BNNSGraph), W16A32 (decoder/joiner), per_row_int8 y block32_int8 (embeddings) |
| Idiomas soportados | zh, en, ru, uk |
| Licencia | no disponible |
| Formato de pesos | Core ML (.mlmodelc), NPZ (.npz), JSON |
| Modelo base | TelegramMessenger/TinyASR (relación: quantized) |
| Tags | coreml, apple-neural-engine, bnnsgraph, automatic-speech-recognition, zipformer2, streaming-asr, ios, macos |
| Pipeline | automatic-speech-recognition |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Zipformer2 U-Net de TelegramMessenger/TinyASR, un codificador de 15 capas distribuido en 6 stacks, con un decoder y joiner de tipo TDT (Token-and-Duration Transducer) para la decodificación. La conversión a Core ML divide el codificador en tres chunks (p1 con 4 capas, p2 con 6 capas y p3 con 5 capas) mediante el esquema `[(0,2), (2,4), (4,6)]`, de forma que cada gráfico permanezca por debajo del límite de compilación de un solo grafo en el ANE y sin necesidad de tensores skip adicionales (la salida `h_out[:, :, 384:512]` de p2 transporta el cola `s3` que necesita el `combine` de p3).

Entre las optimizaciones técnicas destacan: la división algebraica de convoluciones depthwise de kernel grande (k=15/16/31) en convoluciones nativas del ANE con K <= 13, lo que elimina 42 barreras de fallback a CPU y acelera el streaming 9,6 veces; el uso de buckets completos `t656` y `t1504` que evitan dimensiones de canal ocultas críticas (por ejemplo `ff3_dim=640`) y logran una consistencia entre buckets de 57 dB; el encadenamiento sin copias entre p1, p2 y p3 con reutilización total de `MLPredictionOptions.outputBackings`; y la ejecución del decoder, joiner, `eou_head`, TinyPar y Silero VAD en CPU/AMX mediante `Accelerate.BNNSGraph` con scratchpads de 9 a 102 KB. No se indica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en streaming de baja latencia (chunks de 640 ms en chino y 320 ms en inglés) y en modo de contexto completo.
- Transcripción multilingüe para chino, inglés, ruso y ucraniano; la variante `en-ru-uk` incluye una cabeza EOU (end-of-utterance) para detección de fin de turno.
- Decodificación TDT (Token-and-Duration Transducer) con pasos sparse de decoder y joiner.
- Modelo auxiliar TinyLID para detección de idioma (Whisper-tiny de 4 capas, 100 % ANE, Top-1 del 100 % según la model card).
- Modelo auxiliar TinyPar para puntuación y segmentación en párrafos (BNNSGraph FP32, RangeDim 2..64).
- Detección de actividad de voz con Silero VAD (chunks de 32 ms a 16 kHz, BNNSGraph FP32).
- Ejecución nativa en Apple Neural Engine y Apple Silicon, sin dependencias de nube.
- Inferencia en las dos direcciones: modo full-context para precisión máxima y modo streaming para latencia mínima.

## Casos de uso

- Transcripción en directo en apps de iOS: integración del modo streaming con chunks de 320–640 ms para subtitular conversaciones o reuniones en tiempo real dentro de una aplicación nativa, con residencia total en ANE y sin coste de servidor.
- Asistentes de voz locales en Mac: uso de la variante `en-ru-uk` con la cabeza EOU para detectar el final del turno del usuario en un asistente conversacional que no sale del dispositivo.
- Dictado y notas de voz offline: transcripción de audios grabados con el modo full-context (`t656`/`t1504`) para maximizar la precisión en notas o mensajes de voz, prescindiendo de conectividad.
- Transcripción multilingüe en el propio dispositivo: combinación de TinyLID (detección de idioma) y TinyASR-CoreML para aplicar la ruta `zh` o `en-ru-uk` según el idioma detectado en contenidos mezclados.
- Segmentación y post-procesado de transcripciones: encadenamiento de TinyPar para añadir puntuación y agrupar en párrafos las salidas del ASR antes de mostrarlas o almacenarlas.
- Activación por voz (wake word y VAD): uso de Silero VAD para filtrar silencios y disparar el ASR solo cuando hay habla, reduciendo consumo de batería y cómputo en dispositivos móviles.
- Investigación en ASR eficiente: reproducir y evaluar la conversión a Core ML como referencia para investigar residencia en ANE, cuantización W8A16/W16A32 y división de grafos en pipelines embebidos.

## Benchmarks y rendimiento

Los datos publicados en la model card evalúan velocidad, tamaño y fidelidad numérica frente a la referencia PyTorch FP32 en Apple Silicon. No se reportan métricas estándar tipo WER, MMLU o HumanEval.

### Velocidad del codificador y residencia en ANE

| Variante | Tamano del pack (Enc / Full Pack) | zh.full_t656 (13,1 s) | zh.stream (640 ms) | en.stream (320 ms) | Residencia ANE en streaming |
|---|---:|---:|---:|---:|---:|
| fp16-w8-fp16 | 81,9 MiB / 98,2 MiB (zh); 81,7 MiB / 92,6 MiB (en-ru-uk) | 58,05 ms (226x) | 3,67 ms (174x) | 3,52 ms (91x) | 100,00 % (0 CPU) |
| fp16 | 114,1 MiB / 130,4 MiB (zh); 114,0 MiB / 124,9 MiB (en-ru-uk) | 57,92 ms (227x) | 4,23 ms (151x) | 4,14 ms (77x) | 100,00 % (0 CPU) |

### Precisión numérica (PT FP32 frente a CoreML ANE) y paridad de transcripción

| Pack | Variante | Corto (t656) | Weak low1% | Largo (t1504) | Stream closed-loop | EOU abs(diff) | Exact Token Match (s/l/st) |
|---|---|---:|---:|---:|---:|---:|---|
| zh | fp16-w8-fp16 | 49,27 dB | 49,57 dB | 31,06 dB | 48,87 dB | — | True / True / True |
| zh | fp16 | 50,93 dB | 51,30 dB | 28,77 dB | 51,68 dB | — | True / True / True |
| en-ru-uk | fp16-w8-fp16 | 47,09 dB | 45,21 dB | 48,82 dB | 48,20 dB | 1,48e-4 | True / True / True |
| en-ru-uk | fp16 | 52,04 dB | 48,81 dB | 52,81 dB | 52,48 dB | 6,59e-5 | True / True / True |

### BNNSGraph y modelos auxiliares

| Modelo | Backend | Latencia | Workspace | Precision vs referencia |
|---|---|---:|---:|---|
| zh decoder_step / joiner_step | BNNSGraph (W16A32) | 0,210 ms / 0,136 ms | 46 KB / 30 KB | 67,6–93,9 dB |
| en-ru-uk decoder / joiner / eou | BNNSGraph (W16A32) | 0,194 ms / 0,058 ms / 0,033 ms | 46 / 14 / 102 KB | 68,3–83,4 dB |
| TinyLID (t512, 10,2 s) | ANE (FP16) 100 % | 5,41 ms (1.893x) | — | 56,4–76,1 dB (100 % Top-1) |
| TinyPar (N=16, RangeD...) | no disponible (tabla truncada en la model card) | no disponible | no disponible | no disponible |

Según la model card, la variante mixta `fp16-w8-fp16` gana entre +6,1 y +6,5 dB frente a W8 completo con solo +0,27 ms de sobrecoste en streaming, y la variante `fp16` pura alcanza el techo de precisión FP16 del hardware ANE (aproximadamente 51–53 dB frente a PyTorch FP32).

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con Apple Neural Engine; requisitos mínimos iOS 18+ y macOS 15+.
- Memoria: las variantes mixto-precision ocupan 92,6–98,2 MiB de pack completo; la variante FP16 ocupa 124,9–130,4 MiB; los modelos auxiliares suman 22,0 MiB. No se especifica VRAM adicional (el ANE dispone de memoria unificada del sistema).
- GPUs recomendadas: no aplica en sentido estricto; la ejecución es en ANE (iPhone/iPad/Mac con chip A-series o M-series). No se documenta soporte para GPUs NVIDIA ni AMD.
- Cabe en consumer hardware: sí, en cualquier dispositivo Apple con ANE compatible con iOS 18 / macOS 15; no hay opción documentada para GPUs de escritorio no Apple.
- Opciones de despliegue: Core ML Runtime / Create ML, `mlmodelc` nativo, `Accelerate.BNNSGraph` para las piezas no ANE, y componentes auxiliares (VAD, LID, puntuación) integrados en el mismo pipeline. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este formato).
- Latencia y throughput: en streaming, 3,52–4,23 ms por chunk según variante e idioma; en full-context, 57,92–58,05 ms para 13,1 s de audio en chino (aceleración de 226–227x); decoder/joiner en 0,194–0,210 ms / 0,058–0,136 ms. La residencia en ANE es del 100 % en streaming.

## Comparativa con modelos similares

No se han publicado comparativas directas en la información disponible. A modo de referencia estructural, el propio modelo base TelegramMessenger/TinyASR y Whisper-tiny (empleado aquí únicamente como TinyLID) son alternativas relacionadas, pero no se dispone de datos de rendimiento WER comparativos en la model card.

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR-CoreML | no disponible (pack 92,6–130,4 MiB) | full_t656 / full_t1504 / stream 320–640 ms | 100 % residencia ANE; exact token match en zh y en-ru-uk | no disponible | Hugging Face (bitsbyteslab/TinyASR-CoreML) |
| TelegramMessenger/TinyASR (base) | no disponible | no disponible | referencia PyTorch FP32 | no disponible | Hugging Face (TelegramMessenger/TinyASR) |
| Whisper-tiny (referencia TinyLID) | no disponible (arquitectura 4 capas, 512/t1500) | t512 / t1500 (LID) | 100 % Top-1 en LID, 5,41 ms | no disponible | Uso como modelo auxiliar en este repo |

## Limitaciones y advertencias

- Licencia no disponible: no se confirma si se permite uso comercial; conviene verificarla antes de desplegar en producción.
- Solo funciona en Apple Silicon / ANE y requiere iOS 18+ o macOS 15+; no hay soporte documentado para otras plataformas.
- La model card está parcialmente truncada (sección de Benchmark de TinyPar cortada en `RangeD...`), por lo que faltan datos de esa pieza.
- Sin métricas estándar de calidad ASR (WER/CER) publicadas: los benchmarks reportados miden fidelidad numérica frente a PyTorch y speedups, no calidad transcrita.
- Contexto limitado a ventanas concretas (t656, t1504, stream_chunk); audios muy largos deben trocearse o usar streaming.
- Idiomas restringidos a zh, en, ru y uk; no se cubren otros idiomas.
- La variante mixta `fp16-w8-fp16` introduce pérdida de precisión frente a `fp16` pura (de 28,77–52,81 dB frente a 31,06–52,81 dB según bucket), por lo que para máxima calidad numérica conviene `fp16`.
- Repositorio muy reciente (creado el 26/12/2026) y con 0 descargas/0 likes: no hay evidencia comunitaria aún, por lo que el soporte y la madurez están por validar.
- Riesgo de alucinación y sesgos no evaluados en la información disponible; las transcripciones de un ASR siempre deben considerarse sujetas a errores de reconocimiento.

## Enlaces

- Hugging Face: https://huggingface.co/bitsbyteslab/TinyASR-CoreML
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
