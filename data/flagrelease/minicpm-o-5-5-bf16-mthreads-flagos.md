# FlagRelease/MiniCPM-o-5.5-BF16-mthreads-FlagOS

## Resumen

MiniCPM-o 5.5 es un modelo omni-modal de tipo agente desarrollado por ModelBest, publicado en la comunidad FlagOS con adaptación para aceleradores de distintos fabricantes. Combina entrada y salida de audio, vídeo y texto con interacción audiovisual full-duplex: el modelo puede recibir contexto visual continuo y audio bidireccional mientras genera respuestas, detectando interrupciones del usuario y cambios en la escena.

La versión publicada por FlagRelease (`MiniCPM-o-5.5-BF16-mthreads-FlagOS`) es una adaptación optimizada del checkpoint original de ModelBest para el stack FlagOS-Mthreads, orientada a GPUs Moore Threads S5000. Emplea una arquitectura Mixture-of-Experts con 35.944.829.138 parámetros totales (unos 36 B) y aproximadamente 3 B activados por inferencia, lo que reduce el coste computacional por token pese al tamaño del modelo.

Su relevancia actual radica en dos aspectos: por un lado, lleva la interacción audiovisual en tiempo real (hasta 60 fotogramas de vídeo por cada unidad de audio de un segundo) a un modelo abierto con licencia Apache 2.0; por otro, FlagOS demuestra que el mismo checkpoint puede ejecutarse sobre 11 chips de fabricantes distintos (T-Head, NVIDIA, Moore Threads, Huawei Ascend, MetaX, Kunlunxin, Hygon, Iluvatar CoreX, Apple y AMD), reduciendo la dependencia de un único proveedor de hardware.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal omni (texto, audio y vídeo); detalles internos de bloques no disponibles |
| Parámetros totales | 35.944.829.138 (≈ 36 B) |
| Parámetros activos | ≈ 3 B por inferencia |
| Longitud de contexto | No disponibles en la información proporcionada (la model card indica capacidad de recibir hasta 60 fotogramas de vídeo por unidad de audio de 1 s) |
| Tipos de cuantización | No disponible (el repositorio se publica en BF16) |
| Idiomas soportados | Zh (chino) y en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (tags del repositorio); requiere `custom_code` |
| Pipeline | No disponible |
| Tamaño del repositorio | 73,2 GB |
| Hardware de referencia de esta versión | Moore Threads S5000 (MUSA 4.3.8, driver 5.2.0-server) |
| Software de referencia | Linux AMD64, Python 3.10.12, PyTorch 2.9.0 + torch_musa 2.9.0, SGLang 1.0.0 / Transformers 5.19.0 |
| Fecha de creación / actualización | 2026-12-30 / 2026-12-30 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

MiniCPM-o 5.5 emplea una arquitectura Mixture-of-Experts con 35 B de parámetros totales y aproximadamente 3 B activados en cada inferencia. El modelo es omni-modal: integra codificación de audio y vídeo junto con el backbone de lenguaje, y está diseñado para operar en modo full-duplex, es decir, recibir y emitir audio de forma simultánea. La model card destaca la capacidad de aceptar hasta 60 fotogramas de vídeo por unidad de audio de un segundo, lo que permite mantener contexto visual continuo durante una conversación.

El componente diferencial es el mecanismo OmniAgent-Flow, que prioriza la generación de voz y utiliza el tiempo restante para razonamiento y llamadas a herramientas (tool calling) sin bloquear la respuesta hablada. Además, el modelo detecta interrupciones del usuario y cambios visuales en tiempo real, y permite revisar instrucciones mientras las herramientas están en ejecución. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

A nivel de sistema, la versión FlagOS-Mthreads añade una capa de adaptación (SGLang 1.0.0 con plugin de FL y soporte torch_musa) que expone un endpoint compatible con el SDK OpenAI Realtime vía WebSocket (`ws://127.0.0.1:8145/v1/realtime`), con streaming de audio PCM16 a 24 kHz. Según la model card, ejecutar cuatro sesiones de voz full-duplex simultáneas en una única NVIDIA H100 redujo la latencia P95 de procesamiento de la unidad de audio un 46 % respecto a la implementación nativa.

## Capacidades

