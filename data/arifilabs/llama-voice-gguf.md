# ArifiLabs/llama-voice-gguf

## Resumen

llama-voice-gguf es un paquete de descarga en formato GGUF que sirve de soporte al motor de inferencia llama-voice.cpp, desarrollado por ArifiLabs. No se trata de un modelo de lenguaje único, sino de un bundle que agrupa los pesos de 17 motores neuronales de voz nativos en C++20 con ggml, mas 5 etapas DSP de consumo practicamente nulo, todo empaquetado para descargarse con un solo comando mediante `llama-voice-cli --download <pack>`. El objetivo es ofrecer un pipeline de audio-audio completamente local, sin Python en la ruta critica y con un binario de unos 3,5 MB.

El repositorio integra tareas muy distintas dentro del procesamiento de voz: sintesis de voz (TTS), reconocimiento automatico del habla (STT/ASR), restauracion de senal a 48 kHz, deteccion de turno de palabra en duplex completo, identificacion y diarizacion de hablantes, deteccion de actividad de voz (VAD), deteccion de palabra de activacion (wake word) y transcripcion multilingue de respaldo. Cada componente mantiene su propio repositorio dedicado en la coleccion de ArifiLabs, con sus propias tarjetas de benchmarks y sumas SHA-256.

Su relevancia radica en el enfoque de despliegue: el paquete esta pensado para ejecutarse en hardware modesto, desde portatiles de 8 GB sin GPU hasta mini-PC con iGPU o hubs de domotica de 48 GB, con un consumo de memoria medido y declarado de forma explicita. La licencia Apache-2.0 y la disponibilidad de pesos en GGUF facilitan su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de 17 motores neuronales nativos en C++20 + ggml, mas 5 etapas DSP; no es un transformer unico |
| Parametros totales | 455.944.695 (dato de safetensors del repo); el bundle completo ocupa 2,5 GB |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con variantes Q4_K, Q5_0 y Q8_0 segun componente |
| Idiomas soportados | en, ar, ro, bs, hr, sr, es, fr, de, it, pt, zh, ja, ko (segun tags); cobertura adicional de 600+ idiomas en OmniVoice y 99 idiomas en el fallback Whisper Tiny |
| Licencia | Apache-2.0 (algunos componentes del bundle son MIT, como Silero VAD v5 y Whisper Tiny) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El paquete no corresponde a un unico modelo entrenado de forma monolotica, sino a una coleccion de motores especializados que comparten el runtime llama-voice.cpp. Entre los componentes destacados figuran k2-fsa OmniVoice (613M parametros, TTS con soporte de mas de 600 idiomas e instrucciones `[instruct]`), LavaSR v2 (14M, restaurador de voz a 48 kHz), Srota-Turn (deteccion de turno de palabra en duplex completo), Cohere Transcribe 2.0 Nano y Cohere Transcribe 2.0 de 2B (STT), Kokoro-82M (TTS multilingue con 54 voces y 9 idiomas), Ceva-IP DPDFNet (reductor de ruido), WeSpeaker ResNet34-LM (identificacion y diarizacion de hablantes), Silero VAD v5, openWakeWord y Whisper Tiny como respaldo de 99 idiomas.

La innovacion tecnica principal es el propio motor: inferencia nativa en C++20 sobre ggml, sin dependencias de Python en la ruta caliente, con carga perezosa de modelos (OmniVoice Q5_0 y Whisper Turbo despiertan en 178 ms partiendo de 0 MiB en reposo) y modos de ahorro energetico (`--idle-sleep-s` reduce el consumo a unos 0,20 GiB). No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion de datasets ni si se aplicaron tecnicas de RLHF o DPO en los componentes individuales.

## Capacidades

