# Mozilla/en-fr-embedding-distilled

## Resumen

Mozilla/en-fr-embedding-distilled es un modelo de embeddings de frases (sentence embeddings) bilingüe inglés-francés desarrollado por Mozilla para su uso en el navegador Firefox y en aplicaciones en dispositivo. Se deriva de intfloat/multilingual-e5-small mediante poda de vocabulario a un conjunto conjunto de 24.000 tokens inglés+francés y destilación de conocimiento desde Snowflake/snowflake-arctic-embed-m-v2.0. Produce vectores de 256 dimensiones en un espacio compartido entre ambos idiomas, de modo que una consulta en inglés puede recuperar texto en francés y viceversa.

El modelo resuelve el problema de la recuperación semántica multilingüe de bajo coste: con solo 30,7 millones de parámetros y 31,6 MB en formato ONNX int8, ofrece una calidad de recuperación claramente superior a multilingual-e5-small en tareas de memoria y recuperación cruzada, a una fracción del tamaño. Está pensado para ejecutarse en el propio dispositivo (transformers.js, onnxruntime) sin infraestructura de servidor.

Es relevante ahora porque ejemplifica la tendencia de modelos de embeddings compactos y destilados para funciones de navegador (memoria, historial, agrupación de pestañas) y para despliegues en el borde con requisitos estrictos de latencia y privacidad. La licencia MIT facilita su integración comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (base: intfloat/multilingual-e5-small), con proyección 384→256 y pooling |
| Parámetros totales | 30.707.712 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 dinámica por canal (q8, ONNX), fp32 (ONNX y safetensors) |
| Idiomas soportados | inglés (en), francés (fr) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch/sentence-transformers), ONNX (fp32 y q8) |
| Dimensión de embedding | 256 |
| Tamaño del repositorio | 0,3 GB |
| Tamaño q8 ONNX | 31,6 MB |
| Tamaño fp32 ONNX | 123 MB |
| Vocabulario | 24.000 tokens (conjunto inglés+francés podado) |
| Prefijos | `query: ` para consultas; documentos sin prefijo |

## Arquitectura y entrenamiento

El modelo parte de intfloat/multilingual-e5-small, un transformer tipo BERT, y aplica dos transformaciones principales. Primero, poda el vocabulario original multilingüe a un conjunto conjunto de 24.000 tokens que cubre inglés y francés, lo que reduce el tamaño del embedding de tokens y del modelo. Segundo, incorpora una proyección de 384 a 256 dimensiones aplicada por token dentro de los grafos ONNX, de modo que la operación estándar de mean pooling seguida de normalización L2 produce directamente el embedding final.

El entrenamiento se basa en destilación desde Snowflake/snowflake-arctic-embed-m-v2.0 (311 MB en q8), un modelo profesor de mayor tamaño. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, aunque sí indica que se eliminaron del conjunto de evaluación los elementos que solapaban con el texto de entrenamiento del estudiante. No se especifica si hubo RLHF o DPO, algo poco habitual en modelos de embeddings. La cuantización int8 por canal mantiene una similitud coseno de al menos 0,999 respecto a fp32 en textos de prueba, según el autor.

## Capacidades

