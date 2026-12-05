# adventists-ai/DuplexJev-27B

## Resumen

DuplexJev-27B es un modelo de voz de extremo a extremo desarrollado por adventists-ai que combina un encoder de reconocimiento de voz con un modelo de lenguaje de gran tamano para producir decisiones tipadas sobre el habla en un solo paso de decodificacion. La version 2.0 abandona el backbone de 32B de la generacion anterior y se apoya en una arquitectura hibrida de 27B, con un encoder Qwen3-ASR-0.6B congelado, un conector y el modelo de lenguaje de Qwen3.8-27B con LoRAs fusionados en bf16. El resultado son aproximadamente 27.285 millones de parametros y un repositorio de 54,6 GB distribuido en 14 shards.

El modelo resuelve un problema concreto en el ambito de los asistentes de voz: extraer informacion paralinguistica y pragmatica del audio (genero, emocion, turnos de palabra, enfasis, pausas, sonidos no verbales, estilo de habla) sin necesidad de generar texto libre. En lugar de decodificar tokens secuencialmente, lee decisiones cerradas del habla como una distribucion de un unico token del LLM, lo que permite responder en paralelo a multiples preguntas sobre el mismo clip con cero pasos de decodificacion. Es relevante ahora porque mejora a la generacion de 32B en deteccion de fin de turno, prosodia y emocion con menos parametros, y ademas mantiene conversacion hablada y razonamiento explicito cuando se le pide.

El modelo soporta nueve idiomas (chino, ingles, japones, coreano, vietnamita, tailandes, arabe, ruso y cantones), se distribuye bajo licencia Apache 2.0 y esta pensado para servirse con vLLM mediante un plugin especifico. Su ventana de contexto operativa en los ejemplos de despliegue es de 4096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: encoder de voz Qwen3-ASR-0.6B congelado + conector + modelo de lenguaje Qwen3.8-27B con LoRAs fusionados |
| Parametros totales | 27.285.834.880 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (valor usado en el despliegue de ejemplo con vLLM); no se especifica el maximo arquitectonico |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | zh, en, ja, ko, vi, th, ar, ru, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (14 shards, bf16, ~55 GB) |

## Arquitectura y entrenamiento

DuplexJev-27B emplea una arquitectura hibrida de tres componentes: un encoder de voz Qwen3-ASR-0.6B que permanece congelado, un conector que proyecta las representaciones acusticas al espacio del modelo de lenguaje, y el backbone de lenguaje de Qwen3.8-27B con adaptadores LoRA fusionados en los pesos finales. La innovacion central es el mecanismo de lectura de decisiones: el modelo formula cada pregunta cerrada como una eleccion entre opciones y extrae la respuesta directamente de la distribucion de un unico token, lo que elimina la decodificacion autoregresiva para esas tareas y permite lanzar en paralelo muchas consultas sobre el mismo audio. El audio se lee a su longitud real, tal como indica la opcion `audio_full_length: true` en la configuracion.

La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset. Si se menciona que el conjunto de entrenamiento incluye el split de entrenamiento de Smart Turn v3.2 y el split in-domain de Easy-Turn, lo que convierte algunos resultados en mediciones dentro de la distribucion. Tambien se advierte que el audio de entrenamiento para emocion y sonidos no verbales es mayoritariamente actuado, lo que explica el descenso de rendimiento en conversacion natural. No se documenta el uso de RLHF o DPO.

## Capacidades

- Preguntas y respuestas habladas: responde a preguntas formuladas oralmente con texto listo para ser sintetizado.
- Clasificacion de genero y emocion a partir del audio.
- Deteccion de turno de palabra (turn-taking) y de fin de turno con umbrales configurables de espera.
- Extraccion de significado del enfasis: identifica que palabra esta acentuada y si ninguna lo esta.
- Deteccion de pausas y de sonidos no verbales (por ejemplo, risas).
- Identificacion de estilo de habla y rasgos prosodicos.
- Razonamiento explicito en voz alta cuando se le pide, con formato de respuesta guiado por prompt de sistema.
- Lectura de decisiones cerradas como distribucion de un unico token, con cero pasos de decodificacion.
- Soporte multilingue en nueve idiomas, con especial rendimiento en ingles y chino.
- Capacidad de conversacion multi-turno en modo chat.
- No se documenta soporte de tool calling ni de function calling.

