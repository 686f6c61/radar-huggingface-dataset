# iamtatsuki05/Sentence-Sarashina-Bi-EN-1B-PT

## Resumen

Sentence-Sarashina-Bi-EN-1B-PT es un modelo de embeddings de frases en inglés desarrollado por iamtatsuki05 dentro de la familia MIREI. Se construye envolviendo el modelo base iamtatsuki05/sarashina2.2-Bi-1b (arquitectura Llama, 1.224 millones de parámetros) mediante entrenamiento contrastivo débilmente supervisado sobre los subconjuntos débilmente supervisados del dataset sentence-transformers/embedding-training-data. El resultado es un encoder que produce embeddings de 1.792 dimensiones mediante mean pooling, pensado para tareas de recuperación de información y similitud semántica.

El modelo forma parte de una serie que compara arquitecturas encoder y decoder bajo condiciones de entrenamiento idénticas (ModernBERT, Llama y Sarashina), y se acompaña de un artículo en arXiv (2611.41554) que analiza qué hace fuertes a los embeddings de frases basados en decoders. Su relevancia actual reside en la tendencia a reutilizar decoders LLM como encoders de frases (llm2vec) para aprovechar su conocimiento preentrenado en tareas de retrieval.

Con 8.192 tokens de longitud máxima de secuencia, tokenizer SentencePiece con vocabulario de 102.400 y licencia MIT, el modelo está orientado exclusivamente al inglés y se distribuye en formato safetensors con código personalizado, lo que exige confiar en el código remoto del autor para su carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (decoder transformer) adaptada a embeddings de frases |
| Parametros totales | 1.224.038.144 (1.224M; 1.040M sin embeddings) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (el repo distribuye safetensors en bfloat16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 4,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de un decoder Llama de 1.224 millones de parametros (1.040 millones sin la capa de embeddings), con codificacion posicional RoPE y un tokenizer SentencePiece de vocabulario 102.400. Sobre esa base se aplica un entrenamiento contrastivo debilmente supervisado sobre los subconjuntos debilmente supervisados de sentence-transformers/embedding-training-data; la serie MIREI emplea 25 subconjuntos de ese dataset, con aproximadamente 43 millones de pares en total. La representacion de frase se obtiene por mean pooling, generando vectores de 1.792 dimensiones, y la similitud se mide con coseno.

El enfoque se enmarca en la linea de trabajo llm2vec, que reutiliza decoders preentrenados como encoders de frases. El articulo asociado (arXiv 2611.41554) compara arquitecturas encoder y decoder bajo condiciones identicas de entrenamiento para analizar que factores hacen fuertes a los embeddings basados en decoders. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas de RLHF o DPO (no aplicables tipicamente a un modelo de embeddings).

## Capacidades

- Generacion de embeddings de frases en ingles de 1.792 dimensiones mediante mean pooling.
- Similitud semantica entre textos mediante distancia coseno.
- Recuperacion de informacion (retrieval) densa: busqueda semantica sobre corpus documentales.
- Extraccion de caracteristicas (feature-extraction) para pipelines de NLP.
- Codificacion de secuencias de hasta 8.192 tokens, adecuada para documentos largos.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar manuales y articulos con embeddings de 1.792 dimensiones y recuperar los fragmentos mas relevantes para una consulta en lenguaje natural, aprovechando la ventana de 8.192 tokens para trozos largos.
- Sistemas RAG (generacion aumentada por recuperacion): usar el modelo como retriever para alimentar un LLM generativo con contexto relevante extraido de una base de conocimiento en ingles.
- Deduplicacion y agrupamiento de textos: calcular similitud coseno entre pares de documentos para detectar duplicados o agrupar noticias y tickets por tematica.
- Clasificacion de texto por similitud: comparar embeddings de entradas contra prototipos de cada clase, util cuando no hay suficientes datos etiquetados para entrenar un clasificador supervisado.
- Motor de recomendacion de contenido: representar articulos o productos como vectores y recuperar los mas similares a un elemento de referencia o al historial de un usuario.
- Deteccion de plagio y similitud entre respuestas: comparar respuestas de estudiantes o candidatos contra una base de referencia usando la similitud coseno del modelo.
- Filtrado de candidatos en pipelines de moderacion: recuperar mensajes semanticamente proximos a patrones problematicos previamente identificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MTEB, BEIR ni otras evaluaciones de retrieval o similitud para este modelo concreto.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,5 GB solo para pesos (1.224M parametros), mas el espacio de activaciones, que crece con la longitud de secuencia; para secuencias de 8.192 tokens conviene reservar varios GB adicionales.
- GPU recomendadas: A100, H100 o L40S para throughput alto en produccion; RTX 4090 o RTX 3090 son suficientes para inferencia en bfloat16 con lotes moderados.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GB de VRAM para lotes pequenos y secuencias cortas; con secuencias largas se recomienda 16 GB o mas.
- Opciones de despliegue: sentence-transformers (requisito >=4.1.0), transformers >=4.51.0, accelerate >=1.6.0, flash-attn >=2.7.3 para atencion optimizada, y text-embeddings-inference para servir via API.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Dimension embedding | Licencia |
|---|---|---|---|---|---|
| Sentence-Sarashina-Bi-EN-1B-PT | Llama | 1.224M | 8.192 | 1.792 | MIT |
| Sentence-Llama-Bi-EN-1B-PT | Llama | 1.224M | no disponible | no disponible | MIT |
| Sentence-ModernBERT-EN-1B-PT | ModernBERT | 1.304M | no disponible | no disponible | MIT |

Los tres modelos de la serie MIREI comparten la misma receta de entrenamiento debilmente supervisado sobre los mismos 25 subconjuntos del dataset (unos 43 millones de pares), lo que permite comparar arquitecturas bajo condiciones controladas. No se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: al entrenarse sobre un dataset debilmente supervisado de origen no documentado en detalle, puede heredar sesgos presentes en esos pares; no se han publicado analisis de sesgo.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la similitud coseno puede producir recuperaciones erroneas si los textos comparten vocabulario sin compartir significado.
- Limitacion de idioma: solo soporta ingles; su uso con textos en castellano u otros idiomas no esta garantizado ni evaluado.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion; conviene revisar las condiciones del modelo base y del dataset de entrenamiento.
- Codigo personalizado: requiere trust_remote_code=True, lo que implica ejecutar codigo del autor; auditar antes de desplegar en produccion.
- Dependencias estrictas: exige versiones minimas concretas de sentence-transformers, transformers, accelerate y flash-attn; entornos con versiones anteriores pueden fallar.
- Adopcion muy baja: 100 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia empirica de terceros sobre su comportamiento en produccion.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-EN-1B-PT)
- [Modelo base sarashina2.2-Bi-1b](https://huggingface.co/iamtatsuki05/sarashina2.2-Bi-1b)
- [Coleccion MIREI en Hugging Face](https://huggingface.co/collections/iamtatsuki05/mirei)
- [Repositorio GitHub MIREI](https://github.com/iamtatsuki05/MIREI)
- [Dataset sentence-transformers/embedding-training-data](https://huggingface.co/datasets/sentence-transformers/embedding-training-data)
- [Articulo arXiv 2611.41554](https://arxiv.org/abs/2611.41554)
- [Sentence-ModernBERT-EN-1B-PT](https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-EN-1B-PT)
- [Sentence-Llama-Bi-EN-1B-PT](https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-EN-1B-PT)
- [Licencia MIT](https://opensource.org/license/mit/)
