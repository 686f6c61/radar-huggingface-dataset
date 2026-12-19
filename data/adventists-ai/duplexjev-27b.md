# adventists-ai/DuplexJev-27B

## Resumen

DuplexJev-27B (v2.0) es un modelo de lenguaje y audio de tipo speech-to-decision desarrollado por adventists-ai. Su propuesta es inusual: en lugar de transcribir el habla y razonar sobre el texto resultante, recibe audio crudo y devuelve decisiones tipadas como distribuciones de un solo token (por ejemplo, si el usuario ha terminado de hablar, que palabra ha enfatizado o si su tono es de enfado). Esta orientacion lo convierte en una capa de escucha para agentes de voz full-duplex, donde la latencia de la deteccion de turno y la lectura de prosodia son criticas.

La version 2.0 sustituye al anterior DuplexJev-32B-Para v1.5 por un backbone hibrido de 27.285.834.880 parametros (27B) que, segun el autor, supera al modelo de 32B en la mayoria de tareas evaluadas y cabe en una unica GPU de 80 GB. El modelo se distribuye bajo licencia Apache-2.0, lo que elimina las restricciones de uso comercial que suelen acompanar a los modelos de voz de gran tamano. Su relevancia actual radica en que cubre un nicho mal servido: la deteccion de fin de turno y el analisis paralinguistico en tiempo real, con soporte para nueve idiomas o variantes (zh, en, ja, ko, vi, th, ar, ru, yue).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone hibrido de 27B, base Qwen/Qwen3.8-27B, con adaptacion de audio (tag ultravox) |
| Parametros totales | 27.285.834.880 |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (valor usado en el ejemplo de despliegue con vLLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en, ja, ko, vi, th, ar, ru, yue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria vllm) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B como backbone y le incorpora una capa de percepcion de audio, segun la etiqueta `ultravox` del Hub, que indica una adaptacion del tipo encoder de audio mas proyector hacia el modelo de lenguaje. El autor describe el backbone como hibrido, aunque no detalla en la informacion disponible que componentes hibridos concretos emplea. El pipeline declarado es `audio-text-to-text`, y el modelo funciona en dos modos: un modo de decision, en el que cada pregunta se responde como una distribucion de un solo token sin transcripcion ni decodificacion, y un modo de chat en el que genera texto listo para ser leido en voz alta.

Un detalle tecnico destacable es que varias preguntas sobre el mismo clip de audio comparten una unica pasada hacia adelante, lo que reduce el coste cuando se quieren obtener simultaneamente deteccion de turno, genero, emocion y enfasis. El autor no publica el numero de tokens de entrenamiento ni la composicion del dataset, pero si advierte que algunos conjuntos de evaluacion (el split de entrenamiento de Easy-Turn y el conjunto de entrenamiento de Smart Turn v3.2) estan incluidos en la mezcla de entrenamiento, por lo que sus resultados son in-distribution. No se menciona el uso de RLHF o DPO.

## Capacidades

- Deteccion de fin de turno (turn-taking) en tiempo real, con decision a los 0,2 s de cada pausa.
- Analisis paralinguistico: genero del hablante, emocion, enfasis de palabra, pausas y prosodia.
- Respuesta a preguntas de tipo decision como distribuciones de un solo token, sin transcripcion intermedia.
- Modo de chat con razonamiento en voz alta antes de dar una respuesta, pensado para que el texto generado se locute.
- Soporte multilingue en zh, en, ja, ko, vi, th, ar, ru y yue.
- Capacidad de seguir instrucciones de formato, longitud, idioma y estilo en el modo de chat (IFEval prompt-level strict de 63,0).
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Deteccion de fin de turno en agentes de voz full-duplex: el modelo decide si el usuario ha terminado de hablar a partir de 0,2 s de pausa, lo que permite al agente responder sin cortar al usuario ni esperar de mas. Es adecuado porque su tarea principal es precisamente esta y se evalua contra LiveKit Turn Detector y Smart Turn v3.2.
- Atencion al cliente telefonica automatizada: el modelo puede leer la emocion y el enfasis del cliente en cada turno para modular la respuesta del agente (por ejemplo, detectar enfado y escalar a un humano), gracias a sus tareas de emocion y prosodia.
- Enrutamiento por intencion en call centers: con una pregunta de decision disenada como una linea de texto (pregunta mas opciones), el modelo clasifica la llamada en una categoria sin transcribir el audio, lo que ahorra latencia y coste de ASR.
- Asistentes de voz multilingues en Asia-Pacifico: cubre zh, ja, ko, vi, th y yue, ademas de en, ar y ru, lo que permite un unico modelo para mercados con alfabetos y prosodias muy distintas.
- Analisis de calidad de llamadas: el modelo puede etiquetar genero, emocion y enfasis sobre grabaciones ya existentes para auditar conversaciones, reutilizando una sola pasada por clip para varias preguntas.
- Sistemas de subtitulado con marcas prosodicas: en modo chat, el modelo genera texto listo para locucion y puede anadir informacion de enfasis o pausa para sistemas de sintesis de voz expresiva.
- Pruebas de aceptacion de agentes de voz: el harness y los conjuntos de evaluacion publicados (eot-bench, Smart Turn v3.2, MSPB, EMO-pack) permiten usar el modelo como referencia en pipelines de evaluacion continua.

