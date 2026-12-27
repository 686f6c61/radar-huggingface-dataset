# ghostai1/internalRAGCX

## Resumen

`ghostai1/internalRAGCX` es un repositorio alojado en Hugging Face (bajo el identificador de "model") que no contiene un modelo de lenguaje en sentido estricto, sino una demo de pipeline de preprocesado de datos orientada a sistemas RAG (Retrieval-Augmented Generation) y CAG (Context-Augmented Generation). Lo publica el usuario `ghostai1` y su contenido es una aplicación Gradio que limpia conjuntos de datos de call center (columnas `call_id`, `question`, `answer`, `language`) para generar FAQs de alta calidad destinadas a pipelines de recuperación posteriores.

La pieza central es un flujo de limpieza implementado con Pandas: eliminación de nulos (`dropna`), deduplicación por pregunta, filtrado de entradas demasiado cortas (preguntas de menos de 10 caracteres, respuestas de menos de 20), detección de entradas malformadas mediante expresiones regulares (`[!?]{2,}` y marcadores como `Invalid` o `N/A`) y normalización de texto (por ejemplo, expandir "mo" a "month"). El resultado se exporta como `cleaned_call_center_faqs.csv` junto con métricas de limpieza y una gráfica generada con Matplotlib.

Es relevante ahora por su encuadre práctico: la calidad del dataset es un cuello de botella habitual en RAG empresarial, y la demo se presenta como compatible con Amazon SageMaker (para entrenar modelos BERT de clasificación de intenciones o recuperación de FAQs) y con Azure Machine Learning (para ajustar modelos como DistilBERT), además de servir de base para ajustar LLMs generativos pequeños como `distilgpt2`. No obstante, conviene señalar que el repositorio no incluye un modelo entrenado, pesos ni documentación de arquitectura de red neuronal; el contenido es código y datos de ejemplo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: el repositorio contiene una pipeline de preprocesado de datos (Pandas, Gradio, Matplotlib), no un modelo neuronal |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (la pipeline tiene una columna `language` con valor por defecto "en", pero no declara cobertura multilingüe) |
| Licencia | no disponible |
| Formato de pesos | no disponible (se distribuye código Python y CSV procesado; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento documentado. El repositorio describe una pipeline de preprocesado con las siguientes etapas: ingesta de CSV mediante `pd.read_csv` con `io.StringIO` para datos embebidos y manejo explícito de `quotechar` y `escapechar`; limpieza de nulos con `df.dropna()`; deduplicación con `df[~df['question'].duplicated()]`; filtrado de entradas cortas con la condición `df['question'].str.len() >= 10` y `df['answer'].str.len() >= 20`; detección de malformados con la regex `[!?]{2,}|(Invalid|N/A)`; y normalización y relleno de idioma.

La demo se acompaña de un panel de monitorización que mide los tiempos de ingesta, limpieza y salida con `time.perf_counter()` y los reporta en milisegundos, además de una gráfica de barras `cleanup_stats.png` con las categorías Nulls, Duplicates, Short y Malformed. Todo el stack está pensado para ejecutarse en CPU con Python 3.9 o superior, sin dependencias de GPU, y el autor lo presenta como extensible hacia integración con RAG/CAG y despliegues en funciones serverless (AWS Lambda, Azure Functions).

Los modelos que se mencionan como posibles consumidores del dataset limpio (BERT, DistilBERT, distilgpt2) no forman parte del repositorio: se citan como destinos compatibles de entrenamiento o ajuste, sin evidencia de que el autor los haya entrenado ni publicado pesos.

## Capacidades

- Limpieza de CSV de call center con columnas `call_id`, `question`, `answer` y `language`.
- Eliminación de filas con `question` o `answer` nulos.
- Detección y eliminación de preguntas duplicadas.
- Filtrado por longitud mínima de pregunta (10 caracteres) y respuesta (20 caracteres).
- Detección de entradas malformadas mediante regex (repetición de `!` o `?`, y valores `Invalid` o `N/A`).
- Normalización textual básica (por ejemplo, "mo" a "month") y relleno del campo `language` con "en".
- Exportación del dataset limpio como `cleaned_call_center_faqs.csv`.
- Generación de estadísticas de limpieza (conteo de nulos, duplicados, entradas cortas y malformadas eliminadas).
- Medición de tiempos de procesamiento por etapa y visualización con Matplotlib en `cleanup_stats.png`.
- Interfaz interactiva en Gradio con carga de CSV o uso de un dataset demo embebido.
- No incluye capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, modo de pensamiento ni procesamiento de audio.

## Casos de uso

- Preparación de FAQs para un asistente virtual corporativo: la pipeline elimina filas nulas, duplicadas y malformadas antes de indexar las preguntas en un almacén vectorial, lo que reduce ruido en la recuperación del sistema RAG.
- Higiene de datos de un contact center antes del ajuste fino: el CSV limpio sirve para entrenar un clasificador de intenciones basado en BERT en SageMaker o DistilBERT en Azure ML, evitando que las etiquetas del entrenamiento arrastren ejemplos corruptos.
- Normalización de transcripciones multi-idioma: al rellenar la columna `language` con "en" cuando falta y expandir abreviaturas como "mo", el dataset queda homogéneo para su posterior filtrado por idioma.
- Auditoría de calidad de datos en un piloto de IA de experiencia de cliente: las métricas de nulos, duplicados y malformados permiten cuantificar de forma objetiva qué porcentaje del histórico es utilizable.
- Generación de una batería de preguntas frecuentes para un portal de autoservicio: tras la limpieza, las preguntas resultantes se exportan a un CMS o a una base de conocimiento de eCommerce para respuestas automatizadas.
- Construcción de un dataset de demostración reproducible: el ejemplo embebido (10 FAQs con 2 nulos, 1 duplicado y 1 entrada corta que se reducen a 6 limpias) sirve como caso de prueba para validar pipelines de procesado antes de producción.
- Evaluación de tiempo de procesamiento en entornos serverless: las medidas por etapa permiten dimensionar la ejecución en AWS Lambda o Azure Functions con límites de tiempo ajustados.
- Filtrado previo a la generación de embeddings para una base de conocimiento en SaaS: la deduplicación por pregunta evita chunks redundantes y reduzca el coste de indexación.
- Preparación de material de entrenamiento para un modelo generativo pequeño (por ejemplo, `distilgpt2`) que responda preguntas frecuentes de atención al cliente.
- Demo interactiva para presentar a stakeholders: la interfaz Gradio permite cargar un CSV propio y ver en tiempo real la reducción de filas junto con la gráfica de métricas, sin necesidad de infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento que aparecen en la información del autor son las métricas de una ejecución de ejemplo del propio pipeline sobre un dataset embebido de 10 FAQs: 6 FAQs resultantes tras eliminar 4 entradas basura (2 nulos, 1 duplicado y 1 entrada corta, 0 malformadas), con tiempos de 50 ms en ingesta, 30 ms en limpieza y 10 ms en escritura de salida.

## Requisitos de hardware

- Inferencia: no aplicable, ya que no hay un modelo entrenado. La pipeline es CPU-only y está declarada como libre de dependencias GPU.
- VRAM estimada: 0 GB. Se indica explícitamente "CPU hardware (no GPU)".
- GPU recomendadas: ninguna. No requiere aceleración por hardware.
- Consumer GPU: no aplica; funciona en cualquier entorno con Python 3.9+ (incluido un portátil o un contenedor sin GPU).
- Opciones de despliegue: ejecución local con Python y Gradio 4.44.0; el autor menciona compatibilidad con AWS Lambda, Azure Functions, Amazon SageMaker y Azure AI / Azure Machine Learning para los modelos que consuman el dataset.
- Dependencias citadas: `gradio==4.44.0`, `pandas==2.2.3`, `matplotlib==3.9.2` y el archivo `requirements.txt` correspondiente.
- Latencia y throughput: los únicos datos informados son los tiempos del ejemplo (50 ms / 30 ms / 10 ms por etapa sobre 10 filas). No hay medidas de throughput a mayor escala.

## Comparativa con modelos similares

No hay un modelo comparable en la misma categoría dentro de la información disponible: este repositorio no distribuye pesos ni un modelo de lenguaje, por lo que la comparación habitual con modelos de parámetros equivalentes no aplica. Los únicos elementos que se sugiere consumir tras la limpieza son:

| Elemento citado en la documentación | Tipo | Papel en el flujo | Disponibilidad |
|---|---|---|---|
| `bert-base-uncased` | Modelo de clasificación / embedding | Entrenamiento de clasificación de intenciones o recuperación de FAQs en SageMaker | Mencionado como destino, no incluido |
| `distilgpt2` | Modelo generativo pequeño | Ajuste para respuestas generativas a partir del CSV limpio | Mencionado como destino, no incluido |
| `ghostai1/internalRAGCX` | Pipeline de preprocesado | Limpieza de datasets de call center | Repositorio público en Hugging Face, sin licencia declarada |

No hay datos de descargas ni de "likes" relevantes: el repositorio registra 0 descargas y 0 "likes", lo que impide comparar su adopción con pipelines alternativos mediante métricas de la propia plataforma.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado ni pesos; quien busque inferencia con un LLM o un clasificador de intenciones no los encontrará aquí.
- La licencia no está declarada en la información disponible, por lo que el uso comercial no está autorizado de forma explícita. Antes de reutilizar el código o el dataset en producción conviene ponerse en contacto con el autor o asumir el riesgo de ausencia de permisos.
- El idioma por defecto es "en" y la documentación no describe cobertura de otros idiomas más allá del relleno del campo `language`.
- Las reglas de limpieza son heurísticas y agresivas: cualquier pregunta de menos de 10 caracteres o respuesta de menos de 20 se descarta, y la regex malformada podría eliminar respuestas legítimas que contengan varios signos de puntuación o literalmente la palabra "Invalid".
- La normalización textual se limita a ejemplos puntuales (por ejemplo, "mo" a "month") y no se documenta exhaustivamente, por lo que puede introducir sustituciones incorrectas en contextos concretos.
- No hay tests ni métricas de precisión publicadas; las únicas cifras son el resultado del ejemplo embebido de 10 filas, que no es representativo de un dataset real.
- El repositorio muestra un aviso de configuración incompleta en el último estado de actualización ("Configuration missing in update.ini ... Expected sections InternalragcxUpdate and InternalragcxEmojis"). No se detalla si esto afecta al funcionamiento de la aplicación.
- El modelo card emplea un tono comercial ("over 5 years of AI expertise", "enterprise-grade") que no está respaldado por datos cuantitativos; conviene tratarlo como una demo, no como un componente validado.
- Riesgo de sobreajuste del ejemplo de demostración: reduce 10 filas a 6 con estadísticas precalculadas, por lo que resultados con datasets reales serán muy distintos.
- La compatibilidad con SageMaker, Azure AI, AWS Lambda y Azure Functions es una afirmación del autor sin pruebas de integración publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ghostai1/internalRAGCX
- No hay papers, blogs, repositorios adicionales ni demos enlazados en la información proporcionada.
- Referencias mencionadas dentro del repositorio (no enlazadas): modelos `bert-base-uncased`, `distilgpt2` y `DistilBERT`; servicios Amazon SageMaker, Azure AI / Azure Machine Learning, AWS Lambda y Azure Functions; librerías `gradio==4.44.0`, `pandas==2.2.3` y `matplotlib==3.9.2`.
