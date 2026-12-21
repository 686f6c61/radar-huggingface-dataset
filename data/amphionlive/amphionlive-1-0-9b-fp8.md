# AmphionLive/AmphionLive-1.0-9B-FP8

## Resumen

AmphionLive-1.0-9B-FP8 es la version cuantizada en FP8 del Thinker de 9.000 millones de parametros de AmphionLive-1.0, un modelo de interaccion por voz full-duplex desarrollado por AmphionLive. A diferencia de los asistentes de voz por turnos, procesa el audio entrante en tramas de 80 ms mientras habla, lo que permite solapamiento entre escucha y respuesta. El checkpoint esta pensado para servir conversaciones de voz en una sola GPU mediante la integracion de AmphionLive para SGLang-Omni.

La arquitectura es de tipo Qwen3.5-texto (etiqueta `qwen3_5_text` en el Hub) para el Thinker, construida sobre el backbone Xiaomi MiMo-V2.6-Distill-Qwen-9B, y se combina con un modulo Perception (codificador de audio en streaming) y un modulo Talker que genera audio a 48 kHz. El modelo base tiene 8.953.803.264 parametros y el repo FP8 ocupa 11,5 GB, con 10,23 GiB de tensores del backbone frente a 16,68 GiB en BF16.

Su relevancia actual es practica: reduce el pico de VRAM medido a 22,83 GiB en una A100-SXM4-80GB con 24 GiB disponibles, frente a un fallo por falta de memoria al cuantizar el export BF16 durante la carga. La licencia es Apache 2.0 para las contribuciones de AmphionLive, con los terminos MIT heredados del backbone MiMo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo Qwen3.5-texto (Thinker) sobre backbone Xiaomi MiMo-V2.6-Distill-Qwen-9B, con modulos Perception y Talker |
| Parametros totales | 8.953.803.264 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3FN con una escala FP32 por matriz (248 matrices de proyeccion cuantizadas); embeddings, output head y pesos especificos de voz en precision original |
| Idiomas soportados | no disponible (la model card lo describe como multilingue sin enumerar idiomas) |
| Licencia | Apache 2.0 (contribuciones AmphionLive) y MIT (backbone MiMo y plantilla de chat) |
| Formato de pesos | safetensors (repo de 11,5 GB) |

## Arquitectura y entrenamiento

El modelo es un sistema de tres etapas: Perception (codificador de audio en streaming), Thinker (el backbone de 9B que razona sobre la entrada) y Talker (sintetizador que produce audio PCM a 48 kHz). El Thinker procesa audio entrante en tramas de 80 ms de forma concurrente con la generacion de voz, lo que constituye el nucleo del comportamiento full-duplex. El checkpoint FP8 cuantiza 248 matrices de proyeccion del backbone a E4M3FN con una unica escala FP32 por matriz, y conserva en precision original los embeddings, la cabeza de salida y los pesos especificos de voz.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se menciona el dataset EmiliaDuplex, publicado por AmphionLive, como recurso asociado al proyecto. La model card indica que el checkpoint esta disenado para usar pesos FP8 con Marlin weight-only en SGLang-Omni y que el calculo nativo FP8 en otras arquitecturas esta pendiente de evaluacion.

## Capacidades

- Interaccion de voz full-duplex: escucha y habla simultaneamente, procesando audio en tramas de 80 ms.
- Audio-to-audio: el pipeline declarado en el Hub es `audio-to-audio`, con salida PCM a 48 kHz.
- Razonamiento sobre preguntas habladas: la model card documenta un ejemplo de aritmetica oral ("dos mas tres igual a cinco") resuelto en una sola llamada.
- Capacidades multilingues: la model card describe el modelo como multilingue, sin detallar idiomas.
- Sin informacion disponible sobre tool calling, function calling, uso de agentes o modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo puede mantener una conversacion hablada donde el usuario interrumpe o solapa su turno, gracias al procesamiento en tramas de 80 ms y a la generacion concurrente de audio.
- Atencion al cliente telefonica: integrado en SGLang-Omni con el endpoint `/v1/realtime`, puede atender llamadas con respuestas habladas a 48 kHz sin esperar a que el usuario termine de hablar.
- Educacion y tutoria oral: el ejemplo documentado de una pregunta aritmetica hablada demuestra que puede responder a problemas planteados en voz alta, util para practicas de calculo o idiomas.
- Accesibilidad: interfaz conversacional para personas con discapacidad visual o movilidad reducida, donde la latencia y el solapamiento de turnos son criticos.
- Demos y prototipos en espacios de Hugging Face: existe un Space oficial (`hugging-apps/amphionlive`) que ejecuta la version BF16, y este checkpoint FP8 permite desplegar en GPUs con 24 GiB.
- Investigacion en interaccion full-duplex: el dataset EmiliaDuplex y el paper arXiv asociado permiten reproducir y comparar experimentos de dialogo de voz con solapamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medicion documentada es de memoria GPU: 22,83 GiB de pico en una A100-SXM4-80GB con 24 GiB disponibles, 1.195 MiB libres en el pico, y una respuesta de 1,92 segundos de PCM a 48 kHz para una pregunta hablada de 3,33 segundos. El export BF16 cuantizado a FP8 durante la carga agoto la memoria en la misma configuracion de 24 GiB y alcanzo 28,09 GiB de pico en una A100 sin restriccion.

