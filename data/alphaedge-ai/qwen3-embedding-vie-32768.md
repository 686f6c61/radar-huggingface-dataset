# alphaedge-ai/Qwen3-Embedding-vie-32768

## Resumen

Qwen3-Embedding-vie-32768 es una variante recortada (trimmed) del modelo de embeddings Qwen/Qwen3-Embedding-0.6B, publicada por el usuario alphaedge-ai. Se trata de un modelo de la familia Qwen3 Embedding, orientado a la generacion de representaciones vectoriales de texto para tareas de similitud semantica, recuperacion de informacion y reranking. La modificacion principal consiste en una reduccion del vocabulario del tokenizador de 151.669 a 32.768 tokens, lo que reduce el numero de parametros del modelo en un 20,44% (de 595.776.512 a 474.021.888) y disminuye la huella de memoria.

El modelo esta especializado en vietnamita (codigo de idioma `vi`) y se genera mediante la tecnica de trimming descrita en el blog de Hugging Face, usando 200.000 textos del dataset lbourdois/fineweb-2-trimming para seleccionar los tokens del vocabulario. La licencia es Apache 2.0 y el pipeline declarado es `sentence-similarity`. Es relevante para desarrolladores que necesitan un modelo de embeddings ligero para vietnamita con menor consumo de memoria que el modelo base, aunque con la contrapartida de un rendimiento degradado en otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-Embedding-0.6B) |
| Parametros totales | 474.021.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el nombre del modelo sugiere 32.768, sin confirmar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-Embedding-0.6B, un transformer de la familia Qwen3 Embedding descrito en el paper arXiv:2506.05176. La modificacion aplicada es un trimming de vocabulario: se reduce el tokenizador de 151.669 a 32.768 tokens, eliminando los tokens poco frecuentes en vietnamita. Como consecuencia, el numero de parametros baja de 595.776.512 a 474.021.888 (-20,44%) y el tamano del repositorio es de 0,9 GB.

La seleccion de tokens se realizo mediante mineria sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming. No se detalla en la informacion disponible si hubo reentrenamiento adicional, fine-tuning o ajuste con datos etiquetados; el modelo se presenta como una version recortada del base con el mismo comportamiento esperado para vietnamita. No se dispone de datos sobre el numero de tokens de entrenamiento original, composicion del dataset de preentrenamiento ni tecnicas de alineacion (RLHF/DPO).

## Capacidades

- Generacion de embeddings de texto para similitud semantica (`sentence-similarity`).
- Codificacion diferenciada de consultas y documentos (`encode_query` / `encode_document`) mediante la API de sentence-transformers.
- Recuperacion de informacion y ranking de documentos por similitud coseno.
- Procesamiento de texto en vietnamita como idioma objetivo.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No se dispone de informacion sobre soporte de tool calling, agentes, vision, audio ni modo de razonamiento, dado que es un modelo de embeddings y no un modelo generativo conversacional.

## Casos de uso

- Busqueda semantica en vietnamita: el modelo permite indexar documentos y consultas en vietnamita para motores de busqueda vectorial, con una huella de memoria un 20,44% menor que el modelo base.
- Sistemas de recuperacion aumentada por generacion (RAG) para corpus vietnamitas: se usaria para generar embeddings de chunks y consultas, reduciendo el coste de almacenamiento en bases vectoriales al tener menos parametros.
- Deduplicacion y agrupacion de documentos: calcular similitudes entre textos vietnamitas para detectar duplicados o clusters tematicos.
- Clasificacion y etiquetado por similitud: comparar textos con prototipos etiquetados para asignar categorias sin entrenamiento adicional.
- Reranking de resultados de busqueda: ordenar candidatos recuperados por un buscador lexico usando la similitud de embeddings.
- Moderacion o filtrado de contenido: comparar mensajes con listas de referencia para detectar contenido similar.
- Sistemas de recomendacion de contenido textual: representar articulos o publicaciones en vietnamita y recomendar por similitud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,9 GB para 474 millones de parametros, mas overhead de activaciones.
- En fp16/bf16: aproximadamente 0,95 GB de pesos.
- En cuantizacion de 8 bits: aproximadamente 0,47 GB; en 4 bits: aproximadamente 0,24 GB (estimaciones teoricas, no confirmadas en la model card).
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM (por ejemplo, RTX 3060, RTX 4060) deberia poder ejecutar el modelo en fp16; para lotes grandes se recomienda RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en la mayoria de GPU con 4 GB o mas de VRAM en fp16.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference y endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Idiomas |
|---|---|---|---|---|---|
| alphaedge-ai/Qwen3-Embedding-vie-32768 | 474.021.888 | 32.768 | no disponible | Apache 2.0 | vi |
| Qwen/Qwen3-Embedding-0.6B | 595.776.512 | 151.669 | no disponible | Apache 2.0 | multilingue |
| Otros modelos de embeddings para vietnamita | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con el modelo base Qwen/Qwen3-Embedding-0.6B: el modelo recortado reduce parametros y vocabulario, pero pierde cobertura multilingue al eliminar tokens no vietnamitas.

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para vietnamita; el rendimiento en otros idiomas puede degradarse significativamente porque se eliminaron tokens de su vocabulario.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero la calidad de las representaciones puede verse afectada por el recorte de vocabulario.
- No hay datos publicados de benchmarks que confirmen el rendimiento del modelo recortado frente al base.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base Qwen3-Embedding-0.6B.
- El modelo tiene muy pocas descargas (23) y ningun like, lo que sugiere poca validacion comunitaria.
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre el proceso exacto de trimming mas alla de la descripcion del blog.
- La longitud de contexto no esta confirmada en la informacion proporcionada; el nombre del modelo sugiere 32.768 tokens pero no hay verificacion explicita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/Qwen3-Embedding-vie-32768
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Qwen3 Embedding: https://arxiv.org/abs/2506.05176
