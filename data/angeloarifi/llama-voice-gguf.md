# angeloarifi/llama-voice-gguf

## Resumen
`angeloarifi/llama-voice-gguf` es un repositorio GGUF de tipo audio-to-audio que actúa como índice maestro y paquete de descarga del proyecto llama-voice.cpp, desarrollado por ArifiLabs y publicado bajo la cuenta `angeloarifi`. No es un modelo único de un solo cerebro: agrupa y cataloga 25 repositorios GGUF independientes de voz, organizados en cinco etapas de un pipeline (limpieza/denoise, detección de turno y VAD, STT, identificación de hablante/diarización y TTS), que la CLI `llama-voice-cli` descarga de forma verificada por SHA-256 y sin dependencia de Python.

La propuesta resuelve el problema de desplegar voz local en tiempo real sin GPU: los packs `lite` (485 MiB), `balanced` (834 MiB) y `studio` (986 MiB) cubren desde CPU pura hasta reuniones de 8 hablantes a 48 kHz. Los metadatos del Hub reportan 455.944.695 parámetros en pesos completos, un tamaño de repo de 2.5 GB y 3.303 descargas, con etiquetas de TTS, STT, VAD, diarización y Wyoming.

Ahora mismo es relevante porque el propio autor ha marcado el repositorio como archivado histórico: `llama-voice.cpp` será reemplazado por Sada, un motor de audio Vulkan en clean-room que usará pesos F16 y F32 sin cuantización para modelos por debajo de 300 MB, dejando los ficheros Q8_0 y Q5_0 en vía de deprecación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio índice de modelos GGUF heterogéneos por etapa de pipeline de voz) |
| Parametros totales | 455.944.695 (según metadatos completos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelos de audio con ventanas de procesamiento propias, no se detallan) |
| Tipos de cuantizacion | Q8_0, Q5_0 (mencionados como deprecated en favor de F16/F32 con Sada) |
| Idiomas soportados | no disponible en metadatos; la card cita capacidades por modelo: 99 idiomas con Whisper, 600+ idiomas con OmniVoice, 14 idiomas con Cohere Transcribe |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El repositorio no corresponde a una arquitectura única, sino a un catálogo de modelos cuantizados en GGUF candidatos a ejecutarse sobre el motor `llama-voice.cpp`. Cada etapa del pipeline usa arquitecturas distintas: denoisers causales (DPDFNet a 16/48 kHz), extracción de hablante objetivo (VoxLock, 24 ms), VAD y end-of-turn (SAVA de 25,5M parámetros con 4 horizontes de EOT, Silero VAD v5 de 1,18 MiB, openWakeWord de 4,71 MiB), STT (Cohere Transcribe 2.0 Nano y 2B, Whisper Large v3 Turbo y Tiny, Moonshine Streaming Medium en Conformer), identificación y diarización (WeSpeaker ResNet34-LM, Nemotron 3 Diarization) y TTS (OmniVoice, Qwen3-TTS 12 Hz, Breeze-TTS-2, Kokoro-82M).

No hay información en los datos proporcionados sobre volúmenes de entrenamiento, composición de datasets, ni si se aplicaron técnicas de RLHF o DPO. Los datos técnicos disponibles son de rendimiento de inferencia: 161x a 654x en tiempo real sobre CPU con 0 MiB de GPU en `llama-voice.cpp v0.7.3`, con auto-relock de 400 ms para AEC Bluetooth.

## Capacidades
- Generación de voz (TTS) con modelos como OmniVoice (600+ idiomas, clonación zero-shot y Voice Design), Qwen3-TTS en streaming a 12 Hz con 512 ms hasta el primer audio y Breeze-TTS-2 con Dual-CFG y marcas inline de risa y suspiro.
- Reconocimiento de voz (STT) con Cohere Transcribe 2.0 Nano (14 idiomas, 177x RT en Vulkan y 79x RT en CPU), Cohere Transcribe 2.0 de 2B y Whisper Large v3 Turbo como respaldo en 99 idiomas.
- Detección de actividad de voz (VAD) y gestión de turnos: SAVA con predicción de fin de turno en 4 horizontes y Srota-Turn para turn-taking estéreo full-duplex en 8,35 ms.
- Limpieza de audio: cinco denoisers causales de DPDFNet a 16 y 48 kHz, y extracción de hablante objetivo de VoxLock en solape.
- Identificación de hablante y diarización: WeSpeaker ResNet34-LM para VoicePrint y Nemotron 3 Diarization para hasta 8 hablantes con solapes.
- Activación por palabra clave con openWakeWord y clasificación de conversación ambiental (Sidechat).
- Procesamiento de audio a audio de extremo a extremo mediante la CLI, con descarga verificada por SHA-256 y sin Python.
- Integración con Wyoming, el protocolo habitualmente usado en asistentes de voz tipo Home Assistant.
- No se documentan capacidades de generación de texto, razonamiento, código ni matemáticas: el propósito es exclusivamente audio.

