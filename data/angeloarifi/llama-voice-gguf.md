# angeloarifi/llama-voice-gguf

## Resumen

`angeloarifi/llama-voice-gguf` es un repositorio de la librería GGUF publicado por el usuario angeloarifi que actúa como paquete de descarga "todo en uno" y como índice maestro del ecosistema **llama-voice.cpp** de ArifiLabs, un stack de IA de voz local orientado a pipelines de audio-a-audio (limpieza, detección de turno, STT, diarización, TTS y códecs). El repo no contiene un único modelo, sino un conjunto de pesos GGUF verificados por SHA-256 que respaldan el comando `llama-voice-cli --download lite|balanced|studio`.

El pipeline declarado es `audio-to-audio` y la licencia es Apache-2.0. Los metadatos del Hub indican 455.944.695 parámetros totales y un tamaño de repositorio de 2,5 GB, coherente con un bundle multipropósito que agrupa varios modelos pequeños en lugar de una única red grande. El repositorio se presenta como el punto de entrada oficial para desplegar voz local sin Python y con requisitos de GPU nulos o mínimos, lo que lo hace relevante para integraciones en domótica, asistentes de escritorio y aplicaciones de reuniones.

La propuesta diferencial es la orquestación: en lugar de un modelo monolítico, el ecosistema separa las etapas del pipeline (limpieza, turno, STT, identificación de hablante, TTS, códec) en 25 repositorios GGUF independientes, cada uno con su propio rol y licencia. Este repo centraliza la selección y descarga de esos componentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (bundle de múltiples modelos GGUF del stack llama-voice.cpp; el repo no describe una arquitectura única) |
| Parametros totales | 455.944.695 (metadatos del Hub, agregado del bundle) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas por submodelo no especificadas; el catálogo menciona Q5_0 en OmniVoice) |
| Idiomas soportados | No disponible en el repo; el catálogo de componentes cita 99 idiomas vía Whisper, 14 idiomas vía Cohere Transcribe y 600+ vía OmniVoice |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento de un modelo propio: es un agregador de pesos GGUF de terceros y de ArifiLabs empaquetados para el runtime `llama-voice.cpp`. Los componentes del catálogo cubren etapas distintas del pipeline de voz: denoising causal (DPDFNet, VoxLock), detección de actividad de voz y turno (SAVA, Silero VAD v5, Srota-Turn, openWakeWord, Sidechat), reconocimiento de voz (Cohere Transcribe 2.0 Nano y 2B, Whisper Large v3 Turbo y Tiny, Moonshine Streaming Medium), identificación de hablante (WeSpeaker ResNet34-LM, Nemotron-3 Diarization), síntesis de voz (OmniVoice, Qwen3-TTS-12Hz, Breeze-TTS-2, Kokoro-82M, Kale-TTS-1-Nano, Reverb-TTS) y códecs (Higgs-Audio-V2-Codec).

Las innovaciones técnicas destacadas en la documentación son la ejecución en CPU pura con velocidades declaradas entre 161x y 654x tiempo real, la verificación SHA-256 de cada GGUF descargado, el soporte de integración con Wyoming (protocolo de Home Assistant) y la cancelación de eco acústico Bluetooth con reenganche automático de 400 ms. No se detallan número de tokens de entrenamiento, composición de datasets ni procesos de RLHF/DPO para los componentes.

## Capacidades

- Paquete de descarga turnkey para el CLI `llama-voice-cli` con tres perfiles: `lite` (485 MiB, solo CPU), `balanced` (834 MiB, domótica y clonación) y `studio` (986 MiB, reuniones de 8 hablantes y 48 kHz).
- Índice maestro de 25 repositorios GGUF independientes organizados por etapa del pipeline.
- Pipeline de voz completo: limpieza de audio, detección de turno, STT, diarización, TTS y códecs.
- Soporte multilingüe delegado a los submodelos (hasta 99 idiomas con Whisper, 14 con Cohere Transcribe, 600+ con OmniVoice).
- Integración con Wyoming para asistentes de voz en Home Assistant.
- Ejecución sin Python y sin GPU en los perfiles de CPU.
- Clonación de voz zero-shot (vía OmniVoice, 5 segundos de referencia).
- Diarización de hasta 8 hablantes con solapamiento (vía Nemotron-3 Diarization).
- Detección de wake word 24/7 (openWakeWord, 4,71 MiB, ~3 % CPU).
- Clasificación de ruido ambiental y conversación de fondo (Sidechat, 37,3 MiB).

