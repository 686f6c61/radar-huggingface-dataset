# ghostai1/internalRAGCX

## Resumen

`ghostai1/internalRAGCX` es un repositorio alojado en Hugging Face bajo la etiqueta de "model", pero cuyo contenido real es una demo de pipeline de preprocesamiento de datos para sistemas RAG (Retrieval-Augmented Generation) y CAG (Context-Augmented Generation), no un modelo de lenguaje entrenado. El autor, identificado como ghostai1, publica aquí una aplicación Gradio que limpia datasets de centros de llamadas (columnas `call_id`, `question`, `answer`, `language`) mediante Pandas, con el objetivo de generar FAQs de calidad para pipelines posteriores de recuperación aumentada.

La pieza central es un script de limpieza que elimina nulos, duplicados, entradas demasiado cortas y preguntas malformadas mediante expresiones regulares, y produce como salida un fichero `cleaned_call_center_faqs.csv` junto con estadísticas de limpieza y una gráfica de barras generada con Matplotlib. El autor lo presenta como una demo orientada a aplicaciones de experiencia de cliente (CX) en SaaS, HealthTech, FinTech y eCommerce, compatible con Amazon SageMaker y Azure AI.

Es relevante únicamente como ejemplo de preprocesamiento de datos para RAG, no como modelo generativo. No contiene pesos, no tiene arquitectura de red neuronal, no se ha entrenado y no ofrece capacidades de inferencia. Cualquier evaluación como modelo de lenguaje carece de sentido con la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; es un pipeline de preprocesamiento en Python con Pandas) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (el pipeline rellena el campo `language` con "en" por defecto) |
| Licencia | no disponible |
| Formato de pesos | no disponible (no hay pesos; el repositorio contiene código Python, `requirements.txt` y assets de demo) |

## Arquitectura y entrenamiento

No existe arquitectura de modelo ni entrenamiento. El repositorio contiene una aplicación Python construida sobre Pandas 2.2.3, Gradio 4.44.0 y Matplotlib 3.9.2, pensada para ejecutarse en CPU (Python 3.9+) sin GPU. El flujo de procesamiento consta de: ingesta de CSV con `pd.read_csv` y `io.StringIO`, limpieza (eliminación de nulos con `dropna`, duplicados con `duplicated`, entradas cortas con filtros de longitud —preguntas menores de 10 caracteres y respuestas menores de 20—, detección de malformados con regex `[!?]{2,}|(Invalid|N/A)`), normalización de texto y relleno del campo `language`.

La monitorización se realiza con `time.perf_counter()` para medir tiempos de ingesta, limpieza y salida en milisegundos, y se genera una gráfica de barras `cleanup_stats.png` con las categorías de entradas eliminadas. No hay datos de entrenamiento, ni RLHF, ni DPO, ni innovaciones de decodificación; el autor menciona compatibilidad con SageMaker (por ejemplo, para entrenar `bert-base-uncased` o `distilgpt2`) y con Azure Machine Learning, pero esa compatibilidad es una recomendación de uso, no una característica implementada en el repositorio.

## Capacidades

