# iamtatsuki05/Sentence-InstructLM-Bi-EN-0.5B-PT

## Resumen

Sentence-InstructLM-Bi-EN-0.5B-PT es un modelo de embeddings de frases en inglés construido por iamtatsuki05 (Tatsuki Okada) envolviendo el modelo base InstructLM-Bi-EN-0.5B mediante entrenamiento contrastivo débilmente supervisado. Produce representaciones densas de 1.536 dimensiones y está pensado exclusivamente para tareas de similitud semántica, recuperación de información (retrieval) y feature extraction, no para generación de texto.

El modelo forma parte de la familia MIREI, una serie de encoders de 0,5B que comparten la misma receta de entrenamiento sobre los subconjuntos débilmente supervisados del dataset sentence-transformers/embedding-training-data (aproximadamente 16,1 millones de pares). La arquitectura subyacente es Mistral, con 518,7 millones de parámetros totales (469M sin contar embeddings), tokenizer Mistral de 32.000 tokens, codificación posicional RoPE y una longitud máxima de secuencia de 2.048 tokens.

Su relevancia actual radica en que la investigación asociada (artículo arXiv 2611.41554) analiza qué hace fuertes a los embeddings de frases basados en arquitecturas decoder, comparando encoders y decoders bajo condiciones controladas. El modelo se distribuye con licencia MIT, lo que facilita su uso comercial, y es compatible con text-embeddings-inference y endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral (decoder transformer) adaptada a embeddings de frases |
| Parametros totales | 518.702.592 (518M); 469M sin embeddings |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (safetensors en bfloat16 recomendado) |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension del embedding | 1.536 (mean pooling) |
| Tokenizer | Mistral, vocabulario de 32.000 tokens |
| Codificacion posicional | RoPE |
| Metrica de similitud | coseno |
| Libreria | sentence-transformers (>=4.1.0) |
| Tamano del repo | 2,1 GB |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Mistral, un transformer decoder, que se adapta a la produccion de embeddings de frases mediante mean pooling sobre las representaciones del ultimo nivel, generando vectores de 1.536 dimensiones. La codificacion posicional es RoPE y el tokenizer es el nativo de Mistral con un vocabulario de 32.000 tokens. La longitud maxima de secuencia es de 2.048 tokens.

El entrenamiento consiste en ajuste contrastivo debilmente supervisado sobre los subconjuntos debilmente supervisados de sentence-transformers/embedding-training-data, con aproximadamente 16,1 millones de pares de entrenamiento. No se detalla en la informacion disponible el numero exacto de tokens procesados, la composicion completa del dataset ni si se aplicaron etapas de RLHF o DPO (no aplicables a un modelo de embeddings). La innovacion tecnica destacable es el propio estudio comparativo de la familia MIREI, que analiza el rendimiento de embeddings de frases segun arquitectura encoder frente a decoder bajo condiciones controladas.

## Capacidades