## Casos de uso
- Atención al cliente telefónica en local: combinar Cohere Transcribe 2.0 Nano con un TTS como OmniVoice permite transcribir y responder en 14 o más idiomas con latencia baja y sin enviar audio a la nube.
- Domótica por voz: el pack `balanced` con SAVA, Silero VAD, openWakeWord y Cohere Nano permite respuestas en menos de 200 ms en un equipo con CPU, integrándose en Home Assistant mediante Wyoming.
- Actuación y doblaje: Breeze-TTS-2 con Overtone Base a 48 kHz y marcas inline de risa o suspiro sirve para generar locuciones de vídeo y podcast con fraseo natural y rango de 12 a 24 kHz.
- Clonación de voz: OmniVoice Q5_0 clona un hablante a partir de 5 segundos de audio y cubre más de 600 idiomas, útil para voces regionales o localización.
- Transcripción de reuniones: el pack `studio` con Nemotron 3 Diarization (hasta 8 hablantes, 360,7x RT en Vulkan) y un STT permiten actas separadas por interlocutor a 48 kHz.
- Dictado diario en portátiles sin GPU: Kokoro-82M (162 MiB, 22,8x RT) o Kale Nano (22,6 MiB, 91x en CPU) permiten dictado y respuesta vocal en máquinas de 8 GB sin tarjeta gráfica.
- Dispositivos de borde de 2 a 4 GB: Whisper Tiny (36,9 MiB) y Silero VAD v5 (1,18 MiB) permiten transcripción con detección de voz en microcontroladores y Raspberry Pi.
- Automatización de CI o ingesta de audio: al no requerir Python ni GPU, el pipeline puede ejecutarse en contenedores como paso de procesamiento por lotes con coste de infraestructura bajo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento es el ritmo en tiempo real del motor: 161x a 654x RT sobre CPU con 0 MiB de GPU en `llama-voice.cpp v0.7.3`, más cifras por modelo (Kokoro-82M 22,8x RT, Cohere Transcribe Nano 177x RT en Vulkan y 79x RT en CPU, Nemotron 3 Diarization 360,7x RT en Vulkan y 140x en CPU, Silero VAD v5 1.819x RT, openWakeWord aproximadamente 3 % de CPU).

