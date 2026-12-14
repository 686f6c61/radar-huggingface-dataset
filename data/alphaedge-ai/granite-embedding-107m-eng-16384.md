# alphaedge-ai/granite-embedding-107m-eng-16384

## Resumen

`granite-embedding-107m-eng-16384` es un modelo de embeddings de frases (sentence-similarity) publicado por el usuario `alphaedge-ai` en Hugging Face. No es un modelo entrenado desde cero: es una version recortada (*trimmed*) del modelo `ibm-granite/granite-embedding-107m-multilingual` de IBM, en la que se ha reducido el vocabulario del tokenizador de 250.002 a 16.384 tokens para optimizarlo exclusivamente al ingles. El resultado es un modelo un 83,84 % mas pequeno en parametros (de 106.994.304 a 17.284.992), pensado para reducir huella de memoria en despliegues de recuperacion de informacion.

La tecnica de *trimming* consiste en seleccionar, mediante mineria sobre un corpus de referencia (200.000 textos de `lbourdois/fineweb-2-trimming`), los tokens realmente utiles para el idioma objetivo y eliminar el resto del vocabulario y de la matriz de embeddings. Esto mantiene el comportamiento del modelo original en ingles con un coste de almacenamiento y de computo notablemente menor, a cambio de perder cobertura multilingue.

Es relevante ahora porque los embeddings son el cuello de botella de memoria en pipelines RAG y de busqueda semantica: un modelo de 17 M de parametros con contexto de 16.384 tokens permite indexar documentos largos en entornos con VRAM limitada o incluso en CPU, manteniendo la calidad de un modelo derivado de una familia (Granite Embedding) con paper tecnico publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo XLM-RoBERTa (tag `xlm-roberta`), derivado de Granite Embedding |
| Parametros totales | 17.284.992 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (segun el nombre del modelo; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de sentence-transformers/optimum, no documentada por el autor) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del encoder de `ibm-granite/granite-embedding-107m-multilingual`, basada en XLM-RoBERTa con 107 M de parametros en su version original. La intervencion de `alphaedge-ai` no consiste en un reentrenamiento completo, sino en una reduccion del vocabulario: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en ingles, se recorto la matriz de embeddings de 250.002 a 16.384 entradas (93,45 % de reduccion) y se elimino el resto de parametros asociados, dando lugar a un modelo de 17,28 M de parametros.

No se documenta en la informacion disponible si hubo una fase de ajuste fino posterior al recorte para recuperar calidad, ni detalles sobre la composicion exacta del corpus de mineria, el numero de tokens de entrenamiento o el uso de tecnicas como RLHF o DPO (irrelevantes en un modelo de embeddings). La innovacion tecnica destacable es precisamente el metodo de *trimming* descrito en el blog de Hugging Face referenciado, que permite especializar un modelo multilingue a un solo idioma con una reduccion de tamano drastica.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica y ranking.
- Recuperacion de informacion (retrieval) en ingles, con soporte de `encode_query` y `encode_document` en sentence-transformers.
- Busqueda semantica y *dense retrieval* sobre pasajes largos gracias a la ventana de contexto de 16.384 tokens.
- Calculo de similitud coseno entre consultas y documentos mediante `model.similarity`.
- Integracion con Text Embeddings Inference (TEI) y endpoints compatibles, segun los tags del repositorio.
- Capacidad multilingue: no, el modelo esta limitado a ingles por diseno.
- Tool calling, agentes, vision, audio o modo de razonamiento: no disponible (no es un modelo generativo).

## Casos de uso

- RAG sobre documentacion tecnica en ingles: el modelo indexa fragmentos de hasta 16.384 tokens, lo que permite reducir el numero de chunks y preservar contexto en cada embedding, con un coste de memoria muy bajo.
- Busqueda semantica en corpus grandes: con 17 M de parametros, el indice y el modelo caben en CPU o en GPU de gama baja, lo que abarata el despliegue de motores de busqueda interna.
- Deduplicacion y clustering de documentos: los embeddings permiten agrupar articulos, tickets o registros similares en pipelines de limpieza de datos en ingles.
- Clasificacion de texto por similitud a prototipos: útil para enrutado de tickets o moderacion cuando no se dispone de un clasificador supervisado.
- Filtrado previo en sistemas de recomendacion de contenido: embeddings de articulos o descripciones para recuperar candidatos antes de un ranking mas costoso.
- Despliegue en edge o entornos con VRAM limitada: al ocupar aproximadamente 0,1 GB en safetensors, puede ejecutarse en contenedores pequenos, funciones serverless o dispositivos sin GPU.
- Evaluacion de similitud semantica en benchmarks en ingles (STS), como sustituto ligero del modelo original multilingue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma que el modelo recortado "deberia comportarse de forma similar al original" en ingles, sin cifras de MTEB, STS u otras evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,1 GB en precision completa (fp32) para los pesos; en la practica, menos de 1 GB incluyendo activaciones y overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100. En la mayoria de casos la CPU es viable.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: sentence-transformers (libreria nativa), Text Embeddings Inference (TEI, segun tags), y servidores de embeddings compatibles con endpoints. No se documenta soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/granite-embedding-107m-eng-16384` | 17,28 M | 16.384 | en | Apache 2.0 | Version recortada, 83,84 % mas pequena |
| `ibm-granite/granite-embedding-107m-multilingual` | 106,99 M | no disponible en la informacion | multilingue | Apache 2.0 | Modelo original del que deriva |
| Otros modelos de embeddings ligeros (p. ej. familia MiniLM) | ~22 M | 512 tipicamente | en / multilingue segun variante | Apache 2.0 o MIT | No se dispone de datos comparativos en la informacion |

No se dispone de resultados de benchmarks que permitan comparar rendimiento entre estas opciones; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Solo ingles: el recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento en lenguas distintas del ingles puede degradarse severamente.
- Riesgo de perdida de calidad frente al original: la model card no aporta evaluaciones que confirmen la equivalencia de rendimiento tras el recorte.
- Sesgos: no documentados por el autor; al derivar de un modelo entrenado con datos web, puede heredar sesgos presentes en esos corpus.
- Alucinacion: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes espurias en dominios muy especializados.
- Contexto de 16.384 tokens: indicado en el nombre del modelo, pero no confirmado explicitamente en la model card; conviene validarlo antes de usarlo en produccion con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base de IBM y citar los trabajos correspondientes.
- Repositorio con muy poca traccion (31 descargas, 0 likes en el momento de la consulta): no hay garantia de mantenimiento ni de soporte por parte del autor.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-embedding-107m-eng-16384
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Paper Granite Embedding Models: https://arxiv.org/abs/2502.20204
- Blog Introduction to Trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