## Casos de uso

- **Asistente de voz para domótica (Home Assistant)**: usar el perfil `balanced` con DPDFNet-8, Cohere Transcribe 2.0 Nano y LavaSR/AP-BWE para respuestas locales en menos de 200 ms. La integración Wyoming permite conectar el pipeline al ecosistema de Home Assistant sin escribir código adicional.
- **Transcripción de reuniones con diarización**: usar el perfil `studio` con Nemotron-3 Diarization (8 hablantes, solapamiento) y Whisper Large v3 Turbo como STT. El pipeline completo se ejecuta en CPU con velocidades declaradas de 140x RT en diarización.
- **Dictado de escritorio multilingüe**: desplegar Cohere Transcribe 2.0 (2B, 14 idiomas) o Whisper Large v3 Turbo (99 idiomas) como backend de dictado. El perfil `balanced` prioriza latencia; el perfil `studio` prioriza precisión.
- **Clonación de voz y generación de audiolibros**: usar OmniVoice Q5_0 (414 MiB, ~4x RT) con Overtone Base 48 kHz para clonar una voz a partir de 5 segundos de audio y generar locuciones en 600+ idiomas.
- **Atención al cliente telefónica con cancelación de eco**: el stack incluye AEC Bluetooth con reenganche de 400 ms y VAD SAVA con detección de fin de turno en 4 horizontes, adecuado para líneas de voz en tiempo real.
- **Asistente de voz para portátiles sin GPU**: el perfil `lite` (485 MiB) con Kokoro-82M (22,8x RT) o Kale Nano (22,6 MiB, 91x CPU) permite respuestas habladas en máquinas de 8 GB sin acelerador.
- **Transcripción de podcasts y vídeos en inglés**: usar Breeze-TTS-2 con Overtone Base 48 kHz, que soporta marcadores inline `(laugh)`/`(sigh)` y salida de 12 a 24 kHz.
- **Activación manos libres 24/7 en dispositivos edge**: openWakeWord (4,71 MiB, ~3 % CPU) más Silero VAD v5 (1,18 MiB) permiten wake word y gate de voz en dispositivos de 2-4 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La documentación cita métricas de velocidad relativas al tiempo real (RT) en CPU y Vulkan, pero no compara con benchmarks estándar como MMLU, HumanEval o GSM8K.

| Metrica declarada | Valor | Componente |
|---|---|---|
| Velocidad CPU (rango global) | 161x a 654x RT | llama-voice.cpp v0.7.3, 0 MiB GPU |
| Cohere Transcribe 2.0 Nano | 177x RT Vulkan / 79x RT CPU | STT 14 idiomas |
| Cohere Transcribe 2.0 (2B) | 57,7x RT | STT 14 idiomas |
| Nemotron-3 Diarization | 360,7x RT Vulkan / 140x RT CPU | Diarización 8 hablantes |
| Kokoro-82M | 22,8x RT | TTS 54 voces, 9 idiomas |
| Kale-TTS-1-Nano | 118,5x RT CPU | TTS inglés edge |
| OmniVoice Q5_0 | ~4x RT | TTS 600+ idiomas, clonación |
| SAVA | 29,3x RT en 1 núcleo CPU | VAD + EOT |
| Silero VAD v5 | 1.819x RT | Gate de voz |
| openWakeWord | ~3 % CPU | Wake word 24/7 |
| Breeze-TTS-2 | No disponible | TTS teatral Dual-CFG |
| Qwen3-TTS-12Hz | 512 ms TTFA | TTS streaming 12 Hz |

