# alphaedge-ai/granite-embedding-107m-arb-16384

## Resumen

granite-embedding-107m-arb-16384 es un modelo de embeddings de frases derivado de ibm-granite/granite-embedding-107m-multilingual mediante la tecnica de trimming (podado de vocabulario), especializado en arabe estandar (codigo ISO `arb`). Lo publica el usuario alphaedge-ai y reduce el vocabulario original de 250.002 a 16.384 tokens, lo que recorta el numero de parametros de 106.994.304 a 17.284.992 (un 83,84% menos) y deja el repositorio en unos 0,1 GB.

El modelo resuelve el problema del coste de almacenamiento y de inferencia de los embeddings multilingues cuando solo se necesita un idioma: al eliminar los tokens poco frecuentes en arabe, la huella de memoria cae drasticamente manteniendo, segun el autor, un comportamiento similar al modelo original para esa lengua. Es relevante para pipelines de busqueda semantica, RAG y deduplicacion en corpus arabes donde el despliegue en CPU o en GPUs modestas es un requisito.

La arquitectura subyacente es XLM-RoBERTa (tag `xlm-roberta` en el Hub), con 17,28 millones de parametros efectivos y una ventana de 16.384 tokens que da nombre al modelo. La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors, compatibles con sentence-transformers y text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer, tag `xlm-roberta`) |
| Parametros totales | 17.284.992 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF u ONNX) |
| Idiomas soportados | arabe estandar (`arb`); el autor advierte que el rendimiento en otras lenguas puede degradarse |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-embedding-107m-multilingual, un encoder XLM-RoBERTa entrenado por IBM Research para similitud de frases. Sobre esa base, alphaedge-ai aplica la tecnica de trimming descrita en el blog de Hugging Face: se minan 200.000 textos del dataset lbourdois/fineweb-2-trimming para estimar que tokens del vocabulario original son realmente frecuentes en arabe, se conservan los 16.384 mas relevantes y se recorta la matriz de embeddings de entrada y la capa de salida en consecuencia. El resultado es un modelo con el mismo numero de capas y dimension oculta que el original, pero con un vocabulario un 93,45% menor.

No se documenta en la model card ningun reentrenamiento adicional, ajuste fino supervisado ni fase de RLHF/DPO: el trimming es una operacion de podado sobre los pesos del modelo base, por lo que las capacidades semanticas heredadas dependen del entrenamiento original de IBM. El tag `base_model_relation: quantized` indica que el Hub lo registra como una variante derivada del modelo base. La innovacion principal es puramente de eficiencia: reducir el coste de memoria y de computo del tokenizer sin tocar la profundidad de la red.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica y ranking.
- Busqueda semantica y recuperacion de informacion (retrieval) en corpus arabes.
- Soporte nativo de `encode_query` y `encode_document` en sentence-transformers, lo que permite separar consultas y pasajes.
- Ventana de contexto de 16.384 tokens, adecuada para fragmentos largos o documentos completos sin trocear en exceso.
- Capacidades multilingues limitadas: el vocabulario podado conserva principalmente tokens arabes, por lo que el uso en otras lenguas no esta garantizado.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder de embeddings, no un modelo generativo.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Busqueda semantica en arabe: indexar un corpus de documentos arabes con `encode_document` y consultar con `encode_query` para recuperar los pasajes mas similares; el contexto de 16.384 tokens permite indexar fragmentos largos sin perder coherencia.
- RAG sobre documentacion arabe: usar el modelo como retriever en un pipeline de generacion aumentada, enviando los pasajes recuperados a un LLM generativo; su tamano reducido permite ejecutarlo en la misma maquina que el generador.
- Deduplicacion de corpus: calcular embeddings de articulos o registros arabes y agrupar por similitud coseno para eliminar duplicados en procesos de limpieza de datos.
- Clasificacion y clustering de textos arabes: generar embeddings y aplicar k-means o un clasificador ligero para agrupar noticias, tickets o reseñas por tematica.
- Despliegue en CPU o edge: con 17,28 millones de parametros y un repositorio de 0,1 GB, el modelo cabe en entornos con recursos muy limitados, como funciones serverless o dispositivos con poca RAM.
- Filtrado y moderacion de contenido en arabe: comparar mensajes entrantes contra una lista de referencias embebidas para detectar duplicados, spam o contenido similar a casos conocidos.
- Motor de recomendacion basado en contenido: embeber descripciones de productos o articulos en arabe y recomendar items con embeddings proximos al historial del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta las estadisticas de reduccion (vocabulario de 250.002 a 16.384 tokens, parametros de 106.994.304 a 17.284.992) y la afirmacion cualitativa de que el modelo podado deberia comportarse de forma similar al original en arabe, sin cifras de MMLU, MTEB ni tareas de retrieval.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (17,28 millones de parametros ocupan unos 69 MB en FP32 y unos 35 MB en FP16); el cuello de botella real es la memoria del tokenizer y los buffers de activacion para secuencias de 16.384 tokens.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4060 o superior ejecuta el modelo con holgura. Para lotes grandes con contexto maximo conviene una RTX 4090 o una A100/H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2-4 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: sentence-transformers (libreria nativa), text-embeddings-inference (tag `text-embeddings-inference` y `endpoints_compatible` en el Hub), y servidores de embeddings compatibles con la API de Hugging Face. No se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; el tamano reducido sugiere un throughput alto en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/granite-embedding-107m-arb-16384 | 17,28 M | 16.384 | arabe (`arb`) | Apache 2.0 | Version podada del modelo de IBM, especializada en arabe |
| ibm-granite/granite-embedding-107m-multilingual | 106,99 M | 8.192 (segun model card original de IBM; no confirmado en esta ficha) | multilingue | Apache 2.0 | Modelo base sin podar; mayor huella y cobertura multilingue |
| ibm-granite/granite-embedding-30m-multilingual | 30 M aprox. | no disponible | multilingue | Apache 2.0 | Alternativa mas pequena de la familia Granite, sin especializacion por idioma |

La comparativa se limita a la familia Granite porque la informacion proporcionada no incluye datos de otros modelos de embeddings arabes (como los de la familia AraBERT o multilingual-e5) que permitan una comparacion rigurosa de rendimiento. No se dispone de cifras de MTEB para ninguno de los modelos listados en esta ficha.

## Limitaciones y advertencias

- El vocabulario podado elimina tokens no frecuentes en arabe; el rendimiento en otras lenguas puede degradarse notablemente respecto al modelo base multilingue.
- Al ser un encoder de embeddings, no genera texto ni razona: no debe usarse para tareas generativas, tool calling ni agentes.
- No se han publicado evaluaciones de sesgo ni de robustez para esta variante podada; los sesgos heredados del modelo base de IBM no estan auditados en esta ficha.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero la similitud semantica puede producir recuperaciones erroneas en dominios muy especializados si el corpus de minado no los cubre.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base de IBM y del dataset fineweb-2-trimming antes de desplegar en produccion.
- El modelo tiene solo 12 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.
- La fecha de creacion (2026-02-23) y la de actualizacion (2026-12-14) son posteriores a la mayoria de los modelos de referencia; conviene comprobar que los pesos descargados coinciden con la version documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-embedding-107m-arb-16384
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Granite Embedding Models: https://arxiv.org/abs/2502.20204