## Benchmarks y rendimiento

Resultados publicados en la model card (lectura de un solo token, PyTorch; porcentaje de acierto salvo indicacion):

| Tarea | DuplexJev-32B-Para v1.5 | DuplexJev-27B v2.0 |
|---|---:|---:|
| Genero / emocion (800 cada uno) | 93,0 / 89,0 | 98,0 / 89,6 |
| Easy-Turn (in-domain) | 95,3 | 95,8 |
| StressTest / StressPresso | 85,3 / 89,1 | 86,7 / 90,6 |
| DEBATE held-out (zh): enfasis / pausa | 90,7 / 81,4 | 96,0 / 86,1 |
| Discurso neutro a "ninguna palabra enfatizada": zh / en / en-sintetico | 98,0 / 77,9 / 98,1 | 99,7 / 92,0 / 98,9 |
| Pares minimos (zh): neutro / enfatizado | 92,9 / 37,4 | 97,1 / 47,3 |
| MSPB, seis tareas de prosodia (160 items) | 71,3 | 91,9 |
| EMO-pack, media de CREMA-D / ESD-en / ESD-zh | 88,1 | 88,8 |
| LISTEN (EACL 2026), media de las 4 condiciones solo audio | 37,6 | 38,2 |
| MMSU (5.000 items) | 68,4 (v1.3) | 75,5 |

Deteccion de turno en LiveKit eot-bench (conjunto de validacion, decision a 0,2 s de cada pausa, modo rapido; falsos cortes con espera maxima de 300 / 600 ms, menor es mejor):

| Modelo | Ingles | Chino |
|---|---:|---:|
| LiveKit Turn Detector v1 | 9,9 / 4,5 % | 20,6 / 8,7 % |
| DuplexJev-32B-Para v1.5 | 17,7 / 7,0 % | 41,0 / 13,3 % |
| DuplexJev-27B v2.0 | 16,7 / 7,2 % | 35,0 / 11,7 % |
| Smart Turn v3.2 | 35,2 / 14,8 % | 42,9 / 13,2 % |

Conjunto de test de Pipecat Smart Turn v3.2 (ingles y chino, 8.749 clips, exactitud con umbral 0,5):

| Modelo | Todos | Ingles | Chino |
|---|---:|---:|---:|
| Smart Turn v3.2 | — | 94,7 | 90,5 |
| DuplexJev-32B-Para v1.5 | 94,4 | — | 94,6 |
| DuplexJev-27B v2.0 | 95,1 | 95,2 | 94,6 |

Modo chat (sin thinking, 300 items muestreados por conjunto, entrada tipada):

| BBH | MMSU | OpenBookQA | IFEval (prompt-level strict) |
|---:|---:|---:|---:|
| 78,0 | 74,7 | 89,3 | 63,0 |

## Requisitos de hardware

