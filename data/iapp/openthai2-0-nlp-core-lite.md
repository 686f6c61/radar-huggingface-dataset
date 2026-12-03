# iapp/OpenThai2.0-NLP-Core-Lite

## Resumen

OpenThai2.0-NLP-Core-Lite es un modelo ligero de procesamiento del lenguaje natural para tailandés, desarrollado por iapp (iApp Technology) como parte de la familia OpenThai 2.0. A diferencia de los modelos generativos, es un modelo discriminativo de etiquetado de tokens (pipeline `token-classification`) que resuelve simultáneamente varias tareas clásicas de NLP tailandés: segmentación de frases y cláusulas, segmentación de palabras en tres granularidades (larga, corta y mínima), etiquetado de partes de la oración (POS) con dos esquemas (UD y 37 etiquetas basadas en ORCHID), análisis de dependencias (UD), análisis de constituyentes (estilo Penn Treebank) y reconocimiento de entidades nombradas con los 16 tipos de ThaiNER.

Su relevancia radica en dos factores. Primero, unifica en una sola red lo que normalmente requiere una cadena de herramientas independientes, de modo que todas las tareas comparten la misma tokenización y coherencia interna. Segundo, está diseñado para ejecutarse exclusivamente en CPU: 26,5 millones de parámetros en 31 MB de ficheros int8, con solo ONNX Runtime y NumPy como dependencias. Según la model card, procesa aproximadamente 25.000 caracteres por segundo en segmentación de frases, 20.000 en POS, 18.000 en entidades y 8.900 en dependencias sobre un único hilo.

El modelo está pensado para texto tailandés sin espacios entre palabras, incluido texto conversacional sin puntuación, y se ha entrenado únicamente con datos cuyas licencias permiten uso comercial. La licencia del modelo es CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal única multi-tarea sobre ONNX (arquitectura interna no detallada en la información disponible) |
| Parametros totales | 26,5 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en int8 (31 MB de ficheros de modelo) |
| Idiomas soportados | Tailandés (th) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (distribuido también como wheel de Python) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna (tipo de transformer, número de capas, dimensión oculta ni mecanismo de atención). Lo que sí se especifica es que se trata de una red única que resuelve todas las tareas de forma conjunta: las cabezas de segmentación, POS, dependencias, constituyentes y entidades comparten la misma representación de palabras, lo que garantiza consistencia entre tareas. El modelo se distribuye en formato ONNX cuantizado a int8 y está diseñado para inferencia en CPU con un solo hilo.

El entrenamiento utiliza exclusivamente datos con licencias compatibles con uso comercial. Los conjuntos declarados son HuggingFaceFW/fineweb-2, wikimedia/wikipedia, pythainlp/wisesight_sentiment, pythainlp/wisesight1000, typhoon-ai/khammoon-data, airesearch/scb_mt_enth_2020 y pythainlp/blognone_news. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste fino supervisado o preferencias (RLHF/DPO). Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Segmentación de frases en texto tailandés sin espacios y sin puntuación, incluyendo texto de estilo conversacional.
- Segmentación de cláusulas.
- Segmentación de palabras en tres unidades: `long` (palabras compuestas unidas), `short` (por defecto) y `minimal`.
- Etiquetado de partes de la oración con dos esquemas: Universal Dependencies (UD) y 37 etiquetas basadas en el conjunto ORCHID.
- Análisis de dependencias sintácticas con etiquetas UD (por ejemplo, `nsubj`, `obj`, `obl`, `case`, `root`).
- Análisis de constituyentes en estilo Penn Treebank (árboles con etiquetas como S, NP, VP, PP).
- Reconocimiento de entidades nombradas con los 16 tipos de ThaiNER (ORGANIZATION, LOCATION, DATE, etc.).
- API unificada `analyze()` que devuelve un documento con todas las anotaciones, o ejecución selectiva por tarea mediante `tasks=["pos", "ner"]`.
- Ejecución offline en CPU con ONNX Runtime y NumPy; no requiere GPU.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.

## Casos de uso

- Preprocesado de pipelines de NLP tailandés: el modelo proporciona tokenización, POS y árboles sintácticos coherentes entre sí, lo que evita inconsistencias al encadenar herramientas independientes en tareas posteriores como búsqueda, indexación o análisis de sentimiento.
- Indexación y búsqueda en tailandés: la segmentación de palabras en tres granularidades permite generar índices tanto con unidades compuestas como con unidades mínimas, mejorando la recuperación en sistemas de búsqueda sobre texto sin espacios.
- Extracción de entidades en noticias y documentos: el reconocimiento de 16 tipos de ThaiNER permite poblar bases de datos de organizaciones, localizaciones y fechas a partir de corpus periodísticos, con velocidad de unos 18.000 caracteres por segundo en CPU.
- Análisis sintáctico para investigación lingüística: los árboles de dependencias UD y de constituyentes Penn Treebank facilitan estudios de estructura gramatical del tailandés y la construcción de corpus anotados.
- Moderación y clasificación de contenido: la segmentación de frases y cláusulas en texto sin puntuación permite dividir comentarios y publicaciones en unidades analizables antes de aplicar clasificadores de toxicidad o sentimiento.
- Despliegue en entornos sin GPU: al necesitar solo CPU y 31 MB de pesos int8, es adecuado para servidores modestos, contenedores ligeros o dispositivos edge donde no hay acelerador disponible.
- Normalización de texto para TTS y ASR: la segmentación de frases y cláusulas en texto sin puntuación resulta útil para dividir transcripciones o guiones antes de la síntesis de voz.