## Requisitos de hardware

- VRAM estimada: 22,83 GiB de pico medidos para una sesion con las tres etapas en la misma GPU y 10 pasos ODE del Talker; el repo ocupa 11,5 GB en disco.
- GPU recomendadas: A100-SXM4-80GB es la unica arquitectura verificada en la model card; se requiere Marlin weight-only FP8.
- Cabe en GPU de consumo: no hay datos que lo confirmen; con 22,83 GiB de pico, las GPUs de 24 GiB son el limite teorico y no se ha validado en ellas.
- Despliegue: SGLang-Omni con la integracion de AmphionLive (repositorio con acceso controlado, probado en el commit `a48a2b53db40fb77bf0d20a98ff03752a4e71fa3`), endpoint `/v1/realtime`; existe un bundle MLX de 4 bits para Apple Silicon y un servidor BF16 nativo con cargadores distintos.
- Latencia y throughput: una llamada de 3,33 segundos de audio produjo 1,92 segundos de PCM; no se proporcionan cifras de throughput ni de concurrencia (la configuracion de prueba fija `max_sessions: 1`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-1.0-9B-FP8 | 8,95B | no disponible | Voz full-duplex, audio-to-audio | Apache 2.0 + MIT | Hugging Face |
| AmphionLive-1.0-9B (BF16) | 8,95B | no disponible | Voz full-duplex, audio-to-audio | Apache 2.0 + MIT | Hugging Face |
| AmphionLive-1.0-9B-MLX-4bit | no disponible | no disponible | Voz full-duplex en Apple Silicon | Apache 2.0 + MIT | Hugging Face |
| Xiaomi MiMo-V2.6-Distill-Qwen-9B | 9B (backbone) | no disponible | Modelo de texto base | MIT | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La integracion de AmphionLive para SGLang-Omni usada en las pruebas esta en un repositorio con acceso controlado; el despliegue requiere acceso a ese repositorio y a un export completo de 9B con codificador en streaming, Talker y referencias de voz.
- El calculo nativo FP8 en arquitecturas distintas de Ampere no se ha evaluado; las llamadas concurrentes y las evaluaciones amplias de calidad tambien estan pendientes.
- La configuracion de servicio probada limita a una sesion (`max_sessions: 1`) y mantiene las tres etapas en la GPU 0.
- No hay informacion sobre sesgos, riesgo de alucinacion, longitud de contexto ni idiomas concretos soportados.
- La licencia Apache 2.0 cubre las contribuciones de AmphionLive, pero el backbone MiMo y la plantilla de chat conservan terminos MIT que deben respetarse.
- El arranque en A100 requiere un timeout extendido (2400 s) por la compilacion de kernels Marlin en el primer uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B-FP8
- Modelo base BF16: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Revision BF16 de origen: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B/tree/2c529ffd7d18c0dff8442f2b7ecd6263fee15501
- Bundle MLX 4 bits: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B-MLX-4bit
- Talker compartido: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Backbone Xiaomi MiMo: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Paper: https://arxiv.org/abs/2612.13684
- Paper en Hugging Face: https://huggingface.co/papers/2612.13684
- Repositorio GitHub: https://github.com/AmphionTeam/AmphionLive
- Pagina del proyecto: https://amphionlive.github.io/
- Demo en Space: https://huggingface.co/spaces/hugging-apps/amphionlive
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Video de demo: https://github.com/user-attachments/assets/015eff0a-51cc-449b-afa2-a86dda7dd1e7?raw=1
