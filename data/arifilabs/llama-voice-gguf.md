# ArifiLabs/llama-voice-gguf

## Resumen

`ArifiLabs/llama-voice-gguf` es un repositorio de pesos en formato GGUF publicado por ArifiLabs que actúa como paquete de descarga "llave en mano" y como índice maestro de la colección de 25 modelos de voz locales del proyecto `llama-voice.cpp`. No es un modelo único entrenado de cero, sino un bundle que agrupa varios GGUF verificados por SHA-256 que la CLI `llama-voice-cli --download` utiliza para desplegar distintas etapas de un pipeline de voz (limpieza, detección de turno, STT, identificación de hablante, TTS y postprocesado a 48 kHz) sin dependencias de Python.

El repositorio declara el pipeline `audio-to-audio` y etiquetas de voz (tts, stt, vad, diarization, wyoming), con un tamaño total de 2,5 GB y 455.944.695 parámetros agregados según los metadatos del Hub. Su relevancia actual radica en que ofrece un catálogo coherente de modelos de voz de distintos tamaños (desde 1,18 MiB hasta cientos de MiB) con tasas de tiempo real medidas sobre CPU y Vulkan, pensado para asistentes de voz locales y domótica.

La licencia del repositorio es Apache-2.0, aunque varios de los modelos referenciados en el catálogo tienen licencias distintas (MIT, BSD-2-Clause, OpenMDW-1.1, CC-BY-NC-4.0, Breeze-NC, Boson-Comm, CC-BY-NC-SA), por lo que el uso comercial debe comprobarse modelo a modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos de voz en GGUF (VAD, STT, diarización, TTS, codec, BWE); no disponible la arquitectura interna de cada componente |
| Parametros totales | 455.944.695 (metadatos del Hub, agregados del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (se citan ficheros `q4_k` y `q5_0` en el listado de archivos) |
| Idiomas soportados | No disponible en metadatos; el catálogo menciona componentes con 9, 14, 54, 99 y 600+ idiomas según el modelo |
| Licencia | Apache-2.0 (repo); licencias heterogéneas en los modelos referenciados |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo monolítico, sino un conjunto de ficheros GGUF que respaldan el pipeline de `llama-voice.cpp`. El catálogo organiza los componentes en seis etapas: limpieza (DPDFNet, VoxLock), detección de turno (SAVA, Silero-VAD-v5, Srota-Turn, openWakeWord, Sidechat), STT (Cohere-Transcribe-2.0-Nano, Cohere-Transcribe-2.0, Whisper-Large-v3-Turbo, Whisper-Tiny, Moonshine-Streaming-Medium), identificación (WeSpeaker-ResNet34-LM, Nemotron-3-Diarization), TTS (OmniVoice, Qwen3-TTS-12Hz, Breeze-TTS-2, Kokoro-82M, Kale-TTS-1-Nano, Reverb-TTS, Higgs-Audio-V2-Codec) y postprocesado a 48 kHz (AP-BWE, Overtone, LavaSR-v2). Además incluye un modelo "omni" de 2B (`EdgeIn-Omni-2B-GGUF`).

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO para los componentes. Las innovaciones técnicas destacables que menciona la model card son la verificación SHA-256 de los GGUF descargados, la ausencia de Python en el flujo de descarga y despliegue, y métricas de tiempo real medidas por componente (por ejemplo, `78,7x RT` en CPU para el STT nano por lotes, `29,3x RT` en un núcleo para SAVA, `1.819x RT` para Silero-VAD-v5, `360,7x RT` en Vulkan para el diarizador Nemotron-3, o `118,5x RT` en CPU para Kale-TTS-1-Nano).

## Capacidades

- Reconocimiento de voz (STT) con múltiples opciones: 14 idiomas en los modelos Cohere-Transcribe, 99 idiomas en Whisper, streaming en inglés con Moonshine.
- Detección de actividad de voz (VAD) y detección de fin de turno (EOT) con cuatro horizontes en SAVA.
- Diarización de hasta 8 hablantes con solapamiento (Nemotron-3-Diarization).
- Identificación de hablante mediante VoicePrint (WeSpeaker-ResNet34-LM, con 0,00 % EER declarado).
- Síntesis de voz (TTS) con clonación zero-shot, Voice Design y control por instrucciones (`--instruct` en Qwen3-TTS-12Hz).
- Detección de palabra de activación (openWakeWord, 5 wake words).
- Clasificación de ruido ambiental y conversación de fondo (Sidechat).
- Limpieza y extracción de voz objetivo en solapamiento (DPDFNet, VoxLock).
- Postprocesado de audio: reconstrucción de banda (BWE) y mejora a 48 kHz.
- Codec de audio 24 kHz con vocoder DAC y clonador HuBERT (Higgs-Audio-V2-Codec).
- Integración con Wyoming, el protocolo de asistentes de voz (Home Assistant).
- Modelo omni de 2B con voz full-duplex (EdgeIn-Omni-2B), con 70,9 ms de TTFA declarados.

## Casos de uso

- Asistente de voz local en domótica: combinando openWakeWord, SAVA, Cohere-Transcribe-2.0-Nano y Kokoro-82M se puede montar un asistente completo que corre en CPU sin GPU, con latencias de tiempo real muy superiores a 1x en cada etapa.
- Transcripción por lotes en servidores sin GPU: el STT nano en `q4_k` (273,4 MiB) declara `78,7x RT` en CPU, adecuado para procesar grabaciones de reuniones o llamadas en máquinas modestas.
- Diarización de reuniones multipartícipe: Nemotron-3-Diarization con 8 hablantes y solapamiento permite etiquetar quién habla en cada segmento antes de pasar el audio a STT.
- Atención al cliente con identificación de hablante: WeSpeaker-ResNet34-LM (12,7 MiB, 0 VRAM) permite verificar la identidad del usuario antes de dar acceso a información sensible en un flujo telefónico o de voz.
- Generación de voz para contenido multilingüe: OmniVoice (600+ idiomas, clonación zero-shot) o Kokoro-82M (54 voces, 9 idiomas) permiten locuciones y doblajes sin depender de servicios en la nube.
- Limpieza de audio para grabaciones de campo: DPDFNet y VoxLock eliminan ruido y extraen la voz objetivo en situaciones de solapamiento antes de la transcripción.
- Mejora de audio para producción: AP-BWE y LavaSR-v2 reconstruyen y pulen audio de 8/16/24 kHz a 48 kHz, útil en postproducción de pódcast o vídeo.
- Despliegue en dispositivos edge: Whisper-Tiny (36,9 MiB) y Kale-TTS-1-Nano (22,6 MiB) caben en equipos de 2-4 GB de RAM y permiten STT y TTS en inglés sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER, MOS) en la información disponible. La model card únicamente aporta métricas de velocidad en tiempo real (RT) por componente:

