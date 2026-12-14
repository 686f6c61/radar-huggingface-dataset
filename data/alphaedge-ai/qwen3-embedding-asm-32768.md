# alphaedge-ai/Qwen3-Embedding-asm-32768

## Resumen

Qwen3-Embedding-asm-32768 es una versión podada (trimmed) del modelo de embeddings Qwen/Qwen3-Embedding-0.6B, publicada por alphaedge-ai y optimizada específicamente para el idioma asamés (código ISO `as`). La poda consiste en reducir el vocabulario del tokenizador de 151.669 a 32.768 tokens, lo que elimina el 78,40 % de las entradas del vocabulario y reduce el número de parámetros del modelo un 20,44 %, pasando de 595.776.512 a 474.021.888 parámetros.

El modelo se distribuye en formato safetensors a través de la librería sentence-transformers y está pensado para tareas de similitud de frases y generación de embeddings de texto en asamés. Al eliminar los tokens poco frecuentes en ese idioma, se obtiene una huella de memoria menor y una inferencia más ligera, a costa de perder cobertura multilingüe. Es relevante para desarrolladores que despliegan búsqueda semántica o RAG en asamés con recursos de hardware limitados.

La ficha se basa únicamente en los metadatos del Hub y en la model card del autor; no se han publicado resultados de benchmarks ni detalles sobre el proceso de entrenamiento más allá de la poda del vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-Embedding-0.6B) |
| Parametros totales | 474.021.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cuantizar posteriormente con herramientas estándar) |
| Idiomas soportados | asamés (`as`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer de Qwen3-Embedding-0.6B y aplica una poda de vocabulario mediante la técnica de trimming documentada por Hugging Face. El vocabulario se reduce de 151.669 a 32.768 tokens, lo que recorta el 78,40 % de las entradas y reduce el total de parámetros un 20,44 % (de 595.776.512 a 474.021.888). El proceso de minado de tokens se realizó sobre 200.000 textos del conjunto de datos lbourdois/fineweb-2-trimming.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento original ni sobre si hubo etapas de RLHF o DPO. La model card indica que el modelo podado debería comportarse de forma similar al original en asamés, pero advierte de que puede rendir peor en otros idiomas porque se eliminaron tokens poco usados en el idioma seleccionado.

## Capacidades

- Generación de embeddings de texto para similitud de frases y recuperación semántica.
- Codificación diferenciada de consultas y documentos mediante `encode_query` y `encode_document`.
- Cálculo de similitudes entre embeddings para ranking de documentos.
- Soporte específico para asamés (`as`).
- Integración con la librería sentence-transformers.
- Compatibilidad con text-embeddings-inference y endpoints compatibles según los tags del Hub.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes.

## Casos de uso

- Búsqueda semántica en asamés: el modelo genera embeddings de consultas y documentos para recuperar pasajes relevantes mediante similitud coseno, aprovechando su vocabulario reducido y su menor huella de memoria.
- RAG sobre corpus en asamés: se usa como codificador de documentos y consultas en pipelines de recuperación aumentada, con un coste de almacenamiento menor al del modelo original.
- Deduplicación de textos: comparar embeddings de documentos para detectar contenido duplicado o casi duplicado en asamés.
- Clasificación y agrupamiento de documentos: agrupar noticias o textos por similitud semántica sin necesidad de etiquetas.
- Sistemas de recomendación de contenido: ordenar artículos o publicaciones por afinidad semántica con la consulta del usuario.
- Moderación y filtrado de contenido: detectar textos similares a patrones conocidos mediante similitud de embeddings.
- Despliegue en entornos con recursos limitados: al ser un 20,44 % más pequeño que el original, es adecuado para servicios de embeddings en CPU o GPU de gama media con presupuesto de memoria reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1,9 GB para los 474 millones de parámetros, más el overhead de activaciones.
- En fp16/bf16: aproximadamente 0,95 GB de pesos.
- En cuantización de 8 bits: aproximadamente 0,5 GB; en 4 bits: aproximadamente 0,25 GB (estimaciones teóricas, no verificadas en la model card).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; RTX 3060, RTX 4090, A100 o H100 son opciones válidas según el volumen de peticiones.
- Cabe en GPU de consumo: sí, en tarjetas con 2 GB o más de VRAM en fp16, y en CPU con memoria suficiente.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference y endpoints compatibles; no se documentan integraciones específicas con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Embedding-asm-32768 | 474.021.888 | no disponible | asamés | apache-2.0 | Hugging Face |
| Qwen/Qwen3-Embedding-0.6B | 595.776.512 | no disponible | multilingüe | apache-2.0 | Hugging Face |
| Otros modelos de embeddings multilingües de ~0,6B | no disponible | no disponible | multilingüe | no disponible | no disponible |

La comparativa principal es frente al modelo base Qwen/Qwen3-Embedding-0.6B: el modelo podado reduce parámetros un 20,44 % y vocabulario un 78,40 %, pero limita el soporte a asamés. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El modelo está optimizado solo para asamés; su rendimiento en otros idiomas puede degradarse porque se eliminaron tokens poco usados en el idioma seleccionado.
- No se han publicado benchmarks que verifiquen la calidad de los embeddings tras la poda.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero la calidad de la recuperación depende de la representación semántica del modelo.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y el proceso de poda deben cumplir sus respectivas condiciones.
- No se documenta la longitud de contexto máxima soportada.
- El modelo tiene 27 descargas y 0 likes en el Hub, lo que indica una validación comunitaria muy limitada.
- No se documentan restricciones adicionales de uso ni sesgos conocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/Qwen3-Embedding-asm-32768
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper Qwen3 Embedding: https://arxiv.org/abs/2506.05176