## Requisitos de hardware

- **Perfil `lite`**: 485 MiB de pesos, funciona en CPU sin GPU. Adecuado para portátiles y máquinas de 8 GB.
- **Perfil `balanced`**: 834 MiB de pesos, orientado a domótica y clonación de voz; puede ejecutarse en CPU o con aceleración Vulkan.
- **Perfil `studio`**: 986 MiB de pesos, para reuniones de 8 hablantes y audio de 48 kHz; recomendable GPU con soporte Vulkan o CUDA.
- **VRAM**: 0 MiB en los componentes de limpieza, turno, identificación y varios TTS (DPDFNet, VoxLock, WeSpeaker, Kokoro, Kale). Whisper Large v3 Turbo declara 0 VRAM en reposo (carga perezosa).
- **GPU recomendadas**: no se especifican modelos concretos; la documentación cita Vulkan como backend acelerado. La ejecución en GPU dedicada (A100, H100, RTX 4090) no está documentada.
- **Opciones de despliegue**: `llama-voice-cli` con descarga verificada por SHA-256; integración con Wyoming (Home Assistant); ejecución en CPU pura y en Vulkan.
- **Latencia y throughput**: se declara respuesta en vivo por debajo de 200 ms en el perfil `balanced` y 512 ms de TTFA en Qwen3-TTS-12Hz. El resto de cifras están en la tabla de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `angeloarifi/llama-voice-gguf` | 455,9 M (bundle) | No disponible | Pipeline de voz completo en GGUF | Apache-2.0 | Hugging Face, 2.510 descargas |
| Whisper Large v3 Turbo (referencia STT) | 809 M | 30 s por ventana | STT 99 idiomas | MIT | Hugging Face |
| Kokoro-82M (referencia TTS) | 82 M | No aplica | TTS 54 voces, 9 idiomas | Apache-2.0 | Hugging Face |
| Cohere Transcribe 2.0 (referencia STT) | 2 B | No disponible | STT 14 idiomas | Apache-2.0 | Hugging Face (ArifiLabs GGUF) |

La comparativa directa no está disponible porque el repo agrega componentes heterogéneos en lugar de ser un modelo único. Frente a un STT aislado como Whisper, la ventaja es la orquestación integrada con limpieza, VAD y diarización; la desventaja es la ausencia de una arquitectura única y de benchmarks estandarizados.

## Limitaciones y advertencias

- El repositorio no es un modelo único: es un índice y un bundle de descarga. Los parámetros totales (455,9 M) son un agregado y no corresponden a una red ejecutable por sí sola.
- No hay información sobre sesgos, alucinación ni evaluación cualitativa de los submodelos.
- Los idiomas soportados dependen del submodelo elegido; el repo no declara un conjunto propio.
- Licencias mezcladas: aunque el repo es Apache-2.0, el catálogo incluye componentes con Breeze-NC, CC-BY-NC-4.0, MIT, BSD-2-Clause y OpenMDW-1.1. Es imprescindible revisar la licencia de cada submodelo antes de uso comercial.
- Las cifras de velocidad (161x-654x RT) son declaradas por el autor y no se han verificado de forma independiente en la información disponible.
- Los requisitos de GPU dedicada (A100, H100, RTX 4090) no están documentados; el stack está optimizado para CPU y Vulkan.
- La fecha de creación del repo (2026-12-06) y la actualización (2026-12-22) son posteriores a la fecha actual; conviene verificar la vigencia del contenido.
- El repo tiene 0 likes y 2.510 descargas, lo que indica adopción limitada y poca validación comunitaria.
- No se documenta el proceso de cuantización ni la precisión numérica de cada GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/angeloarifi/llama-voice-gguf
- Repositorio GitHub del runtime: https://github.com/ArifiLabs/llama-voice.cpp
- Colección completa de 25 modelos: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Benchmarks y comparativas en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