- Sintesis de voz multilingue con OmniVoice (600+ idiomas, control por instrucciones) y Kokoro-82M (54 voces, 9 idiomas).
- Reconocimiento automatico del habla con Cohere Transcribe 2.0 Nano (14 idiomas) y Cohere Transcribe 2.0 de 2B (mayor precision).
- Transcripcion de respaldo en 99 idiomas mediante Whisper Tiny.
- Restauracion y mejora de senal de voz a 48 kHz con LavaSR v2.
- Deteccion de turno de palabra en conversaciones de duplex completo con Srota-Turn.
- Identificacion de hablante y diarizacion con WeSpeaker ResNet34-LM.
- Deteccion de actividad de voz (VAD) con Silero VAD v5, incluyendo Smart-EOS y barge-in.
- Deteccion de palabra de activacion 24/7 con openWakeWord (bundle de 5 wake words).
- Reduccion de ruido con Ceva-IP DPDFNet en modo Natural Mode v3.
- Pipeline completo de audio a audio ejecutable de forma local y sin conexion.
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso en la informacion disponible, ya que no es un modelo de lenguaje generativo de proposito general.

## Casos de uso

- Asistentes de voz locales en domotica: el bundle permite mantener un hub siempre activo con 1,05 GiB de memoria total en reposo (202,5 MiB de CPU y 870,6 MiB de GPU) en un SER7 con Radeon 780M, combinando wake word, VAD y STT para activar rutinas del hogar sin enviar audio a la nube.
- Transcripcion de reuniones y actas: Cohere Transcribe 2.0 de 2B ofrece un 6,5 % de WER y un 3,4 % de error en nombres propios, con diarizacion mediante WeSpeaker para separar interlocutores y generar actas etiquetadas por hablante.
- Subtitulado y doblaje de contenido audiovisual: la combinacion de STT multilingue, TTS con OmniVoice y restauracion a 48 kHz de LavaSR permite generar pistas dobladas o subtitulos con calidad de emision en local.
- Atencion al cliente telefonica automatizada: Srota-Turn aporta deteccion de turno de palabra con 0,894 de AUC en TurnBench v2 y 8,35 ms por tick, lo que habilita conversaciones fluidas con barge-in y sin solapamientos.
- Procesamiento por lotes en servidores sin GPU: Cohere Transcribe 2.0 Nano alcanza 78,7x de tiempo real en CPU y 177,4x en Vulkan, adecuado para transcribir grandes volumenes de audio en infraestructura modesta.
- Aplicaciones de accesibilidad: la sintesis de voz Kokoro-82M con 54 voces y carga perezosa de 160 ms permite lectores de pantalla y asistentes personales que responden con baja latencia en portatiles de 8 GB.
- Limpieza de grabaciones de campo: DPDFNet reduce ruido en grabaciones a 16 y 48 kHz con 0 MiB de VRAM, util para entrevistas, periodismo o investigacion de campo en dispositivos sin GPU.

## Benchmarks y rendimiento

Los datos disponibles en la informacion proporcionada son los siguientes, medidos por el autor:

| Componente | Metrica | Valor |
|---|---|---|
| OmniVoice Q5_0 | Velocidad Vulkan | 4,52x tiempo real; 436 ms de TTFA en la primera clausula |
| LavaSR v2 Q8_0 | Velocidad | 310,9x RT en Vulkan; 153,8x RT en CPU |
| Srota-Turn | TurnBench v2 (Sesame) | 0,894 AUC (primero entre pesos abiertos); 8,35 ms por tick |
| Cohere Transcribe 2.0 Nano | Velocidad por lotes | 177,4x RT en Vulkan; 78,7x RT en CPU (273 MiB Q4_K) |
| Cohere Transcribe 2.0 (2B) | Precision | 6,5 % WER; 3,4 % de error en nombres; 10 ms de alineamiento |
| Kokoro-82M | Velocidad y carga | 13,5x RT; carga perezosa de 160 ms |
| DPDFNet | Calidad de ruido | DNSMOS 3,28 en Natural Mode v3 |
| WeSpeaker ResNet34-LM | Diarizacion | 37,3x RT |
| Silero VAD v5 | Velocidad | 1.819x RT |
| openWakeWord | Robustez | 17/17 clips de reunion rechazados; 0/81 falsos positivos con TV |

No se han publicado resultados de benchmarks comparativos tipo MMLU, HumanEval o GSM8K, ya que no se trata de un modelo de lenguaje generativo.

