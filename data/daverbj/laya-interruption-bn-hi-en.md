# daverbj/laya-interruption-bn-hi-en

## Resumen

Laya interruption detector (Bengali, Hindi, English) es un modelo de texto de 322 millones de parametros desarrollado por el usuario daverbj, orientado a la deteccion de interrupciones (barge-in) en agentes de voz. Su funcion es decidir, a partir de la conversacion reciente, la respuesta que el asistente esta pronunciando y las palabras que se han escuchado hasta ese momento, si el usuario quiere interrumpir o simplemente esta escuchando o reaccionando.

El modelo es un fine-tuning de laya-turn-detector, que a su vez se construye sobre Laya y mmBERT, con un total de 321.908.998 parametros en pesos safetensors. Esta especializado en tres idiomas: bengali, hindi e ingles, y se distribuye bajo licencia Apache 2.0. Su relevancia radica en que aborda un problema practico de los agentes conversacionales por voz: distinguir entre una interrupcion genuina y una mera reaccion de escucha, algo critico para una gestion natural del turno de palabra.

El modelo clasifica la situacion en dos etiquetas: INTERRUPTION (el interlocutor quiere que el asistente pare, responda, repita o cambie algo) y CONTINUATION (el interlocutor solo escucha o reacciona con expresiones como "achha", "thik hai" u "okay", o alguien habla cerca). No procesa audio directamente, sino el texto ya transcrito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (basada en mmBERT, modelo transformer) |
| Parametros totales | 321.908.998 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bengali (bn), hindi (hi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de laya-turn-detector, que a su vez deriva de Laya y de mmBERT-base (jhu-clsp/mmBERT-base). No se proporcionan detalles sobre el numero de capas, dimensiones de atencion o longitud de contexto en la informacion disponible; los metadatos confirman 321.908.998 parametros y un tamano de repositorio de 0,7 GB.

El entrenamiento se realizo con 15.511 ejemplos sinteticos. Las lineas fueron escritas a mano y tambien generadas por Sarvam-30B con conversaciones y lineas especificas de dominio. Muchas de ellas se sintetizaron con Maya 2 Native, se mezclaron con ruido de ESC-50 o con hablantes de SLR53, y se transcribieron con modelos Whisper para que el texto contuviera errores reales de reconocimiento. Solo se empleo texto para el entrenamiento (no se incluye audio) y no se usaron llamadas reales. No se especifica si hubo RLHF o DPO.

## Capacidades

- Clasificacion binaria de turno de palabra: distingue entre INTERRUPTION y CONTINUATION.
- Deteccion de interrupciones genuinas: el usuario quiere que el asistente pare, responda, repita o corrija algo.
- Reconocimiento de reacciones de escucha: expresiones como "achha", "thik hai" u "okay".
- Deteccion de hablantes cercanos: identifica cuando otra persona habla cerca y no es el interlocutor principal.
- Multilingue en bengali, hindi e ingles.
- Diseñado para operar sobre salida de ASR (speech recognition), tolerando errores de transcripcion.
- Soporte de tool calling y agentes: no disponible.

## Casos de uso

- Gestion de barge-in en agentes de voz: en un asistente telefonico, el modelo recibe la transcripcion parcial del usuario y la respuesta que el asistente esta pronunciando y decide si debe detener la locucion, permitiendo interrupciones naturales en lugar de esperar a que el asistente termine.
- Atencion al cliente automatizada multi-turno: en un sistema de atencion con reconocimiento de voz, el modelo filtra falsas interrupciones durante la respuesta del asistente y evita cortes innecesarios cuando el usuario solo emite reacciones de escucha.
- Integracion en pipelines de agentes conversacionales por voz: el modelo actua como modulo de decision entre el ASR y el motor de dialogo, añadiendo una capa de turn-taking antes de generar la siguiente respuesta.
- Deteccion de interrupciones en entornos ruidosos: gracias al entrenamiento con ruido ESC-50 y errores de Whisper, es adecuado para escenarios con ruido de calle donde las transcripciones contienen errores.
- Sistemas de voz multilingues para India: al cubrir bengali, hindi e ingles, puede desplegarse en lineas de atencion que atiendan a usuarios que alternan entre idiomas.
- Evaluacion de la calidad de dialogos y simulacion de conversaciones: puede emplearse para etiquetar automaticamente si un turno de usuario constituye interrupcion en conjuntos de datos de dialogos.
- Deteccion de voces cercanas en cabina o habitacion: la capacidad de identificar cuando habla alguien cerca puede reducir falsos positivos en entornos compartidos.

## Benchmarks y rendimiento

Los resultados publicados corresponden a dos examenes escritos a mano cuyas lineas quedaron fuera del entrenamiento. Cada linea se probo tal cual (escrita), hablada y hablada con ruido de calle, usando salida de reconocimiento de voz. El segundo examen se puntuo solo tras finalizar el entrenamiento.

| Metodo | Exam 1 (348) | Exam 2 (195) | Exam 2: interrupciones | Exam 2: reconocimientos | Exam 2: personas cercanas |
|---|---|---|---|---|---|
| Reglas de palabras escritas a mano | 78% | 60% | 97% | 50% | 0% |
| Modelo base | 77% | no medido | no disponible | no disponible | no disponible |
| Este modelo | 94% | 85% | 84% | 93% | 73% |

Desglose del Exam 2 por idioma: bengali 82%, hindi 83%, ingles 92%. Una decision tardo 32 ms (percentil 95 de 59 ms) en una GPU NVIDIA de 96 GB compartida con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 321.908.998 parametros en safetensors, el modelo completo ocupa aproximadamente 0,7 GB en pesos de 16 bits.
- GPU recomendadas: la model card menciona una GPU NVIDIA de 96 GB compartida con otros modelos (latencia de 32 ms por decision, percentil 95 de 59 ms), pero no se especifican modelos concretos.
- Cabe en GPU de consumo: no se indica; por el tamano de pesos (0,7 GB) cabria en GPUs consumer, aunque no se ha confirmado ni documentado.
- Opciones de despliegue: la libreria es `laya` (carga con `laya.load`), con soporte de `device="cuda"`.
- Latencia y throughput: 32 ms por decision, percentil 95 de 59 ms en la GPU de 96 GB compartida.

## Comparativa con modelos similares

No se proporcionan datos de modelos comparables de deteccion de interrupciones en la informacion disponible. Como referencia dentro de la misma familia se citan laya-turn-detector (modelo base) y Laya, pero no hay comparativa de parametros, contexto, rendimiento o licencia mas alla de las cifras ya recogidas en la tabla de resultados: el modelo base obtuvo 77% en el Exam 1, frente al 94% de este modelo.

## Limitaciones y advertencias

- El modelo fallo en el 16% de las interrupciones del Exam 2, especialmente en las muy cortas (por ejemplo, "parashu?") y en comandos que el reconocimiento de voz transcribio mal.
- No puede determinar a partir solo de las palabras quien esta hablando; debe combinarse con una comprobacion de voz.
- Los examenes son pequenos, escritos por un solo autor y el habla sintetica; esto limita la generalizacion.
- El entrenamiento se realizo con datos sinteticos y no con llamadas reales.
- El formato de entrada debe seguir exactamente el usado en entrenamiento (`state_text`, segun `app/decision.py` y `app/decide_server.py` del repositorio de asistente de voz); no respetarlo puede degradar la precision.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero se recomienda revisar las condiciones de atribucion.
- La longitud de contexto no esta documentada, lo que dificulta prever el comportamiento con historiales de conversacion extensos.
- No se procesa audio: requiere un ASR previo, cuyos errores afectan directamente a la precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daverbj/laya-interruption-bn-hi-en
- Modelo base laya-turn-detector: https://huggingface.co/hiteshwadhwani/laya-turn-detector
- Modelo Laya: https://huggingface.co/convaiinnovations/laya
- Modelo mmBERT: https://huggingface.co/jhu-clsp/mmBERT-base
- Repositorio del asistente de voz: https://github.com/daverbj/indic-voice-assistant
