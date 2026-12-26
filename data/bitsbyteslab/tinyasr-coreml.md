# bitsbyteslab/TinyASR-CoreML

## Resumen

TinyASR-CoreML es una conversión a Core ML del modelo de reconocimiento automático de voz TelegramMessenger/TinyASR, publicada por el usuario bitsbyteslab. El paquete está diseñado específicamente para ejecutarse sobre Apple Neural Engine y la API Accelerate.BNNSGraph en iOS 18+ y macOS 15+, ofreciendo dos modos de inferencia: contexto completo y streaming de baja latencia. La arquitectura subyacente es Zipformer2, un transformer con estructura U-Net de 15 capas y 6 stacks, con decodificador y joiner TDT (Transducer).

El modelo cubre cuatro idiomas (chino, inglés, ruso y ucraniano) en dos packs separados: uno para chino y otro para inglés-ruso-ucraniano. El repo incluye dos variantes de precisión (mixta fp16-w8-fp16, recomendada, y fp16 pura), modelos auxiliares (TinyLID para identificación de idioma, TinyPar para puntuación y Silero VAD) y una tabla de embeddings cuantizada. El pack completo ocupa 98,2 MiB (zh) y 92,6 MiB (en-ru-uk) en la variante recomendada.

Su relevancia radica en que permite ASR de streaming enteramente en dispositivo sobre Apple Silicon con residencia 100 % en el Neural Engine, latencias de 3,5-3,7 ms por chunk y cero fallbacks a CPU, lo que lo hace apto para aplicaciones móviles de dictado y transcripción en tiempo real. Existen variantes oficiales de precisión y modelos auxiliares empaquetados en el mismo repo, todo ello derivado del modelo base de Telegram.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer2 (transformer U-Net de 15 capas, 6 stacks) con decodificador/joiner TDT |
| Parámetros totales | no disponible (el pack `zh` completo pesa 98,2 MiB en fp16-w8-fp16 y 130,4 MiB en fp16; `en-ru-uk` 92,6 MiB y 124,9 MiB) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como tokens de texto; el encoder usa ventanas de audio `t656` (full) y `t1504` (full largo), y chunks de streaming de 640 ms (`zh`) y 320-640 ms (`en`) |
| Tipos de cuantización | FP16, W8A16/W16A32 en BNNSGraph, embeddings `per_row_int8` y `block32_int8` |
| Idiomas soportados | chino (zh), inglés (en), ruso (ru), ucraniano (uk) |
| Licencia | no disponible |
| Formato de pesos | Core ML (`.mlmodelc`), `Accelerate.BNNSGraph`, `.npz` para embeddings y sidecars |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Zipformer2 del modelo base TelegramMessenger/TinyASR: un encoder tipo U-Net con 15 capas divididas en 6 stacks y un decodificador TDT (Transducer) con joiner. La conversión Core ML divide el encoder en tres chunks de 4, 6 y 5 capas (`p1`, `p2`, `p3`) para mantenerse por debajo del límite de compilación de un solo grafo del ANE, sin necesidad de tensores skip adicionales (la salida de `p2` en el rango de canales 384:512 transporta el tail `s3` que necesita `p3`). Las convoluciones depthwise de kernel grande (`k=15/16/31`) se han descompuesto algebraicamente en kernels `K ≤ 13` para poder ejecutarse nativamente en ANE, eliminando 42 barreras de fallback a CPU y acelerando el streaming 9,6 veces.

La precisión se gestiona con una mezcla FP16 + W8A16 + FP16 ('p1' FP16, 'p2' W8A16, 'p3' FP16) que reduce el tamaño a 98,2 MiB (zh) con solo +0,27 ms de sobrecoste frente a FP16 puro, o bien la variante FP16 pura que alcanza el techo de precisión del ANE. Los modelos auxiliares (TinyLID de 4 capas basado en Whisper-tiny, TinyPar para puntuación y párrafos, y Silero VAD para detección de actividad de voz) completan el pipeline. No se han detallado en la información disponible los datos de entrenamiento, número de tokens, composición del dataset ni si se aplicaron técnicas de RLHF/DPO; el modelo es un fine-tune derivado de TinyASR de Telegram.

## Capacidades