## Casos de uso

- Deteccion de fin de turno en agentes de voz: el modelo evalua si el usuario ha terminado de hablar 0,2 s despues de cada pausa, con tasas de corte falso del 16,7 % en ingles y del 35,0 % en chino cuando el agente puede esperar hasta 300 ms. Es adecuado para integrarse en pipelines de telefonia y asistentes conversacionales que necesitan reducir interrupciones.
- Moderacion y analisis de emocion en centros de llamadas: clasifica emocion y genero sobre el audio de cada intervencion, lo que permite enrutar llamadas o activar protocolos de escalado cuando se detecta malestar.
- Analisis de prosodia para investigacion linguistica: las tareas de MSPB y los conjuntos StressTest y StressPresso permiten estudiar el enfasis y las pausas en corpus de habla con una precision medida del 91,9 % en las seis tareas de prosodia de MSPB.
- Asistentes de voz con respuesta hablada natural: con el prompt de sistema recomendado, responde en una o dos frases para charla informal y razona paso a paso cuando la pregunta exige calculo o eleccion entre opciones, lo que encaja en altavoces inteligentes y asistentes embebidos.
- Evaluacion de calidad de locucion y doblaje: la deteccion de enfasis, pausas y estilo de habla permite auditar grabaciones y comparar interpretaciones de un mismo guion.
- Sistemas de accesibilidad para personas con dificultades del habla: la deteccion de pausas y de fin de turno ayuda a construir interfaces que respeten ritmos de habla lentos o irregulares.
- Analisis de reuniones y transcripcion enriquecida: combina la transcripcion con etiquetas de emocion, enfasis y turnos para generar actas con informacion pragmatica adicional.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con el mismo harness y los mismos items para ambas generaciones (% de acierto salvo indicacion):

| Prueba | 32B-Para v1.5 | 27B v2.0 |
|---|---:|---:|
| Genero / emocion (800 cada uno) | 93,0 / 89,0 | 98,0 / 89,6 |
| Easy-Turn (in-domain) | 95,3 | 95,8 |
| Significado del enfasis: StressTest / StressPresso | 85,3 / 89,1 | 86,7 / 90,6 |
| DEBATE held-out (zh): enfasis / pausa | 90,7 / 81,4 | 96,0 / 86,1 |
| Habla neutra sin palabra acentuada: zh / en / en-sintetico | 98,0 / 77,9 / 98,1 | 99,7 / 92,0 / 98,9 |
| Pares minimos (zh): neutro / acentuado | 92,9 / 37,4 | 97,1 / 47,3 |
| MSPB, seis tareas de prosodia (160 items) | 71,3 | 91,9 |
| EMO-pack, media de CREMA-D / ESD-en / ESD-zh | 88,1 | 88,8 |
| LISTEN (EACL 2026), media de las 4 condiciones solo audio | 37,6 | 38,2 |
| MMSU (5.000 items) | 68,4 | 75,5 |

Deteccion de fin de turno con LiveKit eot-bench (conjunto de validacion, decision a 0,2 s de cada pausa, modo rapido; porcentaje de cortes falsos con espera maxima de 300 / 600 ms, menor es mejor):

| Modelo | Ingles | Chino |
|---|---:|---:|
| LiveKit Turn Detector v1 | 9,9 / 4,5 % | 20,6 / 8,7 % |
| DuplexJev-32B-Para v1.5 | 17,7 / 7,0 % | 41,0 / 13,3 % |
| DuplexJev-27B v2.0 | 16,7 / 7,2 % | 35,0 / 11,7 % |
| Smart Turn v3.2 | 35,2 / 14,8 % | 42,9 / 13,2 % |

Conjunto de test de Pipecat Smart Turn v3.2 (ingles y chino, 8.749 clips, exactitud con umbral 0,5):

| Modelo | Global | Ingles | Chino |
|---|---:|---:|---:|
| Smart Turn v3.2 | no disponible | 94,7 | 90,5 |
| DuplexJev-32B-Para v1.5 | 94,4 | no disponible | 94,6 |
| DuplexJev-27B v2.0 | 95,1 | 95,2 | 94,6 |

