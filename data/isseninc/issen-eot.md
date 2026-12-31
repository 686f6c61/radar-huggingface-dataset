# isseninc/issen-eot

## Resumen

ISSEN-EOT v1.3 es un modelo de pesos abiertos especializado en deteccion de fin de turno (end-of-turn) e interrupciones para sistemas de voz en tiempo real. Lo desarrolla isseninc, empresa detrás de la aplicación de aprendizaje de idiomas ISSEN, y nace de una necesidad concreta: los modelos de deteccion de turno disponibles no funcionaban bien con estudiantes que tardan hasta 6 segundos en construir frases, mezclan idiomas o tienen pronunciación incorrecta. El modelo predice si una pausa marca el final del turno, con qué probabilidad el hablante reanudará y si el interlocutor está a punto de tomar la palabra, sin necesidad de transcripción.

Tecnicamente, combina el backbone `mistralai/Voxtral-Mini-4B-Realtime-2602` con un segundo codificador de audio procedente de `Qwen/Qwen3-ASR-1.7B`, lo que permite que el modelo "oiga a través del ruido": en condiciones de ruido fuerte, el ROC-AUC en su conjunto de 500 pausas sube del 86,5 % al 89,3 %. Se publica bajo licencia Apache 2.0 y soporta 15 idiomas (incluyendo yue), con una latencia media de 598 ms en el benchmark de LiveKit a 5 % de falsos cortes, la mas baja entre modelos de pesos abiertos.

