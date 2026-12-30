# FlagRelease/MiniCPM-o-5.5-BF16-kunlunxin-FlagOS

## Resumen

MiniCPM-o 5.5 es un modelo agente omnicanal (texto, audio y vídeo) desarrollado por ModelBest que soporta interacción audiovisual full-duplex de forma nativa. La versión publicada por FlagRelease es la adaptación oficial del modelo al stack FlagOS para hardware Kunlunxin (P800), realizada por la comunidad FlagOS el mismo día del lanzamiento oficial junto con adaptaciones para 11 tipos de chip de distintos proveedores.

El modelo emplea una arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activados por inferencia, lo que reduce el coste de cómputo respecto a un modelo denso del mismo tamaño. Su innovación principal es el mecanismo OmniAgent-Flow, que prioriza la generación de voz y usa el tiempo restante para razonamiento y llamadas a herramientas, permitiendo además detectar interrupciones del usuario y cambios visuales en tiempo real.

Es relevante porque demuestra un flujo "desarrollado una vez, ejecutado en cualquier acelerador": este repositorio concreto permite desplegar MiniCPM-o 5.5 en GPUs Kunlunxin mediante contenedores Docker y SGLang, con una pérdida medida de 3 puntos en mathvista (78 frente a 81 en la versión original NVIDIA).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal omnicanal |
| Parametros totales | 35.944.829.138 (~35,9 B) |
| Parametros activos | ~3 B por inferencia |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados en BF16 sobre Kunlunxin) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (repo de 73,2 GB) |

## Arquitectura y entrenamiento

El modelo usa una arquitectura MoE con 35,9 B de parámetros totales y ~3 B activos, diseñada específicamente para interacción audiovisual full-duplex. Acepta hasta 60 fotogramas de vídeo por cada unidad de audio de un segundo, lo que le permite mantener contexto visual continuo durante una conversación. El mecanismo OmniAgent-Flow gestiona la planificación temporal: emite primero la respuesta de voz y aprovecha el margen restante para razonamiento y llamadas a herramientas, lo que habilita a un agente que reacciona con baja latencia.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF o DPO. Los metadatos del Hub indican `custom_code` y el pipeline no está especificado. La adaptación de FlagOS se comporta como una capa de ejecución sobre el modelo original: según la model card, la versión Kunlunxin obtiene 78 en mathvista frente a 81 de la versión NVIDIA original, y el FDB-V3-Full (selección de herramientas, F1) está marcado como "evaluando".

## Capacidades

- Generación de texto y razonamiento multimodal (visión y audio).
- Interacción de voz bidireccional full-duplex.
- Detección de interrupciones del usuario en tiempo real.
- Detección de cambios visuales en flujo de vídeo continuo (hasta 60 fotogramas por unidad de audio de 1 s).
- Llamada a herramientas en tiempo real (tool calling), con capacidad de revisar instrucciones mientras las herramientas se ejecutan.
- Orquestación de agentes: mecanismo OmniAgent-Flow para priorizar respuesta de voz y repartir el tiempo restante entre razonamiento y tool calling.
- Multilingüe limitado a chino e inglés.
- Revisión de instrucciones en mitad de una ejecución de herramientas.
- Integración con clientes de chat vía API compatible tipo servidor SGLang (puerto 8146, endpoint WebSocket `/v1/duplex`).

## Casos de uso

- Asistente de voz en tiempo real: el modelo gestiona conversaciones full-duplex con detección de interrupciones, permitiendo pausar, corregir o reescribir la instrucción mientras está hablando.
- Atención al cliente multimodal: puede recibir vídeo del cliente (por ejemplo, una captura de pantalla o un producto) y responder por voz en el mismo flujo, con contexto continuo sin reiniciar la sesión.
- Agente de escritorio (FlagDive): la comunidad FlagOS ha publicado FlagDive, un agente de escritorio basado en MiniCPM-o 5.5 que usa las capacidades full-duplex para automatizar tareas con supervisión continua.
- Automatización con tool calling en tiempo real: el modelo decide cuándo invocar herramientas durante la conversación y permite al usuario rehacer instrucciones mientras están en ejecución.
- Análisis de vídeo en directo: al aceptar hasta 60 fotogramas por segundo de audio, sirve para asistencia visual en línea (monitorización, identificación de objetos, soporte a operadores).
- Despliegue en infraestructura Kunlunxin: el repositorio incluye imagen Docker, script `start-ws serve` y validación de handshake WebSocket, pensado para operar en dos tarjetas P800 en producción.
- Integración con AnythingLLM: la model card documenta el procedimiento para conectar el servidor de inferencia con el cliente AnythingLLM, útil como interfaz de chat de escritorio.

## Benchmarks y rendimiento

