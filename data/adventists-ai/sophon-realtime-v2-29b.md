# adventists-ai/Sophon-Realtime-v2-29B

## Resumen

Sophon-Realtime-v2-29B es un modelo de voz full-duplex desarrollado por Adventists AI que combina escucha, razonamiento y síntesis de voz en un único sistema. A diferencia de los pipelines tradicionales de voz (STT → LLM → TTS), este modelo recibe el audio del usuario directamente, sin paso intermedio de transcripción, decide cuándo tomar el turno y empieza a hablar aproximadamente medio segundo después de que el usuario termina, mientras sigue razonando en segundo plano. Está construido sobre DuplexJev-27B (el "cerebro" y "oídos") y Sophon-TTS-Flash (la "voz"), empaquetados junto a un gateway en tiempo real, prompts y adaptadores LoRA de identidad.

El modelo resuelve el compromiso clásico de los asistentes de voz: o bien razonan primero y hacen esperar al usuario, o bien responden al instante y fallan en preguntas difíciles. v2 arranca la respuesta de inmediato mientras un segundo flujo de razonamiento continúa; antes de cada cláusula, el hablante lee lo que el pensador ha resuelto hasta ese momento y retiene conclusiones o cifras hasta que el razonamiento las alcanza. Según la model card, ambos flujos provienen de un único cerebro de 27B entrenado para cooperar, no de dos modelos ensamblados.

La relevancia actual radica en que es un modelo abierto (Apache-2.0) que, según el autor, supera a los modelos de voz realtime de OpenAI en Big Bench Audio (97,3 frente a 96,6 del mejor GPT-Realtime-2 High) y en paralingüística (51,5 frente a 35,6 de GPT-Realtime-2.1 en 11 datasets públicos). El paquete incluye despliegue con un solo comando, soporte de tool calling, visión, clonación de voz zero-shot y builds para GPU de 80 GB, GPU consumer de 32 GB en 4 bits y Mac vía MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Full-duplex speech-to-speech; cerebro DuplexJev-27B (any-to-any) + Sophon-TTS-Flash para síntesis; gateway de turn-taking |
| Parametros totales | 29B (según nombre del modelo; el componente thinker es de 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Full precision (FP), 4-bit; build MLX para Mac (~23 GB) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 59,2 GB); incluye LoRA de identidad en adapters/identity/ |

## Arquitectura y entrenamiento

Sophon-Realtime v2 se organiza como un sistema de tres procesos coordinados por `gateway.py`: un "thinker" (DuplexJev-27B, que actúa como oídos y cerebro y procesa el audio de entrada directamente sin STT), un "talker" (Sophon-TTS-Flash, servido por vLLM-Omni) y un gateway que gestiona el turn-taking, el barge-in y el bucle de cooperación entre pensador y hablante. Un parche en `plugins/` permite que el texto se transmita al servidor de síntesis a nivel de carácter mientras se escribe, de modo que la respuesta se sintetiza como un flujo continuo. El modelo base declarado es adventists-ai/DuplexJev-27B, con fine-tuning sobre él.

La innovación central es el razonamiento concurrente con el habla: el flujo de pensamiento se ejecuta en paralelo a la generación de voz y se expone opcionalmente al cliente mediante eventos `thought.delta` y `thought.done` sobre el WebSocket. La model card indica que ambos flujos se entrenaron conjuntamente para cooperar. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. El sistema soporta tool calling estilo OpenAI Realtime y modo Live compatible con GPT-Live, LiveKit y Pipecat.

## Capacidades

- Voz full-duplex: escucha mientras el usuario habla y responde ~0,5 s después de que este termina.
- Barge-in: el usuario puede interrumpir al modelo en cualquier momento.
- Razonamiento concurrente con el habla (thinking while talking), con stream de pensamiento opcional.
- Comprensión paralingüística: tono, emoción, énfasis, pausas, risas, suspiros y toses, al procesar el audio directamente sin STT.
- Tool calling / function calling compatible con OpenAI Realtime.
- Modo Live: integración con LiveKit y Pipecat; compatible con GPT-Live.
- Visión: acepta imágenes y frames de cámara (~1 fps) por el mismo WebSocket para conversar sobre lo que ve.
- Clonación de voz zero-shot a partir de un clip de 3–10 s, con barge-in y back-channels en la voz clonada.
- Multilingüe limitado a inglés y chino.
- Personalización de persona mediante system prompt y adaptador LoRA de identidad.

## Casos de uso