- Interacción audiovisual full-duplex: entrada y salida simultánea de audio y vídeo, con streaming continuo.
- Ingreso de contexto visual en tiempo real: hasta 60 fotogramas de vídeo por unidad de audio de un segundo.
- Detección de interrupciones del usuario y de cambios visuales durante la conversación.
- Llamadas a herramientas (tool calling) en tiempo real, con posibilidad de revisar instrucciones mientras las herramientas se ejecutan.
- Razonamiento y mathvista (razonamiento matemático-visual), con puntuación reportada de 80,5 en el stack FlagOS-Mthreads.
- Agente de escritorio: la comunidad FlagOS publica FlagDive, un agente de escritorio construido sobre MiniCPM-o 5.5.
- Soporte multilingüe limitado a chino e inglés.
- Streaming de voz: el cliente envía audio por `input_audio_buffer.append` y recibe `response.output_audio.delta`, compatible con el SDK OpenAI Realtime.
- Integración con clientes de chat de terceros mediante API compatible con AnythingLLM.
- Ejecución en 11 familias de aceleradores a través del stack FlagOS (incluye Apple, AMD, NVIDIA, Moore Threads, Huawei Ascend, entre otros).

## Casos de uso

- Asistente visual en tiempo real para atención remota: el modelo recibe vídeo continuo (hasta 60 fotogramas por segundo de audio) y puede describir o razonar sobre la escena mientras conversa, lo que lo hace adecuado para soporte técnico por videollamada o asistencia a personas con discapacidad visual.
- Agente de escritorio (por ejemplo FlagDive): integración de voz y visión para controlar herramientas del sistema con interrupciones naturales del usuario y corrección de instrucciones en mitad de una tarea.
- Atención al cliente por voz: interacción full-duplex con interrupción del usuario y respuesta hablada en streaming, con detección de cambios de contexto en pantalla compartida.
- Tutoría interactiva con material visual: el modelo puede leer pizarras, diapositivas o gráficos (mathvista 80,5) y resolver problemas explicando el procedimiento en voz alta.
- Automatización de procesos con llamadas a herramientas en tiempo real: el mecanismo OmniAgent-Flow permite que las herramientas se ejecuten mientras el modelo mantiene la conversación, útil en asistentes que consultan APIs o bases de datos.
- Validación de modelos en hardware alternativo: al estar adaptado por FlagOS para 11 aceleradores, sirve como banco de pruebas de rendimiento y latencia en GPUs no NVIDIA, comparando resultados con el stack original antes de decidir una migración.
- Análisis de vídeo en directo con etiquetado hablado: descripción continua de eventos con razonamiento intercalado, aplicable a monitorización de seguridad o control de calidad industrial.

## Benchmarks y rendimiento

| Métrica | MiniCPM-o-5.5-Nvidia-Origin | MiniCPM-o-5.5-Mthreads-FlagOS |
|---|---|---|
| mathvista | 81 | 80,5 |
| FDB-V3-Full (F1 de selección de herramientas) | 84,1 | 87,2 |

Además, la model card de ModelBest reporta, para MiniCPM-o 5.5:

| Métrica | Resultado |
|---|---|
| Omni-StreamingEval | 76,6 |
| FDB v1.5 (media de cuatro tareas de habla) | 86,4 |
| Tool calling en tiempo real (Pass@1) | 60,0 % |
| OmniLiveAct | 35,0 |

La comparación principal es entre el checkpoint original sobre NVIDIA y la adaptación sobre Moore Threads S5000: la diferencia es de 0,5 puntos en mathvista a favor del original y de 3,1 puntos en FDB-V3-Full a favor de la versión FlagOS-Mthreads. No se dispone de resultados de MMLU, HumanEval o GSM8K en la información proporcionada.

## Requisitos de hardware

