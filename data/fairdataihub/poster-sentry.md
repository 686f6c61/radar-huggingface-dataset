# fairdataihub/poster-sentry

## Resumen

PosterSentry es un clasificador multimodal ligero desarrollado por el FAIR Data Innovations Hub del California Medical Innovations Institute (CalMI²) para determinar si un PDF es un poster científico o un documento no-poster (artículo, actas, boletín, libro de resúmenes, etc.). Forma parte del pipeline de control de calidad de posters.science, una plataforma que busca hacer los posters de conferencias Findables, Accessibles, Interoperables y Reutilizables (FAIR). El modelo actúa como filtro previo a la extracción estructurada con Llama-3.1-8B-Poster-Extraction, evitando costes computacionales innecesarios en documentos que no son posters.

Técnicamente no es un transformer generativo, sino un clasificador de dos etapas basado en regresión logística apilada sobre un embedding de texto model2vec (potion-base-32M) y 30 features visuales y estructurales extraídas del PDF. La etapa 1 puntúa el embedding de 512 dimensiones y su probabilidad de poster se convierte en la feature `text_score` de la etapa 2, que clasifica 31 features en total. Los pesos completos caben en un fichero numpy `.npz` de unos 20 KB y la inferencia es numpy puro, sin necesidad de torch.

La versión actual 1.4.0 (28 de octubre de 2026) se entrenó sobre un corpus de 3.235 documentos con licencias permisivas (CC0, CC-BY o equivalentes) y alcanza una precisión held-out del 94,4% (IC 95%: 92,0 a 96,2). Es relevante para equipos que necesiten un filtro de documentos barato, interpretable y ejecutable en CPU dentro de pipelines de gestión de publicaciones científicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de dos etapas (stacked logistic regression) sobre embedding model2vec + features visuales y estructurales |
| Parametros totales | No disponible (cabecera numpy `.npz` de ~20 KB; el embedding base potion-base-32M tiene 32M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa la primera página del PDF mediante el motor de layout poster2json) |
| Tipos de cuantizacion | No aplica (pesos en numpy, sin cuantizacion) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | `.npz` (numpy); el embedding base se distribuye como model2vec |
| Dimension de features | 31 (1 text_score + 15 visuales + 15 estructurales) |
| Dimension del embedding de texto | 512 |
| Modelo de embedding base | model2vec potion-base-32M |
| Libreria | model2vec |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

La arquitectura es un clasificador apilado de dos etapas. La etapa 1 aplica una regresión logística sobre el embedding de texto de 512 dimensiones generado por model2vec (potion-base-32M); su probabilidad de poster se convierte en una única feature `text_score` para la etapa 2. La etapa 2 clasifica 31 features: la text_score, 15 visuales (estadísticas de color, densidad de bordes, complejidad espacial por FFT, espacio en blanco) y 15 estructurales (número de páginas, área, diversidad de fuentes, bloques de texto, densidad). La etapa 2 se entrena con text_scores out-of-fold de una validación cruzada interna de 5 folds para evitar que la feature de texto sea optimista in-sample. Ambas etapas (pesos y escaladores) viven en un único `.npz` de unos 20 KB y la inferencia es numpy puro.

El entrenamiento de la versión 1.4.0 usó un corpus de 3.235 documentos con licencias permisivas (CC0, CC-BY o equivalentes), con el texto de la primera página leído por el motor de layout poster2json incluido en el paquete. La versión 1.0.0 se entrenó sobre 3.381 documentos etiquetados por una encuesta de tres revisores (alfa de Krippendorff 0,79) con adjudicación ciega de los 439 documentos en disputa. La versión 1.3.0 eliminó 84 documentos cuyas licencias no permitían redistribución y reentrenó sobre 3.298 documentos. La versión 1.1.0 migró la extracción de features de PyMuPDF (AGPL) a pdfplumber y pypdfium2 (permisivas), haciendo toda la pila compatible con MIT. La versión 1.2.0 introdujo la cabecera apilada y corrigió un problema de doble logit que inflaba las confidencias reportadas.

## Capacidades

- Clasificación binaria de PDFs como poster científico o no-poster (artículo, actas, boletín, libro de resúmenes).
- Procesamiento multimodal: combina señal textual (embedding semántico), visual (layout, color, densidad de bordes) y estructural (geometría del PDF).
- Ejecución en CPU sin GPU, con inferencia en numpy puro y sin dependencia de torch en tiempo de predicción.
- Integración como etapa de filtrado previa a pipelines de extracción más costosos (Llama-3.1-8B-Poster-Extraction).
- Interpretabilidad: cada coeficiente de la etapa 2 corresponde a una feature nombrada y comprensible.
- Salida de probabilidad calibrada para umbral de decisión configurable (por defecto 0,5).
- Capacidad multilingüe limitada: solo inglés declarado.

## Casos de uso

