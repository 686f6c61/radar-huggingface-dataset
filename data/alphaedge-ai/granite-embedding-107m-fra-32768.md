# alphaedge-ai/granite-embedding-107m-fra-32768

## Resumen

`alphaedge-ai/granite-embedding-107m-fra-32768` es un modelo de embeddings de frases derivado de `ibm-granite/granite-embedding-107m-multilingual` mediante la tecnica de *trimming* de vocabulario, especializado en frances. El autor del repositorio es alphaedge-ai, mientras que el modelo original procede de IBM Granite. El objetivo es reducir drasticamente el coste de memoria y almacenamiento manteniendo un rendimiento similar al original para el idioma frances.

El proceso de trimming recorta el vocabulario de 250.002 a 32.768 tokens (una reduccion del 86,89%) y, en consecuencia, el numero de parametros pasa de 106.994.304 a 23.576.448 (una reduccion del 77,96%). Esto convierte al modelo en una alternativa mucho mas ligera para pipelines de recuperacion de informacion (RAG), busqueda semantica y clustering de documentos en frances, donde el original multilingue resulta sobredimensionado.

La arquitectura subyacente es XLM-RoBERTa (encoder transformer), y el modelo se distribuye en formato safetensors compatible con `sentence-transformers` y `text-embeddings-inference`. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) |
| Parametros totales | 23.576.448 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el nombre del modelo; no verificado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en XLM-RoBERTa, heredado directamente de `ibm-granite/granite-embedding-107m-multilingual`. La innovacion principal no es arquitectonica sino de vocabulario: se aplica la tecnica de trimming, que elimina del vocabulario original de 250.002 tokens aquellos que no son frecuentes en frances, dejando 32.768 tokens. Esto reduce el tamano de la matriz de embeddings y, con ello, el numero total de parametros en un 77,96%. El modelo resultante es una version "quantized" del base segun los metadatos del Hub, en el sentido de que se ha reducido su vocabulario, no de que se haya aplicado cuantizacion numerica.

Para seleccionar los tokens a conservar se utilizaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, que sirven para estimar la frecuencia de uso del vocabulario en frances. No se dispone de informacion sobre el proceso de entrenamiento posterior al trimming (si hubo fine-tuning adicional, RLHF o ajuste de la cabeza de embeddings). El modelo conserva la funcionalidad de `encode_query` y `encode_document` de sentence-transformers, lo que sugiere que mantiene el comportamiento de embedding asimetrico del original.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica.
- Recuperacion de informacion (retrieval) en frances: busqueda semantica, RAG, reranking.
- Clustering y deduplicacion de documentos en frances.
- Clasificacion de textos por similitud de embeddings.
- Soporte de `encode_query` y `encode_document` (embedding asimetrico query/documento).
- Compatible con `text-embeddings-inference` y endpoints del Hub.
- Capacidad multilingue limitada: solo frances de forma fiable; otros idiomas pueden degradarse por la eliminacion de tokens de sus vocabularios.
- No soporta tool calling, agentes ni generacion de texto (es un modelo de embeddings, no generativo).

## Casos de uso

- RAG sobre documentacion en frances: el modelo genera embeddings de chunks y consultas para recuperar pasajes relevantes en un pipeline de generacion aumentada, con una huella de memoria muy inferior al original multilingue.
- Busqueda semantica en sitios web o intranets francesas: indexar articulos, FAQ o bases de conocimiento y servir resultados por similitud coseno con baja latencia gracias a sus 23,5M de parametros.
- Deduplicacion de corpus franceses: calcular embeddings de grandes volumenes de textos y agrupar near-duplicates por similitud, aprovechando el reducido coste de almacenamiento de vectores.
- Moderacion y clasificacion de contenido: comparar embeddings de mensajes contra prototipos de categorias para etiquetar textos en frances en tiempo real.
- Sistemas de recomendacion de contenido textual: medir similitud entre articulos o productos descritos en frances para sugerir items relacionados.
- Clustering tematico de noticias o reseñas: agrupar documentos por tematica sin supervision usando los embeddings como entrada a algoritmos como HDBSCAN.
- Evaluacion de similitud en pares de frases (STS) en frances: usar el modelo como componente de metricas semanticas en pipelines de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MTEB, STS ni comparaciones cuantitativas de rendimiento frente al modelo original, mas alla de las cifras de reduccion de vocabulario y parametros.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (23,5M parametros, ~94 MB de pesos) mas overhead de activaciones; en la practica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. Tambien es viable en CPU para cargas moderadas.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en GPUs integradas.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (TEI), endpoints de Hugging Face, y potencialmente ONNX si se exporta.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera throughput alto y latencia de milisegundos en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/granite-embedding-107m-fra-32768 | 23,5M | 32.768 (segun nombre) | Frances | Apache 2.0 | Version trimmed del Granite multilingual |
| ibm-granite/granite-embedding-107m-multilingual | 107M | no disponible | Multilingue | Apache 2.0 | Modelo base original, mayor huella |
| Otros modelos de embeddings para frances (p. ej. variantes de sentence-transformers) | no disponible | no disponible | Frances/multilingue | variable | No se dispone de datos comparativos en la informacion |

No se dispone de datos de rendimiento comparativo (MTEB, STS) entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El trimming elimina tokens no frecuentes en frances; el rendimiento en otros idiomas puede degradarse significativamente respecto al modelo original.
- Es un modelo de embeddings, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinacion no aplica directamente, pero la calidad del retrieval depende de la calidad de los embeddings; textos con vocabulario muy especializado o fuera de dominio pueden representarse deficientemente.
- La longitud de contexto de 32.768 tokens figura en el nombre del modelo pero no se verifica en la model card; conviene validarla empiricamente antes de usarla en produccion.
- No se han publicado benchmarks que confirmen que el rendimiento es equivalente al original en frances; la afirmacion de la model card ("should perform similarly") es una expectativa, no un resultado medido.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base de IBM.
- El repositorio tiene muy pocas descargas (28) y cero likes, lo que sugiere escasa validacion por parte de la comunidad; para produccion conviene evaluar contra el modelo original en el dominio concreto.
- No se especifican tipos de cuantizacion disponibles ni versiones GGUF/ONNX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-embedding-107m-fra-32768
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Granite Embedding Models: https://arxiv.org/abs/2502.20204
