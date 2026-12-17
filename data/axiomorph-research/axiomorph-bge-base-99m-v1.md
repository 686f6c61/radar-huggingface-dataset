# axiomorph-research/Axiomorph-BGE-Base-99M-v1

## Resumen

Axiomorph-BGE-Base-99M-v1 es un modelo de embeddings densos de texto en inglés, desarrollado por Axiomorph Research, derivado de BAAI/bge-base-en-v1.5. Con 99.153.600 parámetros, se posiciona como una variante compacta (por debajo de los 100M) que mantiene representaciones de salida de 768 dimensiones y compatibilidad total con BertModel y sentence-transformers sin kernels personalizados ni envoltorios dispersos.

El modelo resuelve tareas de similitud semántica y recuperación de información en inglés, ofreciendo un equilibrio entre tamaño reducido y rendimiento cercano al modelo base original. Según la verificación oficial en MTEB(eng, v2) con 41 tareas, obtiene una media de tarea de 64,95 frente a 65,27 del upstream, con una reducción de aproximadamente 10,3M de parámetros.

Su relevancia radica en que permite desplegar búsqueda semántica y sistemas RAG con un modelo de menos de 100M de parámetros, licencia MIT y formatos estándar, lo que facilita la integración en entornos con recursos limitados sin renunciar a la compatibilidad con el ecosistema sentence-transformers y text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (BertModel, transformer encoder) |
| Parametros totales | 99.153.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una adaptación del transformer encoder BERT de BAAI/bge-base-en-v1.5, con 99.153.600 parámetros y dimensión de embedding de 768. Mantiene la interfaz estándar de BertModel y sentence-transformers, con trust_remote_code=False, sin kernels personalizados ni envoltorios dispersos. No se especifica en la información disponible la longitud máxima de contexto ni los detalles de la arquitectura interna más allá de la base BERT.

El proceso de adaptación utilizó calibración y adaptación con texto estrictamente procedente de corpus públicos genéricos en inglés (WikiText-2 train y premisas de MultiNLI train), con separación causal estricta y cero solapamiento con tareas o splits de evaluación de MTEB. La verificación se realizó mediante recarga en frío con AutoModel de transformers y SentenceTransformer, con paridad exacta de salida en safetensors. No se detalla en la información disponible si hubo entrenamiento adicional con RLHF, DPO u otras técnicas, ni el número total de tokens de entrenamiento.

## Capacidades

- Generación de embeddings densos de texto en inglés con representaciones de 768 dimensiones.
- Similitud semántica entre frases y recuperación de pasajes (asymmetric retrieval) mediante el prompt estándar de consulta del upstream: "Represent this sentence for searching relevant passages: ".
- Extracción de características (feature-extraction) compatible con BertModel y sentence-transformers.
- Clasificación de pares de frases (pair classification) y reranking.
- Clustering y summarization evaluados en MTEB(eng, v2).
- Soporte de normalización de embeddings (normalize_embeddings=True).
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes, al ser un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en documentación técnica: el modelo genera embeddings de 768 dimensiones que permiten indexar y recuperar pasajes relevantes en inglés con una ventana de contexto no especificada, adecuado para corpus de tamaño medio con recursos limitados.
- Sistemas RAG (retrieval-augmented generation): se usa como recuperador denso en pipelines de preguntas y respuestas, aprovechando la compatibilidad con sentence-transformers y el prompt de consulta asimétrica para mejorar la recuperación de pasajes.
- Deduplicación y clustering de textos: las representaciones normalizadas permiten agrupar documentos o detectar duplicados semánticos en inglés, con buen rendimiento en la tarea de clustering (47,38 en MTEB).
- Reranking de resultados de búsqueda: el modelo puede puntuar pares consulta-documento para reordenar resultados de un recuperador inicial, con una puntuación de reranking de 46,80 en MTEB.
- Clasificación de pares de frases: útil para tareas de detección de paráfrasis o similitud entre oraciones, con 86,28 en pair classification.
- Moderación y filtrado de contenido: comparando embeddings de mensajes contra patrones conocidos para detectar contenido similar, aprovechando la normalización y el tamaño reducido del modelo.
- Integración en entornos de producción con text-embeddings-inference: al ser compatible con endpoints y safetensors, puede desplegarse como servicio de embeddings en infraestructura estándar.

## Benchmarks y rendimiento

Resultados oficiales en MTEB(eng, v2) con 41 tareas, comparados con el modelo upstream BAAI/bge-base-en-v1.5:

| Metrica / Categoria | Axiomorph-BGE-Base-99M-v1 (99,15M) | BAAI/bge-base-en-v1.5 (109,48M) |
|---|---|---|
| Mean (Task) | 64,95 | 65,27 |
| Mean (Type) | 60,57 | 60,89 |
| Classification | 78,03 | 77,73 |
| Clustering | 47,38 | 47,93 |
| PairClassification | 86,28 | 86,57 |
| Reranking | 46,80 | 46,78 |
| Retrieval | 53,78 | 54,83 |
| STS | 82,22 | 82,10 |
| Summarization | 29,52 | 30,31 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 99,15M de parámetros en safetensors (tamaño del repo 0,4 GB), la inferencia en fp32 requiere aproximadamente 0,4 GB de pesos más overhead; en fp16 o bf16 aproximadamente 0,2 GB. No se dispone de datos específicos de cuantización.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también puede ejecutarse en CPU para cargas moderadas. No se especifican GPUs de datacenter concretas en la información disponible.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM libre, y también en CPU.
- Opciones de despliegue: sentence-transformers, transformers (AutoModel), text-embeddings-inference y endpoints compatibles. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB(eng, v2) Mean (Task) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiomorph-BGE-Base-99M-v1 | 99,15M | no disponible | 64,95 | MIT | Hugging Face |
| BAAI/bge-base-en-v1.5 | 109,48M | no disponible | 65,27 | MIT | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa documentada en la información proporcionada es el modelo base BAAI/bge-base-en-v1.5, con 10,3M de parámetros más y una diferencia de 0,32 puntos en la media de tarea de MTEB(eng, v2).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de un modelo entrenado en inglés, puede heredar los sesgos del corpus original.
- Riesgo de alucinación: al ser un modelo de embeddings y no de generación, no produce texto; el riesgo se limita a representaciones inexactas en dominios fuera de su distribución de entrenamiento.
- Limitaciones de contexto o idioma: solo soporta inglés; la longitud máxima de contexto no está disponible en la información proporcionada.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; se mantiene en conformidad con la licencia del upstream BAAI/bge-base-en-v1.5.
- Caveats para producción: el modelo tiene solo 53 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria limitada; la evaluación se realizó exclusivamente en MTEB(eng, v2) con separación causal estricta, pero no se han publicado evaluaciones independientes adicionales.
- La recuperación (53,78) y el summarization (29,52) son las categorías con mayor caída respecto al upstream, por lo que conviene validar en tareas de retrieval antes de desplegar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-BGE-Base-99M-v1
- Modelo base: https://huggingface.co/BAAI/bge-base-en-v1.5
- Benchmark Hub: https://github.com/axiomorph-research/benchmarks
- MTEB: https://github.com/embeddings-benchmark/mteb
- Contacto: evals@axiomorph-research.org
