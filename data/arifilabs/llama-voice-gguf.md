# ArifiLabs/llama-voice-gguf

## Resumen

`ArifiLabs/llama-voice-gguf` es un repositorio de pesos en formato GGUF que actúa como paquete de descarga "todo en uno" y como índice maestro de la colección de 25 modelos de voz de ArifiLabs, todos ellos convertidos a GGUF para su uso con el motor `llama-voice.cpp`. No es un modelo único de lenguaje, sino un bundle de componentes de audio (limpieza, detección de actividad de voz, transcripción, diarización, síntesis de voz, códec y mejora de frecuencia de muestreo) que respalda los comandos `llama-voice-cli --download tier1-cpu`, `smart-home-pack` y `starter-pack`.

El repositorio tiene un tamaño de 2,5 GB y declara 455.944.695 parámetros totales en los metadatos del Hub, una cifra agregada que corresponde al conjunto de GGUFs incluidos y no a una arquitectura monolítica. La pipeline declarada es `audio-to-audio`, y el objetivo es ofrecer un stack de voz local, sin Python y con verificación SHA-256, ejecutable desde CPU de gama baja hasta estaciones de trabajo con GPU.

Su relevancia actual radica en la propuesta de despliegue: en lugar de instalar un ecosistema Python completo, el usuario elige un tier de hardware y la CLI descarga únicamente los GGUFs necesarios. La licencia del repositorio es Apache-2.0, aunque los modelos individuales de la colección tienen licencias heterogéneas (MIT, BSD-2-Clause, OpenMDW-1.1, CC-BY-NC-4.0, Boson-Comm, Breeze-NC), lo que exige revisar cada componente por separado antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (bundle de múltiples modelos de audio: VAD, STT, TTS, diarización, códec, BWE) |
| Parametros totales | 455.944.695 (metadatos del Hub, suma agregada del bundle) |
| Parametros activos | No disponible (no es un modelo MoE único) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; se observan cuantizaciones `q4_k` y `q5_0` en los ficheros listados del bundle |
| Idiomas soportados | No disponibles en los metadatos del repositorio; los componentes individuales declaran entre 9 y 99 idiomas según el modelo |
| Licencia | Apache-2.0 (repositorio); licencias individuales variables por componente |
| Formato de pesos | GGUF |
| Tamano del repositorio | 2,5 GB |
| Pipeline | audio-to-audio |
| Libreria | gguf |
| Descargas | 1.751 |
| Likes | 0 |

## Arquitectura y entrenamiento

El repositorio no describe una arquitectura de red neuronal propia, sino un catálogo estructurado en seis etapas de pipeline más un modelo "omni". Las etapas son: limpieza (denoisers causales de 16/48 kHz y extracción de hablante objetivo), gestión de turnos (VAD, detección de fin de turno, wake word, clasificador de conversación ambiental), STT (Cohere Transcribe 2.0 Nano y 2B, Whisper Large v3 Turbo y Tiny, Moonshine Streaming Medium), identificación de hablante (WeSpeaker ResNet34-LM y Nemotron-3 Diarization), TTS (OmniVoice, Qwen3-TTS-12Hz, Breeze-TTS-2, Kokoro-82M, Kale-TTS-1-Nano, Reverb-TTS) y procesado a 48 kHz (AP-BWE, Overtone, LavaSR-v2). Además incluye un códec Higgs-Audio-V2 y un modelo omni de 2B parámetros.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de alineación como RLHF o DPO para este repositorio. Las innovaciones técnicas que sí aparecen documentadas son de despliegue: cuantización GGUF para todos los componentes, ejecución sin Python, verificación de integridad mediante SHA-256, y la existencia de tiers de hardware que van desde aproximadamente 0,40 GiB en CPU hasta configuraciones de mastering de estudio. Algunos componentes declaran métricas de rendimiento notables, como Silero-VAD-v5 a 1.819x tiempo real, SAVA a 29,3x tiempo real en un núcleo de CPU, o LavaSR-v2 a 311x tiempo real en Vulkan.

## Capacidades