Su relevancia actual radica en que resuelve el cuello de botella de latencia en agentes de voz: al decidir con precision cuándo callar y cuándo responder, reduce la latencia percibida y los cortes indebidos sin sacrificar fluidez conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone `Voxtral-Mini-4B-Realtime-2602` con segundo codificador de audio de `Qwen3-ASR-1.7B` |
| Parametros totales | No disponible (el backbone base es de 4B; no se especifica el conteo total del checkpoint) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 15: en, es, fr, de, it, pt, nl, tr, ar, hi, id, ja, ko, zh, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (tamano del repo: 3,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Voxtral-Mini-4B-Realtime-2602` como backbone y le incorpora un segundo codificador de audio extraido de `Qwen/Qwen3-ASR-1.7B`. Este diseño de doble codificador es la innovacion principal de v1.3: el segundo codificador "repara" lo que el primero malinterpreta en entornos ruidosos, mejorando el ROC-AUC en ruido fuerte de 86,5 % a 89,3 % y la precisión balanceada media en seis condiciones de sonido de 83,0 % a 84,9 %. El modelo acepta audio crudo a 16 kHz, bien en un canal (con texto de conversación opcional) o en dos canales a 50 Hz, y produce predicciones de fin de turno, probabilidad de reanudacion del hablante e inminencia de interrupcion.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card menciona evaluaciones sobre conjuntos como ISSEN learner calls, Sesame TurnBench v2, Krisp v1, SmartTurn v3.2, Easy-Turn y LiveKit eot-bench, lo que sugiere un entrenamiento orientado a esos dominios, pero no se especifica la metodologia. La salida de dos canales es identica bit a bit a la de v1.2, por lo que sus resultados de TurnBench se mantienen.

## Capacidades

- Deteccion de fin de turno (end-of-turn) en audio en tiempo real, con prediccion de si la pausa marca el final del turno o una pausa intra-utterance.
- Deteccion de interrupciones (interruption detection) y prediccion de cuando un interlocutor esta a punto de tomar la palabra, orientado a sistemas de voz full-duplex.
- Prediccion del tiempo hasta que el hablante reanuda su turno.
- Funcionamiento sin transcripcion: procesa audio crudo a 16 kHz directamente.
- Modo dual: un canal (mono, con texto de conversacion opcional) o dos canales a 50 Hz; la salida de dos canales es identica bit a bit a v1.2.
- Streaming mediante `create_stream()`, aunque este modo no aplica la reparacion de ruido de v1.3.
- Multilingue en 15 idiomas (en, es, fr, de, it, pt, nl, tr, ar, hi, id, ja, ko, zh, yue).
- API de inferencia mediante `predict()` (recomendado para pausas en entornos ruidosos) y `mono_only=True` para agentes de voz (mas rapido y con menor uso de memoria).

## Casos de uso

- Agentes de voz en atencion al cliente: el modelo decide si el cliente ha terminado de hablar o esta haciendo una pausa, permitiendo respuestas inmediatas cuando corresponde y evitando interrumpir. La latencia media de 598 ms en LiveKit eot-bench a 5 % de falsos cortes lo hace adecuado para conversaciones en tiempo real.
- Aplicaciones de aprendizaje de idiomas: el caso de uso original, donde los estudiantes tardan hasta 6 segundos en construir frases y mezclan idiomas. El modelo gestiona pausas largas y pronunciacion incorrecta sin cortar al estudiante; en produccion redujo la latencia mediana de voz a voz en 388 ms y los cortes del tutor en un 36 %.
- Sistemas de voz full-duplex: deteccion de cuando un usuario va a interrumpir al agente, permitiendo que el sistema ceda la palabra de forma natural en lugar de esperar a que termine su propia locucion.
- Endpointing en pipelines de ASR: decidir cuando cortar un segmento de audio para enviarlo a transcripcion o a un LLM, reduciendo tanto latencia como cortes erróneos.
- Call centers y asistencia telefonica automatizada: clasificacion de pausas en llamadas reales con ruido de fondo, donde v1.3 alcanza 89,3 % de ROC-AUC en ruido fuerte y 93,6 % en llamadas limpias (conjunto de 500 pausas).
- Evaluacion de calidad de interlocutores (turn-taking) en herramientas de analisis de conversaciones: medir interrupciones y tiempos de respuesta en grabaciones de dos canales.
- Integracion en frameworks de agentes conversacionales (por ejemplo, LiveKit Agents o Pipecat) como modulo de VAD/turn detection para reemplazar detectores basados en energia o silencio fijo.

## Benchmarks y rendimiento

| Benchmark | ISSEN-EOT v1.3 | ISSEN-EOT v1.2 | ISSEN-EOT v1.0 | Comparativa |
|---|---|---|---|---|
| ISSEN learner calls (500 pausas) | 93,6 % AUC | 93,3 % AUC | 93,3 % AUC | Sprag SPEV (cerrado): 89,3 % |
| Mismas llamadas con ruido fuerte | 89,3 % AUC | 86,5 % AUC | 88,8 % AUC | — |
| Seis condiciones de sonido (media) | 84,9 % | 83,0 % | 84,5 % | p99lab/turn-1: 76,1 % |
| Sesame TurnBench v2 dev, end of turn | 90,5 % | 90,5 % | 84,5 % | VAP-2 dev: 88,5 % |
| Sesame TurnBench v2 dev, interruption | 89,9 % | 89,9 % | — | VAP-2 dev: 87,1 % |
| Krisp v1 (solo audio) | 97,9 % AUC / 94,2 % bal. acc. / 91,3 % F1 | 98,0 % AUC / 94,0 % / 90,9 % | 97,0 % AUC / 92,0 % / 88,9 % | Sprag Turns (cerrado): 97,7 % |
| SmartTurn v3.2 test (humano / 10.887 clips) | 99,86 % / 99,22 % | 99,73 % / 98,93 % | 99,84 % / 99,33 % | Pipecat SmartTurn v3.2: 98,50 % / 98,00 % |
| Easy-Turn test (real / todos) | 99,1 % / 98,8 % | 98,9 % / 97,0 % | — / 98,3 % | ultraVAD: 98,5 % en todos los clips |
| LiveKit eot-bench (14 idiomas / 13 no ingleses) | 598 ms / 576 ms | 651 ms / 632 ms | 652 ms / 626 ms | LiveKit v1.1-mini (abierto): 744 ms |

Resultados en produccion de ISSEN (llamadas reales no de test):

| Stack de produccion | Tamano de muestra | Latencia mediana S2S | Cortes <1,5 s | Colisiones duras <500 ms | ROC-AUC de pausas en vivo |
|---|---|---|---|---|---|
| SmartTurn baseline (48 h) | 111.937 turnos | 2.353 ms | 3,43 % | 2,23 % | — |
| SPEV + SmartTurn (24 h) | 47.836 turnos / 76.765 pausas | 2.250 ms | 2,82 % | 1,90 % | 0,8381 |
| ISSEN-EOT v1.0 (18 h estado estable) | 30.221 turnos / datos parciales | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El tamano del repositorio es de 3,1 GB, por lo que los pesos en precision de punto flotante original rondarian ese orden; la memoria de inferencia adicional (activaciones, codificadores) no se detalla.
- GPU recomendadas: no se especifica un listado. La model card proporciona una latencia medida en una A100: 86 ms por prediccion en v1.3, frente a 68 ms en v1.2.
- Cabe en GPU de consumo: no disponible; el tamano del repo (3,1 GB) sugiere que seria viable en GPUs consumer de gama alta con 8-16 GB de VRAM, pero no hay confirmacion del autor.
- Opciones de despliegue: la model card menciona la API integrada `predict()` y `create_stream()` del propio modelo (`mono_only=True` para agentes de voz). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 86 ms por prediccion en A100 (v1.3); en produccion de ISSEN, la latencia mediana de voz a voz es de 2.353 ms con el baseline y de 2.250 ms con SPEV + SmartTurn, mejorando tras adoptar ISSEN-EOT en 388 ms (a 1.965 ms). En LiveKit eot-bench, la espera media es de 598 ms en 14 idiomas a 5 % de falsos cortes.

## Comparativa con modelos similares

| Modelo | Parametros / base | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ISSEN-EOT v1.3 | Voxtral-Mini-4B-Realtime + Qwen3-ASR encoder | no disponible | 93,6 % AUC en pausas; 598 ms en LiveKit eot-bench (14 idiomas) | Apache 2.0 | Pesos abiertos en Hugging Face |
| Pipecat SmartTurn v3.2 | no disponible | no disponible | 98,50 % / 98,00 % en SmartTurn test | no disponible (open source) | Disponible en Pipecat |
| LiveKit v1.1-mini | no disponible | no disponible | 744 ms en LiveKit eot-bench | abierto | Disponible en LiveKit |
| Sprag SPEV (cerrado) | no disponible | no disponible | 89,3 % en ISSEN learner calls; 97,7 % en Sprag Turns | propietaria | No abierto |
| ultraVAD | no disponible | no disponible | 98,5 % en Easy-Turn (todos los clips) | no disponible | no disponible |

*(Los modelos comparados no tienen datos completos de parametros, contexto ni licencia en la informacion disponible.)*

## Limitaciones y advertencias

- Es mas lento que v1.2: 86 ms frente a 68 ms por prediccion en A100. En aplicaciones con presupuesto de latencia muy ajustado, conviene tenerlo en cuenta.
- El modo streaming (`create_stream()`) no aplica la reparacion de ruido de v1.3; en entornos ruidosos puntua aproximadamente igual que v1.2. Para llamadas en lugares ruidosos, el autor recomienda usar `predict()` en la pausa.
- Las mejoras de latencia en LiveKit eot-bench no aplican a indonesio y turco, donde v1.0 sigue siendo mas rapido.
- En Krisp v1, v1.3 esta practicamente empatado con v1.2 (97,9 % frente a 98,0 % AUC), con ligeras diferencias en precisión balanceada y F1.
- Riesgo de alucinacion: no aplica clasico alucinacion de texto, pero el modelo puede producir cortes o falsos positivos de fin de turno; el autor reporta 5 % de falsos cortes en la configuracion del benchmark de LiveKit.
- El modelo esta disenado para deteccion de turno, no para transcripcion ni generacion de texto; su salida es clasificacion de audio.
- La licencia Apache 2.0 permite uso comercial sin restricciones de atribucion mas alla de las de la propia licencia, pero los modelos base (`Voxtral-Mini-4B-Realtime-2602` y `Qwen3-ASR-1.7B`) tienen sus propias condiciones que conviene revisar.
- No se especifican sesgos conocidos ni limitaciones de idioma por debajo de los 15 idiomas soportados.
- No hay informacion publicada sobre cuantizacion ni sobre metodologia de entrenamiento, lo que dificulta auditar reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/isseninc/issen-eot
- Modelo base (backbone): https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602
- Modelo base del segundo codificador de audio: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio/empresa ISSEN: no disponible
- Paper o blog del modelo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
