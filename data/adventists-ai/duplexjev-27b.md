# adventists-ai/DuplexJev-27B

## Resumen

DuplexJev-27B es un modelo de audio-texto-a-texto desarrollado por adventists-ai, especializado en lo que el autor denomina "speech-to-decision": convertir audio en bruto en decisiones tipadas de un solo token, sin transcripcion ni decodificacion autoregresiva. Responde preguntas como si el usuario ha terminado de hablar, que palabra ha enfatizado, o si su tono es de enfado, risa o susurro, devolviendo cada respuesta como una distribucion sobre opciones predefinidas. Esta pensado como la capa de escucha de agentes de voz full-duplex.

La version 2.0 se construye sobre un backbone hibrido de 27.285.834.880 parametros derivado de Qwen/Qwen3.8-27B, con licencia Apache-2.0 y despliegue pensado para una unica GPU de 80 GB mediante vLLM. Segun el autor, supera a la generacion anterior de 32B en la mayoria de tareas de paralinguistica, deteccion de turno y prosodia, manteniendo el mismo formato de prompt.

El modelo cubre nueve idiomas (chino, ingles, japones, coreano, vietnamita, tailandes, arabe, ruso y cantonés) y combina dos modos: uno de decision de un solo token para senales acusticas y otro de chat conversacional con razonamiento explicito para respuestas habladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone hibrido (derivado de Qwen/Qwen3.8-27B); no se detalla la composicion interna |
| Parametros totales | 27.285.834.880 |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (valor usado en el ejemplo de despliegue con vLLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en, ja, ko, vi, th, ar, ru, yue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y lo adapta como modelo de audio, siguiendo la estela de la familia Ultravox (etiqueta presente en el repositorio). La innovacion central es el mecanismo de lectura de un solo token: en lugar de transcribir el audio y despues razonar sobre el texto, el modelo expone directamente una distribucion sobre las opciones de una pregunta formulada en lenguaje natural, de modo que varias preguntas sobre el mismo clip comparten una unica pasada forward. Esto reduce la latencia y elimina la dependencia de un modulo ASR separado.

El autor indica que el backbone es hibrido y que la version 2.0 "oye mas" que la generacion anterior de 32B, pero no se detalla en la informacion disponible la composicion exacta de la arquitectura, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. Se menciona que el conjunto de entrenamiento incluye el split de entrenamiento de Smart Turn v3.2, lo que convierte algunos resultados en in-distribution, y que el audio de eot-bench no forma parte de los datos de entrenamiento.

## Capacidades

- Deteccion de fin de turno (turn-taking) en conversaciones de voz, con decision temprana a los 0,2 s de pausa.
- Clasificacion paralinguistica: genero del hablante, emocion, risa, susurro.
- Analisis de prosodia: identificacion de la palabra enfatizada y del patron de pausas.
- Extraccion de significado a partir del enfasis (stress) en chino e ingles.
- Deteccion de habla neutra sin palabra enfatizada.
- Respuesta a preguntas habladas en modo chat, con razonamiento explicito antes de concluir.
- Salida en texto listo para ser sintetizado por voz (sin markdown ni anotaciones).
- Soporte multilingue en nueve idiomas, con especial cobertura de chino e ingles.
- Preguntas personalizables: el usuario define una linea de texto con la pregunta y las opciones.
- Capacidad de reutilizar una misma pasada forward para multiples preguntas sobre el mismo audio.

## Casos de uso

- Deteccion de fin de turno en agentes de voz: el modelo decide en 0,2 s si el usuario ha terminado, permitiendo que el asistente responda sin esperas artificiales y reduciendo los cortes falsos en ingles (16,7 %) y chino (35,0 %) a 300 ms.
- Enrutamiento por emocion en atencion al cliente: clasificar el tono del usuario (enfado, risa, neutral) en un unico token para derivar la llamada a un agente humano o ajustar la respuesta del bot.
- Analisis de prosodia en investigacion linguistica: identificar que palabra ha enfatizado un hablante en chino o ingles para estudiar patrones de enfasis en corpus de habla.
- Moderacion de reuniones y transcripcion enriquecida: anotar pausas, enfasis y emociones sobre grabaciones para generar resumenes con senales acusticas.
- Asistentes de voz full-duplex: usar el modelo como capa de escucha que alimenta a un LLM conversacional, compartiendo una sola pasada forward para turno, genero y emocion.
- Evaluacion de calidad de sintesis de voz: comparar si un TTS reproduce correctamente el enfasis y las pausas esperadas en pares minimos.
- Deteccion de habla neutra en sistemas de subtitulado: descartar falsos positivos de enfasis antes de aplicar formato.
- Chat de voz con razonamiento: responder preguntas habladas que requieren calculo o eleccion entre opciones, verbalizando los pasos antes de la conclusion.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentaje de acierto salvo indicacion), comparando 32B-Para v1.5 con 27B v2.0:

| Tarea | 32B-Para v1.5 | 27B v2.0 |
|---|---:|---:|
| gender / emotion (800 cada uno) | 93,0 / 89,0 | 98,0 / 89,6 |
| Easy-Turn (in-domain) | 95,3 | 95,8 |
| StressTest / StressPresso | 85,3 / 89,1 | 86,7 / 90,6 |
| DEBATE held-out (zh): stress / pause | 90,7 / 81,4 | 96,0 / 86,1 |
| Habla neutra: zh / en / en-synthetic | 98,0 / 77,9 / 98,1 | 99,7 / 92,0 / 98,9 |
| Pares minimos (zh): neutro / enfatico | 92,9 / 37,4 | 97,1 / 47,3 |
| MSPB, seis tareas de prosodia (160 items) | 71,3 | 91,9 |
| EMO-pack (media CREMA-D / ESD-en / ESD-zh) | 88,1 | 88,8 |
| LISTEN (EACL 2026), media de 4 condiciones | 37,6 | 38,2 |
| MMSU (5.000 items) | 68,4 (v1.3) | 75,5 |

