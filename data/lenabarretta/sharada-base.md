# lenabarretta/sharada-base

## Resumen

Sharada-base es un encoder de 150 millones de parámetros desarrollado por Lena Barretta (lenabarretta) que convierte la clasificación de texto en un proceso de decisión tipada en un único forward pass. A diferencia de un clasificador convencional, las etiquetas candidatas forman parte de la entrada, no de los pesos, de modo que el modelo puede responder a conjuntos de etiquetas con los que nunca fue entrenado. El modelo está construido sobre `answerdotai/ModernBERT-base` y se distribuye con licencia Apache 2.0.

El modelo resuelve el problema del enrutamiento y la clasificación con conjuntos de etiquetas cambiantes: en lugar de reentrenar un clasificador por cada tarea, se envía el texto, una pregunta y una lista de opciones, y se obtiene una probabilidad por opción. Soporta tres tipos de pregunta (`choice` para etiquetas sin orden, `scale` para pasos ordenados y `binary` para sí/no) y está calibrado con una temperatura ajustada por tarea.

Es relevante para equipos que necesitan enrutadores de tickets, clasificación de intenciones o etiquetado flexible con requisitos de calibración (ECE bajo) y latencia reducida (19,8 ms por pregunta), sin depender de un modelo generativo. La librería asociada, `sharada`, permite ajuste fino con unos cientos de ejemplos propios y guardado del modelo calibrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT-base) con ramas de opción independientes |
| Parametros totales | 150.196.993 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens de texto, más 48 para la pregunta y 12 por opción |
| Tipos de cuantizacion | no disponible (pesos float16 en disco, float32 en memoria; el autor indica que es formato de almacenamiento, no cuantización) |
| Idiomas soportados | no disponible (el dataset de entrenamiento incluye un conjunto multilingüe agrupado, pero no se declaran idiomas oficiales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float16 en disco) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` y añade una estructura de decisión por ramas: cada opción candidata se procesa en una rama que comienza en el mismo position id, lee el texto, la pregunta y la propia opción. Esta construcción garantiza tres propiedades por diseño: el orden de las opciones no altera la respuesta, la puntuación de una opción no depende de qué otras opciones se ofrezcan, y el texto se lee una sola vez independientemente del número de preguntas formuladas. La salida es una probabilidad por opción en un único forward pass.

El entrenamiento utilizó 488.991 ejemplos procedentes de 32 conjuntos de etiquetas públicos (intenciones, temas, puntuaciones de reseñas, emoción, toxicidad, spam y entailment), durante 15.000 pasos con batch de 32, optimizador AdamW con tasa de aprendizaje 3e-05, schedule coseno y pérdida de entropía cruzada. Los pesos publicados corresponden al paso 14.000, el mejor medido en datos de validación; más allá de ese punto el modelo no mejora en acierto y solo incrementa su confianza. Se reservaron 6 conjuntos de etiquetas completamente fuera del entrenamiento (arxiv-category, claim-veracity, massive-scenario, medical-pair, poem-tone, subjective). Durante el entrenamiento se barajaron las opciones, se mostraron subconjuntos muestreados de conjuntos largos y se formularon varias redacciones de la pregunta por conjunto, de modo que el modelo aprende a leer opciones y pregunta en lugar de sus posiciones. Se ajustó una temperatura por conjunto de etiquetas sobre los mismos datos de validación.

## Capacidades

- Clasificación zero-shot con conjuntos de etiquetas arbitrarios, incluidos conjuntos nunca vistos en entrenamiento.
- Tres modalidades de pregunta: `choice` (etiquetas sin orden), `scale` (pasos ordenados) y `binary` (sí/no).
- Salida de una probabilidad calibrada por opción en un único forward pass, sin generación ni parseo posterior.
- Independencia del orden de las opciones y del conjunto de opciones ofrecidas.
- Lectura única del texto para múltiples preguntas sobre el mismo texto.
- Ajuste fino con unos cientos de ejemplos etiquetados propios, con retención del 20 %, early stopping y ajuste de temperatura por tarea.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un clasificador, no un generador).
- No dispone de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de tickets de soporte: se envía el texto del ticket, la pregunta "¿qué equipo debe gestionarlo?" y las opciones de equipo; el modelo devuelve la probabilidad por equipo y permite derivar a revisión humana cuando la confianza es baja. Adecuado por su calibración (ECE de 0,027 en banking-intent) y su latencia de 19,8 ms.
- Clasificación de intenciones en asistentes conversacionales: con 151 intenciones ofrecidas simultáneamente alcanza 0,908 de accuracy en clinc-intent, sin reentrenar al añadir nuevas intenciones.
- Moderación de contenido: detección binaria de toxicidad o spam con probabilidades calibradas (0,930 de accuracy y ECE de 0,022 en toxic-comment; 0,992 en spam), útil para umbrales operativos configurables.
- Análisis de sentimiento y puntuación de reseñas: modo `scale` para estrellas o tono, con probabilidades por paso ordenado (0,720 en app-stars, 0,646 en review-stars).
- Etiquetado de temas y secciones editoriales: clasificación de noticias en secciones (0,942 en news-section) o temas de foro (0,756 en forum-topic) con conjuntos de etiquetas definidos por el cliente.
- Deduplicación y detección de paráfrasis: pregunta binaria de equivalencia semántica entre dos textos, útil en pipelines de ingesta documental.
- Extracción de tipo de entidad: clasificación de entidades en 14 tipos con 0,992 de accuracy, integrable en etapas de preprocesado de NER.
- Enrutamiento multi-etiqueta en producción: al no depender del orden ni del conjunto de opciones, permite cambiar el catálogo de etiquetas sin redeploy del modelo.

## Benchmarks y rendimiento

Resultados medidos en ejemplos de validación, con todas las etiquetas ofrecidas a la vez y una temperatura por conjunto de etiquetas ajustada sobre los mismos datos. ECE es el error de calibración esperado sobre 15 bandas.

| Conjunto de etiquetas | Opciones | Tipo | Entrenado con | Medido en | Accuracy | Log loss | ECE | T |
|---|---|---|---|---|---|---|---|---|
| clinc-intent | 151 | choice | 24.000 | 480 | 0,908 | 0,353 | 0,037 | 0,944 |
| banking-intent | 77 | choice | 19.986 | 480 | 0,879 | 0,438 | 0,027 | 1,189 |
| massive-intent | 59 | choice | 23.028 | 480 | 0,867 | 0,500 | 0,038 | 1,26 |
| question-type-fine | 50 | choice | 10.904 | 240 | 0,912 | 0,298 | 0,043 | 1,189 |
| fine-emotion | 28 | choice | 18.000 | 360 | 0,583 | 1,295 | 0,054 | 1,122 |
| newsgroup | 20 | choice | 14.592 | 292 | 0,695 | 0,884 | 0,047 | 1,26 |
| entity-type | 14 | choice | 18.000 | 360 | 0,992 | 0,021 | 0,006 | 0,891 |
| forum-topic | 10 | choice | 18.000 | 360 | 0,756 | 0,758 | 0,058 | 1,0 |
| question-type | 6 | choice | 10.904 | 240 | 0,979 | 0,097 | 0,020 | 1,414 |
| emotion | 6 | choice | 15.000 | 300 | 0,897 | 0,247 | 0,030 | 1,26 |
| app-stars | 5 | scale | 15.000 | 300 | 0,720 | 0,806 | 0,054 | 0,944 |
| review-stars | 5 | scale | 24.000 | 480 | 0,646 | 0,730 | 0,072 | 0,944 |
| sentence-tone | 5 | scale | 15.000 | 300 | 0,617 | 0,954 | 0,091 | 1,414 |
| news-section | 4 | choice | 18.000 | 360 | 0,942 | 0,155 | 0,023 | 0,794 |
| tweet-emotion | 4 | choice | 6.514 | 240 | 0,846 | 0,447 | 0,067 | 1,059 |
| entailment-short | 3 | scale | 18.000 | 360 | 0,892 | 0,307 | 0,029 | 0,891 |
| entailment | 3 | scale | 24.000 | 480 | 0,833 | 0,448 | 0,044 | 1,122 |
| tweet-sentiment | 3 | scale | 15.000 | 300 | 0,693 | 0,683 | 0,038 | 1,26 |
| spam | 2 | binary | 10.034 | 240 | 0,992 | 0,024 | 0,010 | 1,122 |
| product-tone | 2 | scale | 15.000 | 300 | 0,957 | 0,105 | 0,024 | 0,944 |
| movie-verdict | 2 | scale | 15.000 | 300 | 0,930 | 0,149 | 0,048 | 1,122 |
| toxic-comment | 2 | binary | 15.000 | 300 | 0,930 | 0,185 | 0,022 | 1,059 |
| short-verdict | 2 | scale | 12.000 | 240 | 0,929 | 0,151 | 0,042 | 1,059 |
| paraphrase | 2 | binary | 15.000 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; el modelo no es generativo y no aplica a ese tipo de evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos son de 150 millones de parámetros en float16 (unos 300 MB); en memoria se cargan en float32 (unos 600 MB), más el overhead de activaciones, por lo que una GPU con 2-4 GB es suficiente.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; A100, H100 o L40S para despliegues de alto throughput; RTX 4090, RTX 3090, RTX 4060 Ti o superiores para producción en un solo nodo.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más, incluidas GTX 1650, RTX 3050 y similares.
- Opciones de despliegue: la librería oficial `sharada` (`pip install sharada`) con `DecisionModel.from_pretrained`; al estar basado en ModernBERT, puede exportarse a formatos compatibles con ONNX Runtime, TorchScript o infraestructura estándar de Hugging Face Transformers para servir tras una API.
- Latencia y throughput: 19,8 ms por pregunta según el autor; el texto se lee una sola vez, por lo que múltiples preguntas sobre el mismo texto comparten el coste de codificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lenabarretta/sharada-base | 150 M | 256 tokens de texto + 48 de pregunta + 12 por opción | Clasificación zero-shot con opciones en la entrada y calibración por tarea | Apache 2.0 | Hugging Face, librería `sharada` |
| answerdotai/ModernBERT-base | 149 M | 8.192 tokens | Encoder base para ajuste fino supervisado por tarea | Apache 2.0 | Hugging Face |
| facebook/bart-large-mnli | 407 M | 1.024 tokens | Clasificación zero-shot NLI (entailment por etiqueta) | MIT | Hugging Face |
| MoritzLaurer/deberta-v3-base-zeroshot-v2.0 | 184 M | 512 tokens | Clasificación zero-shot NLI | MIT | Hugging Face |

La comparación con modelos NLI zero-shot es la más directa: sharada-base se diferencia por soportar tipos de pregunta `choice`, `scale` y `binary`, por la independencia del orden y del conjunto de opciones, y por ofrecer calibración explícita (ECE por conjunto de etiquetas). No se dispone de comparaciones directas de accuracy entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un encoder clasificador, no un generador: no produce texto libre, no razona en varios pasos y no soporta tool calling ni agentes.
- La longitud de contexto es corta: 256 tokens de texto más 48 para la pregunta y 12 por opción; textos largos deben truncarse o dividirse.
- No se declaran idiomas oficialmente soportados; el rendimiento fuera de los idiomas representados en el entrenamiento no está garantizado.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de sobreconfianza: el autor advierte que más allá del paso 14.000 el modelo "solo crece en certeza" sin mejorar el acierto, y que conjuntos con pocas muestras de validación (por ejemplo, 96 ejemplos) pueden variar un punto entero de accuracy con un solo cambio de respuesta.
- Algunos conjuntos muestran accuracy moderada o baja (fine-emotion 0,583; sentence-tone 0,617; review-stars 0,646), por lo que no es adecuado para tareas de alta precisión sin ajuste fino propio.
- La calibración depende de la temperatura ajustada por conjunto de etiquetas; en conjuntos nuevos sin ajuste, las probabilidades pueden no estar calibradas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los 32 conjuntos de datos de entrenamiento originales si se redistribuye el modelo en productos regulados.
- El modelo tiene un uso muy limitado (45 descargas y 1 like en el momento de la consulta), por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lenabarretta/sharada-base
- Repositorio de código, ejemplos y entrenamiento: https://github.com/LenaBarretta/sharada
- Notas de diseño y experimentos: https://lenatriestounderstand.com/notes/llm/024-rlcr/
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
