# BuilderHelm/Cohere-Transcribe-2-CoreML

## Resumen

Cohere Transcribe 2 Core ML es una conversión a Core ML del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 de Cohere Labs (2.15B parámetros), realizada por BuilderHelm AI para ejecución local en Apple Silicon. El objetivo es ofrecer transcripción multilingüe offline (14 idiomas) aprovechando la Apple Neural Engine (ANE), sin depender de servicios en la nube ni de GPUs dedicadas.

La versión 1.1.0 incluye dos builds: INT8 (por defecto, 2.10 GB) y FP16 (referencia, 4.25 GB). El build INT8 reduce el encoder de 48 capas a 1.98 GB, por debajo del límite de ~2 GB por modelo de la ANE, lo que permite ejecutarlo en `CPU_AND_NE` con una aceleración de 3.5× frente a FP16 y una precisión equivalente (4.09% frente a 4.13% de error medio en FLEURS).

La relevancia actual reside en la combinación de tamaño reducido, soporte multilingüe amplio y ejecución totalmente local en hardware de consumo Apple, con velocidades de hasta 68× tiempo real en inglés sobre un M5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (48 capas en encoder), convertido a Core ML |
| Parametros totales | 2.15B (modelo base Cohere Transcribe 2.0) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas de audio de 10, 20 y 35 s) |
| Tipos de cuantizacion | INT8 simétrico por canal (encoder) + tablas de 6 bits (decoder); FP16 sin cuantizar |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage), compilado localmente en el dispositivo |

## Arquitectura y entrenamiento

El modelo es una conversión del Cohere Transcribe 2.0 de Cohere Labs, un sistema ASR encoder-decoder de 2.15B parámetros. El encoder tiene 48 capas y se ha cuantizado a INT8 simétrico por canal con cómputo en FP16; el decoder emplea tablas de búsqueda de 6 bits (`FastDecoder6Bit.mlpackage`) y mantiene sus cachés en el estado de Core ML. El paquete incluye tres ventanas de encoder (10, 20 y 35 segundos) que comparten un único conjunto de pesos, de modo que cada clip usa la ventana más pequeña que le cabe.

