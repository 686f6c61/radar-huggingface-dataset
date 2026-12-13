# angeloarifi/llama-voice-gguf

## Resumen

`angeloarifi/llama-voice-gguf` es un paquete de descarga (bundle pack) en formato GGUF que reúne los pesos de los motores de voz que alimentan la herramienta de linea de comandos `llama-voice-cli --download <pack>` del proyecto [ArifiLabs/llama-voice.cpp](https://github.com/ArifiLabs/llama-voice.cpp). No se trata de un modelo de lenguaje generativo al uso, sino de una coleccion empaquetada de 17 motores neuronales de voz implementados en C++20 sobre `ggml`, mas 5 etapas DSP que no consumen VRAM, distribuidos en un unico binario de aproximadamente 3,5 MB sin dependencia de Python en la ruta critica.

El paquete cubre el pipeline completo de voz: sintesis de voz (TTS) con OmniVoice y Kokoro-82M, reconocimiento automatico del habla (ASR/STT) con Cohere Transcribe 2.0 y Whisper Tiny, restauracion de audio con LavaSR v2, deteccion de actividad de voz con Silero VAD v5, deteccion de palabra de activacion con openWakeWord, identificacion y diarizacion de hablante con WeSpeaker ResNet34-LM, reduccion de ruido con DPDFNet y gestion de turnos en duplex completo con Srota-Turn. El pipeline declarado es `audio-to-audio`, y la libreria es `gguf`.

Su relevancia actual radica en que ofrece una via de despliegue local, sin Python y con huella de memoria muy contenida, para un stack de voz completo. El autor reporta cifras medidas con `fdinfo` de Linux: unos 0,40 GiB en modo CPU puro, 0,78 GiB en iGPU de estudio y 1,05 GiB en reposo en un hub de domotica con 48 GB de RAM. Los parametros totales reportados en el repositorio (455.944.695) corresponden al conjunto de pesos empaquetados, no a un unico modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion de motores neuronales de voz en C++20 sobre `ggml` (TTS, ASR, VAD, diarizacion, denoising, turn-taking); no es un transformer unico |
| Parametros totales | 455.944.695 (conjunto de pesos del paquete) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto de texto) |
| Tipos de cuantizacion | GGUF con cuantizaciones por componente: Q5_0 (OmniVoice, Whisper Tiny), Q8_0 (LavaSR v2, DPDFNet), Q4_K (Cohere Transcribe 2.0 Nano) |
| Idiomas soportados | en, ar, ro, bs, hr, sr, es, fr, de, it, pt, zh, ja, ko (segun tags); OmniVoice declara 600+ idiomas |
| Licencia | Apache-2.0 (Silero VAD v5 y Whisper Tiny son MIT) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado de forma unificada, sino un bundle de pesos para el motor `llama-voice.cpp`, que integra 17 motores neuronales de voz en C++20 sobre `ggml` y 5 etapas de procesamiento digital de senal (DSP) que no consumen VRAM. Cada componente mantiene su propia arquitectura de origen: OmniVoice (613M) para TTS con soporte de instrucciones, Kokoro-82M para TTS multilingue con 54 voces, Cohere Transcribe 2.0 (2B) y su variante Nano para ASR, Whisper Tiny como respaldo de 99 idiomas, LavaSR v2 (14M) para restauracion a 48 kHz, WeSpeaker ResNet34-LM para embeddings de hablante, Silero VAD v5 para actividad de voz, openWakeWord para palabra de activacion, DPDFNet para reduccion de ruido y Srota-Turn para gestion de turnos en duplex completo.

El autor no detalla en la model card los datos de entrenamiento, el numero de tokens ni si hubo RLHF o DPO para cada componente; esa informacion corresponde a los repositorios dedicados de cada modelo. La innovacion tecnica destacable es el empaquetado: un unico binario de aproximadamente 3,5 MB, sin Python en la ruta critica, con carga perezosa de componentes (OmniVoice Q5_0 y Whisper Turbo despiertan en 178 ms y consumen 0 MiB en reposo) y un modo `--idle-sleep-s` que reduce la huella a unos 0,20 GiB.

## Capacidades