- Detección de actividad de voz (VAD) y detección de fin de turno con múltiples horizontes temporales.
- Extracción de hablante objetivo en solapamiento con latencia declarada de 24 ms.
- Wake word hands-free con cinco palabras de activación y consumo aproximado del 3 % de CPU.
- Clasificación de conversación ambiental (televisión, ruido de fondo) para evitar activaciones espurias.
- Transcripción de voz a texto (STT) con modelos de 14 idiomas y alternativas de 99 idiomas.
- Identificación de hablante mediante VoicePrint y diarización de hasta 8 hablantes con solapamiento.
- Síntesis de voz (TTS) con clonación zero-shot, Voice Design y control por instrucciones.
- Códec de audio de 24 kHz con vocoder DAC y clonador HuBERT.
- Mejora de ancho de banda y mastering de audio hasta 48 kHz.
- Modelo omni de 2B parámetros con operación full-duplex y TTFA declarado de 70,9 ms.
- Integración con el protocolo Wyoming, habitual en asistentes de voz locales como Home Assistant.
- Ejecución sin dependencias de Python mediante la CLI `llama-voice-cli`.

## Casos de uso

- Asistente de voz para domótica local: el pack `smart-home-pack` combina wake word, VAD, STT y TTS con integración Wyoming, de modo que el asistente puede ejecutarse íntegramente en un dispositivo doméstico sin enviar audio a la nube.
- Transcripción de reuniones con separación de hablantes: la combinación de Cohere Transcribe 2.0 y Nemotron-3 Diarization permite generar actas con etiquetas de hablante y manejar solapamientos de hasta 8 voces.
- Dictado en tiempo real en equipos de gama baja: el tier CPU con `cohere-transcribe-2.0-nano-q4_k.gguf` (273,4 MiB) y un rendimiento declarado de 78,7x tiempo real en CPU permite dictado continuo en portátiles sin GPU.
- Atención al cliente telefónica automatizada: el modelo omni full-duplex de 2B con TTFA de 70,9 ms está pensado para conversaciones bidireccionales de baja latencia, con detección de turno y barge-in.
- Producción de audiolibros y locuciones: Kokoro-82M (54 voces, 9 idiomas) o Qwen3-TTS-12Hz con control por instrucciones permiten generar narraciones con voces consistentes y marcas expresivas.
- Postproducción y restauración de audio: AP-BWE para reconstruir contenido de 8/16/24 kHz a 48 kHz sin siseo y Overtone o LavaSR-v2 para mastering y pulido en tiempo real.
- Pipelines de voz para edge computing: Kale-TTS-1-Nano (22,6 MiB, 118,5x tiempo real en CPU) y Whisper-Tiny (36,9 MiB) caben en dispositivos de 2 a 4 GB de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente métricas de rendimiento operativo (factor de tiempo real y tamaño de los ficheros), no evaluaciones de calidad como WER, MOS o EER, salvo la mención aislada de un 0,00 % de EER para el componente WeSpeaker-ResNet34-LM.

| Componente | Metrica declarada | Valor |
|---|---|---|
| Silero-VAD-v5-GGUF | Velocidad | 1.819x tiempo real |
| SAVA-GGUF | Velocidad en 1 núcleo de CPU | 29,3x tiempo real |
| Cohere-Transcribe-2.0-Nano-GGUF | Velocidad | 177x RT Vulkan / 79x RT CPU |
| Cohere-Transcribe-2.0-GGUF | Velocidad | 57,7x RT |
| Nemotron-3-Diarization-GGUF | Velocidad | 360,7x RT Vulkan / 140x RT CPU |
| Kokoro-82M-GGUF | Velocidad | 13,5x RT |
| Kale-TTS-1-Nano-GGUF | Velocidad | 118,5x RT en CPU |
| LavaSR-v2-GGUF | Velocidad | 311x RT Vulkan |
| EdgeIn-Omni-2B-GGUF | TTFA | 70,9 ms |
| Qwen3-TTS-12Hz-GGUF | TTFA | 512 ms |

## Requisitos de hardware

