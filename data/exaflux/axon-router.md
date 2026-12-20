# exaflux/axon-router

## Resumen

Axon Router es un modelo de decisión de tipo router, desarrollado por exaflux, que la aplicación de escritorio Axon ejecuta localmente en la máquina del usuario para determinar el destino de un mensaje: una skill, un archivo, una tarea programada o una respuesta ordinaria. No genera texto libre; en su lugar responde preguntas cortas de opción múltiple o sí/no sobre el mensaje y su contexto inmediato.

Es un fine-tune de laya-multilingual (basado en mmBERT-base) entrenado con laya-train 0.6.0, con la tabla de embeddings congelada y una ventana de 256 tokens. El modelo pesa aproximadamente 322 millones de parámetros y se distribuye en formato safetensors bajo licencia Apache 2.0, con soporte para diez idiomas.

Su relevancia radica en su función como componente de enrutamiento dentro de un pipeline de agentes: permite clasificar intenciones y decidir acciones con baja latencia en hardware de consumo, sin necesidad de llamar a un modelo generativo grande para cada decisión de control.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | mmBERT-base (transformer encoder), fine-tune para clasificación de decisiones |
| Parámetros totales | 321.908.998 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (tabla de embeddings congelada a 256 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, de, es, fr, hi, ja, zh, ta, te, kn |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de convaiinnovations/laya-multilingual, un checkpoint basado en mmBERT-base, y se ha ajustado con laya-train 0.6.0. La tabla de embeddings se mantuvo congelada durante el entrenamiento y la longitud de contexto se fijó en 256 tokens. El modelo no produce texto: emite decisiones entre opciones predefinidas o respuestas binarias para un conjunto fijo de preguntas (skill, listing, deck, followup, file, report, change, schedule, schedule_ready, command y press).

El conjunto de entrenamiento consta de 17.056 filas generadas a partir de plantillas por un único autor, en diez idiomas. No se menciona el uso de RLHF ni DPO. El estado de entrada combina el mensaje del usuario con el contexto contra el que se interpreta (intercambio previo, títulos de diapositivas, nombre del documento abierto). Las preguntas exactas sobre las que se entrenó están en `questions.json`; una pregunta formulada de otra manera se considera no vista.

## Capacidades

- Clasificación de intención para enrutamiento: decide si un mensaje solicita una skill (presentación, artículo de revisión, informe, resumen de documento, comparación o ninguna).
- Detección de peticiones de listado de archivos del proyecto.
- Desambiguación en contexto de presentación: cambio, nueva presentación o pregunta.
- Detección de seguimiento: si un mensaje de seguimiento se responde con la respuesta anterior o requiere búsqueda.
- Detección de peticiones de archivo, informe o cambio sobre un documento abierto.
- Detección de tareas programadas y de si la petición especifica qué debe hacer la tarea.
- Clasificación experimental de comandos sobre el equipo y de efectos de pulsar un botón (no apta para producción).
- Soporte multilingüe en diez idiomas (en, de, es, fr, hi, ja, zh, ta, te, kn), aunque sin verificación por hablantes nativos.
- No soporta generación de texto, tool calling en el sentido habitual ni razonamiento multi-paso generativo.

## Casos de uso

- Enrutamiento de mensajes en un asistente de escritorio: el modelo decide si el mensaje del usuario debe dirigirse a una skill concreta (por ejemplo, generar una presentación o un informe) o responderse de forma ordinaria, con latencia baja al ejecutarse en local.
- Gestión de contexto en editores de documentos: ante un documento abierto, clasifica si el mensaje pide un cambio sobre él o es una pregunta, evitando acciones destructivas no solicitadas.
- Control de flujos de conversación multi-turno: determina si un mensaje de seguimiento puede resolverse con la respuesta previa o exige una nueva búsqueda, reduciendo llamadas innecesarias al modelo generativo.
- Programación de tareas: detecta peticiones de acciones diferidas o recurrentes y comprueba si el mensaje especifica qué debe hacer la tarea, para pedir aclaración antes de agendar.
- Detección de peticiones de archivos y listados: identifica cuándo el usuario quiere que se cree un archivo o que se enumeren los archivos del proyecto, habilitando acciones de sistema concretas.
- Filtrado previo en pipelines de agentes: como primera etapa de bajo coste, descarta o etiqueta mensajes antes de invocar modelos mayores, reduciendo el coste computacional total.
- Clasificación multilingüe en aplicaciones con usuarios en varios idiomas: cubre diez idiomas con un único modelo de 322 millones de parámetros, adecuado para despliegue local.

## Benchmarks y rendimiento

Resultados en conjuntos held-out (fuera de entrenamiento), según la model card:

| Pregunta | Resultado held-out |
|---|---|
| `skill` (actuado con p ≥ 0.99) | 288/291 correctos, 1 seguro e incorrecto; peticiones cotidianas cortas 74/80, 6 seguros e incorrectos |
| `schedule` | 149/150 peticiones reconocidas, 0/63 ajenas tomadas por una; peticiones cotidianas cortas 3/80, pruebas propias de la app 2/118 |
| `schedule_ready` | 119/125, y 0/25 que omiten el trabajo |
| `listing` | 19/19 |
| `deck` | 19/20 |
| `followup` | 14/14 |
| `file` | 34/35 |
| `report` | 20/20 |
| `change` | 26/26 |
| `command` (experimental) | 118/150 |
| `press` (experimental) | 40/60 |

Los conjuntos están generados por plantillas y un único autor; los conjuntos de peticiones cotidianas cortas y de pruebas propias de la aplicación se consideran más representativos, ya que algunas frases de entrenamiento se escribieron tras observar fallos de checkpoints anteriores en `skill` y `schedule`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 322 millones de parámetros, la inferencia en fp32 ronda los 1,3 GB y en fp16/bf16 unos 0,65 GB, más overhead de activaciones.
- GPU recomendadas: no especificadas por el autor; el modelo está pensado para ejecutarse en la máquina del usuario, por lo que cabe en GPUs de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 2 GB o más de VRAM (no confirmado por el autor).
- Opciones de despliegue: librería `laya` 0.6.0 (`laya.load(path)`) y el port en Rust de Axon (`axon-laya`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo es un router de decisión especializado sobre mmBERT-base; no se han publicado comparativas con alternativas de la misma categoría.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Axon Router (exaflux/axon-router) | 321.908.998 | 256 tokens | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las preguntas `command` y `press` están en los pesos pero no son lo bastante fiables para actuar: 118/150 y 40/60 en held-out. `press` clasificó siete botones que publican o envían algo como ordinarios; no debe usarse para decidir si un botón es seguro de pulsar.
- La ventana de 256 tokens impide juzgar si pasajes recuperados responden a una pregunta, que requiere entre 500 y 3.700 tokens; no fue entrenado para ello y no debe usarse con ese fin.
- Las probabilidades están casi siempre cerca de 0 o 1, incluso cuando el modelo se equivoca; deben tratarse como rangos cerca de los umbrales, no como probabilidades calibradas.
- Las frases en idiomas distintos del inglés no han sido verificadas por hablantes nativos.
- Las preguntas deben formularse exactamente como en `questions.json`; una formulación distinta se considera no vista.
- Los conjuntos de evaluación están generados por plantillas y un único autor; falta un conjunto escrito por personas ajenas al desarrollo, por lo que los números son provisionales.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse `LICENSE` y `NOTICE`.
- Versiones anteriores publicadas como exaflux/laya-decisions siguen siendo usadas por versiones de Axon ya instaladas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exaflux/axon-router
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Versión anterior: https://huggingface.co/exaflux/laya-decisions
