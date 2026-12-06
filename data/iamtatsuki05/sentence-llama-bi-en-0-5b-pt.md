# iamtatsuki05/Sentence-Llama-Bi-EN-0.5B-PT

## Resumen

Sentence-Llama-Bi-EN-0.5B-PT es un modelo de embeddings de frases en ingles desarrollado por iamtatsuki05 (Tatsuki Okada y colaboradores) dentro de la familia MIREI. Se trata de un encoder basado en arquitectura Llama de aproximadamente 662 millones de parametros que transforma texto en vectores densos de 1.280 dimensiones mediante mean pooling, pensado para tareas de similitud semantica, recuperacion de informacion y busqueda semantica.

El modelo parte de un checkpoint base (Llama-Bi-EN-0.5B-PT-stage2) y se afina con entrenamiento contrastivo debilmente supervisado sobre los subconjuntos debilmente supervisados del dataset sentence-transformers/embedding-training-data, que comprende aproximadamente 16,1 millones de pares de entrenamiento. El resultado es un encoder bidireccional de una sola torre que produce embeddings normalizados comparables por similitud coseno.

Su relevancia radica en que forma parte de un estudio sistematico (paper arXiv 2611.41554) que compara arquitecturas encoder y decoder para embeddings de frases bajo condiciones controladas, con una serie de modelos hermanos que comparten receta de entrenamiento (ModernBERT, Llama, Mistral, Qwen2.5, Sarashina). Esto lo convierte en una pieza util para investigadores que quieran reproducir o comparar el comportamiento de distintas arquitecturas en la misma tarea, con licencia MIT y soporte de secuencias de hasta 8.192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (decoder transformer adaptado a encoder bidireccional) |
| Parametros totales | 661.976.320 (~662M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF/AWQ no documentada) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension del embedding | 1.280 (mean pooling) |
| Tokenizer | SentencePiece, vocabulario de 102.400 |
| Codificacion posicional | RoPE |
| Metrica de similitud | Coseno |
| Parametros sin embeddings | ~530M |
| Tamano del repo | 2,7 GB |
| Libreria | sentence-transformers |

## Arquitectura y entrenamiento

El modelo se construye sobre una arquitectura Llama, originalmente un transformer decoder, que se adapta a un uso tipo encoder bidireccional para generar embeddings de frases. La representacion final se obtiene mediante mean pooling sobre las representaciones de tokens, produciendo un vector de 1.280 dimensiones. Emplea RoPE para la codificacion posicional y un tokenizer SentencePiece con un vocabulario de 102.400 entradas, lo que permite manejar secuencias de hasta 8.192 tokens.

El entrenamiento parte del checkpoint Llama-Bi-EN-0.5B-PT-stage2 y aplica un afinamiento contrastivo debilmente supervisado sobre los subconjuntos debilmente supervisados de sentence-transformers/embedding-training-data, con aproximadamente 16,1 millones de pares. La receta es identica a la del resto de la familia MIREI (ModernBERT, Llama, Mistral, Qwen2.5, Sarashina), lo que permite comparaciones controladas entre arquitecturas. El trabajo se enmarca en el paper "What Makes Decoder-Based Sentence Embeddings Strong? Rethinking Encoder and Decoder Architectures for Sentence Embeddings" (arXiv 2611.41554), que analiza por que los embeddings basados en decoder pueden ser competitivos frente a encoders clasicos.

## Capacidades

- Generacion de embeddings de frases en ingles de 1.280 dimensiones, normalizables para similitud coseno.
- Recuperacion de informacion (retrieval) y busqueda semantica sobre documentos.
- Similitud semantica entre pares de textos (sentence-similarity).
- Extraccion de caracteristicas (feature-extraction) para pipelines de NLP.
- Soporte de secuencias largas de hasta 8.192 tokens, util para documentos extensos.
- Integracion con sentence-transformers (encode, similarity) y con text-embeddings-inference.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada: solo ingles.

## Casos de uso

