# ArifiLabs/llama-voice-gguf

## Resumen

`ArifiLabs/llama-voice-gguf` es un paquete de modelos GGUF preconvertidos y verificados por checksum para el runtime local de voz `llama-voice.cpp`, desarrollado por ArifiLabs. No se trata de un unico modelo de lenguaje, sino de una coleccion de 15 artefactos que cubren las distintas etapas de un pipeline de voz completo: reconocimiento automatico del habla (STT/ASR), sintesis de voz (TTS), mejora y denoising de senal, deteccion de actividad vocal (VAD), deteccion de palabra de activacion, identificacion de hablante y diarizacion.

El runtime subyacente es una implementacion pura en C++20 sobre `ggml`, sin dependencias de Python, que integra 14 motores de voz en un unico binario y expone interfaces HTTP compatible con OpenAI, WebSocket y el protocolo Wyoming de Home Assistant. El paquete esta disenado para despliegues locales en GPU o CPU, con presets de descarga que mapean cada fichero a un rol concreto.

La relevancia actual reside en la combinacion de licencias estrictamente permisivas (MIT y Apache-2.0) en todos los componentes, el enfoque "cero Python" y la posibilidad de ejecutar un asistente de voz completo en hardware de consumo, incluido un modo CPU-only para maquinas con 4-8 GB de RAM. El repo ocupa 2.5 GB y acumula 560 descargas desde su publicacion en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion heterogenea: Cohere Transcribe 2.0 (ASR transformer), Kokoro-82M (TTS), DPDFNet (denoising), Silero VAD (RNN), openWakeWord, WeSpeaker ResNet34 (speaker embedding), Whisper Tiny (ASR) |
| Parametros totales | 455.944.695 (suma agregada del repositorio, segun safetensors); por componente: Cohere Full ~2B, Cohere Nano no disponible, Kokoro-82M 82M, Whisper Tiny 39M, WeSpeaker ResNet34 ~6.3M |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K, Q5_0, Q8_0, F16 |
| Idiomas soportados | Cohere Transcribe: 14 idiomas; Kokoro: 9 idiomas (54 voces); Whisper Tiny: 99 idiomas |
| Licencia | Apache-2.0 (mayoria de componentes); MIT (Silero VAD, Whisper Tiny) |
| Formato de pesos | GGUF (con `SHA256SUMS.txt` para verificacion FIPS-180-4) |

## Arquitectura y entrenamiento

El paquete no define una arquitectura propia, sino que agrega modelos preentrenados de terceros convertidos a GGUF para su ejecucion sobre `ggml`. Los componentes principales son: `Cohere Transcribe 2.0` y su variante `2.0 Nano` para ASR (con marcas de tiempo de 10 ms y soporte de keyterms), `Kokoro-82M` para TTS multilingue con 54 voces en 9 idiomas, `DPDFNet` en cinco variantes para denoising de 16 kHz y 48 kHz, `Silero VAD v5` para deteccion de voz y barge-in, `openWakeWord` para deteccion en streaming de palabra de activacion, `WeSpeaker ResNet34-LM` para embeddings de hablante y diarizacion, y `Whisper Tiny` en tres cuantizaciones como ASR ultraligero de 99 idiomas.

No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si los modelos upstream emplearon RLHF o DPO. La innovacion tecnica destacable no esta en los pesos sino en el runtime: un unico binario C++20 que orquesta 14 motores, con verificacion criptografica de descargas, perfiles preconfigurados (`smart-home`, `smart-home-cpu`, `dictation`, `voice-chat`) y una consola web de voz embebida. El modo `voice-chat` permite conversacion full-duplex conectando a cualquier servidor local de `llama.cpp` mediante `--llm-url`.

## Capacidades