- El autor indica que el modelo cabe en una unica GPU de 80 GB para el despliegue con vLLM; no publica cifras de VRAM para cuantizaciones menores.
- GPU recomendadas: A100 80 GB o H100 80 GB para inferencia en precision completa con vLLM.
- No se documenta si cabe en GPU de consumo (RTX 4090 de 24 GB u otras); con 27,3B parametros en safetensors y un repositorio de 54,6 GB, seria necesario cuantizar y no hay datos publicados de ese escenario.
- Despliegue: vLLM con el extra de audio (`vllm[audio]>=0.29`) y el paquete `duplexjev-vllm>=0.5`, usando `--max-model-len 4096` y la plantilla `chat_template_cowork.jinja` con `--chat-template-content-format string`.
- Latencia y throughput: no disponible. El autor solo indica que varias preguntas sobre el mismo clip comparten una pasada hacia adelante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| DuplexJev-27B v2.0 | 27,3B | 4096 | Speech-to-decision y chat de voz full-duplex | Apache-2.0 |
| DuplexJev-32B-Para v1.5 | 32B (no detallado) | no disponible | Generacion anterior del mismo autor | no disponible |
| LiveKit Turn Detector v1 | no disponible | no disponible | Deteccion de fin de turno especializada | no disponible |
| Smart Turn v3.2 | no disponible | no disponible | Deteccion de fin de turno especializada | no disponible |

En eot-bench, DuplexJev-27B v2.0 obtiene 16,7 / 7,2 % en ingles y 35,0 / 11,7 % en chino, frente a 9,9 / 4,5 % y 20,6 / 8,7 % de LiveKit Turn Detector v1 y 35,2 / 14,8 % y 42,9 / 13,2 % de Smart Turn v3.2. En el test de Smart Turn v3.2, DuplexJev-27B v2.0 alcanza 95,1 global frente a 94,7 en ingles y 90,5 en chino de Smart Turn v3.2, aunque este resultado es in-distribution para DuplexJev.

## Limitaciones y advertencias

- Varios resultados de la model card son in-distribution: el split de entrenamiento de Easy-Turn y el conjunto de entrenamiento de Smart Turn v3.2 estan en la mezcla de entrenamiento, por lo que las cifras de esas tareas no reflejan generalizacion.
- Los resultados en tareas dificiles de prosodia siguen siendo bajos: pares minimos en chino con enfasis, 47,3 %; LISTEN, 38,2 % de media en las cuatro condiciones solo audio.
- La deteccion de enfasis en discurso neutro en ingles alcanza 92,0 %, frente a 99,7 % en chino y 98,9 % en ingles sintetico, lo que sugiere una brecha entre idiomas.
- No se documenta el proceso de entrenamiento ni la composicion del dataset, por lo que no se pueden evaluar sesgos de datos ni riesgos de contaminacion mas alla de lo que el propio autor declara.
- El modo de decision depende de una plantilla de chat concreta (`chat_template_cowork.jinja`) y de un formato de contenido en cadena; cambiar la plantilla puede alterar los resultados.
- La licencia Apache-2.0 permite uso comercial, pero el modelo hereda las caracteristicas del backbone Qwen/Qwen3.8-27B, cuyos terminos no se detallan en la informacion disponible.
- No hay datos publicados sobre cuantizacion, latencia ni throughput, lo que dificulta planificar despliegues fuera de una GPU de 80 GB.
- El modelo no esta disenado para transcripcion ni para generacion de texto largo; su modo de chat esta orientado a respuestas locutables breves.

## Enlaces

- Hugging Face: https://huggingface.co/adventists-ai/DuplexJev-27B
- Repositorio GitHub: https://github.com/adventists-ai/duplexjev
- Paper arXiv: https://arxiv.org/abs/2610.02638
- Paquete PyPI: https://pypi.org/project/duplexjev-vllm/
- Espejo en ModelScope: https://www.modelscope.cn/models/AdventistsAI/DuplexJev-27B
- Demo en Spaces: https://huggingface.co/spaces/adventists-ai/adventists-ai-duplexjev-27b
- Coleccion DuplexJev: https://huggingface.co/collections/adventists-ai/duplexjev-6acc69e95e4fc69acd09adaf
- Documentacion de preguntas: https://github.com/adventists-ai/duplexjev/blob/main/docs/questions.md
- LiveKit eot-bench: https://github.com/livekit/eot-bench
- Smart Turn v3.2 (Pipecat): https://huggingface.co/datasets/pipecat-ai/smart-turn-data-v3.2-test
