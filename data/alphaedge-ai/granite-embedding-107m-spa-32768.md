# alphaedge-ai/granite-embedding-107m-spa-32768

## Resumen

Granite-embedding-107m-spa-32768 es un modelo de embeddings de frases especializado en castellano, desarrollado por alphaedge-ai como una version "trimmed" (podada en vocabulario) del modelo ibm-granite/granite-embedding-107m-multilingual de IBM. El proceso de trimming reduce el vocabulario original de 250.002 tokens a 32.768 tokens, conservando unicamente aquellos mas relevantes para el espanol, lo que se traduce en una reduccion del 86,89% en el tamano del vocabulario y del 77,96% en el numero total de parametros (de 106.994.304 a 23.576.448).

El modelo resuelve el problema del coste computacional y de memoria asociado al despliegue de modelos de embeddings multilingues cuando solo se necesita un idioma concreto. Al mantener la arquitectura original xlm-roberta y la dimensionalidad de salida, puede sustituir al modelo base en pipelines de recuperacion de informacion en castellano con una huella de memoria mucho menor, manteniendo un rendimiento esperado similar segun el autor.

Es relevante para desarrolladores que construyen sistemas RAG (Retrieval-Augmented Generation), busquedas semanticas o clustering de documentos en espanol y necesitan un modelo ligero (0,1 GB en el repositorio) que quepa en entornos con recursos limitados o que reduzca costes de inferencia a gran escala. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | xlm-roberta (transformer encoder) |
| Parametros totales | 23.576.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el nombre del modelo sugiere 32.768 tokens, pero no se confirma en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es (espanol) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura xlm-roberta del modelo original granite-embedding-107m-multilingual de IBM. La innovacion principal no reside en el entrenamiento desde cero, sino en el proceso de trimming: se redujo el vocabulario de 250.002 a 32.768 tokens eliminando aquellos no frecuentes en espanol. Para determinar que tokens conservar, el autor utilizo 200.000 textos del dataset lbourdois/fineweb-2-trimming, minando la frecuencia de uso en corpus en castellano.

El resultado es un modelo con 23.576.448 parametros (frente a los 106.994.304 del original), lo que supone una reduccion del 77,96%. El modelo conserva la funcionalidad de sentence-transformers con metodos encode_query y encode_document, lo que indica que mantiene el entrenamiento para similitud de frases y recuperacion asimetrica query-documento. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica y recuperacion de informacion.
- Soporte de recuperacion asimetrica mediante encode_query y encode_document, adecuado para sistemas RAG.
- Capacidades multilingues limitadas al espanol; el autor advierte que puede no funcionar bien en otros idiomas al haberse eliminado tokens no frecuentes en castellano.
- Integracion con la libreria sentence-transformers y con text-embeddings-inference.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No se dispone de informacion sobre tool calling, agentes, vision, audio ni modos de razonamiento, ya que es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en espanol: el modelo genera embeddings de consultas y documentos para recuperar los fragmentos mas relevantes de una base de conocimiento, con una huella de memoria reducida que permite indexar grandes volumenes de texto.
- Sistemas RAG (Retrieval-Augmented Generation): se usa como retriever en pipelines que alimentan a un LLM generativo con contexto recuperado de documentacion en castellano, aprovechando su bajo coste de inferencia.
- Clustering y deduplicacion de documentos: los embeddings permiten agrupar articulos, tickets o registros similares en espanol para tareas de organizacion y limpieza de datos.
- Clasificacion de texto por similitud: se pueden comparar embeddings de textos con prototipos de cada categoria para asignar etiquetas sin entrenar un clasificador adicional.
- Deteccion de duplicados y near-duplicates en corpus en castellano: util en procesos de curaduria de datos o moderacion de contenido.
- Motores de recomendacion basados en contenido: se calcula la similitud entre la descripcion de un item y el historial del usuario para sugerir articulos, noticias o productos.
- Despliegue en entornos con recursos limitados: al ocupar 0,1 GB y tener 23,5M de parametros, puede ejecutarse en CPU o en GPUs de gama baja para servicios de embeddings a gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 23,5M de parametros en safetensors (aproximadamente 0,1 GB en fp32), cabe holgadamente en cualquier GPU consumer; en fp16 ocuparia unos 47 MB.
- GPU recomendadas: cualquier GPU moderna es suficiente; para alto throughput se recomiendan A100, H100 o L4, aunque el modelo tambien funciona en CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (tag text-embeddings-inference), y compatible con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/granite-embedding-107m-spa-32768 | 23,5M | no disponible | es | apache-2.0 | Version trimmed del modelo de IBM, vocabulario de 32.768 tokens |
| ibm-granite/granite-embedding-107m-multilingual | 107M | no disponible | multilingue | apache-2.0 | Modelo base original, mayor huella de memoria |
| Otros modelos de embeddings en espanol | no disponible | no disponible | es | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El autor advierte explicitamente que el modelo puede no funcionar bien en idiomas distintos del espanol, ya que se eliminaron tokens no frecuentes en castellano.
- Al ser una version trimmed, el rendimiento puede diferir ligeramente del modelo original de IBM, aunque el autor espera que sea similar en espanol.
- Riesgo de sesgos inheridos del corpus de minado (fineweb-2-trimming) y del modelo base multilingue de IBM; no se detallan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero los embeddings pueden producir similitudes erroneas en textos ambiguos o dominios muy especializados.
- La longitud de contexto no se confirma en la informacion proporcionada, aunque el nombre del modelo sugiere 32.768 tokens; conviene verificarlo antes de usarlo con documentos muy largos.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base de IBM y del dataset de minado.
- Modelo con muy pocas descargas (24) y sin likes, lo que sugiere poca validacion comunitaria; conviene evaluarlo en el dominio concreto antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/granite-embedding-107m-spa-32768
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Granite Embedding Models: https://arxiv.org/abs/2502.20204