| Componente | Metrica declarada |
|---|---|
| Cohere-Transcribe-2.0-Nano (q4_k) | 78,7x RT en CPU por lotes; 177x RT en Vulkan |
| Cohere-Transcribe-2.0 (2B) | 57,7x RT |
| SAVA (VAD + EOT) | 29,3x RT en 1 núcleo de CPU |
| Silero-VAD-v5 | 1.819x RT |
| Srota-Turn | 8,35 ms |
| Nemotron-3-Diarization | 360,7x RT en Vulkan; 140x RT en CPU |
| WeSpeaker-ResNet34-LM | 0,00 % EER declarado |
| Kokoro-82M | 13,5x RT |
| Kale-TTS-1-Nano | 118,5x RT en CPU |
| Reverb-TTS | 12x RT |
| Qwen3-TTS-12Hz | 512 ms TTFA |
| EdgeIn-Omni-2B | 70,9 ms TTFA |
| AP-BWE | 30x RT |
| LavaSR-v2 | 311x RT en Vulkan |
| Overtone | 2,73x RT en Vulkan |

## Requisitos de hardware

- VRAM: muchos componentes declaran `0` VRAM (DPDFNet, VoxLock, SAVA, Sidechat, WeSpeaker-ResNet34-LM, Kale-TTS-1-Nano), lo que permite ejecución íntegra en CPU.
- Repo completo: 2,5 GB en disco; el paquete CPU-only más pequeño citado ocupa aproximadamente 0,40 GiB.
- GPU recomendadas: no se especifican modelos concretos; sí se mencionan aceleraciones vía Vulkan para Cohere-Transcribe-2.0-Nano, Nemotron-3-Diarization, Moonshine-Streaming-Medium, Overtone y LavaSR-v2.
- Consumer GPU: los componentes individuales (desde 1,18 MiB hasta cientos de MiB) caben holgadamente en cualquier GPU de consumo; el modelo omni de 2B (`EdgeIn-Omni-2B-GGUF`) es el más exigente del catálogo.
- Despliegue: `llama-voice-cli` con packs predefinidos (`tier1-cpu`, `smart-home-pack`, `starter-pack`), integración con Wyoming y formato GGUF compatible con el ecosistema llama.cpp.
- Latencia y throughput: ver tabla de benchmarks; los TTFA declarados van de 70,9 ms (EdgeIn-Omni-2B) a 512 ms (Qwen3-TTS-12Hz).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArifiLabs/llama-voice-gguf | 455.944.695 (agregado) | No disponible | Métricas RT por componente (ver arriba) | Apache-2.0 (repo) | Hugging Face, GGUF |
| EdgeIn-Omni-2B-GGUF (mismo autor) | 2B | No disponible | 70,9 ms TTFA | CC-BY-NC-SA | Hugging Face |
| Whisper-Large-v3-Turbo-GGUF (mismo autor) | No disponible | No disponible | 582 MiB, 99 idiomas | MIT | Hugging Face |
| Kokoro-82M-GGUF (mismo autor) | 82M | No disponible | 13,5x RT, 54 voces, 9 idiomas | Apache-2.0 | Hugging Face |