- Busqueda semantica en bases de conocimiento: indexar documentos como embeddings de 1.280 dimensiones y recuperar los mas similares a una consulta mediante similitud coseno, aprovechando los 8.192 tokens de contexto para fragmentos largos.
- Sistemas de recuperacion aumentada por generacion (RAG): usar el modelo como retriever en ingles para alimentar un LLM generativo con los pasajes mas relevantes de una base documental.
- Deduplicacion y agrupamiento de textos: calcular embeddings de un corpus y agrupar documentos semanticamente equivalentes por distancia coseno.
- Clasificacion de texto por similitud: comparar embeddings de entradas con prototipos de cada clase para clasificacion zero-shot o few-shot sin reentrenamiento.
- Moderacion y filtrado de contenido: medir la cercania semantica de mensajes a patrones conocidos para detectar contenido similar a casos etiquetados.
- Evaluacion comparativa de arquitecturas: al compartir receta con la familia MIREI, sirve como baseline controlado para estudiar el comportamiento de Llama frente a ModernBERT, Mistral o Qwen2.5 en tareas de embeddings.
- Motor de recomendacion basado en contenido: representar items y perfiles de usuario como vectores y recomendar por similitud semantica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en bfloat16: los ~662M parametros ocupan aproximadamente 1,3 GB de pesos; con overhead de activaciones, se recomienda al menos 3-4 GB de VRAM para lotes pequenos y secuencias cortas.
- Secuencias largas (hasta 8.192 tokens): el consumo de memoria crece con la longitud; se recomienda flash-attention 2 (requerido en la model card) y GPUs con 8-16 GB para lotes moderados.
- GPU recomendadas: A100, H100 o L40S para alto throughput en produccion; RTX 4090, RTX 3090 o RTX 4080 para uso en consumer GPU con lotes pequenos.
- Cabe en consumer GPU: si, en GPUs con 8 GB o mas para secuencias cortas; para 8.192 tokens conviene 16 GB o mas.
- Despliegue: sentence-transformers (>=4.1.0), transformers (>=4.51.0) con trust_remote_code, accelerate (>=1.6.0), flash-attn (>=2.7.3); compatible con text-embeddings-inference segun los tags.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Sentence-Llama-Bi-EN-0.5B-PT (este) | Llama | 662M | 8.192 | MIT | Embedding 1.280 dim, ingles |
| Sentence-ModernBERT-EN-0.5B-PT | ModernBERT | 677M | no disponible | MIT | Misma receta MIREI, encoder nativo |
| Sentence-Mistral-Bi-EN-0.5B-PT | Mistral | 518M | no disponible | MIT | Misma receta MIREI |
| Sentence-Qwen2.5-Bi-EN-0.5B-PT | Qwen2.5 | 494M | no disponible | MIT | Misma receta MIREI |

La comparativa de rendimiento entre estos modelos no esta disponible en la informacion proporcionada; al compartir receta de entrenamiento, constituyen un conjunto controlado para evaluar arquitecturas.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado ni documentado.
- Al ser un modelo de embeddings y no generativo, puede producir similitudes erroneas ante textos ambiguos o fuera de dominio; no hay mecanismo de absteccion.
- Riesgo de sesgos heredados del corpus de entrenamiento (embedding-training-data), no evaluado en la model card.
- La supervision es debilmente supervisada, lo que puede limitar la precision en dominios muy especializados frente a modelos afinados con datos etiquetados.
- Requiere trust_remote_code=True y flash-attention 2 para el uso recomendado, lo que anade dependencias y complejidad de despliegue.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero no se ofrecen garantias ni evaluaciones de robustez en produccion.
- No hay benchmarks publicados que permitan estimar su calidad frente a alternativas consolidadas como los modelos de sentence-transformers o E5.

## Enlaces

- Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-EN-0.5B-PT
- Modelo base: https://huggingface.co/iamtatsuki05/Llama-Bi-EN-0.5B-PT-stage2
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de entrenamiento: https://huggingface.co/datasets/sentence-transformers/embedding-training-data
- Paper: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
- Modelo hermano ModernBERT: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-EN-0.5B-PT
- Modelo hermano Sarashina: https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-EN-0.5B-PT
- Modelo hermano Mistral: https://huggingface.co/iamtatsuki05/Sentence-Mistral-Bi-EN-0.5B-PT
- Modelo hermano Qwen2.5: https://huggingface.co/iamtatsuki05/Sentence-Qwen2.5-Bi-EN-0.5B-PT