- El bundle completo ocupa 2,5 GB en disco, pero la model card recomienda descargar solo un tier mediante `llama-voice-cli --download <pack>`.
- Tier CPU mínimo: aproximadamente 0,40 GiB, con modelos como Silero-VAD-v5 (1,18 MiB), Kale-TTS-1-Nano (22,6 MiB) y Whisper-Tiny (36,9 MiB).
- Tier de transcripción por defecto: `cohere-transcribe-2.0-nano-q4_k.gguf` con 273,4 MiB; la variante `q5_0` ocupa 315,2 MiB.
- Componentes de limpieza, VAD y clasificación declaran 0 VRAM, es decir, ejecución íntegra en CPU.
- Modelos más grandes del catálogo, como Cohere Transcribe 2.0 (2B) o EdgeIn-Omni-2B, requieren GPU para operar con latencias bajas; no se especifican VRAM mínimas concretas.
- Aceleración: se mencionan explícitamente Vulkan y CPU; no se documenta soporte CUDA ni ROCm en la información disponible.
- Despliegue: `llama-voice.cpp` y su CLI `llama-voice-cli`; no se mencionan vLLM, llama.cpp estándar, Ollama ni TGI.
- Latencia y throughput: los factores de tiempo real y los TTFA de la tabla anterior son los únicos datos cuantitativos disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArifiLabs/llama-voice-gguf | 455,9M agregados en el bundle | No disponible | Métricas RT por componente | Apache-2.0 (repo); variable por componente | Hugging Face, GGUF |
| ArifiLabs/EdgeIn-Omni-2B-GGUF | 2B | No disponible | TTFA 70,9 ms | CC-BY-NC-SA | Hugging Face, GGUF |
| ArifiLabs/Cohere-Transcribe-2.0-GGUF | 2B | No disponible | 57,7x RT | Apache-2.0 | Hugging Face, GGUF |
| Whisper Large v3 Turbo (referencia externa) | No disponible | No disponible | No disponible | MIT | Hugging Face |

La comparativa directa con stacks de voz completos de otros proveedores no está disponible en la información proporcionada. La principal diferencia frente a alternativas como Whisper o Kokoro por separado es que este repositorio agrupa todas las etapas del pipeline de voz bajo un mismo formato GGUF y un único mecanismo de descarga.

## Limitaciones y advertencias

- El repositorio es un índice y bundle, no un modelo único: los 455,9M parámetros agregados no deben interpretarse como el tamaño de un solo modelo.
- Las licencias son heterogéneas por componente: Breeze-TTS-2 usa Breeze-NC, Reverb-TTS usa CC-BY-NC-4.0, EdgeIn-Omni-2B usa CC-BY-NC-SA y Higgs-Audio-V2-Codec usa Boson-Comm. Varios prohíben el uso comercial pese a que el repositorio contenedor sea Apache-2.0.
- No se declaran idiomas soportados a nivel de repositorio; hay que consultar cada componente individual.
- No hay benchmarks de calidad publicados (WER, MOS, EER) en la información disponible, solo métricas de velocidad.
- La fecha de creación del repositorio (diciembre de 2026) y la ausencia de likes sugieren un proyecto muy reciente; no hay evidencia de adopción en producción.
- El despliegue está atado a `llama-voice.cpp`; no se documenta compatibilidad con runtimes GGUF estándar como llama.cpp u Ollama.
- No se especifican requisitos de VRAM para los modelos de mayor tamaño, lo que dificulta planificar el hardware.
- Riesgo de alucinación y sesgos: no hay información disponible sobre evaluación de sesgos o tasas de error de transcripción.
- La dependencia de descargas verificadas por SHA-256 implica que cualquier alteración de los ficheros rompe la CLI; conviene fijar versiones en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ArifiLabs/llama-voice-gguf
- Motor llama-voice.cpp: https://github.com/ArifiLabs/llama-voice.cpp
- Colección completa de voz local GGUF: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4727
- Demo interactiva: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- EdgeIn-Omni-2B-GGUF: https://huggingface.co/ArifiLabs/EdgeIn-Omni-2B-GGUF
- Cohere-Transcribe-2.0-GGUF: https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-GGUF
- Kokoro-82M-GGUF: https://huggingface.co/ArifiLabs/Kokoro-82M-GGUF
- Nemotron-3-Diarization-GGUF: https://huggingface.co/ArifiLabs/Nemotron-3-Diarization-GGUF