Resultados publicados en la model card (comparativa con la versión NVIDIA original):

| Metrica | MiniCPM-o-5.5-Nvidia-Origin | MiniCPM-o-5.5-Kunlunxin-FlagOS |
|---|---|---|
| mathvista | 81 | 78 |
| FDB-V3-Full (selección de herramientas, F1) | 84,1 | evaluando |

Resultados de ModelBest citados en la introducción (no desglosados por hardware en la información disponible):

| Metrica | Valor |
|---|---|
| Omni-StreamingEval | 76,6 |
| FDB v1.5 (media de las cuatro tareas de voz) | 86,4 |
| Llamada a herramientas en tiempo real (Pass@1) | 60,0 % |
| OmniLiveAct | 35,0 |

No hay más datos de benchmarks en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: pesos en BF16 de ~36 B parámetros → del orden de 70 GB; el repositorio completo ocupa 73,2 GB. Con cuantización a 8 bits bajaría a ~36 GB y a 4 bits a ~18 GB, aunque en este repositorio solo se publican pesos BF16.
- Configuración oficial documentada: dos tarjetas Kunlunxin P800 (`--device /dev/xpu6 --device /dev/xpu7 --device /dev/xpuctrl`), Ubuntu 22.04, driver y SDK 5.19.0.0, Docker 24.0.7.
- No cabe en GPU de consumo tipo RTX 4090 (24 GB) en BF16.
- Despliegue: imagen Docker `harbor.baai.ac.cn/flagrelease-public/minicpm-o-5.5-kunlunxin001-gems0.0.0-tree0.7.1-cx0.0.0-pluginnone-vllmnone-sglang0.5.18-sglangfl0.1.0-cp310-pt29-xrt102-x64-515.58:202612300823`; servidor SGLang 0.5.18 con plugins `sglang_fl`, backend `flagcx` y `USE_FLAGGEMS=1`.
- Latencia/throughput: la introducción afirma que con cuatro sesiones full-duplex simultáneas en una H100, FlagOS reduce el P95 de latencia del procesamiento de la unidad de audio en un 46 % frente a la implementación nativa. Para la configuración Kunlunxin no se publican cifras de latencia.
- No se documentan opciones alternativas (vLLM, llama.cpp, Ollama, TGI) para esta versión concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 (FlagOS, Kunlunxin) | ~35,9 B totales / ~3 B activos | no disponible | mathvista 78; Omni-StreamingEval 76,6 (ModelBest) | Apache 2.0 | Hugging Face + ModelScope; imagen Docker FlagOS |
| MiniCPM-o 5.5 (NVIDIA nativa) | ~35,9 B totales / ~3 B activos | no disponible | mathvista 81 | Apache 2.0 | Hugging Face / ModelScope |
| Otros modelos omnicanal de voz | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; el modelo está entrenado principalmente en chino e inglés, con cobertura limitada de otros idiomas.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad en la información disponible.
- La versión Kunlunxin pierde 3 puntos en mathvista (78 frente a 81) respecto a la original; esa degradación puede afectar a tareas visuales de razonamiento matemático.
- El endpoint de servicio es un WebSocket full-duplex con handshake manual; no se describe una API REST estándar tipo OpenAI para esta variante.
- La licencia Apache 2.0 permite uso comercial, pero al cargarse con `custom_code` hay que revisar el código del repositorio antes de integrarlo en producción.
- En la model card el resultado FDB-V3-Full (F1) está aún en evaluación para la versión Kunlunxin, así que la paridad con NVIDIA no está confirmada.
- Dependencia fuerte de la imagen Docker oficial: desviaciones en el driver/SDK (5.19.0.0) o en las versiones de SGLang pueden impedir el arranque del servidor.
- No hay datos de longitud de contexto ni de rendimiento bajo carga concurrente en la configuración Kunlunxin.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/MiniCPM-o-5.5-BF16-kunlunxin-FlagOS
- Repositorio de pesos alternativo: descarga vía `modelscope download --model FlagRelease/MiniCPM-o-5.5-BF16-kunlunxin-FlagOS`
- Imagen Docker (FlagOS-Kunlunxin): `harbor.baai.ac.cn/flagrelease-public/minicpm-o-5.5-kunlunxin001-gems0.0.0-tree0.7.1-cx0.0.0-pluginnone-vllmnone-sglang0.5.18-sglangfl0.1.0-cp310-pt29-xrt102-x64-515.58:202612300823`
- AnythingLLM: https://anythingllm.com/
- FlagDive: agente de escritorio open source basado en MiniCPM-o 5.5, publicado por FlagOS (no se incluye URL en la información disponible)
- Documentación de FlagOS y SGLang: no se incluye URL en la información disponible