## Requisitos de hardware
- VRAM estimada: 0 MiB de GPU para la mayoría de los modelos, según los datos publicados; el motor está optimizado para CPU.
- Packs oficiales: `lite` 485 MiB (solo CPU), `balanced` 834 MiB (domótica y clonación), `studio` 986 MiB (8 hablantes y 48 kHz).
- GPU recomendadas: no se especifican modelos concretos; se cita aceleración Vulkan para Cohere Transcribe Nano, Moonshine y Nemotron Diarization, por lo que cualquier GPU con Vulkan es candidata.
- Cabe en GPU de consumo: no es requisito; la propuesta es explícitamente CPU-only y también funciona con aceleración Vulkan opcional.
- Despliegue: `llama-voice-cli --download <pack>`, integración Wyoming, y ficheros GGUF estándar descargados con verificación SHA-256.
- Latencia y throughput: 161x a 654x RT en CPU (0 MiB GPU); auto-relock de 400 ms para AEC Bluetooth; Qwen3-TTS con 512 ms hasta el primer audio; Srota-Turn con 8,35 ms; VoxLock con 24 ms.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `angeloarifi/llama-voice-gguf` | Índice GGUF de pipeline de voz | 2.5 GB de repo, 455,9M parámetros | Voz local CPU-first, 25 modelos por etapa | Apache-2.0 | Hugging Face, archivado como histórico |
| Whisper (varios tamaños) | STT | Tiny 36,9 MiB a Large v3 Turbo 582 MiB | Transcripción multilingüe | MIT | Widely available, incluido en este catálogo |
| Silero VAD | VAD | 1,18 MiB | Detección de actividad de voz | MIT | Ampliamente usado, incluido en este catálogo |
| Kokoro-82M | TTS | 82M y 162 MiB en GGUF | Voz rápida en CPU, 54 voces | Apache-2.0 en el repo citado | Hugging Face |
| OmniVoice | TTS y clonación | 414 MiB en Q5_0 | 600+ idiomas y clonación zero-shot | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias
- Repositorio en deprecación: el aviso del autor indica que `llama-voice.cpp` será sustituido por Sada, con pesos F16/F32 por defecto para modelos de menos de 300 MB; los ficheros Q8_0 y Q5_0 están marcados como candidatos a deprecación y el repo quedará como archivo histórico.
- Compatibilidad atada a versión: los pesos están verificados en `llama-voice.cpp v0.7.3`; versiones anteriores o posteriores no garantizan los ritmos RT publicados.
- No es un modelo de lenguaje: no ofrece generación de texto, razonamiento ni código; no debe usarse como sustituto de un LLM local.
- Idiomas: no hay un campo global de idiomas en los metadatos; el multilingüismo depende de cada submodelo (Whisper 99 idiomas, OmniVoice 600+, Cohere 14). Los idiomas no cubiertos por el submodelo elegido no se atienden.
- Licencias mixtas: aunque la licencia raíz es Apache-2.0, el catálogo incluye modelos con MIT, BSD-2-Clause, OpenMDW-1.1 y Breeze-NC (no comercial), por lo que el uso comercial requiere revisar cada submodelo.
- Los benchmarks de calidad (métricas EER, WER, MOS) no están publicados en los datos disponibles más allá de referencias puntuales, como 0,00 % EER en WeSpeaker; no deben asumirse generalizaciones sin medirlas en el dominio propio.
- El tamaño de repo de 2.5 GB corresponde al catálogo completo, no al pack a descargar; descargar todo el repo es innecesario y el autor lo desaconseja explícitamente.
- Riesgo de calidad en TTS y clonación: no se documentan sesgos por idioma, sexo o acento; conviene evaluar antes de producción.

## Enlaces
- Hugging Face: https://huggingface.co/angeloarifi/llama-voice-gguf
- Repo del motor: https://github.com/ArifiLabs/llama-voice.cpp
- Benchmarks y comparativas: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Colección completa GGUF de voz: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- DPDFNet GGUF: https://huggingface.co/ArifiLabs/DPDFNet-GGUF
- VoxLock GGUF: https://huggingface.co/ArifiLabs/VoxLock-GGUF
- SAVA GGUF: https://huggingface.co/ArifiLabs/SAVA-GGUF
- Silero VAD v5 GGUF: https://huggingface.co/ArifiLabs/Silero-VAD-v5-GGUF
- Srota-Turn GGUF: https://huggingface.co/ArifiLabs/Srota-Turn-GGUF
- openWakeWord GGUF: https://huggingface.co/ArifiLabs/openWakeWord-GGUF
- Sidechat GGUF: https://huggingface.co/ArifiLabs/Sidechat-GGUF
- Cohere Transcribe 2.0 Nano GGUF: https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-Nano-GGUF
- Cohere Transcribe 2.0 GGUF: https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-GGUF
- Whisper Large v3 Turbo GGUF: https://huggingface.co/ArifiLabs/Whisper-Large-v3-Turbo-GGUF
- Whisper Tiny GGUF: https://huggingface.co/ArifiLabs/Whisper-Tiny-GGUF
- Moonshine Streaming Medium GGUF: https://huggingface.co/ArifiLabs/Moonshine-Streaming-Medium-GGUF
- WeSpeaker ResNet34-LM GGUF: https://huggingface.co/ArifiLabs/WeSpeaker-ResNet34-LM-GGUF
- Nemotron 3 Diarization GGUF: https://huggingface.co/ArifiLabs/Nemotron-3-Diarization-GGUF
- OmniVoice GGUF: https://huggingface.co/ArifiLabs/OmniVoice-GGUF
- Qwen3-TTS 12 Hz GGUF: https://huggingface.co/ArifiLabs/Qwen3-TTS-12Hz-GGUF
- Breeze-TTS-2 GGUF: https://huggingface.co/ArifiLabs/Breeze-TTS-2-GGUF
- Kokoro-82M GGUF: https://huggingface.co/ArifiLabs/Kokoro-82M-GGUF
