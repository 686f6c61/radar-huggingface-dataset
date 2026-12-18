# angeloarifi/llama-voice-gguf

## Resumen

`angeloarifi/llama-voice-gguf` es un repositorio de pesos en formato GGUF publicado bajo el paraguas del proyecto ArifiLabs/llama-voice.cpp, orientado a pipelines de voz locales (audio-to-audio) que combinan limpieza de audio, detección de actividad de voz, transcripción, diarización y síntesis. El repositorio actúa como paquete de descarga "llave en mano" para el CLI `llama-voice-cli --download` y como índice maestro de una colección de 25 repositorios GGUF independientes organizados por etapa del pipeline.

Los metadatos del Hub indican 455.944.695 parámetros totales y un tamaño de repositorio de 2,5 GB, con licencia Apache-2.0 y pipeline `audio-to-audio`. No se trata de un único modelo monolítico, sino de un bundle de componentes cuantizados en GGUF que se ejecutan sin dependencias de Python, lo que lo hace relevante para despliegues en dispositivos de borde, domótica y entornos con recursos limitados donde se requiere procesamiento de voz íntegramente local.

La propuesta técnica destaca por su enfoque por etapas (limpieza, turnos, STT, identificación de hablante, TTS, postprocesado a 48 kHz) y por incluir alternativas por nivel de hardware, desde configuraciones solo-CPU de aproximadamente 0,40 GiB hasta cadenas de masterización de estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (bundle de múltiples modelos GGUF por etapa de pipeline) |
| Parametros totales | 455.944.695 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K, Q5_0 (observados en los ficheros listados); otras variantes no disponibles |
| Idiomas soportados | No disponible en los metadatos del repo; los componentes referenciados cubren desde 9 idiomas (Kokoro) hasta 99 (Whisper) y 600+ (OmniVoice) según el catálogo |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no describe un entrenamiento propio, sino la distribución de pesos ya entrenados de terceros y de ArifiLabs, convertidos y cuantizados a GGUF para su uso con `llama-voice.cpp`. El catálogo cubre seis etapas diferenciadas: limpieza y separación (DPDFNet, VoxLock), gestión de turnos y activación (SAVA, Silero-VAD v5, Srota-Turn, openWakeWord, Sidechat), reconocimiento de voz (Cohere Transcribe 2.0 Nano y 2B, Whisper Large v3 Turbo y Tiny, Moonshine Streaming Medium), identificación de hablante (WeSpeaker ResNet34-LM, Nemotron-3 Diarization), síntesis de voz (OmniVoice, Qwen3-TTS-12Hz, Breeze-TTS-2, Kokoro-82M, Kale-TTS-1-Nano, Reverb-TTS) y postprocesado a 48 kHz (AP-BWE, Overtone, LavaSR-v2). Se incluye además un codec dedicado (Higgs-Audio-V2-Codec) y un modelo ómnibus (EdgeIn-Omni-2B).

No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, ni si los modelos originales emplearon RLHF o DPO. Tampoco se detallan innovaciones de arquitectura propias del bundle; las innovaciones mencionadas pertenecen a los componentes individuales (por ejemplo, codec DAC de 24 kHz, Conformer de streaming, decodificación causal en los denoisers).

## Capacidades

- Procesamiento audio-to-audio local sin dependencias de Python.
- Detección de actividad de voz (VAD) y detección de fin de turno (EOT) con múltiples horizontes.
- Reconocimiento de voz (STT) multilingüe mediante componentes con cobertura de 14, 99 o más idiomas según el modelo elegido.
- Diarización de hablantes con solapamiento de hasta 8 hablantes.
- Identificación biométrica de hablante mediante VoicePrint.
- Síntesis de voz (TTS) con clonación zero-shot, diseño de voz e instrucciones de estilo.
- Activación por palabra clave (wake word) sin manos.
- Clasificación de ruido ambiental (TV, conversación de fondo).
- Extracción de hablante objetivo en solapamiento con latencia de 24 ms.
- Postprocesado y mejora de banda ancha (8/16/24 kHz a 48 kHz) y masterización generativa.
- Integración con Wyoming (Home Assistant) mediante etiquetas del repositorio.