- Control de calidad en repositorios de posters científicos: el modelo filtra PDFs entrantes en posters.science y descarta artículos o actas antes de la extracción estructurada, reduciendo coste y latencia del pipeline.
- Pre-filtrado en pipelines de extracción con LLM: al clasificar primero con PosterSentry (CPU, ~20 KB de pesos), solo los documentos positivos pasan a Llama-3.1-8B-Poster-Extraction, lo que evita invocar un modelo de 8B sobre documentos irrelevantes.
- Gestión de envíos en conferencias: los organizadores pueden clasificar automáticamente los ficheros subidos por autores y separar posters de comunicaciones orales o artículos completos antes de la revisión.
- Indexación y curación de bibliotecas institucionales: repositorios universitarios pueden etiquetar automáticamente su colección de PDFs y enrutar los posters a un flujo FAIR específico con metadatos DataCite.
- Enriquecimiento de datasets de investigación: investigadores que construyen corpus de posters pueden usar el clasificador para limpiar y validar sus colecciones con una precisión held-out del 94,4%.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con dependencias ligeras (pdfplumber, pypdfium2, numpy, model2vec), puede integrarse en funciones serverless o contenedores pequeños sin GPU.
- Automatización de flujos editoriales: integración en sistemas de gestión de publicaciones para separar tipos documentales antes de asignar revisores o plantillas de metadatos.

## Benchmarks y rendimiento

| Version | Fecha | Corpus | Precision held-out | Notas |
|---|---|---|---|---|
| 1.4.0 | 2026-10-28 | 3.235 documentos | 94,4% (IC 95%: 92,0-96,2) | Nested out-of-fold 94,4%; 80,4% posters en despliegue |
| 1.3.0 | 2026-09-21 | 3.298 documentos | 93,1% | Reentrenamiento con cribado de licencias |
| 1.2.0 | 2026-09-01 | No disponible | 92,9% | Cabecera apilada de 31 features |
| 1.1.0 | 2026-08-28 | No disponible | 89,2% | Migracion a pdfplumber y pypdfium2 |
| 1.0.0 | 2026-08-18 | 3.381 documentos | No disponible | Etiquetado humano, alfa de Krippendorff 0,79 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo es un clasificador binario de documentos y no un modelo generativo.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es en CPU con numpy puro.
- Pesos: cabecera `.npz` de ~20 KB más el embedding model2vec potion-base-32M (32M parámetros).
- GPU recomendadas: ninguna necesaria; funciona en cualquier CPU moderna.
- Cabe en cualquier equipo consumer: portátil, contenedor pequeño, función serverless.
- Opciones de despliegue: paquete Python `poster-sentry` (PyPI/GitHub), integración directa con model2vec y numpy; no requiere vLLM, llama.cpp ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; la naturaleza del modelo (numpy puro sobre 31 features) sugiere latencias muy bajas por documento, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PosterSentry 1.4.0 | Clasificador apilado (model2vec + features) | ~20 KB cabecera + 32M embedding | No disponible | 94,4% held-out | MIT | Hugging Face, GitHub, PyPI |
| Llama-3.1-8B-Poster-Extraction | LLM generativo para extraccion | 8B | No disponible | No disponible | No disponible | Hugging Face |
| Clasificadores de documentos genericos (p. ej. layout classifiers) | Vision/texto | Variable | Variable | No disponible | Variable | Variable |

No se dispone de comparativas directas con otros clasificadores de posters científicos en la información proporcionada. La alternativa más cercana en el mismo ecosistema es Llama-3.1-8B-Poster-Extraction, que resuelve una tarea distinta (extracción estructurada) y es mucho más costoso computacionalmente.

## Limitaciones y advertencias

- Solo declara soporte de inglés; el rendimiento en documentos en otros idiomas no está caracterizado.
- Clasificador binario específico de dominio: no distingue subtipos de posters ni extrae contenido, solo decide poster vs. no-poster.
- Riesgo de falsos positivos y negativos: la precisión held-out es del 94,4%, con un intervalo de confianza del 92,0 al 96,2%; en producción la proporción de posters es del 80,4%, lo que puede afectar a la calibración según la distribución real.
- Depende de la calidad de extracción de texto y layout del motor poster2json (pdfplumber y pypdfium2); PDFs escaneados sin capa de texto podrían degradar el rendimiento.
- Los pesos de versiones anteriores (abril de 2026, etiquetado heurístico) están obsoletos y no deben usarse.
- Licencia MIT: permite uso comercial, pero conviene verificar las licencias de los documentos de entrada y del embedding base model2vec.
- No es un modelo generativo: no produce texto, metadatos ni explicaciones; solo una probabilidad de poster.
- La corrección del doble logit en 1.2.0 implica que confidencias reportadas por versiones anteriores estaban infladas; las decisiones a umbral 0,5 no cambiaban, pero las probabilidades sí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fairdataihub/poster-sentry
- Paquete instalable (GitHub): https://github.com/fairdataihub/poster-sentry
- Código y replicación de entrenamiento: https://github.com/fairdataihub/poster-sentry-training
- Dataset de entrenamiento validado por humanos: https://huggingface.co/datasets/fairdataihub/poster-sentry-training-data
- Código del paper de evaluación: https://github.com/fairdataihub/poster-sentry-evaluation-paper-code
- Modelo de extracción Llama-3.1-8B-Poster-Extraction: https://huggingface.co/fairdataihub/Llama-3.1-8B-Poster-Extraction
- Librería poster2json (PyPI): https://pypi.org/project/poster2json/
- Documentación de poster2json: https://fairdataihub.github.io/poster2json/
- Repositorio poster2json (GitHub): https://github.com/fairdataihub/poster2json
- Esquema de metadatos poster-json-schema: https://github.com/fairdataihub/poster-json-schema
- Plataforma posters.science: https://posters.science
- FAIR Data Innovations Hub: https://fairdataihub.org/
