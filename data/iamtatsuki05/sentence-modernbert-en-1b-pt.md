# iamtatsuki05/Sentence-ModernBERT-EN-1B-PT

## Resumen

Sentence-ModernBERT-EN-1B-PT es un modelo de embeddings de frases en inglés desarrollado por iamtatsuki05 dentro de la familia MIREI. Envuelve el modelo base iamtatsuki05/ModernBERT-EN-1B-PT-stage2 con un entrenamiento contrastivo debilmente supervisado sobre los subconjuntos de sentence-transformers/embedding-training-data, generando embeddings de 1.792 dimensiones mediante mean pooling y similitud coseno.

El modelo emplea la arquitectura ModernBERT, una variante de transformer encoder con codificación posicional RoPE y atención optimizada, con una longitud máxima de secuencia de 8.192 tokens y un tokenizador SentencePiece de 102.400 entradas. Cuenta con 1.301 millones de parámetros totales (1.120 millones sin contar los embeddings), lo que lo sitúa en la gama de encoders de aproximadamente 1B de parámetros orientados a recuperación y similitud semántica.

Su relevancia radica en la comparación sistemática entre arquitecturas encoder y decoder para embeddings de frases bajo condiciones de entrenamiento idénticas, un tema abordado en el paper asociado (arXiv 2611.41554). La licencia MIT y la compatibilidad con text-embeddings-inference y endpoints lo hacen directamente desplegable en pipelines de búsqueda y recuperación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, RoPE) |
| Parametros totales | 1.301.108.480 (1.304M; 1.120M sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin GGUF publicado) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 1.792 (mean pooling) |
| Tokenizador | SentencePiece, vocabulario de 102.400 |
| Metrica de similitud | coseno |
| Tamano del repositorio | 5,2 GB |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT, un encoder transformer que incorpora codificación posicional rotatoria (RoPE) y mecanismos de atención eficientes, lo que permite procesar secuencias de hasta 8.192 tokens. Sobre el checkpoint base ModernBERT-EN-1B-PT-stage2 se aplica un entrenamiento contrastivo debilmente supervisado: se utilizan 25 subconjuntos del dataset sentence-transformers/embedding-training-data, con aproximadamente 43 millones de pares en total, compartidos por toda la serie MIREI. El pooling es mean pooling y la salida es un vector de 1.792 dimensiones normalizado para similitud coseno.

La receta es idéntica entre los tres modelos de la serie (ModernBERT, Llama-Bi y Sarashina-Bi), lo que permite aislar el efecto de la arquitectura en la calidad del embedding. El trabajo asociado analiza precisamente qué hace fuertes a los embeddings basados en decoder frente a encoder bajo condiciones controladas. No se detalla en la información disponible el número exacto de tokens vistos, la composición interna de cada subconjunto ni si hubo etapas adicionales de refinamiento supervisado.

## Capacidades

- Generación de embeddings de frases en inglés de 1.792 dimensiones para similitud semántica y recuperación.
- Codificación de secuencias largas de hasta 8.192 tokens, adecuada para documentos extensos en tareas de retrieval.
- Extracción de características (feature-extraction) y uso como encoder en pipelines de sentence-transformers.
- Soporte de búsqueda semántica y ranking de documentos mediante similitud coseno.
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face para despliegue como servicio.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Capacidad monolingüe: solo inglés.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar manuales y fragmentos largos de hasta 8.192 tokens y recuperar pasajes relevantes por similitud coseno, aprovechando la ventana extendida de ModernBERT para evitar trocear en exceso.
- Sistemas de preguntas y respuestas sobre base documental (RAG): usar el modelo como retriever denso que codifica consultas y fragmentos en el mismo espacio de 1.792 dimensiones, integrándose con bases vectoriales como FAISS o Qdrant.
- Deduplicación y agrupación de contenido: calcular embeddings de artículos o tickets y agrupar por similitud para detectar duplicados o temas recurrentes en corpus en inglés.
- Clasificación y clustering de textos: emplear los embeddings como características de entrada para clasificadores ligeros o algoritmos de clustering en análisis de opiniones y catalogación.
- Moderación y filtrado semántico: comparar mensajes entrantes contra un conjunto de referencia de contenido prohibido mediante similitud para priorizar revisiones.
- Evaluación de calidad de respuestas: medir la similitud semántica entre respuestas generadas y respuestas de referencia en pipelines de evaluación automática.
- Motor de recomendación de contenido: codificar ítems y perfiles de usuario para generar recomendaciones basadas en similitud textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas como MTEB, MMLU, HumanEval o GSM8K, ni comparaciones numéricas con otros modelos de la serie.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 1.301 millones de parámetros ocupan aproximadamente 2,6 GB de pesos; con activaciones y overhead, se recomienda al menos 6-8 GB de VRAM para lotes moderados y secuencias largas.
- GPU recomendadas: A100 o H100 para despliegue de alto throughput; RTX 4090 o L40S para producción de gama media; RTX 3090/4080 viables para inferencia por lotes.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en bfloat16 o fp16; con cuantización a 8 bits cabría en 6 GB.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (soporte declarado en los tags), endpoints de Hugging Face; el uso de flash-attn 2.7.3 o superior está indicado en los requisitos.
- Latencia y throughput: no disponible; no se publican cifras en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Dimension embedding | Licencia |
|---|---|---|---|---|---|
| Sentence-ModernBERT-EN-1B-PT (este) | ModernBERT | 1.304M | 8.192 | 1.792 | MIT |
| Sentence-Llama-Bi-EN-1B-PT | Llama (bi-encoder) | 1.224M | no disponible | no disponible | no disponible |
| Sentence-Sarashina-Bi-EN-1B-PT | Llama (bi-encoder) | 1.224M | no disponible | no disponible | no disponible |

Los tres modelos comparten la misma receta de entrenamiento debilmente supervisado sobre los mismos 25 subconjuntos (unos 43 millones de pares), por lo que la comparación entre ellos aísla el efecto de la arquitectura. No se dispone de métricas de rendimiento comparativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo monolingüe: solo soporta inglés; su uso con texto en castellano u otros idiomas degradará la calidad de los embeddings.
- No es un modelo generativo: no puede producir texto, responder preguntas directamente ni ejecutar tool calling; solo genera representaciones vectoriales.
- Riesgo de sesgos: al entrenarse sobre datos web débilmente supervisados, puede heredar sesgos presentes en sentence-transformers/embedding-training-data; no se documentan análisis de sesgo.
- Supervisión débil: la calidad en dominios muy especializados (legal, médico, código) no está garantizada ni medida en la model card.
- Dimensión elevada: los vectores de 1.792 dimensiones incrementan el coste de almacenamiento e índice vectorial frente a embeddings de 384 o 768 dimensiones.
- Sin benchmarks publicados: no hay evidencia numérica de rendimiento en MTEB u otros conjuntos, lo que dificulta la comparación objetiva con alternativas.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del dataset de entrenamiento subyacente.
- Requiere versiones específicas de librerías (sentence-transformers 4.1.0 o superior, transformers 4.51.0 o superior), lo que puede complicar entornos con dependencias fijadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-EN-1B-PT
- Modelo base: https://huggingface.co/iamtatsuki05/ModernBERT-EN-1B-PT-stage2
- Colección MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de entrenamiento: https://huggingface.co/datasets/sentence-transformers/embedding-training-data
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Modelo hermano Llama-Bi: https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-EN-1B-PT
- Modelo hermano Sarashina-Bi: https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-EN-1B-PT
- Licencia MIT: https://opensource.org/license/mit/
