# alphaedge-ai/granite-embedding-107m-eng-32768

## Resumen

`granite-embedding-107m-eng-32768` es un modelo de embeddings de frases (sentence-similarity) derivado de `ibm-granite/granite-embedding-107m-multilingual` mediante la tecnica de *trimming* de vocabulario, publicada por el autor `alphaedge-ai`. El objetivo es reducir drasticamente el tamano del modelo recortando el vocabulario del tokenizador a los tokens realmente utiles para ingles, manteniendo el comportamiento en tareas de similitud semantica.

El resultado es un modelo un 77,96 % mas pequeno en parametros (de 106.994.304 a 23.576.448) y con un vocabulario de 32.768 tokens frente a los 250.002 del original (una reduccion del 86,89 %). La arquitectura subyacente es XLM-RoBERTa, el mismo encoder que emplea el modelo base de IBM, por lo que conserva su naturaleza de encoder bidireccional para generar representaciones densas.

Es relevante para escenarios de recuperacion de informacion (RAG), busqueda semantica y clustering en ingles donde el coste de memoria y el tamano del artefacto importan: el repositorio ocupa apenas 0,1 GB, lo que facilita su despliegue en entornos con recursos limitados o su inclusion en pipelines de embeddings a gran escala. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer bidireccional) |
| Parametros totales | 23.576.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el nombre del modelo sugiere 32.768 tokens, pero la model card no lo confirma explicitamente) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de sentence-transformers, pero no se documenta) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder XLM-RoBERTa heredado del modelo base `ibm-granite/granite-embedding-107m-multilingual`. No se ha reentrenado desde cero: la intervencion consiste en el recorte del vocabulario del tokenizador a 32.768 tokens seleccionados como los mas frecuentes en ingles, y el ajuste correspondiente de la matriz de embeddings del encoder. La model card no detalla si hubo una fase posterior de fine-tuning tras el recorte ni si se aplico entrenamiento contrastivo adicional.

El proceso de seleccion de tokens se realizo sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, que sirvio para identificar los tokens relevantes para ingles. La tecnica de trimming se documenta en el blog de Hugging Face "Introduction to Trimming". No se especifica el numero total de tokens de entrenamiento, la composicion del dataset de preentrenamiento original ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo de embeddings). El modelo base de IBM se describe en el paper arXiv:2502.20204.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica en ingles.
- Recuperacion de informacion (retrieval) mediante `encode_query` y `encode_document`.
- Busqueda semantica y ranking de documentos por similitud coseno.
- Clustering y deduplicacion de textos en ingles.
- Clasificacion de textos por similitud a prototipos.
- Integracion con la libreria `sentence-transformers` y con Text Embeddings Inference (TEI).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento (es un encoder, no un modelo generativo).
- Capacidad multilingue limitada: el vocabulario recortado elimina tokens de otros idiomas, por lo que su uso fuera del ingles degrada el rendimiento.

## Casos de uso

- Recuperacion aumentada por generacion (RAG) en ingles: el modelo genera embeddings de chunks de documentacion y de la consulta del usuario para recuperar los fragmentos mas relevantes antes de pasarlos a un LLM. Su tamano reducido (0,1 GB) permite indexar grandes volumenes sin un coste de memoria elevado.
- Busqueda semantica en bases de conocimiento internas: se pueden precalcular embeddings de todos los documentos y almacenarlos en una base vectorial (FAISS, Qdrant, pgvector); en consulta solo se codifica la query, con latencia baja gracias al reducido numero de parametros.
- Deduplicacion y clustering de articulos o tickets de soporte en ingles: agrupando textos por similitud coseno para detectar contenido duplicado o categorizar incidencias.
- Clasificacion zero-shot de textos: comparando el embedding de un texto con embeddings de descripciones de categoria para asignar etiquetas sin entrenamiento supervisado.
- Filtrado y moderacion de contenido: calculando similitud con frases de referencia de contenido no deseado para priorizar revision humana.
- Sistemas de recomendacion de contenido textual: midiendo la similitud entre el historial de lectura del usuario y articulos candidatos.
- Despliegue en entornos edge o con recursos limitados: al ocupar solo 0,1 GB, cabe en instancias pequenas o incluso en dispositivos con poca memoria, a diferencia del modelo original de 107M parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que "deberia rendir de forma similar al modelo original" en ingles, pero no aporta metricas (MTEB, BEIR, STS, etc.) que lo confirmen.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,5 GB en precision FP32 (23,5 M de parametros); en la practica, unos pocos cientos de MB incluyendo overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una RTX 3060, RTX 4090 o incluso una GPU integrada pueden ejecutarlo con holgura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM; tambien puede ejecutarse en CPU con throughput aceptable para cargas moderadas.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI), Hugging Face Endpoints, y cualquier runtime compatible con safetensors (ONNX Runtime, Optimum).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/granite-embedding-107m-eng-32768 | 23.576.448 | no disponible | en | apache-2.0 | Hugging Face |
| ibm-granite/granite-embedding-107m-multilingual (modelo base) | 106.994.304 | no disponible | multilingue | apache-2.0 | Hugging Face |
| Otros modelos de embeddings en ingles de tamano similar | no disponible | no disponible | en | no disponible | no disponible |

La comparativa principal es con su modelo base: el modelo recortado reduce parametros un 77,96 % y vocabulario un 86,89 %, a costa de perder capacidades multilingues. No se dispone de datos de rendimiento comparado (benchmarks) que permitan cuantificar la perdida de calidad en ingles.

## Limitaciones y advertencias

- Solo soporta ingles de forma fiable; el vocabulario recortado elimina tokens de otros idiomas, por lo que el rendimiento en lenguas distintas del ingles puede degradarse significativamente.
- La model card no aporta benchmarks que confirmen que el rendimiento en ingles se mantiene respecto al modelo original; la afirmacion de "rendimiento similar" no esta cuantificada.
- Al ser un modelo de embeddings, puede heredar sesgos presentes en los datos de preentrenamiento del modelo base de IBM (no documentados en la informacion disponible).
- No es un modelo generativo: no puede usarse para generar texto, razonar, hacer tool calling ni tareas de agente.
- La longitud de contexto no se confirma explicitamente en la model card; el nombre del modelo sugiere 32.768 tokens, pero conviene verificarlo antes de usarlo con secuencias largas.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base de IBM por si hubiera obligaciones adicionales de atribucion.
- El modelo tiene muy pocas descargas (27) y ningun "like", lo que sugiere escasa validacion por parte de la comunidad; para produccion conviene evaluar su calidad en el dominio concreto antes de adoptarlo.
- No se documenta si se aplico fine-tuning tras el recorte de vocabulario, lo que introduce incertidumbre sobre la calidad de los embeddings resultantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-embedding-107m-eng-32768
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Granite Embedding Models: https://arxiv.org/abs/2502.20204
