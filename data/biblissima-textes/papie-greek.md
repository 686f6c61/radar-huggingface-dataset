# biblissima-textes/papie-greek

## Resumen

Papie-greek es un modelo de etiquetado de secuencias (token classification) especializado en griego antiguo y bizantino, desarrollado por el proyecto biblissima-textes. Resuelve dos tareas conjuntas sobre texto griego: lematización (asignar a cada token su lema de diccionario) y etiquetado morfosintáctico (POS tagging según el inventario UPOS de Universal Dependencies). Los lemas se alinean con las entradas del léxico Liddell-Scott-Jones (LSJ), lo que lo hace directamente útil para proyectos de filología clásica y humanidades digitales.

El repositorio contiene dos variantes del mismo modelo: `gold` (por defecto), afinada sobre el conjunto de referencia con lemas resueltos a entradas LSJ, y `full`, entrenada sobre todos los tokens del conjunto unificado antes de ese ajuste fino. Según la model card, la variante `gold` alcanza una precisión de lema de 0,9442 y de POS de 0,9235 en el split de test con lemas LSJ, con resultados ligeramente inferiores en el test general.

Es relevante por su nicho: el procesamiento automático de griego antiguo cuenta con pocos recursos y menos modelos abiertos con lematización alineada a un léxico de referencia. La licencia CC BY 4.0 permite uso comercial con atribución. El tamaño del repositorio es de 0,1 GB y la librería de inferencia es `pie-thunder`, propia del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de token classification; la model card no detalla la arquitectura subyacente) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | griego antiguo y bizantino (código `grc`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del modelo; solo indica que se trata de un modelo de token classification para lematización y POS tagging, cargable mediante la librería `pie-thunder`. No se documentan el número de parámetros, la profundidad de la red ni el mecanismo de atención, por lo que estos datos deben considerarse no disponibles.

El entrenamiento se realizó sobre un conjunto unificado de griego antiguo y bizantino que agrega múltiples fuentes: LXX, AGDT, Pedalion, UD PROIEL, UD Perseus, Gregori, Gorman, PapyGreek y otras, con sus licencias detalladas en el archivo ATTRIBUTION del dataset. Los lemas se alinearon a las entradas del léxico LSJ. La variante `gold` se afina sobre el conjunto de referencia con lemas resueltos a LSJ (train-lsj), mientras que `full` se entrena sobre todos los tokens del conjunto unificado antes de ese ajuste. La entrada se normaliza en NFKC. Se trata de una única ejecución sin semillas múltiples, lo que limita la estimación de varianza en los resultados.

## Capacidades

- Lematización de tokens de griego antiguo y bizantino, con lemas alineados a entradas del léxico LSJ.
- Etiquetado morfosintáctico (POS tagging) según el inventario UPOS de Universal Dependencies.
- Procesamiento por lotes de listas de tokens mediante `tagger.annotate([["word", "word"]])`.
- Normalización de entrada en NFKC para homogeneizar variantes Unicode del griego.
- Dos variantes seleccionables (`gold` y `full`) según el objetivo de la anotación.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; el modelo es exclusivamente de etiquetado.

## Casos de uso

- Anotación de corpus papiráceos y epigráficos: el modelo procesa secuencias de tokens de griego antiguo y devuelve lema y POS, lo que permite enriquecer colecciones como PapyGreek con capas morfológicas de forma automática y revisión posterior por filólogos.
- Creación de índices de lemas para ediciones digitales: al alinear los lemas con LSJ, los resultados pueden enlazarse directamente a entradas del diccionario en portales de consulta, facilitando la navegación léxica en bibliotecas digitales.
- Búsqueda léxica en corpus históricos: la lematización permite que una consulta por lema recupere todas sus formas flexionadas en un corpus de griego bíblico o patrístico (LXX, Padres griegos), algo imposible con búsqueda de cadenas.
- Enseñanza de griego antiguo asistida: el etiquetado POS y los lemas generados pueden alimentar ejercicios de análisis morfológico o glosas automáticas de textos para estudiantes, con la ventaja de la alineación a LSJ.
- Preprocesamiento para pipelines de NLP histórico: los resultados del modelo pueden servir como entrada para tareas posteriores (desambiguación semántica, análisis sintáctico, alineación de traducciones) que requieran lemas y categorías gramaticales normalizadas.
- Investigación en lingüística diacrónica: la anotación homogénea de fuentes diversas (PROIEL, Perseus, AGDT) con un mismo esquema UPOS y lemas LSJ permite comparar fenómenos morfosintácticos entre periodos y registros del griego.
- Control de calidad de anotaciones manuales: comparar la salida del modelo con anotaciones humanas en proyectos de edición puede señalar discrepancias y acelerar la revisión.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Variante | Split | lemma_accuracy | pos_accuracy |
|---|---|---|---|
| gold | test-lsj | 0,9442 | 0,9235 |
| gold | test | 0,9447 | 0,9159 |
| full | test-lsj | 0,9428 | 0,9201 |
| full | test | 0,9440 | 0,9171 |

El split test-lsj conserva solo las oraciones cuyos lemas son todos entradas del léxico LSJ. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, lo que sugiere un modelo pequeño que probablemente cabe en GPU de consumo, pero no se confirma en la model card.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del repositorio es plausible, pero no se documenta.
- Opciones de despliegue: la model card solo documenta la librería `pie-thunder` (`from piethunder.hub import from_pretrained`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de lematización o POS tagging de griego antiguo con los que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Entrenamiento con una única ejecución y sin semillas múltiples, según la model card; no hay estimación de varianza de los resultados.
- Los benchmarks se reportan sobre los splits del propio dataset unificado; no hay evaluación en dominios externos ni en textos fuera de las fuentes de entrenamiento.
- El modelo solo cubre griego antiguo y bizantino (`grc`); no soporta griego moderno ni otras lenguas.
- La lematización está sesgada hacia el léxico LSJ: los lemas no presentes como entradas de LSJ pueden quedar fuera del esquema esperado, como refleja la existencia del split test-lsj.
- No se documentan sesgos sociales, pero al ser un modelo de anotación entrenado sobre corpus históricos puede heredar las convenciones y sesgos de las fuentes (LXX, Padres, papiros) en la categorización morfológica.
- Riesgo de error en formas ambiguas, hapax y variantes ortográficas no vistas; la precisión reportada de POS (0,9159 en el test general) implica un margen de error relevante para producción sin revisión humana.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero exige citar adecuadamente el modelo y respetar las licencias de las fuentes del dataset detalladas en el archivo ATTRIBUTION.
- Dependencia de la librería `pie-thunder`, menos extendida que transformers; conviene fijar la revisión (commit sha) al cargar el modelo, como recomienda la propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/biblissima-textes/papie-greek
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
