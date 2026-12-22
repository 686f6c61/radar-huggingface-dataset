# ArifiLabs/Nemotron-3-Diarization-GGUF

## Resumen

Nemotron-3-Diarization-GGUF es la conversion a formato GGUF del modelo nvidia/Nemotron-3-Diarization, un diarizador de hablantes (speaker diarization) desarrollado por NVIDIA y empaquetado por ArifiLabs para su ejecucion nativa en C++20 mediante el runtime llama-voice.cpp. El modelo original emplea una arquitectura de Arrival-Order Speaker Cache (AOSC) en modo streaming, capaz de separar hasta 8 hablantes solapados simultaneamente con una resolucion temporal de 10 ms.

El artefacto publicado es un unico fichero Q8_0 de 102,1 MiB con 99.260.363 parametros, pensado para ejecutarse sin Python y con requisitos de hardware minimos: alcanza 360,7x tiempo real sobre Vulkan y 139,9x tiempo real en CPU pura con 0 MiB de VRAM. Su relevancia actual radica en que permite integrar diarizacion de reuniones y podcasts en tiempo real en entornos locales y de bajos recursos, con un DER (Diarization Error Rate) reportado del 9,03 % sobre el corpus AMI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AOSC (Arrival-Order Speaker Cache), diarizador en streaming; runtime nativo C++20/ggml |
| Parametros totales | 99.260.363 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (resolucion temporal de 10 ms; ventana de contexto en segundos no especificada) |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (pesos); runtime y scripts de conversion MITNC-1.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo upstream es un diarizador en streaming basado en Arrival-Order Speaker Cache (AOSC) de NVIDIA, disenado para identificar y separar hablantes en audio continuo con hasta 8 voces solapadas y una granularidad de 10 ms. La conversion a GGUF conserva la funcionalidad del modelo original pero la reempaqueta en un unico fichero de 102,1 MiB cuantizado a Q8_0, ejecutable mediante el runtime llama-voice.cpp (v0.7.3), escrito en C++20 sobre ggml.

No se dispone de informacion sobre el numero de tokens o horas de audio empleados en el entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Tampoco se detallan innovaciones de entrenamiento mas alla de la propia arquitectura AOSC del modelo original.

## Capacidades

- Diarizacion de hablantes en streaming con hasta 8 hablantes solapados simultaneamente.
- Resolucion temporal de 10 ms para la asignacion de turnos de palabra.
- Procesamiento por lotes de reuniones y transcripciones multi-hablante.
- Integracion con motores de reconocimiento automatico del habla (STT) para generar transcripciones etiquetadas por hablante (por ejemplo, cohere-transcribe-2.0-nano-q5_0).
- Ejecucion nativa sin Python mediante llama-voice-cli.
- Compatibilidad con modelos auxiliares de identificacion de hablantes (WeSpeaker-ResNet34-LM-GGUF) para sustituir etiquetas genericas SPEAKER_0 por nombres reales.
- Capacidad de ejecucion en GPU via Vulkan o en CPU pura con --aux-cpu (0 MiB de VRAM).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling: es un modelo especializado exclusivamente en diarizacion.

## Casos de uso