## Requisitos de hardware

- VRAM estimada: 0 MiB en configuracion CPU-only; entre 202,5 MiB y 870,6 MiB de GPU en configuracion con iGPU segun el componente activo.
- Memoria total medida: aproximadamente 0,40 GiB en portatil o mini-PC de 8 GB sin GPU; 0,78 GiB en iGPU de 16 GB (Ryzen o Mac Mini), reducible a 0,20 GiB con `--idle-sleep-s`; 1,05 GiB en reposo en un SER7 de 48 GB con Radeon 780M.
- GPU recomendadas: no requiere GPU dedicada; funciona en iGPU Radeon 780M y en Mac Mini. No se especifican modelos como A100, H100 o RTX 4090 porque el diseno esta orientado a hardware de consumo y edge.
- Cabe en cualquier mini-PC de 4 GB en adelante (Whisper Tiny Q5_0 ocupa 36,9 MiB y corre en un mini-PC de 4 GB).
- Opciones de despliegue: llama-voice.cpp mediante `llama-voice-cli --download <pack>`; el binario es nativo C++20 sobre ggml, sin Python en la ruta caliente. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFA de 436 ms en OmniVoice, carga perezosa de 178 ms para OmniVoice Q5_0 y Whisper Turbo, 8,35 ms por tick en Srota-Turn, y velocidades de tiempo real detalladas en la seccion de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llama-voice-gguf (ArifiLabs) | 455,9M en el repo; bundle de 2,5 GB | No disponible | Suite de voz todo en uno (TTS, STT, VAD, diarizacion, wake word) en C++/ggml | Apache-2.0 y MIT segun componente | Hugging Face y GitHub |
| Whisper (OpenAI) | 39M a 1,55B segun variante | 30 s por ventana | STT multilingue | MIT | Amplia, con multiples runtimes |
| Kokoro-82M (hexgrad) | 82M | No disponible | TTS multilingue ligero | Apache-2.0 | Hugging Face y ONNX |
| Silero VAD (snakers4) | ~1M | No aplica | VAD | MIT | Hugging Face y ONNX |

La comparativa directa es limitada porque llama-voice-gguf no es un modelo unico sino un paquete de motores; su ventaja diferencial es la integracion de todas las tareas de voz en un solo runtime C++ con consumo de memoria declarado, frente a soluciones que requieren orquestar varios frameworks y dependencias de Python.

## Limitaciones y advertencias

- El repositorio es un bundle de descarga, no un modelo autonomo: requiere el binario llama-voice.cpp para su uso.
- No se dispone de informacion sobre sesgos, composicion de datasets ni evaluaciones de equidad para los distintos componentes.
- Riesgo de alucinacion en la transcripcion y en la sintesis, especialmente en idiomas con menos cobertura o en audio con ruido; el WER declarado del 6,5 % en Cohere Transcribe 2.0 implica errores residuales en produccion.
- La cobertura linguistica varia mucho entre componentes: OmniVoice declara 600+ idiomas, Cohere Transcribe 2.0 Nano 14, Kokoro 9 y Whisper Tiny 99; conviene verificar el componente concreto para cada idioma.
- La licencia Apache-2.0 permite uso comercial, pero algunos componentes del bundle son MIT y otros pueden tener condiciones propias; es necesario revisar cada repositorio dedicado antes de redistribuir.
- Las cifras de rendimiento y memoria proceden del autor y estan medidas en hardware concreto (SER7 con Radeon 780M, Linux con `fdinfo`); pueden no reproducirse en otras plataformas.
- No se documentan garantias de soporte a largo plazo ni versionado semantico mas alla de la etiqueta v0.6.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/llama-voice-gguf
- Motor en GitHub: https://github.com/ArifiLabs/llama-voice.cpp
- Product hub y laboratorio A/B: https://arifilabs.com/llama-voice-cpp/
- Nota de la version v0.6.0: https://arifilabs.com/news/llamavoice-v0-6-0/
- Coleccion completa de repositorios GGUF: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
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
- Espacio interactivo de demostracion: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
