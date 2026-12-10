# angeloarifi/llama-voice-gguf

## Resumen

llama-voice-gguf es un paquete de pesos GGUF preconvertidos para ArifiLabs/llama-voice.cpp, un runtime de voz local escrito en C++20 sobre ggml. No se trata de un modelo unico, sino de una coleccion de 15 ficheros que cubren las funciones de un pipeline de voz completo: reconocimiento de habla (STT/ASR), sintesis de voz (TTS), mejora y denoising de senal, deteccion de actividad vocal (VAD), deteccion de palabra de activacion (wake-word) y biometria de hablante con diarizacion. El objetivo es ofrecer un stack de voz integro sin dependencias de Python, ejecutable tanto en GPU como en CPU.

Los componentes principales son Cohere Transcribe 2.0 y 2.0 Nano para transcripcion (14 idiomas, timestamps de 10 ms), Kokoro-82M para TTS multilingue (54 voces en 9 idiomas), DPDFNet en varias variantes para denoising de 16 kHz y 48 kHz, Silero VAD v5, openWakeWord y WeSpeaker ResNet34-LM para identificacion de hablante. El total de parametros safetensors declarado es de 455.944.695, aunque esa cifra corresponde a la suma agregada del paquete y no a un unico modelo.

La relevancia actual reside en la posibilidad de desplegar un asistente de voz completo en local, con licencias permisivas (MIT y Apache-2.0), verificacion de integridad SHA-256 y presets de descarga integrados en el CLI. El repo ocupa 2,5 GB y esta pensado para escenarios de hogar inteligente, dictado, chat de voz full-duplex y limpieza de audio de estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete multi-modelo: Cohere Transcribe 2.0 (STT), Kokoro-82M (TTS), DPDFNet (denoising), Silero VAD v5, openWakeWord, WeSpeaker ResNet34-LM, Whisper Tiny |
| Parametros totales | 455.944.695 (suma agregada del paquete, no un unico modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K, Q5_0, Q8_0, F16 |
| Idiomas soportados | STT Cohere: 14 idiomas; Whisper Tiny: 99 idiomas; TTS Kokoro: 9 idiomas |
| Licencia | Apache-2.0 (mayoria de componentes); MIT (Silero VAD, Whisper) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El paquete no define una arquitectura propia: agrupa pesos ya entrenados por terceros y convertidos a GGUF para el runtime llama-voice.cpp, basado en ggml. Cada componente conserva su arquitectura original: Cohere Transcribe 2.0 y 2.0 Nano para ASR, Kokoro-82M para TTS, DPDFNet para mejora de senal, Silero VAD v5 como detector neuronal, openWakeWord para wake-word en streaming y WeSpeaker ResNet34-LM para embeddings de hablante. Whisper Tiny se incluye como alternativa STT ultraligera de 99 idiomas.

No se dispone de informacion sobre volumen de tokens, composicion del dataset ni procesos de RLHF/DPO en la informacion proporcionada. La innovacion tecnica destacable es la integracion de 14 motores en un unico runtime C++20 sin Python, con verificacion FIPS-180-4 SHA-256 de cada fichero y presets de descarga (`smart-home-pack`, `smart-home-cpu-pack`, `dictation-pack`, `starter-pack`) que seleccionan combinaciones coherentes de modelos segun el hardware y el caso de uso.

## Capacidades

- Reconocimiento de habla (STT/ASR) con Cohere Transcribe 2.0 (full y nano) y Whisper Tiny.
- Timestamps de 10 ms en la salida de Cohere Transcribe.
- Fusion de keyterms personalizados en el modo dictado.
- Sintesis de voz (TTS) multilingue con Kokoro-82M: 54 voces en 9 idiomas.
- Denoising de voz a 16 kHz y 48 kHz con DPDFNet en varias calidades (hasta 184x tiempo real en la variante ultraligera).
- Deteccion de actividad vocal (VAD) neuronal y barge-in con Silero VAD v5.
- Deteccion de palabra de activacion en streaming con openWakeWord y Stage-2 Wake Shield multifactor.
- Biometria de hablante, enrollment de voz y diarizacion con WeSpeaker ResNet34-LM.
- Chat de voz full-duplex integrable con cualquier servidor local llama.cpp mediante `--llm-url`.
- Servidor HTTP/WS compatible con OpenAI y con Home Assistant Wyoming.
- Consola web de voz embebida.

## Casos de uso

- Hogar inteligente con Home Assistant: el preset `smart-home-pack` combina Cohere Nano, Kokoro, DPDFNet8, Silero VAD, wake-word y speaker ID para construir un asistente de voz local que responde por Wyoming sin enviar audio a la nube.
- Despliegue en hardware limitado: el preset `smart-home-cpu-pack` usa Cohere Nano en Q4_K (273 MiB) y funciona en maquinas de 4-8 GB de RAM sin GPU, con una mejora de velocidad del 32 % en CPU con AVX-512.
- Dictado de alta precision: el preset `dictation-pack` con Cohere Transcribe 2.0 Full (1,43 GiB) y denoising de 48 kHz permite transcribir reuniones o notas de voz con keyterms personalizados y timestamps de 10 ms.
- Chat de voz full-duplex: combinando el preset `smart-home-pack` con un servidor llama.cpp local (`--llm-url`), se obtiene un asistente conversacional por voz completamente offline con turnos fluidos y barge-in mediante Silero VAD.
- Limpieza de audio de estudio: el comando `--denoise` con `dpdfnet8-48khz-hr` procesa grabaciones ruidosas a 48 kHz con calidad de estudio y 0 VRAM, util para podcasting o postproduccion.
- Diarizacion de reuniones: WeSpeaker ResNet34-LM permite separar hablantes en una transcripcion, util para actas automaticas o analisis de entrevistas.
- Deteccion de palabra de activacion en dispositivos embebidos: openWakeWord (4,7 MiB, 0 VRAM) habilita wake-word en streaming en Raspberry Pi o similares.
- Preprocesado para pipelines ASR: DPDFNet2 (2,8 MiB, 76x tiempo real) reduce ruido de fondo antes de la transcripcion, mejorando el WER en entornos con cocina o ruido domestico.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la model card son de velocidad y WER parciales:

| Metrica | Valor |
|---|---|
| Cohere Nano Q4_K en CPU AVX-512 | +32 % mas rapido que Q5_0 |
| WER Cohere Nano Q4_K | 7,0 % |
| DPDFNet baseline (16 kHz) | 184x tiempo real |
| DPDFNet2 (16 kHz) | 76x tiempo real |
| DPDFNet2 48 kHz HR | 35x tiempo real |
| DPDFNet8 48 kHz HR | 15x tiempo real |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el paquete no es un LLM de proposito general.

## Requisitos de hardware

- VRAM: los modelos de denoising, VAD y wake-word declaran 0 VRAM (ejecucion en CPU). Cohere Nano Q5_0 (315 MiB) y Q4_K (273 MiB) caben en cualquier GPU consumer. Cohere Full Q5_0 (1,43 GiB) requiere al menos 2 GB de VRAM libre. Kokoro-82M F16 (216 MiB) es trivial en GPU.
- GPU recomendadas: cualquier GPU con soporte CUDA o Metal; no se requieren A100/H100. Una RTX 4090 o incluso una GPU integrada moderna es suficiente para el paquete completo.
- Consumer GPU: si, cabe en cualquier GPU consumer (GTX 1060 en adelante) e incluso en CPU-only con 4-8 GB de RAM usando `smart-home-cpu-pack`.
- Opciones de despliegue: llama-voice-server (HTTP/WS compatible OpenAI), Home Assistant Wyoming, CLI `llama-voice-cli`, integracion con cualquier servidor llama.cpp via `--llm-url`.
- Latencia y throughput: DPDFNet baseline alcanza 184x tiempo real en CPU; DPDFNet2 76x; las variantes de 48 kHz bajan a 15-35x. No se publican cifras de latencia para STT/TTS.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llama-voice-gguf (este) | Paquete voz multi-motor | 455,9 M agregados | no disponible | Apache-2.0 / MIT | GGUF, runtime C++ |
| whisper.cpp | Runtime STT | segun modelo Whisper | 30 s audio | MIT | C++, GGUF |
| Coqui TTS | Framework TTS | variable | no aplica | MPL-2.0 | Python |
| sherpa-onnx | Runtime voz multi-motor | variable | no disponible | Apache-2.0 | C++/ONNX |

La ventaja diferencial de llama-voice-gguf frente a whisper.cpp o sherpa-onnx es la integracion de TTS, STT, denoising, VAD, wake-word y diarizacion en un unico runtime con presets y verificacion de integridad. Frente a Coqui TTS, elimina la dependencia de Python y anade el resto de motores.

## Limitaciones y advertencias

- El paquete agrega modelos de terceros; la calidad final depende de cada componente y de su cuantizacion.
- Cohere Transcribe cubre 14 idiomas; fuera de ese conjunto hay que recurrir a Whisper Tiny, con menor precision.
- El WER de 7,0 % corresponde a Cohere Nano Q4_K; en entornos ruidosos o acentos no representados puede degradarse.
- No es un LLM: no genera texto libre ni razona; el chat de voz requiere un servidor llama.cpp externo.
- La cifra de 455,9 M parametros es agregada y puede inducir a error si se interpreta como un unico modelo.
- Licencias permisivas (Apache-2.0, MIT) permiten uso comercial, pero conviene verificar la atribucion de cada componente upstream.
- No se publican datos de sesgo, alucinacion ni evaluacion multilingual en la informacion disponible.
- El repo tiene 0 likes y 636 descargas en el momento de la consulta: ecosistema pequeno, soporte comunitario limitado.

## Enlaces

- Hugging Face: https://huggingface.co/angeloarifi/llama-voice-gguf
- GitHub del runtime: https://github.com/ArifiLabs/llama-voice.cpp
- Recetas y guia de hardware: https://github.com/ArifiLabs/llama-voice.cpp/blob/main/docs/RECIPES.md
- Product hub: https://arifilabs.com/llama-voice-cpp/
- Cohere Transcribe 2.0: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Cohere Transcribe 2.0 Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- DPDFNet: https://github.com/Ceva-IP/DPDFNet
- Silero VAD: https://github.com/snakers4/silero-vad
- openWakeWord: https://github.com/dscripka/openWakeWord
- WeSpeaker: https://github.com/wenet-e2e/wespeaker
- OpenAI Whisper: https://github.com/openai/whisper
