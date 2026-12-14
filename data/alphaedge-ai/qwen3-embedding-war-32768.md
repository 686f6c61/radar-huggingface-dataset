# alphaedge-ai/Qwen3-Embedding-war-32768

## Resumen

Qwen3-Embedding-war-32768 es un modelo de embeddings de texto derivado de Qwen/Qwen3-Embedding-0.6B mediante la técnica de *trimming* de vocabulario, desarrollado por alphaedge-ai y optimizado específicamente para el idioma waray (war). El proceso reduce el vocabulario original de 151.669 tokens a 32.768 tokens (una reducción del 78,40 %) y el número de parámetros de 595.776.512 a 474.021.888 (un 20,44 % menos), lo que se traduce en un modelo de aproximadamente 0,47 mil millones de parámetros con una huella de memoria notablemente menor.

El modelo está pensado para tareas de similitud semántica y recuperación de información en waray, un idioma filipino de la familia austronesia con relativamente pocos recursos digitales. Al eliminar los tokens del vocabulario que no son frecuentes en waray, el modelo mantiene un comportamiento cercano al original en ese idioma, pero pierde capacidad para otros idiomas cuyos tokens hayan sido podados. Es relevante porque permite desplegar un encoder de calidad en entornos con recursos limitados (CPU, GPUs de gama baja, edge) para un idioma de bajos recursos.

La arquitectura subyacente es la del modelo base Qwen3-Embedding-0.6B (transformer encoder), con soporte de contexto largo (hasta 32.768 tokens, según el nombre del modelo y la familia Qwen3-Embedding). La licencia es Apache 2.0 y los pesos están en formato safetensors, compatibles con sentence-transformers y text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de Qwen3-Embedding-0.6B) |
| Parametros totales | 474.021.888 (metadatos Hub: 471.316.480) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (indicado en el nombre del modelo) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo) |
| Idiomas soportados | waray (war) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un *trim* del Qwen3-Embedding-0.6B original: se ha reducido el vocabulario de 151.669 a 32.768 tokens mediante la técnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming". El proceso de minería de vocabulario utilizó 200.000 textos del dataset lbourdois/fineweb-2-trimming para determinar qué tokens son relevantes en waray y eliminar el resto. El resultado es un modelo con 474.021.888 parámetros frente a los 595.776.512 del original (reducción del 20,44 %), y un vocabulario un 78,40 % más pequeño.

No se han publicado detalles adicionales sobre el entrenamiento (número de tokens de preentrenamiento, composición del dataset, uso de RLHF/DPO o ajuste fino específico para waray) en la información disponible. El modelo base Qwen3-Embedding-0.6B pertenece a la familia Qwen3 Embedding, descrita en el paper arXiv:2506.05176, que emplea modelos fundacionales para mejorar el rendimiento en embedding y reranking de texto.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de información.
- Codificación separada de consultas y documentos (`encode_query` / `encode_document`) para pipelines de búsqueda.
- Cálculo de similitudes y ranking entre consultas y documentos.
- Soporte de contexto largo (hasta 32.768 tokens según el nombre del modelo).
- Capacidad multilingüe limitada: optimizado para waray; el rendimiento en otros idiomas puede degradarse porque los tokens no frecuentes en waray fueron eliminados del vocabulario.
- Compatible con sentence-transformers y text-embeddings-inference.
- No se ha documentado soporte de tool calling, agentes o modos de razonamiento (es un modelo de embeddings, no generativo).

## Casos de uso

- Búsqueda semántica en waray: indexar documentos en waray y recuperar los más relevantes para una consulta mediante `encode_query` y `encode_document`; adecuado por su vocabulario optimizado para ese idioma.
- Sistemas de preguntas y respuestas (RAG) para contenidos en waray: usar el modelo como encoder para recuperar pasajes antes de pasarlos a un LLM generador; su contexto de 32.768 tokens permite indexar fragmentos largos.
- Clasificación y agrupamiento de textos en waray: generar embeddings y aplicar clustering o clasificación por similitud para organizar corpus de noticias, foros o documentos.
- Deduplicación de corpus en waray: detectar documentos o pasajes casi duplicados comparando embeddings, útil en la limpieza de datasets de bajos recursos.
- Despliegue en entornos con recursos limitados: al ser un 20,44 % más pequeño que el original, cabe en CPU o GPUs de gama baja para servicios de búsqueda en producción.
- Filtrado y moderación de contenido en waray: comparar mensajes contra embeddings de referencia para detectar contenido similar a patrones conocidos.
- Investigación lingüística en waray: análisis de similitud entre frases o documentos para estudios de corpus y recursos lingüísticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1 GB de pesos (474 M de parámetros × 2 bytes) más overhead de activaciones; en la práctica, entre 1,5 y 2 GB para lotes pequeños.
- En cuantización de 8 bits: alrededor de 0,5 GB de pesos; en 4 bits: alrededor de 0,25 GB (aunque no se documentan cuantizaciones oficiales en el repo).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. El modelo es lo suficientemente pequeño para ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: sentence-transformers (librería declarada), text-embeddings-inference (tag `text-embeddings-inference`), y potencialmente llama.cpp/Ollama si se convierte a GGUF (no documentado en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/Qwen3-Embedding-war-32768 | 474 M | 32.768 | waray | apache-2.0 | Hugging Face |
| Qwen/Qwen3-Embedding-0.6B | 596 M | 32.768 | multilingüe | apache-2.0 | Hugging Face |
| Otros trims de Qwen3-Embedding-0.6B | variable | 32.768 | según idioma | apache-2.0 | Hugging Face |

La ventaja principal frente al original es el menor tamaño (20,44 % menos parámetros) y un vocabulario mucho más compacto (78,40 % menos tokens), lo que reduce memoria y coste de despliegue. La desventaja es la pérdida de cobertura multilingüe: el modelo original soporta muchos idiomas, mientras que este está optimizado solo para waray. No se dispone de datos de benchmarks comparativos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar del modelo base Qwen3-Embedding-0.6B, puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: no aplica directamente (es un modelo de embeddings, no generativo), pero los embeddings pueden producir similitudes engañosas en textos ambiguos.
- Limitaciones de idioma: optimizado solo para waray; el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens no frecuentes en waray del vocabulario.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft; revisar las obligaciones de la licencia.
- Caveats para producción: el modelo tiene muy pocas descargas (5) y likes (0), por lo que no hay validación comunitaria extensa; conviene evaluar en el dominio concreto antes de desplegar. No se documentan cuantizaciones oficiales ni resultados de benchmarks.
- El contexto de 32.768 tokens se deduce del nombre del modelo; no se detalla en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/Qwen3-Embedding-war-32768
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper Qwen3 Embedding: https://arxiv.org/abs/2506.05176