- Atención al cliente por voz: el modelo mantiene conversaciones multi-turno con barge-in y responde en ~0,5 s, lo que reduce la latencia percibida frente a pipelines STT→LLM→TTS y permite interrupciones naturales del cliente.
- Agentes de voz para reservas y gestión: con tool calling estilo OpenAI Realtime, el modelo puede consultar disponibilidad en el backend mientras sigue hablando y verbalizar el resultado cuando llega.
- Asistencia en vivo con visión: usando frames de cámara a ~1 fps por el WebSocket, un técnico puede mostrar un equipo o un gráfico y preguntar por él mientras conversa, con razonamiento concurrente sobre la imagen.
- Clonación de voz para accesibilidad: con un clip de 3–10 s se genera una voz personalizada para usuarios que han perdido la suya, manteniendo barge-in y back-channels.
- Integración en centros de contacto con LiveKit o Pipecat: el modo Live actúa como sustituto directo de GPT-Live, permitiendo migrar infraestructura existente sin reescribir el orquestador.
- Asistente conversacional en chino e inglés: para usuarios bilingües que necesitan comprensión de matices emocionales y de énfasis, algo que un pipeline con STT pierde.
- Evaluación de razonamiento hablado: el stream de pensamiento (`thought_events`) permite auditar cómo llega el modelo a una conclusión mientras la verbaliza, útil en investigación sobre razonamiento en voz.

## Benchmarks y rendimiento

| Benchmark | Sophon-Realtime v2 | Sophon-Realtime v1 | Referencia |
|---|---|---|---|
| Big Bench Audio | 97,3 | 81,8 | GPT-Realtime-2 High 96,6; GPT-Realtime-2.1 High 95,8; GPT-Live-1 90,1 |
| VoiceBench BBH | 88,5 | no disponible | no disponible |
| VoiceBench MMSU | 82,3 | no disponible | no disponible |
| VoiceBench OpenBookQA | 93,6 | no disponible | no disponible |
| Paralingüística (11 datasets, 1.035 ítems) | 51,5 | no disponible | GPT-Realtime-2.1 35,6; GPT-audio-1.5 40,9 |
| Entonación (MSPB) | 91,9 | no disponible | no disponible |
| Énfasis de palabra | 96,0 | no disponible | no disponible |
| Tool calling Full-Duplex-Bench v3 (Pass@1) | 49% | 43% | no disponible |

## Requisitos de hardware

- Full precision: una GPU de 80 GB (p. ej. A100 80 GB o H100).
- 4 bits: una GPU consumer de 32 GB (p. ej. RTX 5090; no confirmado en la información disponible para modelos concretos).
- Mac (MLX): ~23 GB de memoria unificada.
- Despliegue: `./serve.sh --gpu 0 --port 8000` levanta los tres procesos (thinker, talker vía vLLM-Omni y gateway) y expone un WebSocket estilo OpenAI Realtime; `warmup.py` precalienta el sistema.
- Latencia: respuesta ~0,5 s tras el fin del turno del usuario (según el autor).
- Throughput: no disponible.
- No se especifican requisitos de VRAM para el componente TTS por separado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Big Bench Audio | Paralingüística | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sophon-Realtime v2 | 29B | no disponible | 97,3 | 51,5 | Apache-2.0 | Pesos abiertos en HF |
| GPT-Realtime-2 High | no disponible | no disponible | 96,6 | no disponible | Propietaria | API de OpenAI |
| GPT-Realtime-2.1 High | no disponible | no disponible | 95,8 | 35,6 | Propietaria | API de OpenAI |
| GPT-Live-1 | no disponible | no disponible | 90,1 | no disponible | Propietaria | API de OpenAI |

La comparación se limita a los modelos citados en la model card; no se dispone de datos de otros modelos de voz abiertos full-duplex en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; no hay soporte declarado de castellano.
- Visión, clonación de voz, tool calling y modo Live están disponibles en el Space y la API, pero la model card indica que el paquete abierto los recibe "en la actualización de esta semana"; verificar el estado real del repo antes de desplegar en producción.
- Riesgo de alucinación: no se documentan tasas; el modo de razonamiento concurrente puede verbalizar conclusiones antes de que el pensamiento las confirme si el mecanismo de retención falla.
- Sesgos: no documentados en la información disponible.
- Clonación de voz: el autor recomienda clonar solo la propia voz o voces con permiso; implica riesgos de suplantación y obligaciones legales en la UE.
- La licencia Apache-2.0 permite uso comercial, pero el LoRA de identidad y los prompts de personalidad pueden requerir revisión propia antes de redistribuir.
- El repo pesa 59,2 GB; el despliegue completo requiere gestionar tres procesos y dependencias de vLLM-Omni.
- No se especifican longitud de contexto ni límites de duración de sesión, lo que dificulta dimensionar conversaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B
- Modelo base DuplexJev-27B: https://huggingface.co/adventists-ai/DuplexJev-27B
- Repositorio DuplexJev en GitHub: https://github.com/adventists-ai/duplexjev
- Space de demostración: https://huggingface.co/spaces/adventists-ai/Sophon-Realtime-v2
