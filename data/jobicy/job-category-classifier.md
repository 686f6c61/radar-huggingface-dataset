# jobicy/job-category-classifier

## Resumen

Jobicy Job Category Classifier v0.3.0 es un clasificador supervisado de texto que asigna titulos y descripciones de ofertas de empleo en ingles a una de 27 categorias ocupacionales. Lo desarrolla Jobicy, un portal de empleo remoto, y se distribuye bajo licencia Apache 2.0. El modelo resuelve un problema acotado y muy concreto: la categorizacion automatica de vacantes para alimentar taxonomias, filtros de busqueda y pipelines de agregacion de ofertas.

Tecnicamente no es un modelo generativo, sino un clasificador compuesto por un encoder congelado MiniLM (sentence-transformers/all-MiniLM-L6-v2) exportado a ONNX y una cabeza logistica supervisada de 27 clases entrenada sobre vacantes reales. Esta disenado para ejecutarse en CPU, sin acceso a red y sin GPU, lo que lo hace adecuado para despliegues de bajo coste y procesamiento por lotes.

Su relevancia actual es practica: ofrece un artefacto pequeno, offline y determinista para una tarea de etiquetado que muchos equipos de RRHH y agregadores de empleo resuelven con LLMs mucho mas caros. Incluye ademas un mecanismo de revision (`needs_review`) que marca predicciones ambiguas o de baja similitud semantica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer MiniLM congelado (all-MiniLM-L6-v2) exportado a ONNX + cabeza logistica supervisada de 27 clases |
| Parametros totales | No disponible (el encoder base MiniLM-L6 tiene aproximadamente 22,7 M; la cabeza logistica es despreciable) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del encoder MiniLM, tipicamente 256 tokens; no confirmado en la informacion) |
| Tipos de cuantizacion | Encoder ONNX cuantizado (el autor menciona diferencias numericas dependientes del lote en el encoder cuantizado); no se detallan los formatos exactos |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecucion via onnxruntime) |

## Arquitectura y entrenamiento

El modelo combina dos piezas. Por un lado, un encoder MiniLM congelado que convierte el texto de la vacante en una representacion vectorial; por otro, una cabeza de regresion logistica multinomial de 27 clases ajustada de forma supervisada. La inferencia es completamente offline: no hay entrenamiento ni acceso a red en tiempo de ejecucion, y la cabeza entrenada es obligatoria para predecir. El repositorio incluye los ficheros del modelo ya preparados, de modo que el reentrenamiento es opcional.

El corpus de entrenamiento contiene 10.299 vacantes reales en ingles, divididas en 6.182 registros de entrenamiento, 2.061 de validacion y 2.056 de test. Cada categoria tiene al menos 20 ejemplos de entrenamiento y 5 de validacion y test, aunque los tamanos de clase son muy desiguales (desde 26 ejemplos de entrenamiento en Administrative & Office Support hasta 1.374 en Sales & Business Development). La cabeza se ajusta solo con el split de entrenamiento; la validacion selecciona la regularizacion (C=8) y el margen de revision (0.30). Los grupos de empleador/rol repetidos y las descripciones exactas duplicadas se mantienen en un unico split, y las plantillas de funciones muy cercanas se filtran durante la preparacion para evitar fuga de informacion.

## Capacidades

- Clasificacion de titulos y descripciones de empleo en 27 categorias ocupacionales con identificadores estables (por ejemplo `software-development`, `data-analytics-ai`, `sales-business-development`).
- Prediccion con ranking top-k: devuelve `category`, `suggested_category` y una lista `candidates` con IDs, nombres en ingles, puntuaciones y un diagnostico de similitud.
- Abtencion controlada: `category` puede ser `null` cuando la similitud semantica es demasiado baja.
- Senalizacion de revision mediante `needs_review` y `review_reasons`, que cubren ambiguedad, similitud debil, desacuerdo entre titulo y descripcion y muestreo de descripciones largas.
- Procesamiento por lotes de ficheros CSV e modo interactivo, segun la documentacion del repositorio.
- Ejecucion en CPU sin GPU y sin acceso a red durante la inferencia.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es exclusivamente un clasificador.

## Casos de uso

- Categorizacion de agregadores de empleo: procesar feeds RSS o APIs de vacantes y asignar cada oferta a una de las 27 categorias antes de indexarla, gracias a la ejecucion offline en CPU y al procesamiento por lotes de CSV.
- Filtros y facetas de busqueda en portales de empleo: usar `candidates` con puntuaciones para construir navegacion por categoria y ordenar resultados por confianza.
- Enrutamiento de candidaturas en ATS: dirigir cada vacante al equipo de reclutamiento correspondiente (por ejemplo, `cybersecurity` frente a `it-systems-support`) y derivar a revision humana los casos marcados con `needs_review`.
- Enriquecimiento de datos historicos: reclasificar bases de datos de ofertas antiguas que carecen de taxonomia, manteniendo los IDs de categoria originales definidos por Jobicy.
- Analitica de mercado laboral: agregar volumen de vacantes por categoria y periodo para informes de demanda sectorial, con la ventaja de que el etiquetado es determinista y repetible.
- Preetiquetado para anotacion humana: generar una primera etiqueta y una lista top-3 que reduzca el coste de anotacion manual, reservando la revision para los casos ambiguos.
- Control de calidad de taxonomias: detectar desacuerdos entre titulo y descripcion (`review_reasons`) que suelen indicar ofertas mal redactadas o categorias mal definidas.

