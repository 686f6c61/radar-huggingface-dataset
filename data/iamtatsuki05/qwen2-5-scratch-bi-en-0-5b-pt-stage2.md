# iamtatsuki05/Qwen2.5-Scratch-Bi-EN-0.5B-PT-stage2

## Resumen

Qwen2.5-Scratch-Bi-EN-0.5B-PT-stage2 es un modelo de representaciones vectoriales de frases (sentence embeddings) en ingles, desarrollado por iamtatsuki05 dentro del proyecto MIREI. Convierte un modelo base de tipo decoder (Qwen2.5-Scratch-EN-0.5B-PT-stage2) en un encoder bidireccional siguiendo el enfoque LLM2Vec, con el objetivo de producir embeddings de frases y documentos de alta calidad para tareas de recuperacion, similitud semantica y busqueda.

El modelo cuenta con aproximadamente 494 millones de parametros totales, una dimension de embedding de 896 y una longitud maxima de secuencia de 32.768 tokens. Esta pensado para integrarse en pipelines de retrieval aumentado (RAG), busqueda semantica y clustering de textos, ofreciendo una alternativa ligera y entrenada desde cero frente a encoders clasicos como los de la familia BERT o los modelos de embeddings comerciales.

Su relevancia actual radica en el interes por reutilizar modelos decoder como encoders de embeddings (linea LLM2Vec) y en su licencia MIT, que facilita su uso comercial. La model card lo vincula a un articulo aceptado en NLP2026 y a un preprint en arXiv sobre arquitecturas encoder/decoder para sentence embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5 (decoder convertido a encoder bidireccional estilo LLM2Vec) |
| Parametros totales | 494.032.768 (~0.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la model card solo menciona bfloat16) |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 896 |
| Vocabulario | 151.936 (tokenizer Qwen2.5) |
| Codificacion posicional | RoPE |
| Metrica de similitud | coseno |
| Modelo base | iamtatsuki05/Qwen2.5-Scratch-EN-0.5B-PT-stage2 |

## Arquitectura y entrenamiento

El modelo parte de un transformer decoder de tipo Qwen2.5 entrenado desde cero (prefijo "Scratch") en ingles y lo transforma en un encoder bidireccional mediante una adaptacion inspirada en LLM2Vec. Este enfoque habilita la atencion bidireccional y anade cabeceras de pooling para producir un unico vector por frase o documento, con funciones diferenciadas `encode_query` y `encode_document` para escenarios asimetricos de recuperacion.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible. La innovacion principal es la conversion de un decoder de ~0,5B en un encoder de embeddings con ventana de 32.768 tokens, muy superior a la de los encoders clasicos (habitualmente 512 tokens), lo que permite representar documentos largos sin truncamiento agresivo.

## Capacidades

- Generacion de embeddings de frases y documentos en ingles mediante pooling sobre un encoder bidireccional.
- Recuperacion densa (dense retrieval) con codificacion separada de consultas y documentos.
- Calculo de similitud semantica mediante coseno entre vectores de 896 dimensiones.
- Extraccion de caracteristicas (feature-extraction) para pipelines de clasificacion, clustering y deduplicacion.
- Soporte de secuencias largas de hasta 32.768 tokens, adecuado para documentos extensos.
- Integracion con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- No soporta tool calling, agentes ni generacion de texto: es un modelo exclusivamente de embeddings.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Recuperacion aumentada (RAG): indexar fragmentos de documentacion y recuperar los mas relevantes para una consulta mediante similitud coseno, aprovechando la ventana de 32.768 tokens para trozos largos.
- Busqueda semantica en bases de conocimiento internas: generar embeddings de documentos y consultas con `encode_document` y `encode_query` respectivamente, y alimentar un indice vectorial (FAISS, Qdrant, pgvector).
- Deduplicacion y clustering de articulos o tickets: agrupar textos similares calculando distancias entre embeddings de 896 dimensiones.
- Clasificacion de textos por similitud con prototipos: comparar embeddings de entradas nuevas contra representaciones de categorias conocidas.
- Filtrado de contenido y moderacion asistida: medir cercania semantica entre mensajes y conjuntos de referencia etiquetados.
- Sistemas de recomendacion de contenido textual: representar articulos o productos y recomendar por similitud semantica.
- Evaluacion de calidad de respuestas en pipelines de QA: comparar la respuesta generada con la respuesta de referencia mediante similitud de embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en bfloat16 el modelo ocupa aproximadamente 1 GB de pesos; con overhead de activaciones y cache para secuencias largas, se recomienda al menos 4-8 GB de VRAM para uso comodo.
- GPU recomendadas: cualquier GPU con soporte de FlashAttention 2 (la model card exige `flash-attn>=2.7.3`), como A100, H100, L40S o RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090), especialmente con secuencias moderadas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, Text Embeddings Inference (TEI) y endpoints compatibles; requiere `transformers>=4.51.0`, `accelerate>=1.6.0` y `sentencepiece>=0.2.0`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Tipo |
|---|---|---|---|---|---|
| Qwen2.5-Scratch-Bi-EN-0.5B-PT-stage2 | ~0.5B | 32.768 | Ingles | MIT | Encoder de embeddings (LLM2Vec) |
| Alternativas tipo BERT-base (no especificadas) | no disponible | no disponible | no disponible | no disponible | Encoder de embeddings |
| Modelos de embeddings comerciales (no especificados) | no disponible | no disponible | no disponible | no disponible | Embeddings |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado.
- Es un modelo de embeddings, no de generacion: no debe usarse para producir texto ni para tareas de razonamiento generativo.
- Riesgo de sesgos heredados del corpus de entrenamiento del modelo base, no documentado en la model card.
- Posible degradacion de la calidad de los embeddings en dominios muy especializados o con jerga tecnica no representada.
- Requiere `trust_remote_code=True` y codigo personalizado, lo que implica revisar el codigo remoto antes de usarlo en produccion.
- La model card no documenta el proceso de entrenamiento (datos, tokens, tecnicas de alineacion), lo que dificulta evaluar su robustez.
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base y del paper asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Qwen2.5-Scratch-Bi-EN-0.5B-PT-stage2
- Modelo base: https://huggingface.co/iamtatsuki05/Qwen2.5-Scratch-EN-0.5B-PT-stage2
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- GitHub del proyecto: https://github.com/iamtatsuki05/MIREI
- Preprint arXiv: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