Modo chat, sin thinking, 300 items muestreados por conjunto, entrada tipada:

| BBH | MMSU | OpenBookQA | IFEval (prompt-level strict) |
|---:|---:|---:|---:|
| 78,0 | 74,7 | 89,3 | 63,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 55 GB en bf16, lo que requiere una GPU de 80 GB.
- GPU recomendadas: una unica A100 de 80 GB o H100 de 80 GB; no se documentan configuraciones multi-GPU en la model card.
- No cabe en GPU de consumo (RTX 4090 de 24 GB o similares) con los pesos publicados en bf16; no se ofrecen cuantizaciones alternativas.
- Despliegue recomendado: vLLM con `vllm[audio]>=0.29` y el plugin `duplexjev-vllm>=0.5`, usando `--max-model-len 4096` y la plantilla `chat_template_cowork.jinja` con formato de contenido string.
- Alternativa de descarga: espejo en ModelScope (`AdventistsAI/DuplexJev-27B`).
- Latencia y throughput: no se publican cifras de latencia ni de tokens por segundo; la lectura de decisiones en un unico token elimina los pasos de decodificacion en tareas cerradas, lo que reduce la latencia frente a la generacion autoregresiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DuplexJev-27B v2.0 | 27,3B | 4096 tokens en despliegue de ejemplo | Voz a decision con encoder ASR + LLM | Apache 2.0 | Hugging Face y ModelScope |
| DuplexJev-32B-Para v1.5 | no disponible | no disponible | Generacion anterior, mismo enfoque | Apache 2.0 | Hugging Face |
| LiveKit Turn Detector v1 | no disponible | no disponible | Deteccion de fin de turno especializada | no disponible | no disponible |
| Smart Turn v3.2 | no disponible | no disponible | Deteccion de fin de turno especializada | no disponible | Hugging Face (dataset de test) |

Frente a la generacion de 32B, el modelo de 27B mejora en genero, enfasis, prosodia y MMSU, y reduce los cortes falsos en chino de 41,0 % a 35,0 % con espera de 300 ms. Frente a LiveKit Turn Detector v1, el modelo especializado sigue siendo mejor en deteccion de turno pura, mientras que DuplexJev cubre ademas emocion, prosodia y conversacion.

## Limitaciones y advertencias

- El audio de entrenamiento para emocion y sonidos no verbales es mayoritariamente actuado; el rendimiento en conversacion natural es inferior al de los conjuntos de prueba.
- Las respuestas de acento describen como suena una persona, no de donde procede; no deben usarse para tomar decisiones sobre personas.
- El split de entrenamiento de Smart Turn v3.2 y el split in-domain de Easy-Turn estan incluidos en la mezcla de entrenamiento, por lo que esos resultados son dentro de la distribucion y no deben interpretarse como generalizacion.
- La deteccion de fin de turno en chino sigue siendo claramente peor que en ingles (35,0 % frente a 16,7 % de cortes falsos con espera de 300 ms).
- Los pares minimos en chino con palabra acentuada solo alcanzan el 47,3 % de acierto, lo que indica dificultad para discriminar enfasis sutil.
- Riesgo de alucinacion en modo chat y en razonamiento explicito: las respuestas generadas en texto libre no estan verificadas contra el audio.
- La ventana de contexto de 4096 tokens limita conversaciones largas y clips de audio extensos.
- No se documenta soporte de tool calling ni de function calling, lo que restringe su uso en pipelines de agentes con herramientas externas.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece informacion sobre sesgos demograficos ni sobre el origen de los datos de entrenamiento.
- El modelo tiene 2 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adventists-ai/DuplexJev-27B
- Paper: https://arxiv.org/abs/2610.02638
- Codigo: https://github.com/adventists-ai/duplexjev
- Ejemplo de cliente vLLM: https://github.com/adventists-ai/duplexjev/blob/main/examples/vllm_client.py
- Generacion anterior: https://huggingface.co/adventists-ai/DuplexJev-32B-Para
- LiveKit eot-bench: https://github.com/livekit/eot-bench
- Dataset de test de Smart Turn v3.2: https://huggingface.co/datasets/pipecat-ai/smart-turn-data-v3.2-test
