# Gradwanderung/speaker-annotation

## Resumen

speaker-annotation es un ajuste fino de Qwen3-4B-Base desarrollado por Gradwanderung que resuelve una tarea muy concreta dentro de una cadena de produccion de audiolibros: decidir quien pronuncia cada linea de discurso directo en una novela. El modelo lee el libro de principio a fin, un segmento entrecomillado a la vez, y mantiene un catalogo de personajes que va creciendo conforme avanza la narracion. Para cada segmento devuelve una de cuatro acciones en JSON: asignar el segmento a una entrada existente del catalogo, crear una entrada nueva, actualizar la descripcion de una entrada o marcar el texto como no hablado (un titulo, un cartel, una palabra entrecomillada).

El modelo tiene 4.022.468.096 parametros y parte de la arquitectura transformer de Qwen3-4B-Base, sobre la que se aplico un LoRA de rango 16 que despues se fusiono y se cuantizo a Q4_K_M para llama.cpp. El unico artefacto publicado es `catalog-v9-Q4_K_M.gguf`, de 2,5 GB, pensado para ejecutarse mediante el script `annotate.py` de la utilidad speaker_annotation, que arranca `llama-server` y construye el prompt exactamente como se entreno.

Su relevancia es practica: la atribucion de hablantes en ficcion es un problema de resolucion de correferencia de largo alcance que los modelos genericos abordan mal sin un formato de prompt muy especifico. Este modelo encapsula ese formato y ofrece un rendimiento medido sobre diez novelas modernas completas, con un B³ F1 medio del 86,2%, lo que lo hace directamente utilizable en pipelines de narracion automatizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Base) con LoRA rango 16 fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el prompt de referencia usa unos 200 palabras de pasaje mas el catalogo) |
| Tipos de cuantizacion | Q4_K_M (unica version publicada y evaluada) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado de Qwen3-4B-Base, un transformer decoder-only de 4.000 millones de parametros. El ajuste se realizo mediante LoRA de rango 16, que posteriormente se fusiono en los pesos base y se cuantizo a Q4_K_M. El entrenamiento uso aproximadamente 65.000 ejemplos construidos a partir de 23 novelas modernas publicadas; las etiquetas de hablante las genero un modelo de lenguaje de mayor tamano. El texto de la novela aparece unicamente en la parte de entrada de cada ejemplo: la funcion de perdida se calculo solo sobre la respuesta JSON corta, nunca sobre el pasaje, lo que concentra el aprendizaje en la tarea de decision y no en la modelizacion del texto literario.

La innovacion tecnica principal no esta en la arquitectura sino en el diseno de la tarea y del prompt. Cada peticion incluye un catalogo de personajes con identificadores aleatorios regenerados en cada llamada (`c001`..`c999`) y una marca de recencia (`now`, `near`, `far`, `past`) que indica cuantos tokens atras hablo por ultima vez cada personaje. El pasaje incluye unas 200 palabras a cada lado del segmento, con los segmentos anteriores anotados con su id asignado (`◆id◆`) y el segmento objetivo delimitado entre `▶` y `◀`. La decodificacion se restringe mediante una gramatica JSON con el esquema de respuesta y los ids validos de la pagina. El modelo se ejecuta con el modo de razonamiento desactivado (etiquetas think deshabilitadas en la plantilla de chat de Qwen3) y con un mensaje de sistema vacio, no ausente.

## Capacidades

- Atribucion de hablante en discurso directo entrecomillado dentro de novelas en ingles.
- Gestion incremental de un catalogo de personajes: creacion, asignacion y actualizacion de descripciones.
- Deteccion de texto entrecomillado que no es habla (titulos, carteles, palabras citadas) mediante la accion `not_speech`.
- Resolucion de correferencia de largo alcance apoyada en las marcas de recencia del catalogo.
- Manejo de narrador en primera persona como entrada especial del catalogo, con incorporacion del nombre cuando el libro lo revela.
- Salida estructurada en JSON validada por gramatica de decodificacion.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues; esta especializado exclusivamente en la tarea descrita.

## Casos de uso