- Limpieza de datasets CSV de centros de llamadas con columnas `call_id`, `question`, `answer`, `language`.
- Eliminación de filas con `question` o `answer` nulos.
- Eliminación de preguntas duplicadas.
- Filtrado de entradas cortas (preguntas de menos de 10 caracteres, respuestas de menos de 20).
- Detección de preguntas malformadas mediante regex.
- Normalización de texto (por ejemplo, "mo" a "month") y relleno del campo `language` con "en".
- Generación de un CSV limpio descargable (`cleaned_call_center_faqs.csv`).
- Estadísticas de limpieza (nulos, duplicados, cortas y malformadas eliminadas).
- Visualización de métricas con Matplotlib.
- Interfaz Gradio con tema oscuro para subir CSV y descargar resultados.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Preparación de FAQs para un sistema RAG de atención al cliente: el pipeline limpia el CSV bruto de un centro de llamadas y entrega un fichero con preguntas y respuestas normalizadas, listo para indexarse en un almacén vectorial.
- Demo educativa de preprocesamiento: sirve para mostrar a un equipo cómo se depura un dataset de soporte antes de alimentar un pipeline de recuperación, con estadísticas de cuántas entradas se descartan por cada motivo.
- Auditoría rápida de calidad de datos: cargar un CSV de tickets y obtener en segundos un recuento de nulos, duplicados y entradas malformadas, útil como primer diagnóstico antes de un proyecto de CX.
- Prototipado en SageMaker o Azure ML: el CSV limpio puede usarse para entrenar clasificadores de intención tipo BERT o para ajustar modelos generativos pequeños como `distilgpt2`, según indica el autor.
- Validación de pipelines en CI: al ser código Python ligero y determinista, puede integrarse como paso de verificación de calidad de datasets en un flujo de datos de soporte.
- Generación de material de formación interna: a partir de las FAQs limpias, construir bases de conocimiento para agentes humanos o para asistentes conversacionales.
- Despliegue serverless: el autor sugiere AWS Lambda o Azure Functions por su naturaleza CPU-only y sus dependencias ligeras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento que aparece en la model card es un ejemplo de tiempos de procesamiento sobre un dataset de demostración de 10 FAQs: ingesta 50 ms, limpieza 30 ms y salida 10 ms, con un resultado de 6 FAQs limpias y 4 entradas descartadas (2 nulos, 1 duplicado, 1 corta, 0 malformadas). No son medidas de un modelo ni comparables con benchmarks de LLM.

## Requisitos de hardware

- No requiere GPU: el autor indica explícitamente CPU-only.
- Entorno recomendado: Python 3.9 o superior.
- Dependencias principales: `gradio==4.44.0`, `pandas==2.2.3`, `matplotlib==3.9.2`.
- VRAM estimada: 0 GB (no aplica).
- GPU recomendadas: ninguna; no aplica.
- Cabe en cualquier equipo consumer, incluidos portátiles modestos, al no ejecutar inferencia neuronal.
- Opciones de despliegue: Hugging Face Spaces (model repo en free tier), AWS Lambda, Azure Functions, o ejecución local con `python app.py`.
- Latencia y throughput: no disponibles de forma general; el ejemplo de la model card reporta decenas de milisegundos para un CSV de 10 filas, pero no hay cifras para volúmenes mayores.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo de lenguaje, por lo que no existe comparación significativa con LLM. Como referencia de herramientas del mismo ámbito (preprocesamiento para RAG), podría situarse frente a librerías genéricas de limpieza de datos, pero la información proporcionada no incluye comparaciones ni métricas que permitan una tabla rigurosa.

## Limitaciones y advertencias

- No es un modelo: no genera texto, no razona y no puede usarse para inferencia. La etiqueta "model" del repositorio es engañosa.
- No se declara licencia, lo que impide conocer las condiciones de uso comercial.
- No hay idiomas declarados; el pipeline asume inglés por defecto al rellenar `language` con "en".
- La limpieza es heurística: los umbrales de longitud (10 y 20 caracteres) y la regex de malformados pueden descartar entradas válidas o dejar pasar errores.
- La normalización de texto es mínima (ejemplo "mo" a "month") y no cubre corrección ortográfica ni deduplicación semántica.
- El repositorio muestra un aviso de configuración incompleta (`update.ini` sin las secciones `InternalragcxUpdate` y `InternalragcxEmojis`), lo que sugiere un estado de mantenimiento deficiente.
- Las fechas de actualización del repositorio (2026) y el historial de cambios resultan inconsistentes con la fecha de creación (mayo de 2025), lo que resta fiabilidad a la documentación.
- No hay evidencia de pruebas, validación con datasets reales ni métricas de calidad del resultado.
- Para producción en CX se requeriría un modelo de lenguaje y un almacén vectorial adicionales; este repositorio solo cubre la fase de limpieza.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ghostai1/internalRAGCX
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados a este proyecto.
