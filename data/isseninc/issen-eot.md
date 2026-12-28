# isseninc/issen-eot

## Resumen

ISSEN-EOT v1.3 es un modelo de deteccion de fin de turno (*end-of-turn*) y de interrupciones para sistemas de voz en tiempo real, desarrollado por isseninc. Su funcion es decidir si un silencio en el audio marca el final de la intervencion del hablante o una pausa a mitad de frase, y predecir si la otra persona esta a punto de tomar la palabra. Se distribuye como un unico checkpoint para audio de un canal (con texto de conversacion opcional) y para audio de dos canales a 50 Hz, y no requiere transcripcion.

El modelo se construye sobre `mistralai/Voxtral-Mini-4B-Realtime-2602` como *backbone*, con un segundo codificador de audio tomado de `Qwen/Qwen3-ASR-1.7B`. La version 1.3 (diciembre de 2026) anade ese segundo codificador para corregir errores de percepcion en entornos ruidosos, mejora el rendimiento en pausas tras respuestas muy cortas y reduce la latencia media de respuesta en el benchmark eot-bench de LiveKit a 598 ms, frente a 652 ms de la version 1.0.

Es relevante porque el caso de uso original, una aplicacion de aprendizaje de idiomas, presenta pausas de hasta 6 segundos, mezcla de idiomas y pronunciacion defectuosa, condiciones en las que los modelos de deteccion de turno disponibles rendian mal. La licencia Apache 2.0 y la disponibilidad de pesos abiertos facilitan su integracion en agentes de voz full-duplex.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de clasificacion de audio basado en `Voxtral-Mini-4B-Realtime-2602` con un segundo codificador de audio de `Qwen/Qwen3-ASR-1.7B` |
| Parametros totales | No disponible (el backbone Voxtral-Mini-4B lo sugiere, pero la model card no declara el total del checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en terminos de tokens; opera sobre flujos de audio de 16 kHz, en un canal o en dos canales a 50 Hz |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 15: en, es, fr, de, it, pt, nl, tr, ar, hi, id, ja, ko, zh, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio ocupa 3,1 GB) |

## Arquitectura y entrenamiento

El modelo es un clasificador de audio que combina dos encoders de audio: uno procedente de `mistralai/Voxtral-Mini-4B-Realtime-2602` y otro de `Qwen/Qwen3-ASR-1.7B`. La principal innovacion de la version 1.3 es el uso de ese segundo encoder para corregir lo que el primero interpreta erróneamente en condiciones de ruido. Acepta audio crudo a 16 kHz, ya sea mono con texto opcional de la conversacion, o bien dos canales a 50 Hz para el escenario full-duplex. Produce tres tipos de prediccion: si el turno ha terminado, cuanto se espera que tarde el hablante en reanudar y si la otra persona esta a punto de tomar el turno.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO. Si se documentan los conjuntos de evaluacion utilizados (pausas de estudiantes propias de ISSEN, TurnBench v2 de Sesame, Krisp v1, SmartTurn v3.2, Easy-Turn y eot-bench de LiveKit) y se distinguen dos modos de inferencia: `predict()` y `create_stream()`. Una limitacion tecnica declarada es que el streaming no aprovecha la mejora en ruido: `create_stream()` obtiene unas puntuaciones similares a las de la version 1.2 en entornos ruidosos, por lo que se recomienda `predict()` en la pausa si el usuario se encuentra en un lugar ruidoso.

## Capacidades

- Deteccion de fin de turno en audio de 16 kHz sin necesidad de transcripcion.
- Prediccion del tiempo probable hasta que el hablante reanuda (reanudacion de turno).
- Deteccion de interrupciones: predice si otro hablante esta a punto de tomar la palabra.
- Modo full-duplex con audio de dos canales a 50 Hz; la salida de dos canales es identica bit a bit a la de la version 1.2.
- Operacion en modo streaming (`create_stream()`) y en modo de llamada puntual en la pausa (`predict()`).
- Modo rapido con bajo uso de memoria mediante `mono_only=True`, orientado a agentes de voz.
- Soporte de 15 idiomas, con evaluacion especifica en eot-bench (14 idiomas) y desglose para 13 idiomas no ingleses.
- Resistencia a ruido mejorada en la version 1.3, con ROC-AUC de 89,3% en ruido fuerte (86,5% en v1.2).
- Capacidad de manejar pausas largas (hasta 6 segundos en el caso de aprendizaje de idiomas) y de detectar turnos tras respuestas muy breves (menos de medio segundo).
- No incluye generacion de texto, vision ni tool calling; es un modelo exclusivamente de clasificacion de audio.

