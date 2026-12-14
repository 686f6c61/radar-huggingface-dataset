# alphaedge-ai/Qwen3-Embedding-ydd-32768

## Resumen

Qwen3-Embedding-ydd-32768 es un modelo de embeddings de texto derivado de Qwen/Qwen3-Embedding-0.6B, publicado por alphaedge-ai. Se trata de una version "trimmed" (podada) del modelo original, en la que se ha reducido el vocabulario del tokenizador de 151.669 a 32.768 tokens para optimizarlo en yiddish (codigo de idioma `ydd`). El resultado es un modelo un 20,44% mas pequeno en numero de parametros (474.021.888 frente a 595.776.512), con una reduccion del vocabulario del 78,40%, manteniendo la arquitectura y el pipeline de similitud semantica del modelo base.

El modelo esta pensado para tareas de sentence-similarity y recuperacion de informacion en yiddish, con una ventana de contexto de 32.768 tokens (segun el sufijo del nombre). Su relevancia radica en que permite desplegar un encoder de calidad en un idioma de bajos recursos con una huella de memoria notablemente menor, a costa de perder cobertura en otros idiomas cuyos tokens fueron eliminados durante la poda.

Al estar construido sobre Qwen3-Embedding-0.6B, hereda la arquitectura transformer del modelo base y su entrenamiento, aunque la poda del vocabulario puede degradar el rendimiento fuera del yiddish. Se distribuye bajo licencia Apache 2.0 y en formato safetensors, compatible con sentence-transformers y text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (encoder de embeddings, derivado de Qwen3-Embedding-0.6B) |
| Parametros totales | 474.021.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el sufijo del nombre; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Yiddish (`ydd`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una version podada del vocabulario de Qwen/Qwen3-Embedding-0.6B. La tecnica de trimming consiste en reducir el tamano del vocabulario del tokenizador eliminando los tokens menos relevantes para un idioma o conjunto de idiomas objetivo, lo que reduce tanto el numero de parametros del modelo como su huella de memoria. En este caso, el vocabulario pasa de 151.669 a 32.768 tokens (reduccion del 78,40%) y el modelo de 595.776.512 a 474.021.888 parametros (reduccion del 20,44%).

La seleccion de tokens se realizo mediante mineria sobre 125.061 textos del dataset lbourdois/fineweb-2-trimming. El modelo base Qwen3-Embedding-0.6B esta documentado en el articulo arXiv:2506.05176 ("Qwen3 Embedding: Advancing Text Embedding and Reranking Through Foundation Models"). No se dispone de informacion detallada sobre el proceso de entrenamiento posterior a la poda, ni sobre si hubo fine-tuning adicional tras el trimming.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion en yiddish.
- Soporte de codificacion diferenciada de consultas y documentos (`encode_query` y `encode_document`), orientada a pipelines de busqueda y ranking.
- Calculo de similitudes entre embeddings para ranking de documentos.
- Compatibilidad con la libreria sentence-transformers.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- Ventana de contexto de hasta 32.768 tokens (segun el sufijo del nombre).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en yiddish: indexar un corpus de documentos en yiddish y recuperar los fragmentos mas relevantes para una consulta mediante similitud coseno entre embeddings de consulta y documento.
- Sistemas de preguntas y respuestas (RAG) en yiddish: usar el modelo como encoder para recuperar pasajes relevantes antes de pasarlos a un modelo generador, aprovechando su ventana de contexto de 32.768 tokens para fragmentos largos.
- Clasificacion y agrupamiento de textos en yiddish: generar embeddings de documentos y aplicar clustering o clasificacion basada en distancias para organizar colecciones de noticias, articulos o archivos historicos.
- Deduplicacion y deteccion de near-duplicates en corpus en yiddish: comparar embeddings de documentos para identificar contenidos repetidos o muy similares en grandes colecciones.
- Sistemas de recomendacion de contenido en yiddish: representar items y perfiles de usuario como embeddings para calcular afinidad y sugerir articulos o documentos relacionados.
- Moderacion y filtrado de contenido: comparar embeddings de mensajes entrantes con embeddings de referencia de contenido no deseado para detectar coincidencias semanticas.
- Investigacion linguistica en yiddish: analisis de similitud entre textos, estudio de variacion lexica y exploracion de corpus mediante representaciones vectoriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,9 GB solo para pesos (474 M de parametros), mas overhead de activaciones y tokenizador.
- VRAM estimada en fp16/bf16: aproximadamente 0,95 GB para los pesos.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,5 GB; en 4 bits, aproximadamente 0,25 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; modelos como RTX 3060, RTX 4090, A100 o H100 son mas que suficientes.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (TEI), y potencialmente llama.cpp u Ollama si se genera una conversion GGUF (no confirmado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/Qwen3-Embedding-ydd-32768 | 474.021.888 | 32.768 (segun nombre) | Yiddish (`ydd`) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-Embedding-0.6B | 595.776.512 | No disponible en la informacion | Multilingue (modelo base) | Apache 2.0 | Hugging Face |
| Otros modelos trimmed de Qwen3-Embedding | No disponible | No disponible | Segun idioma objetivo | Apache 2.0 | Hugging Face |

El modelo trimmed reduce un 20,44% los parametros y un 78,40% el vocabulario respecto al modelo base, a cambio de perder cobertura multilingue fuera del yiddish. No se dispone de datos de rendimiento comparativo en benchmarks.

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para yiddish; su rendimiento en otros idiomas puede degradarse significativamente porque se eliminaron tokens no comunes en el idioma objetivo.
- La poda del vocabulario puede afectar a la calidad de las representaciones incluso en yiddish si el corpus de mineria (125.061 textos) no cubre toda la variacion lexica del idioma.
- Riesgo de alucinacion no aplica directamente (es un modelo de embeddings), pero la similitud semantica puede producir falsos positivos en tareas de recuperacion.
- No se han publicado benchmarks que validen el rendimiento tras el trimming.
- La longitud de contexto de 32.768 tokens se deduce del nombre del modelo y no esta confirmada explicitamente en la model card.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso correspondientes.
- El modelo tiene muy pocas descargas (6) y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria.
- No se documentan tipos de cuantizacion disponibles ni formatos alternativos a safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/Qwen3-Embedding-ydd-32768
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Articulo Qwen3 Embedding: https://arxiv.org/abs/2506.05176