- Generación de embeddings de frases de 256 dimensiones para similitud semántica y recuperación.
- Espacio de embeddings compartido inglés-francés: recuperación cruzada EN→FR y FR→EN.
- Recuperación de memoria por consulta (memory retrieval) en ambos idiomas.
- Recuperación sobre FAQ web y corpus tipo MIRACL.
- Clasificación de intenciones mediante linear probe (evaluado en MASSIVE).
- Recuperación de bitexto FR→EN entre enunciados paralelos.
- Agrupación (clustering) de pestañas por similitud coseno con enlace promedio.
- Ejecución en dispositivo mediante transformers.js y onnxruntime.
- Soporte de prefijos documentados: `query: ` para consultas, documentos sin prefijo.
- No soporta tool calling, agentes ni generación de texto: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en el navegador: indexar el historial y las páginas visitadas y recuperar resultados por significado en lugar de por coincidencia exacta de palabras, con el modelo ejecutándose localmente vía transformers.js y sin enviar datos a servidores.
- Función de memorias de Firefox: almacenar resúmenes y recuperar los más relevantes para una consulta del usuario mediante similitud coseno; el modelo logra nDCG@5 de 0,946 en inglés y 0,957 en francés en el benchmark interno de Mozilla.
- Agrupación automática de pestañas: calcular embeddings de los títulos de las pestañas y agruparlas por similitud con clustering de enlace promedio; adecuado por su bajo coste y su latencia reducida en dispositivo.
- Recuperación bilingüe en soporte técnico: permitir que una consulta en inglés recupere documentación en francés (y viceversa) en bases de conocimiento o centros de ayuda, gracias al espacio compartido EN→FR y FR→EN.
- Deduplicación y clustering de contenido multilingüe: agrupar artículos, tickets o mensajes en inglés y francés por similitud semántica en pipelines de procesamiento de datos.
- Clasificación de intenciones en asistentes: usar los embeddings como entrada a un clasificador lineal ligero para enrutar consultas de usuario en aplicaciones de chat o atención al cliente bilingües.
- Filtrado de candidatos en sistemas RAG de borde: primera etapa de recuperación de bajo coste en dispositivos con recursos limitados, antes de un reranking más pesado en servidor.

## Benchmarks y rendimiento

Resultados en q8 ONNX con el pipeline de evaluación del autor, nDCG@5 salvo indicación. En negrita, el mejor entre los modelos distintos de la familia profesora (arctic), que es la referencia.

| Modelo | Tamaño q8 | Memory EN | Memory FR | EN→FR | FR→EN | WebFAQ en | WebFAQ fr | MIRACL en | MIRACL fr | MASSIVE en/fr | bitext FR→EN |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Este modelo | 31,6 MB | **0,832** | **0,784** | **0,800** | **0,808** | **0,886** | **0,815** | 0,396 | 0,386 | 0,829 / **0,824** | **0,813** |
| snowflake-arctic-embed-m-v2.0 (profesor) | 310,9 MB | 0,868 | 0,820 | 0,830 | 0,854 | 0,940 | 0,885 | 0,520 | 0,494 | 0,858 / 0,842 | 0,843 |
| multilingual-e5-small | 118,3 MB | 0,779 | 0,612 | 0,615 | 0,654 | 0,882 | 0,750 | **0,422** | **0,404** | 0,803 / 0,769 | 0,774 |
| granite-embedding-97m-multilingual-r2 | 98,2 MB | 0,778 | 0,725 | 0,716 | 0,760 | 0,862 | 0,790 | 0,354 | 0,340 | 0,785 / 0,730 | 0,670 |
| all-MiniLM-L6-v2 | 23,0 MB | 0,804 | 0,565 | 0,631 | 0,610 | 0,883 | 0,447 | 0,258 | 0,100 | **0,850** / 0,724 | 0,229 |

Benchmark de funciones de Firefox (en-US y fr-FR), nDCG@5 y ARI para agrupación de pestañas:

| Modelo | Locale | Memories | History (matched) | History (public) | Tab grouping ARI (umbral) |
|---|---|---|---|---|---|
| Este modelo | en-US | 0,946 | 0,757 | 0,966 | 0,463 (0,5) |
| snowflake-arctic-embed-m-v2.0 | en-US | 0,978 | 0,881 | 0,980 | 0,695 (0,4) |
| multilingual-e5-small | en-US | **0,985** | **0,854** | 0,944 | 0,634 (0,17) |
| granite-embedding-97m-multilingual-r2 | en-US | 0,937 | 0,812 | **0,980** | 0,628 (0,26) |
| all-MiniLM-L6-v2 | en-US | 0,958 | 0,824 | 0,910 | **0,635** (0,775) |
| Este modelo | fr-FR | **0,957** | 0,723 | **0,941** | 0,610 (0,65) |
| snowflake-arctic-embed-m-v2.0 | fr-FR | 0,965 | 0,888 | 0,980 | 0,724 (0,5) |
| multilingual-e5-small | fr-FR | 0,935 | **0,827** | 0,924 | 0,572 (0,18) |
| granite-embedding-97m-multilingual-r2 | fr-FR | 0,921 | 0,817 | 0,916 | **0,611** (0,25) |
| all-MiniLM-L6-v2 | fr-FR | 0,904 | no disponible | no disponible | no disponible |

