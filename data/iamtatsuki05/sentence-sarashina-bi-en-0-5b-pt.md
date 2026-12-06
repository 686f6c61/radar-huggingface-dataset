# iamtatsuki05/Sentence-Sarashina-Bi-EN-0.5B-PT

## Resumen

Sentence-Sarashina-Bi-EN-0.5B-PT es un modelo de embeddings de frases en ingles construido a partir del modelo base iamtatsuki05/sarashina2.2-Bi-0.5b, un transformer de arquitectura Llama de aproximadamente 662 millones de parametros. El autor, iamtatsuki05, lo publica dentro de la coleccion MIREI, una linea de trabajo que compara arquitecturas encoder y decoder para la generacion de representaciones vectoriales de frases bajo condiciones de entrenamiento identicas.

El modelo se obtiene envolviendo el modelo base con un entrenamiento contrastivo debilmente supervisado sobre los subconjuntos debilmente supervisados del dataset sentence-transformers/embedding-training-data, que comprende alrededor de 16,1 millones de pares de entrenamiento. El resultado es un encoder que produce embeddings de 1280 dimensiones mediante mean pooling, con una longitud maxima de secuencia de 8192 tokens y una metrica de similitud coseno.

Es relevante porque forma parte de una comparativa controlada entre familias de arquitecturas (ModernBERT, Llama, Mistral, Qwen2.5, InstructLM) con el mismo recetario de entrenamiento y el mismo presupuesto de parametros, lo que permite aislar el efecto de la arquitectura en la calidad de los embeddings. Su licencia MIT y su compatibilidad con sentence-transformers y text-embeddings-inference facilitan su integracion en pipelines de recuperacion de informacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder) |
| Parametros totales | 661.976.320 (~662 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension del embedding | 1280 (mean pooling) |
| Tokenizer | SentencePiece, vocabulario de 102.400 |
| Codificacion posicional | RoPE |
| Metrica de similitud | Coseno |
| Parametros sin embeddings | 530 M |

## Arquitectura y entrenamiento

El modelo se basa en un transformer de arquitectura Llama con 661.976.320 parametros totales (530 millones excluyendo la capa de embeddings), tokenizer SentencePiece con vocabulario de 102.400 entradas y codificacion posicional RoPE. A diferencia de los encoders clasicos tipo BERT, emplea un decoder adaptado a la extraccion de representaciones de frases, siguiendo la linea de trabajo llm2vec que reutiliza modelos generativos como encoders.

El entrenamiento consiste en un ajuste contrastivo debilmente supervisado sobre los subconjuntos debilmente supervisados del dataset sentence-transformers/embedding-training-data, con aproximadamente 16,1 millones de pares. La representacion final se obtiene mediante mean pooling sobre las salidas del modelo y se normaliza para usar similitud coseno. No se detalla en la informacion disponible el numero exacto de tokens procesados, la composicion desagregada del dataset ni si se aplicaron fases adicionales de RLHF o DPO, que en un modelo de embeddings no serian el mecanismo habitual. La innovacion metodologica principal es la comparativa controlada entre arquitecturas (ModernBERT, Llama, Mistral, Qwen2.5, InstructLM) bajo el mismo recetario y presupuesto de parametros, descrita en el paper arXiv:2611.41554 y en la ponencia NLP2026.

## Capacidades

- Generacion de embeddings de frases en ingles de 1280 dimensiones con mean pooling y normalizacion opcional.
- Recuperacion de informacion (retrieval) densa mediante similitud coseno.
- Busqueda semantica y similitud entre frases y documentos.
- Extraccion de caracteristicas (feature-extraction) para pipelines de sentence-transformers.
- Soporte de secuencias de hasta 8192 tokens, adecuado para documentos largos.
- Integracion con text-embeddings-inference y endpoints compatibles.
- No soporta tool calling ni function calling: es un modelo de embeddings, no generativo.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles (el modelo base Sarashina es de origen japones, pero esta variante se entrena y declara solo para ingles).

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar fragmentos de hasta 8192 tokens y recuperar los mas relevantes para una consulta en ingles mediante similitud coseno, aprovechando la ventana larga para no trocear en exceso.
- Sistemas RAG (retrieval-augmented generation): generar embeddings de chunks de conocimiento y de la pregunta del usuario para alimentar un LLM generativo con el contexto recuperado; el modelo actua como recuperador denso.
- Deduplicacion y agrupamiento de textos: calcular embeddings de un corpus de articulos o tickets y agrupar por similitud para detectar duplicados o temas recurrentes.
- Clasificacion zero-shot por similitud: comparar el embedding de un texto con embeddings de etiquetas descriptivas para asignar categorias sin entrenamiento adicional.
- Moderacion y filtrado de contenido: comparar mensajes con descripciones de referencia de contenido no deseado para priorizar revision humana.
- Motor de recomendacion de contenido textual: representar articulos, posts o productos y recomendar items cercanos en el espacio de embeddings al historial del usuario.
- Evaluacion de similitud en tareas de NLP: usar el modelo como componente de similitud semantica en benchmarks internos o en la construccion de datasets de pares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MTEB, BEIR ni otras metricas de evaluacion; solo referencia el paper arXiv:2611.41554 y la ponencia NLP2026, cuyos resultados numericos no se recogen en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,3-1,5 GB para los pesos (662 M parametros), mas memoria para activaciones segun la longitud de secuencia.
- En secuencias de 8192 tokens, las activaciones pueden elevar el consumo a varios GB; se recomienda al menos 8-12 GB de VRAM para lotes moderados.
- GPU recomendadas: A100, H100 o L40S para alto throughput; RTX 4090, RTX 3090 o RTX 4080 para uso en consumer.
- Cabe en GPU consumer con 8 GB o mas en bfloat16 o float16; en cuantizacion de 8 bits o 4 bits cabria en GPUs de 4-6 GB, aunque la model card no documenta cuantizaciones oficiales.
- Opciones de despliegue: sentence-transformers (libreria nativa), text-embeddings-inference (endpoints compatibles), transformers con trust_remote_code y flash-attn 2.
- Requisitos de software declarados: sentence-transformers>=4.1.0, transformers>=4.51.0, accelerate>=1.6.0, sentencepiece>=0.2.0, flash-attn>=2.7.3.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La model card incluye una tabla de la serie MIREI con el mismo recetario de entrenamiento, lo que permite una comparacion directa entre arquitecturas.

| Modelo | Arquitectura | Parametros | Parametros sin embeddings | Licencia |
|---|---|---|---|---|
| Sentence-Sarashina-Bi-EN-0.5B-PT (este) | Llama | 661 M | 530 M | MIT |
| Sentence-Llama-Bi-EN-0.5B-PT | Llama | 661 M | 530 M | MIT |
| Sentence-ModernBERT-EN-0.5B-PT | ModernBERT | 677 M | 546 M | MIT |
| Sentence-Mistral-Bi-EN-0.5B-PT | Mistral | 518 M | 469 M | MIT |
| Sentence-Qwen2.5-Bi-EN-0.5B-PT | Qwen2.5 | 494 M | 357 M | MIT |
| Sentence-InstructLM-Bi-EN-0.5B-PT | Mistral | 518 M | 469 M | MIT |

Todos comparten el mismo dataset de entrenamiento (subconjuntos debilmente supervisados de sentence-transformers/embedding-training-data, ~16,1 M pares) y la misma receta, por lo que la comparacion aisla el efecto de la arquitectura. No se dispone de resultados de rendimiento comparativo en la informacion proporcionada. Como alternativas externas de la misma categoria (embeddings en ingles de tamano similar) podrian citarse los modelos de la familia sentence-transformers, pero no se dispone de datos concretos de comparacion en el material.

## Limitaciones y advertencias

- Solo soporta ingles; no debe usarse para recuperacion en castellano u otros idiomas sin evaluacion previa.
- Es un modelo de embeddings, no generativo: no produce texto, no hace tool calling ni razonamiento.
- Entrenamiento debilmente supervisado: la calidad puede ser inferior a la de modelos con supervision fuerte o datos curados manualmente, especialmente en dominios especializados.
- Sesgos: al entrenarse sobre datos web y pares debilmente supervisados, puede heredar sesgos de genero, raza o cultura presentes en esos datos; no se documentan analisis de sesgo.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede producir similitudes espurias en dominios fuera de distribucion.
- La ventana de 8192 tokens es amplia, pero el mean pooling sobre secuencias muy largas puede diluir la representacion; conviene evaluar el troceado optimo.
- Licencia MIT permite uso comercial, pero conviene revisar las condiciones del dataset de entrenamiento (sentence-transformers/embedding-training-data) y del modelo base por si imponen restricciones adicionales.
- Requiere trust_remote_code y codigo personalizado (custom_code), lo que implica revisar el codigo remoto antes de desplegar en produccion.
- No se han publicado benchmarks en la informacion disponible, por lo que la calidad real debe validarse en el caso de uso concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-EN-0.5B-PT
- Modelo base: https://huggingface.co/iamtatsuki05/sarashina2.2-Bi-0.5b
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de entrenamiento: https://huggingface.co/datasets/sentence-transformers/embedding-training-data
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Modelo hermano Llama: https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-EN-0.5B-PT
- Modelo hermano ModernBERT: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-EN-0.5B-PT
- Modelo hermano Mistral: https://huggingface.co/iamtatsuki05/Sentence-Mistral-Bi-EN-0.5B-PT
- Modelo hermano Qwen2.5: https://huggingface.co/iamtatsuki05/Sentence-Qwen2.5-Bi-EN-0.5B-PT
- Modelo hermano InstructLM: https://huggingface.co/iamtatsuki05/Sentence-InstructLM-Bi-EN-0.5B-PT
- Licencia MIT: https://opensource.org/license/mit/