- Reconocimiento de voz (ASR/STT) con Cohere Transcribe 2.0 en variante Full (~2B, maxima precision) y Nano (Q5_0 y Q4_K, para GPU y CPU respectivamente).
- Transcripcion con marcas de tiempo de 10 ms y fusion de keyterms personalizados en el preset `dictation`.
- Soporte de 14 idiomas en Cohere Transcribe y 99 idiomas en Whisper Tiny.
- Sintesis de voz (TTS) multilingue con Kokoro-82M: 54 voces en 9 idiomas.
- Denoising de voz en 16 kHz y 48 kHz con DPDFNet, incluyendo modo "natural" para eliminar artefactos metalicos, con 0 VRAM.
- Deteccion de actividad vocal (VAD) neuronal y barge-in con Silero VAD v5.
- Deteccion de palabra de activacion en streaming con openWakeWord, integrada en el "Stage-2 Wake Shield" que combina deteccion acustica con verificacion por LLR del ASR.
- Identificacion de hablante, enrolamiento de voz y diarizacion con WeSpeaker ResNet34.
- Conversacion de voz full-duplex integrable con cualquier servidor local de `llama.cpp`.
- Interfaces de integracion: HTTP compatible con OpenAI, WebSocket y protocolo Wyoming de Home Assistant.
- Sin dependencias de Python en tiempo de ejecucion.

## Casos de uso

- Domotica y asistente de hogar: el preset `smart-home` combina Cohere Nano, Kokoro, DPDFNet8, Silero VAD, wake-word y speaker ID para construir un asistente local integrable en Home Assistant via Wyoming, sin enviar audio a la nube.
- Despliegue en hardware restringido: el preset `smart-home-cpu-pack` usa Cohere Nano Q4_K y esta pensado para maquinas CPU-only con 4-8 GB de RAM, lo que permite montar un asistente de voz en mini-PC o Raspberry Pi de gama alta.
- Dictado profesional con vocabulario tecnico: el preset `dictation` emplea Cohere Transcribe 2.0 Full (~2B) con fusion de keyterms y denoising a 48 kHz, adecuado para transcripcion de reuniones, entrevistas o notas medicas donde la precision terminologica es critica.
- Limpieza de audio en produccion: `dpdfnet8-48khz-hr` permite eliminar ruido de fondo de grabaciones a 48 kHz con 0 VRAM, util para postproduccion de podcast, limpieza de llamadas o preprocesado antes de ASR.
- Conversacion de voz en tiempo real con LLM local: el perfil `voice-chat` conecta el pipeline de voz a un servidor `llama.cpp` local, habilitando un asistente conversacional full-duplex completamente offline.
- Biometria de voz y diarizacion: WeSpeaker ResNet34 permite identificar y separar hablantes en una reunion o verificar la identidad de un usuario antes de ejecutar comandos sensibles.
- Preprocesado para pipelines de ASR en entornos ruidosos: los denoisers DPDFNet (desde 2.4 MiB, hasta 184x tiempo real) pueden insertarse antes del reconocedor para reducir la tasa de error en cocina, coche o espacios publicos.
- Integracion en aplicaciones de escritorio o embebidas: al no requerir Python, el binario puede distribuirse como dependencia unica en apps de escritorio, kioscos o dispositivos empotrados.

## Benchmarks y rendimiento

La model card solo aporta una metrica de calidad y varias de velocidad relativas, sin comparaciones con modelos de referencia. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER absoluto por idioma) en la informacion disponible.

| Metrica reportada | Valor |
|---|---|
| WER de Cohere Nano Q4_K en CPU | 7.0 % |
| Aceleracion de Cohere Nano Q4_K en CPU AVX-512 | +32 % frente a la variante de referencia |
| Throughput DPDFNet baseline 16 kHz | 184x tiempo real |
| Throughput DPDFNet2 16 kHz | 76x tiempo real |
| Throughput DPDFNet2 48 kHz HR | 35x tiempo real |
| Throughput DPDFNet8 48 kHz HR | 15x tiempo real |
| VRAM de los denoisers DPDFNet | 0 VRAM |

## Requisitos de hardware