- Reconocimiento automático de voz (ASR) para chino, inglés, ruso y ucraniano.
- Inferencia en streaming de baja latencia con chunks de 320-640 ms y latencias de 3,5-3,7 ms por chunk.
- Inferencia de contexto completo para transcripciones offline de audio de hasta 13,1 s en ventana `t656` y `t1504`.
- Identificación de idioma automática mediante TinyLID (4 capas, 100 % ANE, 100 % de precisión Top-1 según la model card).
- Puntuación y segmentación de párrafos con TinyPar (FP32 BNNSGraph, ventana dinámica 2-64).
- Detección de actividad de voz (Silero VAD, 32 ms por chunk a 16 kHz) para procesar audio de forma selectiva.
- Detección de fin de turno (EOU) mediante la cabeza EOU del modelo `en-ru-uk`.
- Ejecución 100 % en el Neural Engine en el encoder y en BNNSGraph/CPU/AMX en decodificador y auxiliares, sin fallbacks a GPU.

## Casos de uso

- Dictado offline en aplicaciones iOS: el modelo se ejecuta dentro de la app con el pack `zh` o `en-ru-uk` en Core ML, procesando audio en chunks de 640 ms para mostrar texto transcrito en tiempo real sin conexión a red.
- Transcripción de notas de voz en macOS: usando el modo de contexto completo (`t656`/`t1504`), se transcribe una grabación de hasta varios segundos con una única inferencia del encoder y decodificación TDT completa.
- Streaming de baja latencia para llamadas: la variante `fp16-w8-fp16` con 3,67 ms por chunk permite transcripciones en directo durante una llamada o reunión, con detección de fin de turno (EOU) para gestionar turnos de conversación.
- Aplicaciones de voz multiplataforma: el modelo cubre zh, en, ru y uk, por lo que se puede usar en asistentes de voz para usuarios multilingües sin cambiar de modelo en tiempo de ejecución (con TinyLID para la selección de pack).
- Búsqueda y análisis de audio en dispositivo: usando TinyPar y VAD, se transcriben y puntúan archivos de audio locales (por ejemplo, podcasts o grabaciones) para indexación o búsqueda semántica sin enviar datos a servidores.
- Transcripción en tiempo real con privacidad: la residencia 100 % en ANE y la ausencia de conexiones externas facilitan su uso en dispositivos de salud, atención al cliente o entornos regulados donde el audio no puede salir del dispositivo.
- Reconocimiento en streaming para subtítulos: la variante `en.stream` a 3,52 ms por chunk permite generar subtítulos sincronizados en vídeo o streaming en directo en macOS e iOS.
- Prototipado de nuevos modelos ASR en Apple Silicon: la implementación de referencia y los benchmarks publicados pueden servir como base para comparar nuevos encoders Zipformer contra un baseline Core ML optimizado.

## Benchmarks y rendimiento

Los datos de la model card corresponden a comparaciones entre FP32 de PyTorch y las variantes Core ML en Apple Silicon (no son benchmarks estándar de ASR como WER o MMLU, sino métricas de paridad numérica y velocidad):

| Variante | Pack | Tamaño del pack | Velocidad full (t656) | Velocidad stream | Residencia en ANE (stream) |
|---|---|---:|---:|---:|---:|
| `fp16-w8-fp16` | `zh` | 98,2 MiB | 58,05 ms (226×) | 3,67 ms (174×) | 100,00 % |
| `fp16-w8-fp16` | `en-ru-uk` | 92,6 MiB | — | 3,52 ms (91×) | 100,00 % |
| `fp16` | `zh` | 130,4 MiB | 57,92 ms (227×) | 4,23 ms (151×) | 100,00 % |
| `fp16` | `en-ru-uk` | 124,9 MiB | — | 4,14 ms (77×) | 100,00 % |

Paridad numérica respecto a PyTorch FP32 (en dB, mayor es mejor):

| Pack | Variante | Corto (t656) | low1 % | Largo (t1504) | Stream lazo cerrado |
|---|---|---:|---:|---:|---:|
| `zh` | `fp16-w8-fp16` | 49,27 dB | 49,57 dB | 31,06 dB | 48,87 dB |
| `zh` | `fp16` | 50,93 dB | 51,30 dB | 28,77 dB | 51,68 dB |
| `en-ru-uk` | `fp16-w8-fp16` | 47,09 dB | 45,21 dB | 48,82 dB | 48,20 dB |
| `en-ru-uk` | `fp16` | 52,04 dB | 48,81 dB | 52,81 dB | 52,48 dB |

Métricas de los modelos auxiliares y del decodificador BNNSGraph:

