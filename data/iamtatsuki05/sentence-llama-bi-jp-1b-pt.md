# iamtatsuki05/Sentence-Llama-Bi-JP-1B-PT

## Resumen

Sentence-Llama-Bi-JP-1B-PT es un modelo de embeddings de frases en japones desarrollado por iamtatsuki05 (Tatsuki Okada y colaboradores) dentro de la familia MIREI. Se construye envolviendo el modelo base iamtatsuki05/Llama-Bi-JP-1B-PT-stage2, un transformer de arquitectura Llama de 1.224 millones de parametros, mediante un entrenamiento contrastivo debilmente supervisado sobre el dataset cl-nagoya/ruri-dataset-v2-pt. El resultado es un encoder bi-direccional que produce representaciones densas de 1.792 dimensiones por frase, pensadas para tareas de recuperacion de informacion y similitud semantica en japones.

El modelo resuelve el problema de obtener embeddings de alta calidad en japones partiendo de un decoder Llama adaptado, en lugar de un encoder clasico tipo BERT. Segun la documentacion del autor, esta linea de trabajo analiza que hace fuertes a los embeddings basados en decoder frente a los basados en encoder, lo que lo convierte en un objeto de estudio relevante para investigadores interesados en arquitecturas de representacion.

Con 84 descargas y publicado bajo licencia MIT, es un modelo de nicho pero con implicaciones tecnicas interesantes: demuestra que un Llama de ~1B puede competir en la tarea de sentence embeddings con arquitecturas encoder dedicadas, manteniendo una ventana de contexto de 8.192 tokens y un vocabulario SentencePiece de 102.400 entradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder adaptado a embeddings) |
| Parametros totales | 1.224.038.144 (1.224M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension del embedding | 1.792 (mean pooling) |
| Tokenizador | SentencePiece, vocabulario de 102.400 |
| Codificacion posicional | RoPE |
| Metrica de similitud | coseno |
| Parametros sin embeddings | 1.040M |

## Arquitectura y entrenamiento

El modelo parte de un transformer de arquitectura Llama con 1.224M de parametros totales (1.040M excluyendo la capa de embeddings), adaptado de un modelo base preentrenado en japones (Llama-Bi-JP-1B-PT-stage2). Sobre esa base se aplica un entrenamiento contrastivo debilmente supervisado utilizando hasta dos millones de pares por subconjunto del dataset cl-nagoya/ruri-dataset-v2-pt. La representacion de frase se obtiene mediante mean pooling sobre las salidas del modelo, y se emplea similitud coseno como metrica de comparacion.

La innovacion principal reside en el enfoque metodologico: el autor estudia comparativamente arquitecturas encoder y decoder para embeddings de frases bajo condiciones controladas, como reflejan las publicaciones citadas (NLP2026 y arXiv 2611.41554). El uso de RoPE y una ventana de 8.192 tokens permite manejar documentos relativamente largos en una sola pasada. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO, algo esperable en un modelo de embeddings y no de generacion.

## Capacidades

- Generacion de embeddings de frases en japones de 1.792 dimensiones mediante mean pooling.
- Calculo de similitud semantica entre textos con metrica coseno.
- Recuperacion de informacion (retrieval) y busqueda semantica en japones.
- Soporte de contextos de hasta 8.192 tokens por entrada.
- Integracion con la libreria sentence-transformers (version >= 4.1.0) y transformers (>= 4.51.0).
- Compatibilidad con text-embeddings-inference y endpoints compatibles segun los tags del repositorio.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de representacion, no generativo.
- Capacidad multilingue limitada al japones.

## Casos de uso

- Busqueda semantica en corpus japoneses: indexar documentos y consultas como vectores de 1.792 dimensiones y recuperar por similitud coseno, aprovechando la ventana de 8.192 tokens para fragmentos largos.
- Sistemas de recuperacion aumentada por generacion (RAG) en japones: usar el modelo como retriever para alimentar a un LLM generativo con pasajes relevantes extraidos de bases documentales.
- Deduplicacion y agrupamiento de documentos: calcular embeddings de articulos o registros y agrupar por similitud para eliminar contenido redundante en pipelines de datos.
- Clasificacion de texto por similitud a prototipos: comparar la representacion de una consulta con embeddings de etiquetas o ejemplos representativos para tareas de enrutamiento o categorizacion.
- Motor de recomendacion de contenido: representar items y preferencias de usuario en el mismo espacio vectorial para sugerir articulos, productos o preguntas frecuentes afines.
- Deteccion de plagio o near-duplicates: medir la similitud entre pares de textos largos gracias al contexto de 8.192 tokens, util en entornos editoriales o academicos.
- Evaluacion de calidad de traduccion o parafrasis: comparar la similitud semantica entre un texto original y su reformulacion en japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,5 GB solo para pesos (1.224M parametros x 2 bytes), mas overhead de activaciones y cache KV segun la longitud de secuencia.
- En cuantizacion de 8 bits: alrededor de 1,3 GB; en 4 bits: alrededor de 0,7 GB (estimaciones teoricas, la cuantizacion no esta documentada oficialmente).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para secuencias largas en bf16; A100, H100 o L40S para despliegues de alto throughput.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, especialmente con secuencias moderadas.
- Opciones de despliegue: sentence-transformers, transformers, text-embeddings-inference; llama.cpp u Ollama no estan documentados para este modelo.
- La model card recomienda flash-attn >= 2.7.3 para acelerar la atencion; no se proporcionan cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Dimension | Licencia |
|---|---|---|---|---|---|
| Sentence-Llama-Bi-JP-1B-PT (este) | Llama | 1.224M | 8.192 | 1.792 | MIT |
| Sentence-ModernBERT-JP-1B-PT | ModernBERT | 1.304M | no disponible | no disponible | MIT |
| Sentence-Sarashina-Bi-JP-1B-PT | Llama | 1.224M | no disponible | no disponible | MIT |

Los tres modelos pertenecen a la misma familia MIREI y comparten la receta de entrenamiento debilmente supervisado sobre cl-nagoya/ruri-dataset-v2-pt. La comparativa de rendimiento entre ellos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en japones; su rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Es un modelo de embeddings, no generativo: no produce texto, no razona y no soporta tool calling.
- Riesgo de sesgos inhererentes al corpus de entrenamiento (ruri-dataset-v2-pt), no evaluados en la informacion disponible.
- La calidad de los embeddings depende del preprocesado (mean pooling y normalizacion); un uso incorrecto degrada la similitud coseno.
- Requiere versiones especificas de dependencias (sentence-transformers >= 4.1.0, transformers >= 4.51.0, flash-attn >= 2.7.3) y trust_remote_code, lo que anade complejidad de despliegue.
- La cuantizacion no esta documentada oficialmente; las estimaciones de VRAM en baja precision son teoricas.
- Con solo 84 descargas y 0 likes, la validacion comunitaria es escasa; conviene evaluar en el dominio propio antes de produccion.
- Licencia MIT: permisiva para uso comercial, pero sin garantias implicitas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-JP-1B-PT
- Modelo base: https://huggingface.co/iamtatsuki05/Llama-Bi-JP-1B-PT-stage2
- Dataset de entrenamiento: https://huggingface.co/datasets/cl-nagoya/ruri-dataset-v2-pt
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Modelo hermano ModernBERT: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-JP-1B-PT
- Modelo hermano Sarashina: https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-JP-1B-PT
- README en japones: https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-JP-1B-PT/blob/main/README_JA.md