- Sintesis de voz (TTS) multilingue con OmniVoice (600+ idiomas, soporte de etiquetas `[instruct]` para control de emocion y estilo) y Kokoro-82M (54 voces, 9 idiomas).
- Reconocimiento automatico del habla (ASR/STT) con Cohere Transcribe 2.0 (2B, maxima precision, 14 idiomas) y Cohere Transcribe 2.0 Nano (edge y batch).
- Respaldo ASR multilingue con Whisper Tiny (99 idiomas).
- Restauracion y mejora de audio a 48 kHz con LavaSR v2.
- Deteccion de actividad de voz (VAD) con Silero VAD v5, incluyendo Smart-EOS y barge-in.
- Deteccion de palabra de activacion 24/7 con openWakeWord (bundle de 5 wake words).
- Identificacion de hablante y diarizacion con WeSpeaker ResNet34-LM (Speaker Person Cards).
- Reduccion de ruido con DPDFNet (5 modelos Q8_0 a 16/48 kHz, Natural Mode v3).
- Gestion de turnos en duplex completo con Srota-Turn (turn-taking).
- Pipeline audio-a-audio completo: entrada de audio, transcripcion, razonamiento externo opcional y salida de voz.
- Ejecucion en CPU pura o con aceleracion Vulkan; sin dependencia de Python en la ruta critica.

## Casos de uso

- Asistente de voz local en mini-PC: el pipeline completo cabe en unos 0,40 GiB en CPU pura, lo que permite desplegar un asistente de voz en un mini-PC de 8 GB sin GPU y sin conexion a la nube.
- Hub de domotica siempre activo: con 1,05 GiB en reposo en un equipo de 48 GB y carga perezosa de los modelos pesados, el sistema puede mantener VAD y wake word activos de forma continua y despertar el TTS solo cuando se necesita.
- Transcripcion por lotes de reuniones: Cohere Transcribe 2.0 ofrece 57,7x de tiempo real en Vulkan y un WER del 6,5%, adecuado para procesar grabaciones de forma local y con diarizacion de hablantes mediante WeSpeaker.
- Subtitulado y actas con identificacion de hablantes: la combinacion de ASR y diarizacion permite generar transcripciones etiquetadas por hablante en entornos de videoconferencia.
- Limpieza de audio para podcast o grabaciones de campo: LavaSR v2 restaura a 48 kHz y DPDFNet reduce ruido; ambas etapas corren con 0 MiB de VRAM en CPU.
- Agentes conversacionales con turn-taking natural: Srota-Turn gestiona la alternancia de turnos en duplex completo (0,894 AUC en TurnBench v2, 8,35 ms por tick), lo que permite interrupciones y barge-in fluidos.
- Generacion de audiolibros y locuciones: OmniVoice con etiquetas `[instruct]` y Kokoro con 54 voces permiten producir narraciones en multiples idiomas y estilos de forma local.
- Kioscos y dispositivos de activacion por voz: openWakeWord con 5 wake words y rechazo de falsos positivos (0 de 81 en clips de TV) habilita activacion por voz en entornos con ruido.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a los repositorios dedicados de cada componente:

