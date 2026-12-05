# finvector/sbert_lora_investo-finsent-ccdb-finmodern-finder_2chunks_pair_merged

## Resumen

`finvector/sbert_lora_investo-finsent-ccdb-finmodern-finder_2chunks_pair_merged` es un modelo de embeddings de frases construido sobre una base BERT y publicado por el usuario de Hugging Face finvector. El nombre sugiere un proceso de ajuste fino mediante LoRA sobre un corpus financiero (los segmentos "investo", "finsent", "ccdb" y "finmodern" apuntan a datos del dominio de finanzas y sentimiento), seguido de una fusión de adaptadores ("merged") y de una configuración de entrenamiento por pares sobre fragmentos de dos chunks. El resultado es un encoder que proyecta frases y párrafos a un espacio vectorial denso de 768 dimensiones, pensado para similitud semántica, clustering y búsqueda semántica.

El modelo tiene 109.482.240 parámetros totales (aproximadamente 109,5 millones), lo que corresponde a la arquitectura BERT-base estándar, y el repositorio pesa unos 0,2 GB en formato safetensors. Es un modelo exclusivamente de extracción de características: no genera texto ni razona, sino que produce representaciones vectoriales. Su relevancia práctica es la de un encoder ligero y desplegable en CPU o GPU de consumo para tareas de recuperación de información en el dominio financiero.

Conviene señalar que la model card del repositorio es en gran medida la plantilla heredada de `sentence-transformers/bert-base-nli-mean-tokens`, incluido el aviso de que ese modelo base está obsoleto y produce embeddings de baja calidad. La información específica sobre el entrenamiento propio de finvector (datos, hiperparámetros, evaluación) no está disponible en la documentación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (BertModel) con pooling de media |
| Parametros totales | 109.482.240 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_seq_length según la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en FP32/FP16; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Dimension del embedding | 768 |
| Pooling | media de tokens (mean tokens) |
| Libreria | sentence-transformers |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

La arquitectura es un `SentenceTransformer` compuesto por un `Transformer` (BertModel) con `max_seq_length` de 128 y una capa de `Pooling` con `word_embedding_dimension` de 768 y `pooling_mode_mean_tokens` activado. No usa pooling de CLS ni de máximo. El modelo base declarado en la plantilla es `sentence-transformers/bert-base-nli-mean-tokens`, entrenado originalmente con el esquema de Sentence-BERT descrito en el paper arXiv:1908.10084 (redes siamesas y triples sobre BERT).

El nombre del repositorio indica un ajuste fino con LoRA sobre datos financieros y una posterior fusión de los pesos del adaptador en el modelo base ("merged"), con una configuración de entrenamiento por pares sobre fragmentos de dos chunks. Sin embargo, no se dispone de información publicada sobre el número de tokens de entrenamiento, la composición exacta del dataset, si hubo etapas de RLHF/DPO (poco habituales en encoders de similitud) ni sobre innovaciones técnicas adicionales. La model card no documenta estos detalles y se limita a la plantilla genérica de sentence-transformers.

## Capacidades

- Generación de embeddings de frases y párrafos en un espacio denso de 768 dimensiones.
- Similitud semántica entre pares de textos (pipeline `sentence-similarity`).
- Clustering de documentos o frases por proximidad vectorial.
- Búsqueda semántica y recuperación de información mediante índices vectoriales.
- Extracción de características (`feature-extraction`) para pipelines posteriores.
- Compatibilidad con Text Embeddings Inference (tag `text-embeddings-inference`) y con endpoints compatibles.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- Capacidades multilingües: no disponibles; no se documenta el conjunto de idiomas.

## Casos de uso