Referencias solo de investigación (licencias no comerciales o no declaradas): SciFact — este modelo 0,540, e5-small 0,765, arctic 0,767; SyntecRetrieval — este modelo 0,798, e5-small 0,713, arctic 0,905. Ambas son muestras de 100 consultas.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en q8 para inferencia por lotes pequeños; el modelo q8 ocupa 31,6 MB en disco y el fp32 123 MB.
- Cabe holgadamente en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU moderna; también funciona en CPU.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir por lotes; RTX 4090 sobrada para uso interactivo.
- Despliegue en dispositivo: transformers.js y onnxruntime con el archivo `onnx/model_quantized.onnx`.
- Despliegue en servidor: sentence-transformers (PyTorch) o Text Embeddings Inference (el tag `text-embeddings-inference` y `endpoints_compatible` indica compatibilidad con Hugging Face Inference Endpoints).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dimensión | Tamaño q8 | Idiomas | Licencia | Memory EN/FR |
|---|---|---|---|---|---|---|---|
| Mozilla/en-fr-embedding-distilled | 30,7 M | no disponible | 256 | 31,6 MB | en, fr | MIT | 0,832 / 0,784 |
| multilingual-e5-small | no disponible | no disponible | 384 | 118,3 MB | multilingüe | MIT | 0,779 / 0,612 |
| granite-embedding-97m-multilingual-r2 | 97 M (aprox.) | no disponible | no disponible | 98,2 MB | multilingüe | no disponible | 0,778 / 0,725 |
| all-MiniLM-L6-v2 | no disponible | no disponible | 384 | 23,0 MB | inglés | Apache 2.0 | 0,804 / 0,565 |

Frente a multilingual-e5-small, este modelo mejora la recuperación de memoria en francés (0,784 frente a 0,612) y la recuperación cruzada EN→FR y FR→EN (0,800/0,808 frente a 0,615/0,654) con un tamaño cuatro veces menor en q8. Frente a all-MiniLM-L6-v2, es superior en francés y en recuperación cruzada, aunque MiniLM obtiene mejor ARI en agrupación de pestañas en inglés. Frente al profesor arctic-embed-m-v2.0, queda por debajo en todas las métricas, como es esperable en un modelo destilado diez veces menor.

## Limitaciones y advertencias

- Solo cubre inglés y francés; no está pensado para otros idiomas pese a derivar de un modelo multilingüe.
- Los resultados en MIRACL son inferiores a e5-small y arctic (0,396/0,386), en parte porque estos últimos se ajustaron sobre el split de entrenamiento de MIRACL.
- El rendimiento en agrupación de pestañas en inglés (ARI 0,463) es notablemente inferior al de los competidores; el umbral óptimo de distancia es específico del modelo y no es transferible.
- Los conjuntos de evaluación de funciones de Firefox son pequeños (12-44 casos), por lo que diferencias inferiores a 0,05 son ruido.
- Riesgo de alucinación no aplica directamente (no genera texto), pero la recuperación puede devolver resultados semánticamente próximos pero incorrectos en dominios especializados.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Licencia MIT: permite uso comercial, pero conviene verificar las licencias de los datos de evaluación citados (SciFact CC BY-NC, MIRACL CC BY-SA) si se reutilizan.
- La model card advierte de que versiones anteriores usaban un archivo q8 por tensor y evaluaban e5-small sin sus prefijos, lo que infravaloraba al competidor; conviene usar la versión actual.
- Es necesario respetar los prefijos (`query: ` para consultas, documentos sin prefijo) para obtener el rendimiento declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mozilla/en-fr-embedding-distilled
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Profesor (destilación): https://huggingface.co/Snowflake/snowflake-arctic-embed-m-v2.0
- Modelo hermano alemán-inglés: https://huggingface.co/Mozilla/moz-embeddings-de-en
- Dataset de evaluación de funciones de Firefox: https://huggingface.co/datasets/Mozilla/multilingual-embedding-evals
- Dataset WebFAQRetrieval: https://huggingface.co/datasets/mteb/WebFAQRetrieval