| Modelo | Backend | Latencia | Workspace | Precisión frente a referencia |
|---|---|---:|---:|---|
| `zh` decoder / joiner | BNNSGraph (W16A32) | 0,210 ms / 0,136 ms | 46 KB / 30 KB | 67,6-93,9 dB |
| `en-ru-uk` decoder / joiner / eou | BNNSGraph (W16A32) | 0,194 / 0,058 / 0,033 ms | 46 / 14 / 102 KB | 68,3-83,4 dB |
| TinyLID (t512, 10,2 s) | 100 % ANE (FP16) | 5,41 ms (1 893×) | no disponible | 56,4-76,1 dB (100 % Top-1) |
| TinyPar (N=16) | BNNSGraph (FP32) | no disponible | no disponible | no disponible |

No se han publicado valores de WER (Word Error Rate) ni benchmarks estándar de ASR en la información disponible.

## Requisitos de hardware

- Apple Silicon con Neural Engine: Apple M-series o chips A-series en iPhone/iPad compatibles con iOS 18+ / macOS 15+.
- Tamaño en memoria: 98,2 MiB (pack `zh`, variante recomendada) o 130,4 MiB (pack `zh`, FP16 puro). El pack `en-ru-uk` ocupa 92,6 MiB o 124,9 MiB según variante. Los modelos auxiliares suman 22,0 MiB.
- No se requiere GPU discreta; todo el encoder se ejecuta en ANE y el decodificador en BNNSGraph sobre CPU/AMX.
- No hay datos de requisitos en GPUs NVIDIA (A100, H100, RTX 4090) porque el formato es Core ML específico de Apple Silicon.
- Opciones de despliegue: Core ML en iOS 18+/macOS 15+ con Accelerate.BNNSGraph; no se ha publicado soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 3,5-3,7 ms por chunk de streaming (640 ms en zh, 320 ms en en); 58 ms para inferencia de contexto completo `t656` de 13,1 s de audio.
- Throughput: factor de tiempo real de 91×-227× según variante y pack.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR-CoreML (bitsbyteslab) | no disponible (≈ 98 MiB pack recomendado) | ventanas t656/t1504 + chunks streaming 320-640 ms | zh, en, ru, uk | no disponible | Core ML para iOS 18+/macOS 15+ |
| TelegramMessenger/TinyASR (base) | no disponible en la información proporcionada | no disponible en la información proporcionada | no disponible en la información proporcionada | no disponible | Hugging Face |
| Whisper-tiny (referencia usada para TinyLID) | 4 capas en el derivado TinyLID; tamaño del original no disponible aquí | ventanas de 30 s en Whisper (habitual) | multilingüe | MIT (habitual en Whisper, no verificado aquí) | PyTorch / Core ML / ONNX |
| Silero VAD (auxiliar incluido) | no disponible | chunk de 32 ms a 16 kHz | independiente del idioma | no disponible | ONNX, Core ML, BNNSGraph |

No se dispone de datos comparativos de rendimiento (WER, latencia) frente a los modelos de la fila anterior.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si permite uso comercial; es imprescindible verificarla antes de integrar en producción.
- El modelo es un fine-tune derivado de TelegramMessenger/TinyASR; las condiciones de licencia y atribución del modelo base deben revisarse igualmente.
- Cobertura lingüística limitada a chino, inglés, ruso y ucraniano; no está confirmado el soporte para otros idiomas ni la calidad por idioma (no hay WER publicado).
- La model card no detalla el tamaño exacto de parámetros ni los datos de entrenamiento, lo que dificulta evaluar sesgos de dominio.
- El uso de precisión mixta (W8A16 en `p2`) reduce la paridad numérica respecto a PyTorch FP32 en la ventana larga `t1504` (31,06 dB frente a 52,81 dB en `en-ru-uk`), por lo que la variante `fp16` pura es más fiable para audios largos.
- El formato Core ML limita el despliegue a Apple Silicon con iOS 18+/macOS 15+; no es portable a Linux, Windows ni GPUs NVIDIA sin reconversión.
- Riesgo de alucinación en ASR: como en cualquier modelo de transcripción, se pueden producir sustituciones o repeticiones en secciones de audio ininteligible; la model card no reporta tasas de error.
- El repositorio tiene 0 descargas y 0 likes; la madurez de la comunidad y el soporte posterior no están confirmados.
- No hay cifras de consumo energético ni de comportamiento en dispositivos de gama baja.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bitsbyteslab/TinyASR-CoreML
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