- Búsqueda semántica en documentación financiera: indexar informes, notas y comunicados en un índice vectorial y recuperar los fragmentos más relevantes para una consulta, aprovechando el ajuste aparente al dominio financiero.
- Deduplicación y clustering de noticias económicas: agrupar titulares o párrafos que describen el mismo evento mediante similitud coseno sobre los embeddings de 768 dimensiones.
- Clasificación de sentimiento por similitud: comparar la representación de un texto con prototipos de sentimiento positivo, negativo y neutro para asignar etiquetas sin entrenar un clasificador adicional.
- Motor de recomendación de contenidos: calcular la similitud entre el perfil vectorial de un usuario y el catálogo de artículos o productos financieros.
- Enriquecimiento de pipelines RAG: usar el modelo como retriever ligero en un sistema de recuperación aumentada, con la ventaja de que cabe en CPU y en GPUs de consumo.
- Filtrado y moderación de contenido en foros financieros: detectar mensajes duplicados o semánticamente equivalentes antes de su publicación.
- Etiquetado asistido de grandes volúmenes de texto: precalcular embeddings de un corpus y aplicar k-NN para propagar etiquetas desde un conjunto pequeño de ejemplos anotados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP32 (109,5 M de parámetros) y en torno a 0,25 GB en FP16; el repositorio ocupa 0,2 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; el modelo es sobradamente pequeño para una RTX 3060, RTX 4090, A100 o H100, aunque estas últimas están muy sobredimensionadas para este tamaño.
- Cabe holgadamente en GPU de consumo e incluso en CPU para cargas moderadas.
- Opciones de despliegue: `sentence-transformers`, `transformers` con pooling manual, Text Embeddings Inference (TEI) y endpoints compatibles de Hugging Face. No se documenta soporte de llama.cpp, Ollama ni vLLM para este modelo.
- Latencia y throughput: no disponibles; al tratarse de un BERT-base de 128 tokens de contexto, el coste por frase es bajo, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Notas |
|---|---|---|---|---|---|
| finvector/sbert_lora_investo-finsent-ccdb-finmodern-finder_2chunks_pair_merged | 109,5 M | 128 | 768 | apache-2.0 | Ajuste LoRA aparente sobre dominio financiero; sin benchmarks publicados |
| sentence-transformers/bert-base-nli-mean-tokens | 109,5 M | 128 | 768 | apache-2.0 | Modelo base declarado; marcado como obsoleto por el propio autor |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 256 | 384 | apache-2.0 | Alternativa ligera y ampliamente usada para similitud semántica |
| sentence-transformers/all-mpnet-base-v2 | 109 M | 384 | 768 | apache-2.0 | Alternativa de referencia en calidad para embeddings de frases |

Los datos de los modelos alternativos corresponden a especificaciones públicas habituales; no se dispone de comparaciones de rendimiento medidas frente al modelo de finvector.

## Limitaciones y advertencias

- La model card incluye el aviso heredado de que el modelo base (`bert-base-nli-mean-tokens`) está obsoleto y produce embeddings de baja calidad; ese aviso puede no reflejar el comportamiento tras el ajuste LoRA, pero no hay evaluación que lo contradiga.
- No se documentan datos de entrenamiento, evaluación ni métricas, por lo que no es posible verificar la calidad de los embeddings en el dominio financiero.
- Longitud de contexto limitada a 128 tokens: los textos más largos se truncan y pierden información.
- Riesgo de sesgos derivados del corpus financiero de ajuste, no documentado ni auditado.
- Posible sobreajuste al dominio y a la configuración de entrenamiento por pares sobre dos chunks, con degradación fuera de ese régimen.
- Idiomas soportados no disponibles; el uso en castellano no está garantizado.
- Licencia apache-2.0 permite uso comercial, pero al derivar de un modelo base marcado como obsoleto conviene validar la calidad antes de producción.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en la comunidad ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finvector/sbert_lora_investo-finsent-ccdb-finmodern-finder_2chunks_pair_merged
- Modelo base declarado: https://huggingface.co/sentence-transformers/bert-base-nli-mean-tokens
- Paper Sentence-BERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
- Documentación de Sentence-Transformers: https://www.sbert.net
- Modelos preentrenados recomendados por SBERT: https://www.sbert.net/docs/pretrained_models.html
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