- Produccion de audiolibros con voces diferenciadas: el modelo etiqueta cada linea de dialogo con el personaje que la pronuncia, lo que permite asignar una voz TTS distinta a cada entrada del catalogo y generar una narracion con reparto completo.
- Preprocesado de corpus literarios para analisis narratologico: la salida estructurada permite medir tiempo de habla por personaje, frecuencia de intervenciones y evolucion del reparto a lo largo de la obra.
- Generacion de guiones de audiodrama: a partir de la atribucion se puede construir un guion con acotaciones de personaje listo para grabacion o sintesis.
- Etiquetado asistido para anotacion humana: el modelo produce una primera pasada sobre libros completos que un revisor humano corrige, reduciendo el coste de anotacion manual de forma sustancial.
- Traduccion con preservacion de voces: al conocer quien habla en cada segmento, un pipeline de traduccion puede mantener el registro y estilo de cada personaje de forma consistente.
- Indexacion y busqueda de dialogos por personaje: la salida permite construir indices de todas las intervenciones de un personaje concreto en una biblioteca de novelas.
- Control de calidad de ediciones digitales: la deteccion de `not_speech` ayuda a identificar entrecomillados mal formados o usos atipicos de comillas en un EPUB.

## Benchmarks y rendimiento

Resultados medidos sobre diez novelas modernas leidas completas (34.621 segmentos), ninguna presente en el entrenamiento ni usada para seleccionar versiones del modelo. Las etiquetas de referencia las produjo un modelo de lenguaje mayor que leyo cada libro entero. La evaluacion puntua los 33.230 segmentos que la referencia considera habla con certeza.

| Metrica | Media sobre diez libros | Libro con peor resultado | Libro con mejor resultado |
|---|---|---|---|
| B³ F1 | 86,2% | 74,2% | 94,5% |
| Segmentos con hablante correcto | 86,7% | 69,4% | 96,6% |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB para los pesos en Q4_K_M, mas el espacio de contexto y el estado de llama.cpp; en la practica, entre 3 y 4 GB con contextos moderados.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM es suficiente; una RTX 3060, RTX 4060 o superior ofrece margen holgado. Para procesar libros completos en lote conviene una GPU con mayor throughput, como RTX 4090 o A100, aunque no es imprescindible.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta con 6 GB o mas, e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp mediante `llama-server`, invocado por el script `annotate.py` de la utilidad speaker_annotation. El formato GGUF es compatible con Ollama y otros runners basados en llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste practico depende del numero de segmentos del libro, ya que se realiza una peticion por segmento.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de alternativas especializadas en atribucion de hablante en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. Como referencia cualitativa, el modelo se situa en la categoria de ajustes finos pequenos (4.000 millones de parametros) especializados en una unica tarea, frente a alternativas genericas:

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| speaker-annotation | 4.022 M | no disponible | Atribucion de hablante en novelas | Apache 2.0 | GGUF |
| Qwen3-4B-Base | 4.022 M | no disponible | Generacion de texto general | Apache 2.0 | safetensors, GGUF |
| Modelos de referencia de la evaluacion | no disponible | no disponible | Etiquetado de referencia | no disponible | no disponible |

## Limitaciones y advertencias

- Solo funciona con novelas en ingles y unicamente con discurso directo entre comillas; otros idiomas o formatos de citacion quedan fuera de su entrenamiento.
- El error mas costoso es crear una segunda entrada de catalogo para un personaje que ya tiene una: a partir de ahi, todas las lineas posteriores de ese personaje pueden repartirse entre ambas entradas y degradar la coherencia del reparto.
- Los libros con varios narradores en primera persona estan fuera del ambito de entrenamiento; el modelo mantiene una sola entrada de narrador.
- Solo se ha evaluado la cuantizacion Q4_K_M; no hay datos de rendimiento para otras cuantizaciones ni para los pesos sin cuantizar.
- El modelo debe ejecutarse con el formato de prompt exacto con el que se entreno; cualquier otra formulacion produce respuestas peores, segun advierte el autor.
- Riesgo de alucinacion en la identificacion de hablantes: el modelo puede asignar un segmento a un personaje incorrecto o inventar descripciones, especialmente en pasajes ambiguos o con muchos personajes simultaneos.
- Las etiquetas de entrenamiento y de referencia las genero un modelo de lenguaje mayor, no anotadores humanos, por lo que los sesgos y errores de ese modelo pueden haberse transferido al ajuste fino y a la evaluacion.
- El conjunto de datos de entrenamiento no se ha publicado, lo que limita la reproducibilidad y la auditoria del modelo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Base impone sus propias condiciones, que conviene revisar antes de desplegarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gradwanderung/speaker-annotation
- Modelo base Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Utilidad speaker_annotation (script `annotate.py`): no disponible como enlace en la informacion proporcionada
- Paper o blog del autor: no disponible
- Demo: no disponible