LiveKit eot-bench (validacion, decision a 0,2 s, cortes falsos a 300 / 600 ms, menor es mejor):

| Modelo | Ingles | Chino |
|---|---:|---:|
| LiveKit Turn Detector v1 | 9,9 / 4,5 % | 20,6 / 8,7 % |
| DuplexJev-32B-Para v1.5 | 17,7 / 7,0 % | 41,0 / 13,3 % |
| DuplexJev-27B v2.0 | 16,7 / 7,2 % | 35,0 / 11,7 % |
| Smart Turn v3.2 | 35,2 / 14,8 % | 42,9 / 13,2 % |

Pipecat Smart Turn v3.2 test set (8.749 clips, umbral 0,5, exactitud):

| Modelo | Global | Ingles | Chino |
|---|---:|---:|---:|
| Smart Turn v3.2 | no disponible | 94,7 | 90,5 |
| DuplexJev-32B-Para v1.5 | 94,4 | no disponible | 94,6 |
| DuplexJev-27B v2.0 | 95,1 | 95,2 | 94,6 |

Modo chat (entrada tipada, 300 items por set): BBH 78,0; MMSU 74,7; OpenBookQA 89,3; IFEval (prompt-level strict) 63,0.

## Requisitos de hardware

- VRAM estimada: aproximadamente 80 GB para los pesos en precision completa; no se detalla el consumo con cuantizacion.
- GPU recomendadas: una unica GPU de 80 GB (A100 80 GB, H100 80 GB) segun el autor.
- GPU de consumo: no se confirma que quepa en RTX 4090 (24 GB) ni en otras consumer; el tamano del repositorio es de 54,6 GB.
- Despliegue: vLLM >= 0.29 con extra de audio, plantilla de chat chat_template_cowork.jinja y formato de contenido string; paquete duplexjev-vllm >= 0.5.
- Latencia: decision de turno a 0,2 s de pausa en los benchmarks; no se publican cifras de throughput.
- Alternativa de descarga: espejo en ModelScope.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| DuplexJev-27B v2.0 | 27,3 B | 4096 | Audio a decision de un token + chat | Apache-2.0 | Hugging Face, ModelScope |
| DuplexJev-32B-Para v1.5 | 32 B | no disponible | Generacion anterior, paralinguistica | no disponible en la informacion | Familia DuplexJev |
| LiveKit Turn Detector v1 | no disponible | no disponible | Deteccion de fin de turno | no disponible | LiveKit |
| Smart Turn v3.2 | no disponible | no disponible | Deteccion de fin de turno | no disponible | Pipecat |

En eot-bench, DuplexJev-27B queda por detras de LiveKit Turn Detector v1 en cortes falsos (16,7 % frente a 9,9 % en ingles) pero supera a Smart Turn v3.2. En el test set de Smart Turn v3.2, DuplexJev-27B obtiene 95,1 % global frente a 94,7 % en ingles de Smart Turn, aunque ese resultado es in-distribution.

## Limitaciones y advertencias

- Varios resultados son in-distribution: el split de entrenamiento de Smart Turn v3.2 y el conjunto Easy-Turn forman parte del entrenamiento, por lo que las cifras deben interpretarse con cautela.
- El rendimiento en pares minimos con enfasis en chino es bajo (47,3 %), lo que sugiere dificultad para discriminar enfasis en casos sutiles.
- El rendimiento en LISTEN es limitado (38,2 % de media), muy por debajo de las tareas especificas de prosodia.
- La deteccion de turno en chino sigue siendo notablemente peor que en ingles (35,0 % frente a 16,7 % de cortes falsos a 300 ms).
- No se detalla la composicion del dataset de entrenamiento ni los posibles sesgos de genero, emocion o idioma.
- El modelo no transcribe: no debe usarse como sistema ASR.
- El contexto maximo documentado es de 4096 tokens, adecuado para clips cortos pero no para audio largo.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.8-27B debe verificarse por separado.
- No se publican datos sobre cuantizacion, por lo que el despliegue en hardware de menos de 80 GB no esta validado.

## Enlaces

- Hugging Face: https://huggingface.co/adventists-ai/DuplexJev-27B
- Repositorio GitHub: https://github.com/adventists-ai/duplexjev
- Paper arXiv: https://arxiv.org/abs/2610.02638
- Paquete PyPI: https://pypi.org/project/duplexjev-vllm/
- Espejo ModelScope: https://www.modelscope.cn/models/AdventistsAI/DuplexJev-27B
- Coleccion de la familia: https://huggingface.co/collections/adventists-ai/duplexjev-6acc69e95e4fc69acd09adaf
- Documentacion de preguntas: https://github.com/adventists-ai/duplexjev/blob/main/docs/questions.md
- LiveKit eot-bench: https://github.com/livekit/eot-bench
- Dataset Smart Turn v3.2: https://huggingface.co/datasets/pipecat-ai/smart-turn-data-v3.2-test
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