## Benchmarks y rendimiento

| Metrica en test (27 categorias) | Resultado |
|---|---:|
| Acuerdo top-1 | 82,83% |
| Macro F1 | 0,8234 |
| Acuerdo top-3 | 96,74% |
| Registros de test | 2.056 |

Estas metricas corresponden a inferencia extremo a extremo de una sola vacante y describen las predicciones de mayor rango antes de la revision o abtencion. El autor advierte de que las etiquetas incluyen mapeos explicitos de categoria y reglas ocupacionales conservadoras, y no constituyen verdad de referencia auditada por humanos de forma independiente. La auditoria separada de 35 registros de funciones la realizo un asistente antes del ajuste y se reservo para test, por lo que no es un benchmark humano independiente. Los 54 ejemplos ilustrativos son comprobaciones funcionales, no una medida de precision sobre datos reales. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a un clasificador de este tipo.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta pensado para ejecucion en CPU. El encoder MiniLM cuantizado en ONNX ocupa del orden de decenas de MB, aunque el tamano exacto no se detalla en la informacion disponible.
- GPU recomendadas: ninguna necesaria. Cualquier GPU moderna (RTX 4090, A100, H100) podria ejecutar onnxruntime, pero no aporta ventaja frente a CPU para este modelo.
- Cabe en cualquier ordenador de consumo: el repositorio declara un tamano de 0.0 GB (redondeado) y el entorno fijado se probo con Python 3.14 en Windows.
- Opciones de despliegue: onnxruntime directamente, con scripts `classify.py` e interfaz `JobCategoryClassifier`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un clasificador ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor advierte de que el encoder cuantizado puede presentar diferencias numericas dependientes del lote.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Jobicy Job Category Classifier | Clasificador supervisado ONNX | Encoder MiniLM (~22,7 M) + cabeza logistica | No disponible | Apache 2.0 | 27 categorias ocupacionales, offline, CPU |
| sentence-transformers/all-MiniLM-L6-v2 | Encoder de embeddings | ~22,7 M | 256 tokens (tipico) | Apache 2.0 | Embeddings generales; requiere cabeza o similitud coseno para clasificar |
| LLM generativo de proposito general (por ejemplo, familia Llama o Qwen en variante pequena) | Modelo generativo | Miles de millones | 8K-128K | Variable | Clasificacion zero-shot mediante prompt; mayor coste y latencia, no determinista |

La comparativa con modelos de la misma categoria es limitada: no se dispone de datos publicados de otros clasificadores ocupacionales equivalentes en la informacion proporcionada, por lo que las alternativas se plantean como enfoques arquitectonicos mas que como modelos directamente comparables en rendimiento.

## Limitaciones y advertencias

- Solo soporta ingles; las vacantes en otros idiomas no estan cubiertas y probablemente produzcan predicciones poco fiables o abtencion.
- El desequilibrio de clases es acusado (de 26 a 1.374 ejemplos de entrenamiento), lo que puede penalizar categorias minoritarias como `administrative-office`, `retail-ecommerce` o `real-estate`.
- Las etiquetas no son verdad de referencia auditada por humanos; el propio autor lo advierte, y la auditoria de 35 registros la realizo un asistente, no un anotador humano independiente.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea con alta confianza en ofertas con titulos genericos o descripciones atipicas; el mecanismo `needs_review` mitiga parcialmente este riesgo.
- La abtencion devuelve `category: null`, lo que obliga a los consumidores a gestionar explicitamente ese caso en produccion.
- Las diferencias numericas dependientes del lote en el encoder cuantizado pueden producir resultados ligeramente distintos entre inferencia individual y por lotes; el autor registra por separado la evaluacion con caracteristicas en cache.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende del encoder base all-MiniLM-L6-v2, tambien Apache 2.0; conviene verificar los terminos de cualquier dato de entrenamiento subyacente antes de un despliegue comercial.
- La fecha de creacion del repositorio (2026) y el reducido numero de descargas (54) y likes (0) indican un modelo muy reciente y con poca validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jobicy/job-category-classifier
- Portal Jobicy: https://jobicy.com
- API de empleo remoto y MCP: https://jobicy.com/jobs-rss-feed
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Informe de entrenamiento: training/training_report.json (en el repositorio del modelo)
- Cobertura de etiquetas: training/coverage.json (en el repositorio del modelo)
- Reglas de mapeo de categorias: CATEGORY_MAPPING.md (en el repositorio del modelo)
- Guia de inicio rapido: QUICKSTART.md (en el repositorio del modelo)