## Casos de uso

- Asistente de voz para domótica: el pipeline puede encadenar openWakeWord, Silero-VAD, STT y TTS bajo el protocolo Wyoming, lo que permite integrar un asistente local en Home Assistant sin enviar audio a la nube.
- Transcripción de reuniones con identificación de hablantes: combinando Cohere Transcribe 2.0 con Nemotron-3 Diarization se obtienen transcripciones atribuidas por hablante, con velocidad reportada de 57,7x RT en el modelo 2B y 360,7x RT en Vulkan para el diarizador.
- Atención al cliente en kioscos de borde: usando Kale-TTS-1-Nano (22,6 MiB, 118,5x RT en CPU) y Whisper-Tiny (36,9 MiB) se puede construir un punto de interacción de bajo coste en dispositivos de 2-4 GB.
- Limpieza de audio para grabaciones de campo: DPDFNet aplica denoising causal a 16/48 kHz con 0 VRAM, adecuado para preprocesar audio antes de STT en entornos ruidosos.
- Clonación de voz para locución: OmniVoice ofrece clonación zero-shot con 600+ idiomas a 4,52x RT; Qwen3-TTS-12Hz añade instrucciones de estilo con 512 ms de TTFA para streaming comercial.
- Separación de voces en solapamiento: VoxLock extrae el hablante objetivo en 24 ms sin consumo de VRAM, útil en cabinas compartidas o grabaciones de entrevistas.
- Postprocesado de audio para podcast: la cadena AP-BWE (30x RT) más Overtone (2,73x RT en Vulkan) convierte grabaciones de 8/16/24 kHz a 48 kHz con masterización generativa.
- Detección de eventos en hogar: Sidechat (37,3 MiB) clasifica conversación ambiental y televisión para decidir si activar el asistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio sí reporta cifras de velocidad relativas al tiempo real (RT) para algunos componentes del catálogo, que se recogen a continuación como referencia de rendimiento, no como benchmarks de precisión:

| Componente | Metrica reportada |
|---|---|
| SAVA-GGUF | 29,3x RT en CPU de 1 núcleo |
| Silero-VAD-v5 | 1.819x RT |
| Cohere-Transcribe-2.0-Nano | 177x RT en Vulkan / 79x RT en CPU |
| Cohere-Transcribe-2.0 (2B) | 57,7x RT |
| Nemotron-3-Diarization | 360,7x RT en Vulkan / 140x RT en CPU |
| OmniVoice | 4,52x RT |
| Qwen3-TTS-12Hz | 512 ms TTFA |
| Kokoro-82M | 13,5x RT |
| Kale-TTS-1-Nano | 118,5x RT en CPU |
| AP-BWE | 30x RT |
| Overtone | 2,73x RT en Vulkan |
| LavaSR-v2 | 311x RT en Vulkan |
| EdgeIn-Omni-2B | 70,9 ms TTFA |

## Requisitos de hardware

- VRAM: el bundle declara una opción solo-CPU de aproximadamente 0,40 GiB; varios componentes (DPDFNet, VoxLock, WeSpeaker, Sidechat, Kale-TTS-1-Nano) reportan 0 VRAM en sus fichas.
- GPU recomendadas: no se especifican modelos concretos; el catálogo menciona aceleración Vulkan para varios componentes, lo que cubre GPU de consumo con soporte Vulkan.
- GPU de consumo: el catálogo incluye opciones para dispositivos de 2-4 GB (Whisper-Tiny, Kale-TTS-1-Nano) y un modelo ómnibus de 2B (EdgeIn-Omni-2B) que cabe en GPU de consumo con cuantización.
- Despliegue: `llama-voice-cli --download <pack>` como método oficial; el repositorio cita verificación SHA-256 y ausencia de dependencias Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: ver tabla de benchmarks y rendimiento; las cifras de RT y TTFA corresponden a los componentes individuales, no al pipeline completo.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. El propio catálogo del repositorio ofrece alternativas dentro del mismo ecosistema para cada etapa, que se resumen a continuación:

