# ash-myth/multilingual-e5-small-ml-lecture-rag

## Resumen

`ash-myth/multilingual-e5-small-ml-lecture-rag` es un modelo de embeddings de frases (sentence-transformers) obtenido mediante ajuste fino de `intfloat/multilingual-e5-small`, un transformer BERT multilingue de 117,65 millones de parametros. Lo desarrolla el usuario de Hugging Face `ash-myth` y su proposito es la recuperacion de fragmentos de clases de machine learning en entornos RAG, con enfasis en consultas en ingles, hindi e hinglish (mezcla de ingles e hindi).

El ajuste se realizo con `MultipleNegativesRankingLoss` sobre 316 tripletas con mineria de negativos duros, extraidas exclusivamente del split de entrenamiento del dataset `ash-myth/multilingual-ml-lecture-rag-bench`. La evaluacion en conjuntos de test retenidos muestra mejoras claras frente al modelo base en Hit@3 y MRR@10, especialmente en hinglish e hindi, lo que lo hace relevante para pipelines de busqueda semantica y RAG en contextos educativos multilingues del subcontinente indio.

El modelo tiene 0 descargas y 0 likes en el momento de la consulta, con licencia no disponible, por lo que debe tratarse como un experimento de investigacion mas que como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (base de `intfloat/multilingual-e5-small`) |
| Parametros totales | 117.653.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los modelos E5-small trabajan tipicamente con 512 tokens, pero no se especifica en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, hi (y hinglish como registro mixto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | sentence-transformers |
| Dimension de embedding | no disponible |
| Tamano del repositorio | 0,5 GB |
| Modelo base | intfloat/multilingual-e5-small |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `intfloat/multilingual-e5-small`: un transformer tipo BERT encoder-only de 117,65 millones de parametros, disenado para producir embeddings de frases mediante pooling sobre la salida del encoder. El ajuste fino se realizo con la funcion de perdida `MultipleNegativesRankingLoss`, una perdida contrastiva que trata las demas muestras del batch como negativos, en combinacion con mineria de negativos duros.

El conjunto de entrenamiento consta de 316 tripletas (query, pasaje positivo, pasaje negativo) extraidas estrictamente del split `train` del dataset `ash-myth/multilingual-ml-lecture-rag-bench`, sin fuga de datos de test ni de instructores no vistos. No se reporta en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO (no aplica en un modelo de embeddings). La innovacion principal es el uso de prefijos `"query: "` y `"passage: "` para distinguir consultas y pasajes, convencion heredada de la familia E5.

## Capacidades

- Generacion de embeddings de texto para busqueda semantica y recuperacion de informacion.
- Recuperacion de fragmentos de clases de machine learning en ingles, hindi e hinglish.
- Soporte de prefijos `"query: "` y `"passage: "` para separar consultas y documentos.
- Extraccion de caracteristicas (pipeline `feature-extraction`) compatible con `text-embeddings-inference` y endpoints compatibles.
- Integracion con la libreria `sentence-transformers`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente: es un modelo puramente de embeddings.

## Casos de uso

- Busqueda semantica en apuntes de clase: indexar fragmentos de transcripciones de clases de ML y recuperar los pasajes mas relevantes para una consulta del estudiante, usando los prefijos `query:` y `passage:` para maximizar la precision.
- RAG sobre material docente en hinglish: construir un pipeline de recuperacion aumentada donde las preguntas de estudiantes en hinglish recuperan pasajes en ingles o hindi, aprovechando la mejora medida en Hit@3 de 0,60 a 0,7429 en hinglish in-domain.
- Asistente de estudio multilingue: combinar el modelo con un LLM generador para responder preguntas sobre conceptos de ML citando los fragmentos recuperados, con soporte para consultas en ingles, hindi e hinglish.
- Deduplicacion y agrupacion de apuntes: generar embeddings de fragmentos de clases y agrupar por similitud para detectar contenido repetido o construir clusters tematicos.
- Evaluacion de sistemas RAG educativos: usar el modelo como recuperador de referencia en benchmarks internos de recuperacion sobre el dataset `multilingual-ml-lecture-rag-bench`.
- Recomendacion de material complementario: dado un fragmento de clase, recuperar pasajes relacionados de otros instructores (StatQuest, 3Blue1Brown, MIT OCW) para sugerir refuerzo, con la cautela de que el rendimiento en instructores no vistos es menor.
- Clasificacion zero-shot por similitud: comparar embeddings de consultas con descripciones de categorias para etiquetar preguntas de estudiantes por tema.

## Benchmarks y rendimiento

Resultados de recuperacion reportados en la model card (Hit@1, Hit@3, Hit@10 y MRR@10):

**Test in-domain (n = 35 por idioma)**

| Idioma | Modelo | Hit@1 | Hit@3 | Hit@10 | MRR@10 |
|---|---|---|---|---|---|
| en | base | 0,4571 | 0,6000 | 0,8286 | 0,5605 |
| en | fine-tuned | 0,5143 | 0,7143 | 0,9143 | 0,6491 |
| hinglish | base | 0,3429 | 0,6000 | 0,8571 | 0,5001 |
| hinglish | fine-tuned | 0,5714 | 0,7429 | 0,9429 | 0,6851 |
| hi | base | 0,2000 | 0,4286 | 0,7714 | 0,3568 |
| hi | fine-tuned | 0,4571 | 0,6286 | 0,9143 | 0,5796 |

**Test con instructores no vistos (StatQuest, 3Blue1Brown, MIT OCW; n = 192 por idioma)**

| Idioma | Modelo | Hit@1 | Hit@3 | Hit@10 | MRR@10 |
|---|---|---|---|---|---|
| en | base | 0,2344 | 0,4479 | 0,6302 | 0,3578 |
| en | fine-tuned | 0,2344 | 0,4844 | 0,6719 | 0,3791 |
| hinglish | base | 0,1354 | 0,2865 | 0,5208 | 0,2390 |
| hinglish | fine-tuned | 0,2031 | 0,4688 | 0,6719 | 0,3604 |
| hi | base | 0,0833 | 0,2188 | 0,4219 | 0,1770 |
| hi | fine-tuned | 0,1406 | 0,3281 | 0,5729 | 0,2670 |

No se reportan resultados en benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 117,65 millones de parametros en safetensors (aproximadamente 470 MB en fp32), la inferencia en fp16 requiere alrededor de 0,25 GB de VRAM mas el overhead de activaciones y batch.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas, aunque las GPU de gama alta estan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (el tag `text-embeddings-inference` y `endpoints_compatible` estan presentes en el repo), y servidores de embeddings compatibles con la API de Hugging Face Endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ash-myth/multilingual-e5-small-ml-lecture-rag | 117,65 M | no disponible | en, hi, hinglish | no disponible | Hugging Face (0 descargas) |
| intfloat/multilingual-e5-small | 117,65 M | no disponible | multilingue (familia E5) | MIT (segun el modelo base, no verificado en esta ficha) | Hugging Face, ampliamente usado |
| intfloat/multilingual-e5-base | no disponible | no disponible | multilingue | MIT (segun el modelo base, no verificado en esta ficha) | Hugging Face |

El modelo ajustado supera a su base en todos los idiomas evaluados en el test in-domain y en instructores no vistos, con la mayor ganancia en hinglish (MRR@10 de 0,5001 a 0,6851 in-domain). Frente a `multilingual-e5-base`, no hay datos comparativos en la informacion disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que contactar con el autor o revisar el repositorio antes de usarlo en produccion.
- Entrenamiento con solo 316 tripletas: el ajuste es muy ligero y el riesgo de sobreajuste al dominio del dataset es alto, como sugiere la caida de rendimiento en instructores no vistos (Hit@1 en ingles se mantiene en 0,2344 frente al base).
- Rendimiento limitado en hindi: incluso tras el ajuste, el MRR@10 en hindi es de 0,5796 in-domain y 0,2670 con instructores no vistos, muy por debajo del ingles.
- Dominio restringido a clases de machine learning: fuera de ese dominio el comportamiento no esta evaluado y puede degradarse.
- Riesgo de alucinacion no aplica directamente (es un modelo de embeddings), pero la recuperacion puede devolver pasajes irrelevantes si la consulta cae fuera de la distribucion de entrenamiento.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de mantenimiento continuado.
- No se especifican la dimension de embedding ni la longitud maxima de contexto, datos necesarios para dimensionar un indice vectorial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ash-myth/multilingual-e5-small-ml-lecture-rag
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/ash-myth/multilingual-ml-lecture-rag-bench
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