- Generacion de embeddings de frases en ingles de 1.536 dimensiones con normalizacion opcional para similitud coseno.
- Similitud semantica entre frases y documentos (sentence-similarity).
- Recuperacion de informacion (retrieval) y busqueda semantica densa.
- Feature extraction para pipelines de NLP (clasificacion, clustering, deduplicacion).
- Soporte de instrucciones en el nombre del modelo (Instruct), orientado a tareas de recuperacion guiadas por query.
- Capacidades multilingues: limitadas al ingles; no se declara soporte de otros idiomas.
- No dispone de tool calling, function calling, razonamiento multi-paso ni modo thinking: es un encoder de embeddings, no un modelo generativo.
- No soporta vision ni audio.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar fragmentos de manuales o articulos como embeddings de 1.536 dimensiones y recuperar los mas relevantes ante una consulta en lenguaje natural, aprovechando la ventana de 2.048 tokens para chunks de tamano medio.
- Sistemas RAG (retrieval-augmented generation): usar el modelo como retriever denso en un pipeline que alimente a un LLM generativo, con embeddings normalizados y similitud coseno para el ranking.
- Deduplicacion y clustering de contenido: agrupar noticias, tickets o resenas semanticamente equivalentes calculando similitud entre embeddings, sin necesidad de coincidencia exacta de palabras.
- Moderacion y clasificacion de texto: generar embeddings de mensajes y entrenar clasificadores ligeros encima para deteccion de spam o categorizacion de soporte.
- Recomendacion de contenido: calcular similitud entre el perfil de un usuario (embedding de sus intereses) y el catalogo de articulos para ranking personalizado.
- Motor de FAQ y atencion al cliente: emparejar preguntas de usuarios con respuestas canonicas de una base de conocimiento mediante similitud semantica, con latencia baja por el tamano reducido del modelo (518M).
- Evaluacion de similitud en investigacion: usar el modelo como baseline en experimentos de sentence embeddings y comparar arquitecturas decoder frente a encoder dentro de la familia MIREI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,1 GB solo para pesos (518M parametros x 2 bytes), mas overhead de activaciones; en la practica cabe holgadamente en GPUs de 4 GB o menos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para alto throughput se recomienda A100 o H100 con flash-attention 2.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers (recomendado, con flash_attention_2), text-embeddings-inference, endpoints de Hugging Face, integracion en pipelines con transformers y accelerate.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia en GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Sentence-InstructLM-Bi-EN-0.5B-PT (este) | Mistral | 518M (469M sin emb.) | 2.048 | MIT | Embeddings 1.536 dim, ingles |
| Sentence-Mistral-Bi-EN-0.5B-PT | Mistral | 518M (469M sin emb.) | no disponible | MIT | Misma receta, sin variante Instruct |
| Sentence-Llama-Bi-EN-0.5B-PT | Llama | 661M (530M sin emb.) | no disponible | MIT | Misma receta, mayor numero de parametros |
| Sentence-ModernBERT-EN-0.5B-PT | ModernBERT | 677M (546M sin emb.) | no disponible | MIT | Arquitectura encoder, mayor parametros |

Los cuatro modelos comparten la misma receta de entrenamiento debilmente supervisado sobre aproximadamente 16,1 millones de pares y estan pensados para comparacion directa dentro de la familia MIREI. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; las consultas o documentos en otros idiomas degradaran la calidad de los embeddings.
- Ventana de contexto limitada a 2.048 tokens: documentos mas largos deben dividirse en chunks, con el riesgo de perder contexto entre fragmentos.
- Es un modelo de embeddings, no generativo: no produce texto, no razona de forma multi-paso y no soporta tool calling.
- Riesgo de sesgos heredados del dataset de entrenamiento (sentence-transformers/embedding-training-data) y del modelo base; no se documentan evaluaciones de sesgo en la informacion disponible.
- Posible sensibilidad a la formulacion de la query (modelo Instruct): conviene validar el formato de instruccion en produccion.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del dataset de entrenamiento y del modelo base.
- Requiere versiones concretas de dependencias (sentence-transformers>=4.1.0, transformers>=4.51.0, flash-attn>=2.7.3) y trust_remote_code=True, lo que implica ejecutar codigo remoto del autor.
- Modelo con muy pocas descargas (85) y sin likes: ecosistema de validacion limitado, por lo que conviene evaluarlo en el dominio concreto antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-InstructLM-Bi-EN-0.5B-PT
- Modelo base: https://huggingface.co/iamtatsuki05/InstructLM-Bi-EN-0.5B
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de entrenamiento: https://huggingface.co/datasets/sentence-transformers/embedding-training-data
- Articulo arXiv: https://arxiv.org/abs/2611.41554
- Modelo hermano (Mistral): https://huggingface.co/iamtatsuki05/Sentence-Mistral-Bi-EN-0.5B-PT
- Modelo hermano (Llama): https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-EN-0.5B-PT
- Modelo hermano (ModernBERT): https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-EN-0.5B-PT
- Modelo hermano (Qwen2.5): https://huggingface.co/iamtatsuki05/Sentence-Qwen2.5-Bi-EN-0.5B-PT
- Licencia MIT: https://opensource.org/license/mit/
