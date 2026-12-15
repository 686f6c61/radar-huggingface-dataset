# alphaedge-ai/mmBERT-small-ltz-32768

## Resumen
mmBERT-small-ltz-32768 es una versión recortada (trimmed) del codificador multilingüe jhu-clsp/mmBERT-small, desarrollada por alphaedge-ai y optimizada específicamente para luxemburgués. El proceso de trimming reduce el vocabulario original de 256.000 a 32.768 tokens, lo que disminuye el tamaño del modelo un 61,01% (de 140.493.696 a 54.772.608 parámetros) y su huella de memoria, manteniendo un rendimiento esperado similar al modelo original en el idioma objetivo.

El modelo se publica como feature-extraction y fill-mask sobre la librería transformers, con pesos en safetensors y licencia MIT. Es relevante porque permite desplegar un codificador multilingüe moderno en entornos con recursos limitados cuando solo se necesita luxemburgués, a costa de degradar el rendimiento en otros idiomas cuyos tokens fueron eliminados del vocabulario. El repositorio ocupa 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modernbert (codificador transformer, base jhu-clsp/mmBERT-small) |
| Parametros totales | 54.772.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el trimming no es una cuantizacion numerica) |
| Idiomas soportados | lb (luxemburgués) |
| Licencia | mit |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de jhu-clsp/mmBERT-small, un codificador multilingüe de la familia ModernBERT descrito en el paper mmBERT: A Modern Multilingual Encoder with Annealed Language Learning (arXiv:2509.06888). Sobre esa base se aplica la técnica de trimming documentada en el blog de Hugging Face "Introduction to Trimming": se minan 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes del luxemburgués y se recorta el vocabulario de 256.000 a 32.768 entradas, eliminando los tokens poco usados en ese idioma.

El resultado es un modelo con la misma arquitectura del codificador original pero con una matriz de embeddings mucho menor, lo que reduce el número de parámetros un 61,01%. No se especifican en la información disponible detalles sobre el proceso de ajuste posterior al recorte, datos de RLHF/DPO ni innovaciones adicionales más allá del propio trimming.

## Capacidades
- Extracción de características (feature-extraction) y representaciones contextuales para luxemburgués.
- Relleno de máscaras (fill-mask) mediante la cabeza correspondiente.
- Codificación de texto para tareas downstream: clasificación, similitud semántica, recuperación y reranking.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un codificador, no un modelo generativo).
- Capacidades multilingües: limitadas al luxemburgués tras el recorte de vocabulario; el rendimiento en otros idiomas puede degradarse.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso
- Clasificación de texto en luxemburgués: usar los embeddings del modelo como entrada para un clasificador ligero (regresión logística o MLP) en tareas como detección de spam o categorización de documentos, aprovechando su huella reducida.
- Búsqueda semántica y recuperación: generar embeddings de pasajes y consultas en luxemburgués para un motor de búsqueda vectorial, con un coste de almacenamiento menor gracias a los 54,7M de parámetros.
- Reranking de resultados: puntuar pares consulta-documento en pipelines de recuperación aumentada (RAG) para corpus en luxemburgués.
- Anonimización y etiquetado de entidades: alimentar modelos token-level (NER) sobre las representaciones del codificador en textos administrativos luxemburgueses.
- Análisis de sentimiento en redes sociales: fine-tuning de una cabeza de clasificación sobre reseñas o publicaciones en luxemburgués, con despliegue en CPU por el tamaño reducido.
- Filtrado de contenido y moderación: clasificación binaria de comentarios en plataformas locales luxemburguesas, donde el modelo cabe en memoria de un contenedor pequeño.
- Prototipado de investigación en PLN de bajos recursos: servir como codificador base para experimentos con luxemburgués sin necesidad de GPU de gran capacidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 0,22 GB solo para pesos (54,77M × 4 bytes); en fp16/bf16 alrededor de 0,11 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobradamente suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), servidores de inferencia compatibles con endpoints; no se documentan recetas específicas para vLLM, llama.cpp, Ollama o TGI (al ser un codificador, las opciones habituales son transformers y TEI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-ltz-32768 | 54.772.608 | 32.768 | no disponible | MIT | Codificador recortado para luxemburgués |
| jhu-clsp/mmBERT-small | 140.493.696 | 256.000 | no disponible | no disponible en la informacion | Codificador multilingüe original |
| Modelos multilingües tipo XLM-R base | no disponible en la informacion | no disponible | no disponible | no disponible | Codificador multilingüe general |

La ventaja principal del modelo recortado es el menor tamaño (61,01% menos parámetros) y una huella de memoria reducida; la contrapartida es la pérdida de cobertura en idiomas distintos del luxemburgués.

## Limitaciones y advertencias
- El recorte de vocabulario elimina tokens poco frecuentes en luxemburgués, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- Es un modelo de tipo codificador (feature-extraction/fill-mask), no un modelo generativo conversacional; no debe usarse para generación libre de texto.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las representaciones pueden ser poco fiables en dominios o idiomas fuera del corpus de minado.
- La información disponible no detalla sesgos específicos ni evaluaciones de robustez.
- Licencia MIT: permite uso comercial con atribución; conviene revisar las condiciones del modelo base jhu-clsp/mmBERT-small.
- El contexto máximo no está documentado en la información proporcionada; debe verificarse en la configuración del modelo antes de usarlo con secuencias largas.
- El modelo tiene muy pocas descargas (27) y ningún like en el momento de la consulta, lo que sugiere poca validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-ltz-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