- Transcripcion de reuniones de empresa: el modelo separa hasta 8 participantes solapados con resolucion de 10 ms y se combina con un motor STT para producir actas etiquetadas por hablante, ejecutandose a 360,7x tiempo real en Vulkan.
- Diarizacion en directo via WebSocket: el modo streaming de AOSC permite alimentar una interfaz de diarizacion en vivo que asigna cada fragmento de audio al hablante correspondiente conforme llega.
- Procesamiento de podcasts y entrevistas: con 139,9x tiempo real en CPU pura, se pueden procesar horas de audio en minutos en un servidor sin GPU.
- Despliegue en dispositivos de bajos recursos: el fichero Q8_0 de 102,1 MiB y la ejecucion con --aux-cpu (0 MiB de VRAM) permiten integrar diarizacion en portatiles, mini-PC o entornos edge.
- Identificacion nominal de hablantes: combinado con WeSpeaker-ResNet34-LM-GGUF, se sustituyen las etiquetas SPEAKER_0 por nombres de personas enroladas, util en grabaciones de clientes o soporte.
- Analisis forense o de compliance de grabaciones: la salida por turnos con marcas temporales de 10 ms facilita la revision de conversaciones grabadas y la generacion de registros auditables.
- Pipelines de accesibilidad: generacion de subtitulos o transcripciones con identificacion de quien habla en tiempo real para retransmisiones o clases grabadas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Diarization Error Rate (AMI) | 9,03 % |
| Velocidad Vulkan (warm) | 360,7x tiempo real |
| Velocidad Vulkan (cold) | 275,4x tiempo real |
| Velocidad CPU (warm) | 139,9x tiempo real |
| Velocidad CPU (cold) | 109,9x tiempo real |
| VRAM con --aux-cpu | 0 MiB |
| Tamano del fichero Q8_0 | 102,1 MiB |

Verificado sobre llama-voice.cpp v0.7.3 (48/48 tests). No se han publicado resultados comparativos frente a otros diarizadores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 MiB en modo CPU (--aux-cpu); en GPU Vulkan, el espacio necesario para el fichero Q8_0 de 102,1 MiB mas buffers de trabajo (no cuantificados en la model card).
- GPU recomendadas: cualquier GPU con soporte Vulkan; no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Cabe en cualquier GPU consumer con soporte Vulkan e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: llama-voice.cpp v0.7.3 (runtime nativo C++20/ggml), llama-voice-cli para descarga y ejecucion, y servidor WebSocket integrado para streaming en vivo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 360,7x tiempo real en Vulkan (warm) y 139,9x tiempo real en CPU (warm), lo que implica que una hora de audio se procesa en aproximadamente 10 segundos en GPU y 26 segundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Diarization-GGUF | 99,26 M | 10 ms, 8 hablantes solapados | 9,03 % DER AMI; 360,7x RT Vulkan | OpenMDW-1.1 | GGUF, llama-voice.cpp |
| nvidia/Nemotron-3-Diarization (original) | No disponible | 10 ms, 8 hablantes solapados | No disponible en la info | OpenMDW-1.1 | Pesos originales NVIDIA |
| WeSpeaker-ResNet34-LM-GGUF | No disponible | No disponible | No disponible | No disponible | GGUF, modelo auxiliar de identificacion |

No se dispone de datos de otros diarizadores comparables (por ejemplo, pyannote o NeMo diarization) en la informacion proporcionada, por lo que la comparativa se limita a los modelos citados en la model card.

## Limitaciones y advertencias

- Es un modelo especializado unicamente en diarizacion; no genera texto ni transcripciones por si mismo, requiere un motor STT complementario.
- Solo se publica una cuantizacion Q8_0; no hay variantes Q4, Q5 u otras que reduzcan aun mas el tamano o el coste computacional.
- El DER del 9,03 % se reporta sobre AMI; no hay datos de rendimiento en otros dominios (telefonia, audio ruidoso, acentos no ingleses).
- No se especifican los idiomas soportados ni el comportamiento multilingue del modelo.
- El limite de 8 hablantes solapados puede ser insuficiente en escenarios con mas participantes simultaneos.
- La licencia OpenMDW-1.1 de los pesos y MITNC-1.0 del runtime deben verificarse antes de uso comercial; no se detallan restricciones concretas en la informacion disponible.
- El modelo depende del runtime llama-voice.cpp v0.7.3; no se garantiza compatibilidad con otras herramientas GGUF como llama.cpp u Ollama.
- Riesgo de confusion de hablantes en grabaciones con voces similares o solapamientos densos; el DER del 9 % implica errores residuales en la asignacion de turnos.
- La fecha de creacion del repositorio (2026-12-16) y el bajo numero de descargas (511) y likes (0) sugieren un artefacto reciente con validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/Nemotron-3-Diarization-GGUF
- Modelo original: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Runtime llama-voice.cpp v0.7.3: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space interactivo: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Coleccion de modelos de voz GGUF: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
