# felhen-ai/saracura-ptbr-v0

## Resumen

Saracura PT-BR v0.1 es un checkpoint de clasificación de texto en portugués de Brasil desarrollado por felhen-ai, obtenido mediante ajuste fino del modelo multilingüe Laya (322 millones de parámetros, arquitectura mmBERT-base). Su función no es generar texto, sino resolver "decisiones tipadas" en una sola pasada: elegir una opción entre N candidatas (tipo `choice`) o responder sí/no devolviendo una probabilidad (tipo `noul`). El modelo mantiene la misma API y arquitectura que Laya y no añade ningún componente de inferencia adicional.

El modelo aborda un problema práctico: sustituir clasificadores ad hoc (por ejemplo, TF-IDF con regresión logística) por un único modelo que acepte instrucciones en lenguaje natural y esquemas de decisión configurables, con latencia muy baja. Está entrenado específicamente sobre portugués brasileño nativo y sobre una batería de ocho casos de uso sintéticos (triaje de correo, enrutado de tickets, cualificación de leads, intención en WhatsApp, documentos financieros, reseñas de producto, moderación y supervisión de acciones de agente).

Es relevante ahora porque demuestra que un modelo de 322M puede superar a baselines clásicos y a checkpoints previos en varias tareas de clasificación PT-BR, con un coste computacional mínimo (unos 3 ms por decisión en lote en una RTX 5090). Su licencia Apache 2.0 y su tamaño lo hacen desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mmBERT-base (encoder transformer), empaquetado con la librería `laya` |
| Parametros totales | 321.908.998 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugués (pt, pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 1,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `convaiinnovations/laya-multilingual`, un encoder mmBERT-base de 322M parámetros. Laya está diseñado para "decisiones tipadas": en lugar de generar texto libre, recibe un texto de entrada y un esquema de decisión (con tipos `choice` y `noul`), y produce directamente la opción elegida o una probabilidad de "sí" en una única pasada hacia delante. El ajuste fino de Saracura PT-BR v0.1 conserva esa arquitectura y esa API sin modificaciones.

El entrenamiento se realizó sobre portugués brasileño nativo, combinando textos reales y textos sintéticos de ocho casos de uso, con preguntas variadas generadas por un profesor de pesos abiertos (se citan `Qwen/Qwen3.5-397B-A17B` y `Qwen/Qwen3.8-27B`). Los conjuntos de datos asociados son `felhen-ai/ptbr-typed-decisions-bench` y `telepatia-ai/typed-decisions-pt-es`. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Clasificación de texto mediante elección entre N opciones (`choice`), con instrucciones y criterios definidos en el propio esquema de decisión.
- Respuesta binaria sí/no (`noul`) con salida de probabilidad.
- Ejecución en una sola pasada, sin generación de texto, lo que reduce latencia y coste.
- Soporte de múltiples decisiones simultáneas sobre un mismo texto (varias claves en el diccionario de esquema).
- Capacidades multilingües heredadas del modelo base, aunque el ajuste está orientado a portugués de Brasil.
- Casos de uso cubiertos en entrenamiento: triaje de correo, enrutado de tickets, cualificación de leads, detección de intención en WhatsApp, clasificación de documentos financieros, análisis de reseñas de producto, moderación de contenido y supervisión de acciones de agente.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni visión.

## Casos de uso

- Triaje de correo electrónico: clasificar cada mensaje en categorías como cliente, cobro, administrativo o notificación, y decidir si requiere acción y con qué urgencia. El modelo se entrenó con este escenario y alcanza un 89,7% de concordancia con el profesor en textos no vistos.
- Enrutado de tickets de soporte: asignar cada ticket a un equipo o categoría mediante un esquema `choice`. Es el caso con mayor concordancia reportada (91,8%) y encaja en pipelines de atención al cliente con alto volumen.
- Cualificación de leads: determinar si un contacto cumple criterios comerciales y clasificarlo por segmento, usando decisiones binarias y de elección sobre el texto del formulario o del chat.
- Detección de intención en WhatsApp: identificar la intención del usuario en mensajes cortos e informales de portugués brasileño (85,8% de concordancia), útil para bots de atención.
- Moderación de contenido: detectar comentarios ofensivos y el objetivo de la ofensa. En la evaluación humana sobre comentarios de YouTube obtuvo 52,3% de acierto simple (68,0% balanceado) en "insulta o xinga", y en OLID-BR alcanzó 61,9% en comentario ofensivo y 63,5% en objetivo de la ofensa.
- Clasificación de documentos financieros: categorizar documentos y extraer decisiones tipadas sobre su contenido (92,4% de concordancia en el conjunto sintético).
- Análisis de reseñas de producto: determinar sentimiento y temática de valoraciones (87,5% de concordancia en el conjunto sintético).
- Supervisión de acciones de agente: validar o clasificar acciones propuestas por un agente autónomo (90,9% de concordancia en el conjunto sintético).
- Clasificación de proposiciones legislativas por tema (24 categorías), con un 59,2% de precisión balanceada en el benchmark PT-BR v1.

## Benchmarks y rendimiento

Precisión balanceada (media del acierto por clase) en el benchmark PT-BR v1, split de test, con el orden de opciones barajado por ítem:

| Tarea | Opciones | Laya multilingüe | laya-pt-es-typed | TF-IDF + reg. logística | Saracura PT-BR v0 |
|---|---:|---:|---:|---:|---:|
| Tema de proposición de la Cámara | 24 | 23,6% | 33,9% | 59,7% | 59,2% |
| Veracidad de afirmación (FACTCK.BR) | 3 | 34,5% | 33,0% | 43,2% | 44,8% |
| El fragmento responde a la pregunta (FaQuAD) | sí/no | 65,6% | 78,4% | 56,5% | 89,9% |
| Área de jurisprudencia del TCU | 10 | 17,2% | 28,1% | 74,5% | 68,8% |
| Objetivo de la ofensa (OLID-BR) | 3 | 44,6% | 45,5% | 59,9% | 63,5% |
| Comentario ofensivo (OLID-BR) | sí/no | 56,5% | 54,4% | 60,5% | 61,9% |
| Gran área de resumen científico (SciELO) | 8 | 32,1% | 38,9% | 93,5% | 91,2% |
| Media | | 39,2% | 44,6% | 64,0% | 68,5% |

En una tarea fuera de entrenamiento (FAQ del Banco Central, elegir el inicio correcto de la respuesta entre 4 fragmentos, 373 preguntas): Laya multilingüe 39,1%, este checkpoint 61,1%. Un baseline de solapamiento de palabras alcanza el 71,0% en esa tarea.

Concordancia con el profesor en datos no vistos:

| Conjunto | v0 | v0.1 |
|---|---:|---:|
| Preguntas inéditas sobre textos reales (2.342 preguntas) | 61,9% | 86,8% |
| Casos de uso sintéticos (436 textos) | n/d | 89,6% |

Evaluación humana en 200 correos reales (acierto simple, con precisión balanceada entre paréntesis):

| | Tipo | Requiere acción | Urgencia |
|---|---:|---:|---:|
| Saracura PT-BR 322M (este modelo), sin ajuste | 34,0% (33,7%) | 55,5% (50,1%) | 52,5% (40,7%) |
| Edición privada ajustada con 485 correos revisados | 83,0% (62,6%) | 85,0% (84,9%) | 84,0% (79,3%) |

Evaluación humana en 199 comentarios públicos de YouTube (acierto simple, con precisión balanceada entre paréntesis):

| | Sentimiento | Asunto | Objetivo de la crítica | Insulta o xinga |
|---|---:|---:|---:|---:|
| Saracura PT-BR 322M, solo el comentario | 68,3% (48,1%) | 51,8% (52,6%) | 31,7% (40,1%) | 52,3% (68,0%) |
| Este modelo, con el comentario anterior | 69,3% (48,7%) | 54,3% (50,0%) | 34,7% (41,3%) | 50,8% (67,0%) |
| Saracura PT-BR 4B, solo el comentario | 75,9% (67,4%) | 73,4% (50,2%) | 59,3% (42,0%) | 84,9% (78,4%) |

Velocidad medida en una RTX 5090: aproximadamente 3 ms por decisión en lote y 12-16 ms en llamadas individuales con textos largos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 322M parámetros; en fp32 ocupa aproximadamente 1,3 GB de pesos, y en fp16/bf16 alrededor de 650 MB, más memoria para activaciones y batch.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM libre; se ha medido en una RTX 5090.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; también es viable en CPU para volúmenes moderados.
- Opciones de despliegue: la librería oficial `laya` (`pip install laya`), que carga el checkpoint con `laya.load("felhen-ai/saracura-ptbr-v0")`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: alrededor de 3 ms por decisión en lote y 12-16 ms por llamada individual con textos largos en una RTX 5090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saracura PT-BR v0 | 322M | no disponible | Clasificación tipada PT-BR | Apache 2.0 | Hugging Face |
| Laya multilingüe (base) | 322M | no disponible | Clasificación tipada multilingüe | no disponible | Hugging Face |
| laya-pt-es-typed | no disponible | no disponible | Clasificación tipada PT/ES | no disponible | Hugging Face |
| TF-IDF + regresión logística | no aplica | no aplica | Clasificación por tarea | no aplica | Baseline clásico |
| Saracura PT-BR 4B | 4B (aprox.) | no disponible | Clasificación tipada PT-BR | no disponible | Hugging Face |

En el benchmark PT-BR v1, Saracura PT-BR v0 obtiene una media de 68,5% frente al 64,0% del baseline TF-IDF, el 44,6% de laya-pt-es-typed y el 39,2% de Laya multilingüe. En la evaluación humana de comentarios de YouTube, el modelo de 4B supera claramente al de 322M en sentimiento (75,9% frente a 68,3%) y en detección de insultos (84,9% frente a 52,3%).

## Limitaciones y advertencias

- El modelo publicado, sin ajuste adicional, obtiene resultados modestos en datos reales de usuario: 34,0% de acierto en tipo de correo y 52,3% en detección de insultos en comentarios de YouTube. La model card indica explícitamente que una ronda de ajuste con datos propios es necesaria para alcanzar rendimiento de producción.
- Los números de concordancia con el profesor (86,8% y 89,6%) no son acierto contra etiqueta humana, sino acuerdo con un modelo profesor; pueden sobreestimar el rendimiento real.
- En la tarea de FAQ del Banco Central, un baseline de solapamiento de palabras (71,0%) supera al modelo (61,1%), lo que sugiere que en tareas de recuperación léxica simple el modelo no aporta ventaja.
- El modelo está orientado exclusivamente a portugués de Brasil; su rendimiento en otras variantes del portugués o en otros idiomas no está documentado.
- No genera texto ni soporta tool calling, agentes multi-paso, visión o audio; es un clasificador de una sola pasada.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas confiadas, especialmente en categorías con muchas opciones o clases poco representadas.
- No se documentan sesgos específicos ni evaluaciones de equidad; la moderación de contenido puede verse afectada por sesgos del corpus de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero la model card no ofrece garantías sobre el rendimiento en dominios distintos de los evaluados.
- La longitud de contexto y los tipos de cuantización no están documentados, lo que limita la planificación de despliegues con entradas muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/felhen-ai/saracura-ptbr-v0
- Repositorio de Laya: https://github.com/NandhaKishorM/laya
- Dataset de benchmark PT-BR: https://huggingface.co/datasets/felhen-ai/ptbr-typed-decisions-bench
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Modelo Saracura PT-BR 4B: https://huggingface.co/felhen-ai/saracura-ptbr-4b
- Paper de referencia (arXiv): https://arxiv.org/abs/2509.06888
