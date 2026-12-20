# Nanthasit/Sak-Gem

## Resumen

Sak-Gem es un modelo de embeddings de frases (sentence transformer) desarrollado por el usuario Nanthasit, obtenido mediante fine-tuning de google/embeddinggemma-300m. Su funcion es proyectar frases y parrafos a un espacio vectorial denso de 768 dimensiones, pensado para tareas de similitud semantica, busqueda semantica, mineria de parafrasis, clasificacion y clustering. El checkpoint cuenta con 302.863.104 parametros y una longitud maxima de secuencia de 2048 tokens.

Es importante senalar que se trata de un checkpoint experimental de verificacion funcional: segun la propia model card, fue producido con una ejecucion de entrenamiento de solo 3 muestras para validar la compatibilidad del pipeline de embeddings con el modelo base. El autor recomienda explicitamente usar Nanthasit/sakthai-embedding-multilingual para tareas de produccion en tailandes e ingles. Por tanto, Sak-Gem debe entenderse como una prueba tecnica de integracion y no como un modelo listo para produccion.

La relevancia de este modelo es limitada pero informativa: sirve como ejemplo de como envolver un modelo Gemma3TextModel en la arquitectura estandar de Sentence Transformers (Transformer + Pooling + capas Dense + Normalize) y de como se publica un checkpoint derivado con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sentence Transformer sobre Gemma3TextModel (transformer decoder-only adaptado a feature-extraction) |
| Parametros totales | 302.863.104 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estandar de Sentence Transformers en cuatro modulos: (0) un Transformer con tarea feature-extraction basado en Gemma3TextModel, que devuelve last_hidden_state; (1) un Pooling con pooling_mode mean e include_prompt=True que reduce a un vector de 768 dimensiones; (2) una capa Dense de 768 a 3072 sin sesgo con activacion identidad; (3) una capa Dense de 3072 a 768 sin sesgo con activacion identidad; y (4) una capa Normalize final. La similitud se calcula por coseno.

El entrenamiento se realizo con la libreria sentence-transformers y la funcion de perdida MultipleNegativesRankingLoss, que es la habitual para entrenamiento contrastivo de embeddings con pares positivos y negativos en batch. El dataset de entrenamiento tiene solo 3 muestras (columnas anchor y positive, segun la model card truncada) y no hay informacion sobre numero de tokens, composicion del dataset ni uso de RLHF o DPO. El modelo base es google/embeddinggemma-300m, en la revision 57c266a740f537b4dc058e1b0cda161fd15afa75. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de embeddings densos de 768 dimensiones para frases y parrafos.
- Similitud semantica textual (semantic textual similarity) mediante similitud coseno.
- Busqueda semantica y recuperacion de informacion (retrieval) con codificacion separada de queries y documentos (encode_query / encode_document).
- Mineria de parafrasis.
- Clasificacion de texto y clustering basados en representaciones vectoriales.
- Soporte de secuencias de hasta 2048 tokens.
- Compatibilidad con text-embeddings-inference y endpoints compatibles del Hub.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un modelo exclusivamente de embeddings.

## Casos de uso

- Verificacion de pipelines de embeddings: el proposito declarado del checkpoint es validar que el flujo de Sentence Transformers con google/embeddinggemma-300m funciona de extremo a extremo antes de entrenar con datos reales. Se usaria como smoke test en CI.
- Busqueda semantica de documentos en ingles: el modelo puede indexar documentos en una base vectorial (FAISS, Qdrant, pgvector) y recuperar los mas similares a una consulta mediante encode_query y encode_document, aprovechando la ventana de 2048 tokens.
- Deduplicacion de contenidos: comparando embeddings de articulos o registros para detectar duplicados o casi duplicados por similitud coseno.
- Clustering de textos: agrupacion no supervisada de resenas, tickets o noticias en ingles usando los vectores de 768 dimensiones como entrada a KMeans o HDBSCAN.
- Clasificacion con few-shot: usar los embeddings como caracteristicas para un clasificador lineal entrenado con pocas etiquetas, por ejemplo para enrutar tickets de soporte.
- Mineria de parafrasis en corpus ingleses: identificar pares de frases con significado equivalente para construir datasets de entrenamiento o evaluacion.
- Prototipado de RAG en ingles: como componente de recuperacion en un pipeline de generacion aumentada por recuperacion, siempre que se acepte que el modelo no ha sido entrenado con datos representativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra de rendimiento mencionada en la model card es un ejemplo de similitudes coseno (0.2880, 0.6381, 0.4942) para una consulta y tres documentos de prueba, que no constituye una evaluacion de benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,3 GB en precision completa (fp32, ~303M parametros), alrededor de 0,6 GB en fp16/bf16 y unos 0,3-0,4 GB en cuantizacion de 8 bits o 4 bits, mas el overhead de activaciones para secuencias de hasta 2048 tokens.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; A100, H100, L4 o T4 son adecuadas para servir en produccion con alto throughput.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida; tambien es viable en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers (Python), text-embeddings-inference (soportado segun los tags), endpoints compatibles del Hub, y exportacion a ONNX si se requiere.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanthasit/Sak-Gem | 302,9M | 2048 | 768 | apache-2.0 | Hugging Face (37 descargas) |
| google/embeddinggemma-300m (modelo base) | ~300M | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| Nanthasit/sakthai-embedding-multilingual | no disponible | no disponible | no disponible | no disponible | Hugging Face (recomendado por el autor para produccion) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La diferencia principal entre Sak-Gem y el modelo base es que Sak-Gem anade las capas Dense y Normalize propias de Sentence Transformers y fue ajustado con MultipleNegativesRankingLoss sobre 3 muestras, por lo que su calidad esperada es equivalente o inferior a la del modelo base.

## Limitaciones y advertencias

- Checkpoint experimental: entrenado con solo 3 muestras, no es apto para uso en produccion; el autor recomienda Nanthasit/sakthai-embedding-multilingual para tareas reales.
- Sesgos conocidos: no documentados, pero al derivar de un modelo base en ingles y con datos de entrenamiento minimos, hereda los sesgos del modelo base.
- Riesgo de alucinacion: no aplica directamente al ser un modelo de embeddings, pero las representaciones pueden ser poco fiables para dominios no vistos.
- Limitaciones de idioma: solo se declara soporte de ingles; no hay evidencia de buen rendimiento en castellano ni en tailandes pese a la referencia del autor a tareas tailandes-ingles.
- Limitaciones de contexto: 2048 tokens; textos mas largos deben truncarse o dividirse en fragmentos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base google/embeddinggemma-300m, no incluida en la informacion proporcionada.
- Caveat de produccion: el ejemplo de la model card carga "Nanthasit/my-embedding-gemma", no "Nanthasit/Sak-Gem"; hay que usar el identificador correcto del repositorio.
- El repositorio ocupa 1,3 GB, desproporcionado para 303M parametros, probablemente por incluir pesos en varios formatos o checkpoints intermedios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/Sak-Gem
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Modelo recomendado para produccion: https://huggingface.co/Nanthasit/sakthai-embedding-multilingual
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Documentacion de Sentence Transformers: https://sbert.net
- Repositorio Sentence Transformers: https://github.com/huggingface/sentence-transformers
- Modelos Sentence Transformers en Hugging Face: https://huggingface.co/models?library=sentence-transformers
- Paper MultipleNegativesRankingLoss (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper SimCSE (arXiv:1807.03748): https://arxiv.org/abs/1807.03748