## Casos de uso

- **Agentes de voz full-duplex**: el modelo decide en tiempo real si el agente debe responder o callar, lo que reduce cortes prematuros. Con `mono_only=True` se obtiene una version mas rapida y ligera para produccion.
- **Endpointing en telefonica y centros de contacto**: sustituye heuristicas de silencio por una prediccion que distingue pausas de fin de turno, reduce la latencia percibida y evita interrupciones al cliente.
- **Aplicaciones de aprendizaje de idiomas**: en el escenario ISSEN, con pausas de hasta 6 segundos y mezcla de idiomas, el modelo reduce la latencia mediana de voz a voz en 388 ms (de 2.353 ms a 1.965 ms) y los cortes del tutor en un 36% (de 3,43% a 2,19%) frente a la linea base SmartTurn.
- **Deteccion de interrupciones en asistencia en directo**: en TurnBench v2 dev obtiene 89,9% en la tarea de interrupcion a +200 ms con la conversacion completa como contexto, lo que permite que el agente reaccione cuando el usuario va a intervenir.
- **Sistemas con ruido ambiental**: la mejora de v1.3 lleva el ROC-AUC en ruido fuerte del 86,5% al 89,3%, y la precision balanceada media en seis condiciones sonoras del 83,0% al 84,9%, lo que permite desplegarlo en movilidad o entornos con fondo sonoro.
- **Integracion en frameworks de agentes de voz**: la API basada en `predict()` y `create_stream()` permite integrarlo en pipelines existentes de voz (LiveKit, Pipecat, entre otros) sin reentrenamiento, y el checkpoint unico cubre un canal, dos canales y streaming.
- **Evaluacion comparativa interna**: el eot-bench de LiveKit (14 idiomas) sirve como referencia para decidir entre versiones o frente a valores de terceros, como los 744 ms de LiveKit v1.1-mini (abierto) frente a los 598 ms de ISSEN-EOT v1.3.

## Benchmarks y rendimiento

| Evaluacion | ISSEN-EOT v1.3 | ISSEN-EOT v1.2 | ISSEN-EOT v1.0 | Referencia externa |
|---|---|---|---|---|
| Pausas de estudiantes ISSEN (500 pausas a ciegas) | 93,6% AUC | 93,3% AUC | 93,3% AUC | Sprag SPEV (cerrado): 89,3% |
| Las mismas llamadas en ruido fuerte | 89,3% AUC | 86,5% AUC | 88,8% AUC | No disponible |
| Media de seis condiciones sonoras (precision balanceada) | 84,9% | 83,0% | 84,5% | `p99lab/turn-1`: 76,1% |
| Sesame TurnBench v2 dev, fin de turno (+200 ms, contexto completo) | 90,5% | 90,5% | 84,5% | VAP-2 dev: 88,5% |
| Sesame TurnBench v2 dev, interrupcion (+200 ms, contexto completo) | 89,9% | 89,9% | No disponible | VAP-2 dev: 87,1% |
| Krisp v1, solo audio (AUC / precision balanceada / F1) | 97,9% / 94,2% / 91,3% | 98,0% / 94,0% / 90,9% | 97,0% / 92,0% / 88,9% | Sprag Turns (cerrado): 97,7% |
| SmartTurn v3.2 test (humano / 10.887 clips) | 99,86% / 99,22% | 99,73% / 98,93% | 99,84% / 99,33% | Pipecat SmartTurn v3.2: 98,50% / 98,00% |
| Easy-Turn test (real / todos) | 99,1% / 98,8% | 98,9% / 97,0% | No disponible / 98,3% | ultraVAD: 98,5% en todos los clips |
| LiveKit eot-bench (14 idiomas / 13 no ingleses) | 598 ms / 576 ms | 651 ms / 632 ms | 652 ms / 626 ms | LiveKit v1.1-mini (abierto): 744 ms |

Datos de produccion en llamadas reales (no de test):