No se ha reentrenado el modelo en la conversión: los pesos provienen del modelo base y solo se han transformado para Core ML. El modelo base se evaluó sobre el dataset `google/fleurs`. Los detalles concretos del entrenamiento original (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 14 idiomas.
- Transcripción offline en dispositivo, sin conexión a red.
- Ejecución acelerada por Apple Neural Engine en Apple Silicon (macOS 15+).
- Dos modos de transcripción evaluados: Verbatim y Clean.
- Procesamiento por ventanas de audio de 10, 20 y 35 segundos para optimizar latencia según la duración del clip.
- Soporte de japonés, coreano y mandarín con métrica de character error rate (CER) en lugar de WER.
- No se menciona soporte de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones en local: el modelo procesa clips de hasta 35 segundos por ventana y encadena segmentos, permitiendo transcribir reuniones completas sin enviar audio a la nube, con hasta 68× tiempo real en inglés sobre un M5.
- Subtitulado de vídeo multilingüe: con 14 idiomas soportados y error medio de 4.41% en FLEURS, es adecuado para generar subtítulos automáticos en apps de edición para macOS.
- Dictado por voz en aplicaciones de escritorio: la latencia de 108 ms en clips de ~9 segundos (FLEURS inglés) lo hace viable para dictado interactivo dentro de apps nativas.
- Procesamiento de notas de voz en apps de productividad: la ejecución offline y el bajo uso de memoria (253 MB pico) permiten transcribir notas de voz en segundo plano sin afectar al rendimiento del sistema.
- Análisis de llamadas de atención al cliente: al ejecutarse localmente, permite procesar grabaciones con datos sensibles sin salida a terceros, cumpliendo requisitos de privacidad.
- Accesibilidad en tiempo real: transcripción de audio del sistema para personas con discapacidad auditiva, aprovechando la velocidad de 53× tiempo real en los 13 idiomas no ingleses.
- Investigación en ASR: el build FP16 sin cuantizar sirve como referencia de paridad para estudios comparativos de cuantización.

## Benchmarks y rendimiento

Resultados del build 1.1.0 sobre Apple M5 Mac (datos de la model card):

| Metrica | Valor |
|---|---|
| Tiempo mediano, clip FLEURS inglés (~9 s) | 108 ms |
| Velocidad, inglés | 68× tiempo real |
| Velocidad, otros 13 idiomas | 53× tiempo real |
| WER inglés, Verbatim (647 clips) | 4.55% |
| WER inglés, Clean (647 clips) | 4.50% |
| Error medio, otros 13 idiomas | 4.41% |
| Memoria pico de la app | 253 MB |
| Descarga | 2.10 GB |
| Primer arranque hasta estar listo | 55 s |

Error por idioma (100 clips FLEURS por idioma, Verbatim; CER para ja, ko y zh):

| Idioma | 1.1.0 |
|---|---|
| Arabe | 13.05% |
| Aleman | 3.00% |
| Griego | 4.38% |
| Espanol | 2.78% |
| Frances | 2.67% |
| Italiano | 1.21% |
| Japones | 3.58% |
| Coreano | 5.23% |
| Neerlandes | 3.87% |
| Polaco | 4.14% |
| Portugues | 3.10% |
| Vietnamita | 3.68% |
| Mandarin | 6.66% |
| Promedio | 4.41% |

Comparativa de builds: INT8 obtiene 4.09% de error medio frente a 4.13% de FP16 en el benchmark FLEURS de 14 idiomas, con 2.10 GB frente a 4.25 GB de descarga y 3.5× más velocidad en `CPU_AND_NE`.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon Macs con macOS 15 o superior; validado en un M5 físico.
- Memoria: pico de 253 MB en la app durante inferencia (build 1.1.0).
- Almacenamiento: 2.10 GB de descarga; ~11 GB de espacio total en disco tras el primer arranque (macOS guarda copias compiladas de cada ventana).
- No requiere GPU dedicada ni VRAM; usa Apple Neural Engine y CPU.
- Despliegue: paquetes Core ML (.mlpackage) compilados localmente; requiere BuilderHelmAudio 0.10.0 o superior.
- Primer arranque: 55 s hasta estar listo; preparación en segundo plano de las ventanas cortas (~2 min adicionales); lanzamientos posteriores: 1-2 s.
- Latencia: 108 ms en clip de ~9 s en inglés (M5).
- No cabe plantear despliegue en vLLM, llama.cpp, Ollama o TGI: es un formato Core ML específico de Apple.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cohere Transcribe 2 Core ML (este) | 2.15B | 14 | Apache 2.0 | Core ML | Solo Apple Silicon, offline |
| Cohere Transcribe 2.0 (base) | 2.15B | 14 | Apache 2.0 | safetensors (no confirmado) | Modelo original de Cohere Labs |
| Whisper large-v3 | ~1.55B | ~99 | MIT | safetensors, GGUF | Mayor cobertura de idiomas, ecosistema amplio |
| Whisper large-v3-turbo | ~809M | ~99 | MIT | safetensors, GGUF | Más rápido, menor precisión |

Los datos de comparación directa de rendimiento entre estos modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con macOS 15+; no es portable a Linux, Windows ni GPUs NVIDIA/AMD.
- Requiere BuilderHelmAudio 0.10.0 o superior; versiones anteriores descargan los archivos de 1.0.0.
- El primer arranque consume ~11 GB de disco por las copias compiladas de las ventanas.
- El árabe presenta el error más alto (13.05%), notablemente superior al resto de idiomas.
- El modelo no se ha reentrenado; hereda los sesgos y limitaciones del Cohere Transcribe 2.0 base.
- Riesgo de alucinación en audio con ruido, solapamiento de hablantes o acentos no representados en FLEURS.
- Ventana máxima de audio de 35 segundos por segmento; clips más largos requieren segmentación externa.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Cohere Transcribe 2.0.
- Repositorio con muy pocas descargas (105) y sin likes; validación limitada a un único dispositivo (M5).

## Enlaces

- Hugging Face: https://huggingface.co/BuilderHelm/Cohere-Transcribe-2-CoreML
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio BuilderHelmAudio: https://github.com/BuilderHelm/BuilderHelmAudio
- Perfil BuilderHelm en Hugging Face: https://huggingface.co/BuilderHelm
- Revision 1.0.0: https://huggingface.co/BuilderHelm/Cohere-Transcribe-2-CoreML/tree/741a99bb4e85c314c70edcfb00e08119703b83ff
- ZenVoice (app que usa el modelo): https://getzenvoice.com
- Descarga ZenVoice para Mac: https://getzenvoice.com/download
- Dataset de evaluacion: https://huggingface.co/datasets/google/fleurs