- VRAM estimada: los denoisers, VAD, wake-word y speaker ID funcionan con 0 VRAM (CPU). El ASR Cohere Nano Q5_0 (315 MiB) y Kokoro F16 (216 MiB) caben holgadamente en cualquier GPU de consumo. Cohere Full Q5_0 (1.43 GiB) requiere al menos ~2 GB de VRAM libre para inferencia comoda.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA (RTX 3060 en adelante) para los presets con GPU; para Cohere Full, RTX 4090, A100 o H100 no son necesarias pero ofrecen mayor margen de concurrencia.
- Cabe en GPU de consumo: si, en todas las variantes; el paquete completo esta disenado para ejecutarse en hardware de gama media y baja.
- Modo CPU-only: soportado explicitamente mediante `smart-home-cpu-pack` para maquinas con 4-8 GB de RAM; Cohere Nano Q4_K es la variante recomendada en este escenario.
- Opciones de despliegue: el runtime propio `llama-voice-server` con perfiles (`smart-home`, `smart-home-cpu`, `dictation`, `voice-chat`); integracion con `llama.cpp` para el LLM conversacional; exposicion via HTTP compatible con OpenAI, WebSocket y Wyoming (Home Assistant). No se menciona soporte nativo de vLLM, TGI, Ollama o llama.cpp directo para estos pesos, ya que el formato GGUF esta adaptado al runtime `llama-voice.cpp`.
- Latencia y throughput: solo se publican cifras relativas de los denoisers (15x-184x tiempo real); no hay datos de latencia de ASR ni TTS.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| ArifiLabs/llama-voice-gguf | 455.9M agregados (componente mayor ~2B) | No disponible | 14 (ASR) / 9 (TTS) / 99 (Whisper) | Apache-2.0 + MIT | Paquete de voz completo en GGUF para runtime C++ |
| whisper.cpp (ggml-org) | 39M-1.5B segun variante | No disponible | 99 | MIT | Runtime C++ de ASR Whisper |
| Coqui TTS / XTTS v2 | ~470M | No disponible | 17 | Coqui Public Model License (no comercial) | TTS multilingue con clonacion |
| Piper (rhasspy) | ~5M-60M por voz | No disponible | Decenas | MIT / GPL segun voz | TTS ligero para dispositivos embebidos |
| Silero VAD (standalone) | ~1M | No aplica | No aplica | MIT | VAD neuronal |

La propuesta de ArifiLabs se diferencia de whisper.cpp o Piper en que agrupa ASR, TTS, denoising, VAD, wake-word y biometria en un unico paquete con runtime comun y licencias homogeneas permisivas. Frente a XTTS v2, la ventaja es la licencia Apache-2.0/MIT sin restricciones comerciales, aunque no se documentan capacidades de clonacion de voz.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre ni razona; es un conjunto de componentes de voz. Para la parte conversacional requiere un LLM externo (por ejemplo, un servidor `llama.cpp`).
- No se publican resultados de benchmarks estandar ni WER por idioma mas alla del 7.0 % de Cohere Nano Q4_K en CPU; la evaluacion de calidad queda a cargo del usuario.
- Sesgos conocidos: no documentados en la model card. Los modelos upstream (Whisper, Cohere, Kokoro, WeSpeaker) pueden heredar sesgos acusticos y de hablante (acento, genero, edad) no auditados aqui.
- Riesgo de alucinacion en ASR: los modelos de transcripcion pueden generar texto plausible en segmentos ruidosos o silenciosos; se recomienda combinar con VAD para mitigarlo.
- Limitaciones de contexto: no se especifica la ventana de contexto de los modelos de ASR ni la longitud maxima de audio procesable por fichero.
- Dependencia del runtime propietario: aunque los pesos son GGUF, estan pensados para `llama-voice.cpp`; su uso con otros motores (llama.cpp, Ollama, vLLM) no esta garantizado.
- Licencia: Apache-2.0 y MIT permiten uso comercial sin restricciones adicionales, pero conviene verificar la licencia de cada componente upstream (todas listadas como permisivas en la model card).
- Verificacion de integridad: se debe comprobar `SHA256SUMS.txt` tras la descarga para descartar corrupcion o manipulacion.
- Fecha de publicacion futura (diciembre de 2026) y solo 560 descargas: ecosistema joven, poca validacion independiente y posible inestabilidad de la API del runtime.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/llama-voice-gguf
- Repositorio GitHub: https://github.com/ArifiLabs/llama-voice.cpp
- Guia de recetas y hardware: https://github.com/ArifiLabs/llama-voice.cpp/blob/main/docs/RECIPES.md
- Product hub: https://arifilabs.com/llama-voice-cpp/
- Cohere Transcribe 2.0: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Cohere Transcribe 2.0 Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- DPDFNet: https://github.com/Ceva-IP/DPDFNet
- Silero VAD: https://github.com/snakers4/silero-vad
- openWakeWord: https://github.com/dscripka/openWakeWord
- WeSpeaker: https://github.com/wenet-e2e/wespeaker
- OpenAI Whisper: https://github.com/openai/whisper