| Etapa | Componente principal | Alternativa en el mismo catálogo | Diferencia principal |
|---|---|---|---|
| STT | Cohere-Transcribe-2.0-Nano (14 idiomas, 177x RT Vulkan) | Whisper-Large-v3-Turbo (99 idiomas, 582 MiB) | Cobertura de idiomas frente a velocidad |
| STT | Cohere-Transcribe-2.0 (2B, 57,7x RT) | Whisper-Tiny (36,9 MiB, 99 idiomas) | Precisión frente a tamaño |
| TTS | Qwen3-TTS-12Hz (streaming, 512 ms TTFA) | Kokoro-82M (54 voces, 9 idiomas, 13,5x RT) | Streaming con instrucciones frente a catálogo de voces |
| TTS | OmniVoice (600+ idiomas, clonación) | Kale-TTS-1-Nano (22,6 MiB, solo inglés) | Multilingüe frente a borde puro-CPU |
| Diarización | Nemotron-3-Diarization (8 hablantes) | WeSpeaker-ResNet34-LM (VoicePrint, 0,00% EER) | Diarización frente a verificación de hablante |
| Ómnibus | EdgeIn-Omni-2B (full-duplex, 70,9 ms TTFA) | Pipeline modular completo | Simplicidad frente a flexibilidad |

## Limitaciones y advertencias

- El repositorio es un bundle y un índice, no un modelo único: la calidad final depende de la combinación de componentes elegida.
- No se han publicado datos sobre sesgos, alucinación ni evaluación de precisión en la información disponible.
- La cobertura de idiomas varía drásticamente entre componentes (desde inglés exclusivo en Kale-TTS-1-Nano hasta 600+ en OmniVoice), lo que exige seleccionar el subconjunto adecuado.
- Licencias heterogéneas: aunque el repo principal es Apache-2.0, varios componentes del catálogo tienen licencias no comerciales o restrictivas (Breeze-NC, CC-BY-NC-4.0, CC-BY-NC-SA, Boson-Comm, OpenMDW-1.1, BSD-2-Clause). Es imprescindible revisar la licencia de cada componente antes de uso comercial.
- El repositorio advierte explícitamente de no descargar los 25 modelos completos; hacerlo consume espacio y recursos innecesarios.
- No se detallan requisitos de memoria para el pipeline completo ni latencias extremo a extremo.
- El repositorio no incluye información sobre el proceso de conversión a GGUF ni sobre posibles pérdidas de precisión por cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/angeloarifi/llama-voice-gguf
- Proyecto llama-voice.cpp: https://github.com/ArifiLabs/llama-voice.cpp
- Colección ArifiLabs Local Voice AI (GGUF): https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Space de demostración: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Repositorios de componentes citados en el catálogo: ArifiLabs/DPDFNet-GGUF, ArifiLabs/VoxLock-GGUF, ArifiLabs/SAVA-GGUF, ArifiLabs/Silero-VAD-v5-GGUF, ArifiLabs/Srota-Turn-GGUF, ArifiLabs/openWakeWord-GGUF, ArifiLabs/Sidechat-GGUF, ArifiLabs/Cohere-Transcribe-2.0-Nano-GGUF, ArifiLabs/Cohere-Transcribe-2.0-GGUF, ArifiLabs/Whisper-Large-v3-Turbo-GGUF, ArifiLabs/Whisper-Tiny-GGUF, ArifiLabs/Moonshine-Streaming-Medium-GGUF, ArifiLabs/WeSpeaker-ResNet34-LM-GGUF, ArifiLabs/Nemotron-3-Diarization-GGUF, ArifiLabs/OmniVoice-GGUF, ArifiLabs/Qwen3-TTS-12Hz-GGUF, ArifiLabs/Breeze-TTS-2-GGUF, ArifiLabs/Kokoro-82M-GGUF, ArifiLabs/Kale-TTS-1-Nano-GGUF, ArifiLabs/Reverb-TTS-GGUF, ArifiLabs/Higgs-Audio-V2-Codec-GGUF, ArifiLabs/AP-BWE-GGUF, ArifiLabs/Overtone-GGUF, ArifiLabs/LavaSR-v2-GGUF, ArifiLabs/EdgeIn-Omni-2B-GGUF (todos bajo https://huggingface.co/).