| Pila en produccion | Tamano de muestra | Latencia mediana de respuesta (S2S) | Cortes del tutor (<1,5 s) | Colisiones duras (<500 ms) | ROC-AUC de pausas en vivo |
|---|---|---|---|---|---|
| SmartTurn baseline (48 h) | 111.937 turnos | 2.353 ms | 3,43% | 2,23% | No disponible |
| SPEV + SmartTurn (24 h) | 47.836 turnos / 76.765 pausas | 2.250 ms | 2,82% | 1,90% | 0,8381 |
| ISSEN-EOT v1.0 (18 h en regimen) | 30.221 turnos / 10... (truncado) | No disponible | No disponible | No disponible | No disponible |

## Requisitos de hardware

- La model card reporta 86 ms por prediccion en una GPU A100 (frente a 68 ms en v1.2). No se publican estimaciones de VRAM.
- El repositorio ocupa 3,1 GB, lo que da una cota inferior para carga de pesos, sin cuantizacion documentada.
- No se indican GPU recomendadas ni modelos concretos de consumo (RTX 4090, etc.).
- Opciones de despliegue no documentadas en la informacion disponible; la API interna expone `predict()`, `create_stream()` y el parametro `mono_only=True`.
- Throughput no disponible. La latencia de referencia es de 86 ms por prediccion en A100.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Resultados destacados | Disponibilidad |
|---|---|---|---|---|
| ISSEN-EOT v1.3 | Clasificador de turno full-duplex | Apache 2.0 | 93,6% AUC en pausas ISSEN; 90,5% en TurnBench v2 fin de turno; 598 ms en eot-bench | Pesos abiertos en Hugging Face |
| SmartTurn v3.2 (Pipecat) | Clasificador de fin de turno | No disponible | 98,50% / 98,00% en SmartTurn v3.2 test | No disponible |
| ultraVAD | Deteccion de actividad de voz | No disponible | 98,5% en Easy-Turn (todos los clips) | No disponible |
| LiveKit v1.1-mini | Deteccion de fin de turno | Abierto | 744 ms en eot-bench | No disponible |
| VAP-2 | Deteccion de turno full-duplex | No disponible | 88,5% fin de turno y 87,1% interrupcion en TurnBench v2 dev | No disponible |
| Sprag SPEV | Deteccion de fin de turno | Cerrado | 89,3% AUC en pausas ISSEN | Propietario |
| Sprag Turns | Deteccion de fin de turno | Cerrado | 97,7% en Krisp v1 | Propietario |

ISSEN-EOT v1.3 supera a estos modelos en los conjuntos indicados, aunque SmartTurn v3.2 sigue por delante en la prueba de SmartTurn v3.2 test (98,50% frente a 99,86% en ISSEN-EOT v1.3; la tabla muestra el valor mas alto para ISSEN-EOT). En Krisp v1, ISSEN-EOT v1.2 (98,0%) queda ligeramente por encima de v1.3 (97,9%).

## Limitaciones y advertencias

- La deteccion de fin de turno es intrinsecamente probabilistica: el modelo emite una prediccion, no un juicio deterministico, por lo que hay riesgo de cortes prematuros o de esperas excesivas en funcion del umbral.
- El streaming no aplica la mejora en ruido de v1.3: `create_stream()` se comporta como v1.2 en entornos ruidosos.
- v1.3 es mas lento que v1.2: 86 ms frente a 68 ms por prediccion en A100.
- En indonesio y turco, v1.0 sigue siendo mas rapida que v1.0/v1.3 segun la model card.
- No se detalla la composicion del dataset, por lo que no se pueden evaluar sesgos de entrenamiento; la evaluacion se realiza sobre conjuntos de terceros (TurnBench, Krisp, SmartTurn) y conjuntos propios de ISSEN.
- No hay datos de contexto en tokens ni de cuantizaciones disponibles; los requisitos de memoria no estan documentados.
- La model card procede de un repositorio con 0 descargas y 3 me gusta en el momento de la consulta, por lo que la comunidad de usuarios es practicamente inexistente y el soporte puede ser limitado.
- Aunque la licencia es Apache 2.0, el modelo depende de checkpoints base de Mistral AI y Qwen; conviene verificar que sus licencias sean compatibles con el uso previsto.
- El checkpoint ocupa 3,1 GB, lo que puede ser relevante en despliegues con memoria limitada.

## Enlaces

- [Hugging Face: isseninc/issen-eot](https://huggingface.co/isseninc/issen-eot)
- [Modelo base: mistralai/Voxtral-Mini-4B-Realtime-2602](https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602)
- [Modelo base: Qwen/Qwen3-ASR-1.7B](https://huggingface.co/Qwen/Qwen3-ASR-1.7B)
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