- El repositorio ocupa 73,2 GB en BF16; la inferencia con los pesos completos exige del orden de 72-80 GB de memoria de dispositivo, lo que en la práctica implica GPUs de 80 GB o superiores (H100, A100 80 GB) o bien cuantización o paralelismo no documentados en esta ficha.
- Al activar aproximadamente 3 B parámetros por inferencia, el coste por token es sensiblemente menor que el de un modelo denso de 36 B, aunque la memoria residente sigue dominada por los pesos totales.
- GPU de referencia documentada para esta versión: Moore Threads S5000 con MUSA 4.3.8. La model card menciona además NVIDIA H100 como plataforma de las pruebas de latencia (cuatro sesiones de voz full-duplex simultáneas, reducción del 46 % en la latencia P95 de la unidad de audio).
- No se indica compatibilidad con GPUs de consumo (RTX 4090 y similares) en la información disponible; dado el tamaño del checkpoint en BF16, no cabría en una RTX 4090 de 24 GB sin cuantización no documentada.
- Opciones de despliegue: contenedor Docker de FlagOS-Mthreads (`harbor.baai.ac.cn/flagrelease-public/...`) con endpoint WebSocket compatible con OpenAI Realtime en el puerto 8145, SGLang 1.0.0 y Transformers 5.19.0. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: únicamente se publica la reducción del 46 % en la latencia P95 de la unidad de audio en H100 con cuatro sesiones simultáneas; no hay cifras absolutas de latencia ni de tokens por segundo.
- Configuración del contenedor en la model card: `--shm-size=4g`, `--cap-drop ALL`, `no-new-privileges`, seccomp sin confinar, y el endpoint vinculado a 127.0.0.1 (recomienda un gateway TLS autenticado para clientes remotos).

## Comparativa con modelos similares

| Aspecto | MiniCPM-o 5.5 (FlagOS-Mthreads) | MiniCPM-o 5.5 (NVIDIA Origin) | Alternativas de la misma categoría |
|---|---|---|---|
| Arquitectura | MoE omni-modal | MoE omni-modal | No disponible en la información proporcionada |
| Parámetros totales | 35,9 B | 35,9 B | No disponible |
| Parámetros activos | ≈ 3 B | ≈ 3 B | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Mathvista | 80,5 | 81 | No disponible |
| FDB-V3-Full (F1) | 87,2 | 84,1 | No disponible |
| Hardware objetivo | Moore Threads S5000 (MUSA) | NVIDIA (CUDA) | No disponible |
| Licencia | Apache 2.0 | Apache 2.0 | No disponible |

La información proporcionada no identifica modelos comparables de otros autores con los que contrastar parámetros, contexto y rendimiento; por tanto, la comparativa se limita a la contraposición entre el checkpoint original y la adaptación FlagOS.

## Limitaciones y advertencias

- Idiomas: solo chino e inglés (zh, en); no se garantiza calidad en castellano ni en otras lenguas.
- Riesgo de alucinación: no se han publicado tasas de alucinación; como modelo generativo multimodal, puede inventar contenido visual o auditivo, especialmente con audio o vídeo degradados.
- Tool calling en tiempo real: el Pass@1 reportado es del 60,0 %, insuficiente para automatizaciones críticas sin verificación humana o validación posterior de las acciones.
- OmniLiveAct con 35,0 puntos indica margen amplio de mejora en tareas interactivas en directo.
- La ejecución en el stack FlagOS-Mthreads se ha validado sobre Moore Threads S5000; el comportamiento en otros de los 11 aceleradores soportados no está cuantificado en esta ficha.
- La versión está etiquetada con `custom_code` y requiere paquetes no estándar (torch_musa, plugin SGLang de FL); no se ha probado en vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Seguridad del despliegue: la model card recomienda exponer el WebSocket solo en localhost con un gateway TLS autenticado; el contenedor usa `seccomp=unconfined`, lo que reduce el aislamiento.
- Licencia Apache 2.0: permite uso comercial con obligaciones de atribución y avisos, pero debe verificarse si los pesos derivados de audio/vídeo tienen condiciones adicionales fuera de la model card.
- El repositorio presenta 0 descargas y 0 likes en el momento de crear la ficha, sin validación comunitaria todavía.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FlagRelease/MiniCPM-o-5.5-BF16-mthreads-FlagOS
- Ejemplo de cliente para el endpoint full-duplex: https://github.com/flagos-ai/sglang-plugin-FL/blob/77082c2515b0cb6bc813fea39876aa57a5909be8/examples/duplex/REALTIME.md
- Repositorio del plugin SGLang de FlagOS: https://github.com/flagos-ai/sglang-plugin-FL
- AnythingLLM: https://anythingllm.com/
- Model card original de ModelBest: no disponible en la información proporcionada.
- Artículo o blog de ModelBest sobre MiniCPM-o 5.5: no disponible en la información proporcionada.