| Componente | Metrica | Valor |
|---|---|---|
| OmniVoice (613M) | Tamano Q5_0 | 413,5 MiB |
| OmniVoice (613M) | Tiempo real Vulkan | 4,52x |
| OmniVoice (613M) | TTFA clausula 1 | 436 ms |
| LavaSR v2 (14M) | Tamano Q8_0 | 14,95 MiB |
| LavaSR v2 (14M) | Tiempo real Vulkan / CPU | 310,9x / 153,8x |
| Srota-Turn | TurnBench v2 AUC | 0,894 (#1 open-weight) |
| Srota-Turn | Latencia por tick | 8,35 ms |
| Cohere Transcribe 2.0 Nano | Tiempo real batch Vulkan / CPU | 177,4x / 78,7x |
| Cohere Transcribe 2.0 Nano | Tamano Q4_K | 273 MiB |
| Cohere Transcribe 2.0 (2B) | Tiempo real batch Vulkan | 57,7x |
| Cohere Transcribe 2.0 (2B) | WER / error en nombres | 6,5% / 3,4% |
| Cohere Transcribe 2.0 (2B) | Alineacion | 10 ms |
| Kokoro-82M | Tiempo real | 13,5x |
| Kokoro-82M | Carga perezosa | 160 ms |
| DPDFNet | DNSMOS Natural Mode v3 | 3,28 |
| WeSpeaker ResNet34-LM | Tamano | 12,7 MiB |
| WeSpeaker ResNet34-LM | Tiempo real diarizacion | 37,3x |
| Silero VAD v5 | Tamano / tiempo real | 1,18 MiB / 1.819x |
| openWakeWord | Bundle 5 wake words | 4,71 MiB |
| Whisper Tiny | Tamano Q5_0 | 36,9 MiB |

## Requisitos de hardware

- Huella en CPU pura: aproximadamente 0,40 GiB en total, con 0 MiB de VRAM; cabe en un portatil o mini-PC de 8 GB.
- Huella en iGPU de estudio: aproximadamente 0,78 GiB, reducible a unos 0,20 GiB con `--idle-sleep-s`.
- Huella en reposo en hub siempre activo (48 GB, Radeon 780M): 1,05 GiB en total (202,5 MiB de CPU y 870,6 MiB de GPU).
- GPU recomendadas: el autor reporta pruebas con Vulkan en Radeon 780M; no se especifican requisitos para A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: si, el diseno esta orientado a iGPU y mini-PC; no se detallan requisitos para GPUs dedicadas de gama alta.
- Opciones de despliegue: binario `llama-voice.cpp` (C++20 sobre `ggml`), CLI `llama-voice-cli --download <pack>`, aceleracion Vulkan o CPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los valores por componente figuran en la tabla de benchmarks (por ejemplo, 436 ms de TTFA en OmniVoice, 8,35 ms por tick en Srota-Turn, 178 ms de despertar en carga perezosa).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `angeloarifi/llama-voice-gguf` (este bundle) | Suite de voz completa (TTS, ASR, VAD, diarizacion) | 455,9M en conjunto | No aplica | Apache-2.0 | GGUF para `llama-voice.cpp` |
| `ArifiLabs/OmniVoice-GGUF` | TTS multilingue | 613M | No aplica | Apache-2.0 | GGUF |
| `ArifiLabs/Cohere-Transcribe-2.0-GGUF` | ASR de maxima precision | 2B | No aplica | Apache-2.0 | GGUF |
| `ArifiLabs/Kokoro-82M-GGUF` | TTS multilingue | 82M | No aplica | Apache-2.0 | GGUF |

No se dispone de datos comparativos frente a suites de voz de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio es un bundle de descarga, no un modelo unico: las metricas de rendimiento y los datos de entrenamiento deben consultarse en cada repositorio dedicado.
- Los parametros totales reportados (455,9M) agregan pesos de componentes heterogeneos; no deben interpretarse como el tamano de un unico modelo.
- La model card no detalla sesgos, tasas de alucinacion ni limitaciones por idioma de cada componente; esa informacion no esta disponible en este repositorio.
- El rendimiento medido se ha realizado principalmente con Vulkan en hardware concreto (Radeon 780M, mini-PC); los valores pueden no trasladarse a otras GPUs.
- Algunos componentes tienen licencia MIT (Silero VAD v5, Whisper Tiny) y otros Apache-2.0; conviene verificar la licencia de cada componente antes de un uso comercial.
- El ecosistema esta atado a `llama-voice.cpp`; no se documenta compatibilidad con otros runners (llama.cpp, vLLM, Ollama, TGI).
- El repositorio registra 0 likes y 1.117 descargas en el momento de la consulta, lo que sugiere una adopcion aun limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/angeloarifi/llama-voice-gguf
- Motor en GitHub: https://github.com/ArifiLabs/llama-voice.cpp
- Product hub y laboratorio A/B: https://arifilabs.com/llama-voice-cpp/
- Nota de la version v0.6.0: https://arifilabs.com/news/llamavoice-v0-6-0/
- Coleccion de repositorios GGUF de voz: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Demo interactiva: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- OmniVoice GGUF: https://huggingface.co/ArifiLabs/OmniVoice-GGUF
- LavaSR v2 GGUF: https://huggingface.co/ArifiLabs/LavaSR-v2-GGUF
- Srota-Turn GGUF: https://huggingface.co/ArifiLabs/Srota-Turn-GGUF
- Cohere Transcribe 2.0 Nano GGUF: https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-Nano-GGUF
- Cohere Transcribe 2.0 GGUF: https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-GGUF
- Kokoro-82M GGUF: https://huggingface.co/ArifiLabs/Kokoro-82M-GGUF
- DPDFNet GGUF: https://huggingface.co/ArifiLabs/DPDFNet-GGUF
- WeSpeaker ResNet34-LM GGUF: https://huggingface.co/ArifiLabs/WeSpeaker-ResNet34-LM-GGUF
- Silero VAD v5 GGUF: https://huggingface.co/ArifiLabs/Silero-VAD-v5-GGUF
- openWakeWord GGUF: https://huggingface.co/ArifiLabs/openWakeWord-GGUF
- Whisper Tiny GGUF: https://huggingface.co/ArifiLabs/Whisper-Tiny-GGUF