## Benchmarks y rendimiento

La model card proporciona datos de velocidad, no de precisión. Se presentan a continuación tal como figuran en la información disponible:

| Tarea | Velocidad (caracteres/s, 1 hilo CPU) | Comparación declarada |
|---|---|---|
| Segmentación de frases | ~25.000 | 14 a 69 veces más rápido que la mejor herramienta alternativa de cada tarea |
| Etiquetado POS | ~20.000 | 14 a 69 veces más rápido que la mejor herramienta alternativa de cada tarea |
| Entidades nombradas | ~18.000 | 14 a 69 veces más rápido que la mejor herramienta alternativa de cada tarea |
| Árboles de dependencias | ~8.900 | 14 a 69 veces más rápido que la mejor herramienta alternativa de cada tarea |

No se han publicado resultados de benchmarks de precisión (F1, MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras de velocidad corresponden a una sesión de 2026-11-27 con los pesos de 2026-11-25, según las notas de la model card.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia exclusivamente en CPU.
- Almacenamiento: 31 MB de ficheros de modelo int8; el repositorio completo ocupa 0,1 GB.
- Memoria RAM: no especificada en la información disponible; por el tamaño del modelo, el requisito es modesto.
- GPU recomendadas: no aplica; no se ha diseñado para GPU.
- Cabe en cualquier CPU consumer; no se especifican requisitos mínimos de núcleos más allá de que las cifras de velocidad se midieron en un solo hilo.
- Opciones de despliegue: ONNX Runtime con NumPy; paquete Python `openthai2.0-nlp-core-lite` (funciones en `openthai_nlp_core_lite`) o `iapp-ai[nlp]` (funciones en `iapp_ai.nlp.core`); requiere Python 3.10 o superior. También se puede instalar el wheel desde el repositorio de Hugging Face con `huggingface_hub`.
- Latencia y throughput: aproximadamente 25.000 caracteres/s en frases, 20.000 en POS, 18.000 en entidades y 8.900 en dependencias, en un hilo de CPU y una línea por llamada.

## Comparativa con modelos similares

La información proporcionada no incluye datos de modelos comparables (parámetros, contexto, rendimiento o licencia) más allá de la mención a `phayathaibert-thainer` como referencia en la medición de velocidad de entidades. No se dispone de cifras para construir una comparativa rigurosa.

| Modelo | Parámetros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenThai2.0-NLP-Core-Lite | 26,5 M | No disponible | Segmentación, POS, dependencias, constituyentes, NER | CC BY-SA 4.0 | Hugging Face, PyPI |
| phayathaibert-thainer | No disponible | No disponible | NER (referencia de velocidad en la model card) | No disponible | No disponible |
| Otras alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo soporta tailandés; no se ha entrenado ni evaluado para otros idiomas.
- No se han publicado métricas de precisión (F1, exactitud) en la información disponible; las cifras de rendimiento son únicamente de velocidad.
- No se detalla la arquitectura interna ni el volumen de datos de entrenamiento, lo que dificulta evaluar su robustez en dominios alejados de los corpus declarados.
- Al ser un modelo discriminativo de etiquetado, no genera texto; no debe emplearse para tareas generativas.
- Riesgo de errores en texto muy ruidoso, con ortografía no estándar o mezcla de idiomas; no se documenta el comportamiento en estos casos.
- La licencia CC BY-SA 4.0 es copyleft: las obras derivadas deben distribuirse bajo la misma licencia, lo que puede condicionar su integración en productos propietarios.
- La model card contiene notas de borrador privado y referencias a fechas futuras (2026), lo que sugiere que el repositorio podría no estar en su versión final; conviene verificar la versión publicada antes de usarlo en producción.
- No se documentan sesgos específicos del modelo en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iapp/OpenThai2.0-NLP-Core-Lite
- Repositorio de assets de la model card: https://huggingface.co/datasets/iapp/OpenThai2.0-model-card-assets
- No se han encontrado en la búsqueda web papers, blogs, repositorios de código ni demos adicionales del modelo. Los resultados de búsqueda sobre "IAPP" corresponden a la International Association of Privacy Professionals y a la amilina (IAPP), sin relación con este modelo.