La comparación con alternativas externas (por ejemplo, pipelines propios con Whisper + Piper + Silero) no está documentada en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es un bundle y un índice, no un modelo único: el rendimiento real depende de qué componentes se descarguen y combinen.
- Licencias heterogéneas: aunque el repo declara Apache-2.0, varios modelos referenciados tienen licencias no comerciales (CC-BY-NC-4.0 en Reverb-TTS, Breeze-NC en Breeze-TTS-2, CC-BY-NC-SA en EdgeIn-Omni-2B) o específicas (Boson-Comm en Higgs-Audio-V2-Codec, OpenMDW-1.1 en Nemotron-3-Diarization). Verificar antes de uso comercial.
- Idiomas soportados no disponibles en los metadatos del repo; dependen del componente elegido.
- No hay benchmarks estandar publicados (WER, MOS, MMLU); las métricas son de velocidad, no de calidad.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; aplican los habituales de los modelos de STT y TTS subyacentes.
- El listado de archivos de la model card aparece truncado en la información proporcionada, por lo que no se conocen todos los ficheros incluidos.
- Dependencia de la CLI `llama-voice-cli` para el flujo de descarga y despliegue recomendado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/llama-voice-gguf
- Repositorio GitHub: https://github.com/ArifiLabs/llama-voice.cpp
- Colección Local Voice AI (GGUF): https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4721
- Space de demostración: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Repos individuales citados: ArifiLabs/DPDFNet-GGUF, ArifiLabs/VoxLock-GGUF, ArifiLabs/SAVA-GGUF, ArifiLabs/Silero-VAD-v5-GGUF, ArifiLabs/Srota-Turn-GGUF, ArifiLabs/openWakeWord-GGUF, ArifiLabs/Sidechat-GGUF, ArifiLabs/Cohere-Transcribe-2.0-Nano-GGUF, ArifiLabs/Cohere-Transcribe-2.0-GGUF, ArifiLabs/Whisper-Large-v3-Turbo-GGUF, ArifiLabs/Whisper-Tiny-GGUF, ArifiLabs/Moonshine-Streaming-Medium-GGUF, ArifiLabs/WeSpeaker-ResNet34-LM-GGUF, ArifiLabs/Nemotron-3-Diarization-GGUF, ArifiLabs/OmniVoice-GGUF, ArifiLabs/Qwen3-TTS-12Hz-GGUF, ArifiLabs/Breeze-TTS-2-GGUF, ArifiLabs/Kokoro-82M-GGUF, ArifiLabs/Kale-TTS-1-Nano-GGUF, ArifiLabs/Reverb-TTS-GGUF, ArifiLabs/Higgs-Audio-V2-Codec-GGUF, ArifiLabs/AP-BWE-GGUF, ArifiLabs/Overtone-GGUF, ArifiLabs/LavaSR-v2-GGUF, ArifiLabs/EdgeIn-Omni-2B-GGUF
