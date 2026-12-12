# allenai/specter3-late

## Resumen

SPECTER3-late es un modelo de embeddings de recuperación de información científica y de patentes desarrollado por Ai2 (Allen Institute for AI), sucesor del proyecto SPECTER2/SciRepEval. Se trata de la variante de interacción tardía (multi-vector) de la familia SPECTER3, que comprende cuatro modelos: tres densos de un solo vector (270M, 0.6B y 4B parámetros) y este modelo *late* de 0.6B. Frente a los densos, SPECTER3-late genera un vector por token y compara consulta y documento mediante MaxSim, lo que captura coincidencias locales a nivel de término que la similitud coseno sobre un único vector no puede representar.

El modelo parte de `perplexity-ai/pplx-embed-v2-late-0.6b` (arquitectura Qwen3.5, 12 capas) y se afina sobre tareas de SPECTER-Bench: consultas del asistente de investigación Asta, citas, búsqueda de Semantic Scholar, citas de patentes, PatentMatch, QASPER, enlazado de entidades BELB y desambiguación de autores S2AND. Emplea pérdida contrastiva InfoNCE con 10 negativos duros por ejemplo más negativos en lote, y destilación KL desde el reranker cruzado zerank-2.

Su relevancia es doble: cubre una necesidad específica (búsqueda, recomendación y RAG sobre literatura científica y patentes) que los embedders generalistas cubren peor, y lo hace con licencia Apache 2.0 y un tamaño contenido de 594 millones de parámetros. El contexto de entrenamiento llega a 8.192 tokens, el doble que los modelos densos de la familia, y el modelo está publicado con datos, código y resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bi-encoder de interacción tardía (Qwen3.5, 12 capas); base: perplexity-ai/pplx-embed-v2-late-0.6b |
| Parametros totales | 594.321.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (entrenamiento y uso) |
| Tipos de cuantizacion | no disponible en la model card; pesos en safetensors (tamaño de repo 1,2 GB) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería sentence-transformers) |

## Arquitectura y entrenamiento

SPECTER3-late es un bi-encoder de interacción tardía: cada texto se codifica de forma independiente, lo que permite embeber cada documento una sola vez e indexarlo. La salida no es un vector único, sino un vector L2-normalizado de 128 dimensiones por token (descartando tokens de puntuación). La puntuación consulta-documento se calcula como MaxSim sobre los tokens de la consulta (para cada token de consulta, el mejor coseno contra los tokens del documento), promediado sobre los tokens de consulta (MeanMaxSim). El entrenamiento usa esa misma métrica como objetivo, con temperatura 0,02 y consultas y documentos de hasta 8.192 tokens.

Los datos de entrenamiento provienen de SPECTER-Bench, con texto científico y de patentes recogido de Semantic Scholar, registros de Asta y conjuntos externos, etiquetado adicionalmente por un modelo de ranking público (ModernBERT y zerank-2) y evaluado sobre salidas de GPT-6.1 para obtener etiquetas de mayor calidad. La pérdida es contrastiva InfoNCE con 10 negativos duros por ejemplo más negativos en lote, sobre filas limpias por un filtro de falsos negativos; en la mayoría de tareas el modelo aprende además por destilación KL de las puntuaciones del reranker cruzado zerank-2, entrenando solo sobre filas que el profesor ordena correctamente. Para tareas asimétricas, la consulta se prefija con una instrucción breve en lenguaje natural, y SPECTER3-late enmascara los tokens de esa instrucción fuera de los vectores de la consulta; los documentos y las entradas simétricas no llevan instrucción, de modo que cada artículo se embebe una vez y se reutiliza entre tareas.

## Capacidades

- Generación de embeddings de recuperación para artículos científicos, pasajes, patentes y consultas.
- Representación multi-vector por token (128 dimensiones por token) y puntuación MaxSim/MeanMaxSim para el ranking consulta-documento.
- Búsqueda asimétrica consulta-documento con instrucciones de tarea en lenguaje natural para la consulta, enmascaradas en la salida.
- Similitud simétrica artículo-artículo sin instrucción, reutilizando un único embedding por documento.
- Recuperación de pasajes y documentos para RAG sobre literatura científica y de patentes.
- Búsqueda de artículos relacionados o citantes, y emparejamiento de artículos con revisores.
- Enlazado de entidades (BELB) y desambiguación de autores (S2AND) como tareas de entrenamiento.
- Búsqueda sobre patentes y citas de patentes (PatentMatch).
- No soporta tool calling, agentes, visión ni audio: es un modelo de extracción de características (feature-extraction), no generativo.
- Capacidad multilingüe: no; únicamente inglés.

## Casos de uso

- Búsqueda académica sobre corpus propios: indexar los artículos una sola vez (un embedding multi-vector por documento) y recuperar los más relevantes para una consulta mediante MaxSim; la interacción tardía captura coincidencias término a término que un vector denso único diluye.
- RAG sobre literatura científica y patentes: recuperar pasajes de hasta 8.192 tokens para alimentar un generador de respuestas, con la ventaja de que el contexto de entrenamiento duplica el de los modelos densos de la familia.
- Recomendación de artículos relacionados: usar la similitud simétrica artículo-artículo sin instrucción, reutilizando el embedding ya calculado de cada documento.
- Localización de trabajos citantes o de trabajos previos: consultas del tipo "artículos que citan a X" o "trabajos que introducen la técnica Y", apoyadas en las tareas de citas de SPECTER-Bench.
- Emparejamiento de artículos con revisores: recuperar candidatos por similitud temática entre el envío y el historial de publicaciones de los revisores, una de las tareas incluidas en el entrenamiento.
- Búsqueda en bases de patentes: recuperación de patentes y citas de patentes (PatentMatch) para estudios de novedad o vigilancia tecnológica.
- Desambiguación de autores y enlazado de entidades: agrupar registros del mismo autor o enlazar menciones a entidades del grafo (S2AND, BELB), tareas contempladas en el conjunto de entrenamiento.
- Asistente de investigación (Asta): servir consultas en lenguaje natural (citas textuales, peticiones de artículos, afirmaciones, descripciones abstractivas) contra un índice de publicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia una evaluación sobre SPECTER-Bench y remite al artículo (`https://allenai.org/papers/specter3`) y al informe técnico para los resultados numéricos, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: con 594 millones de parámetros, en fp16 el modelo ocupa aproximadamente 1,2 GB de pesos; el coste real depende del tamaño de lote y de la longitud de las secuencias (hasta 8.192 tokens, con un vector por token en la salida).
- GPU recomendadas: para indexación a gran escala, A100 o H100; para volúmenes moderados, RTX 4090 o RTX 3090 son suficientes.
- Cabe en GPU de consumo: sí, con holgura en cualquier GPU con 8 GB o más de VRAM en fp16, incluso con lotes de secuencias largas.
- Opciones de despliegue: sentence-transformers (librería declarada), con soporte de endpoints compatibles según los tags del repositorio; para servir a escala, un servidor de embeddings sobre PyTorch o un runtime de inferencia compatible con safetensors.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Nota de despliegue: la advertencia sobre atención eager afecta a SPECTER3-small (Gemma 3), no a esta variante.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Salida por texto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPECTER3-late | 0,6B | 8.192 tokens | 1 vector por token, 128 dims (MaxSim) | Apache 2.0 | Hugging Face (allenai) |
| SPECTER3-base | 0,6B | 4.096 tokens | 1 vector, 1.024 dims (Matryoshka 1.024/512/256) | Apache 2.0 | Hugging Face (allenai) |
| SPECTER3-small | 270M | 4.096 tokens | 1 vector, 640 dims (Matryoshka 640/512/256) | Apache 2.0 | Hugging Face (allenai) |
| SPECTER3-large | 4B | 4.096 tokens | 1 vector, 2.560 dims (Matryoshka 2.560/1.024/512/256) | Apache 2.0 | Hugging Face (allenai) |

Frente a los densos de la misma familia, SPECTER3-late ofrece el doble de contexto y una representación más granular a cambio de un índice mayor (un vector de 128 dimensiones por token en lugar de uno por documento) y de una puntuación MaxSim más costosa en la búsqueda. Los densos, en cambio, admiten truncado Matryoshka y binarización con distancia de Hamming para reducir el índice. No se dispone de datos de rendimiento comparativo entre variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado: está pensado para embeber publicaciones y patentes científicas, no como embedder de propósito general; su uso fuera de ese dominio no está respaldado por el entrenamiento.
- Solo inglés: no cubre otros idiomas.
- No es un modelo generativo: no produce texto, no soporta tool calling, agentes, visión ni audio.
- Coste de índice: la representación multi-vector por token multiplica el tamaño del índice frente a un vector por documento, y MaxSim es más caro de puntuar que un coseno.
- Sin Matryoshka: a diferencia de los densos de la familia, no admite truncado de dimensiones ni binarización documentada.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las recuperaciones pueden ser irrelevantes si la consulta cae fuera del dominio científico o de patentes.
- Licencia Apache 2.0, con la indicación de que el modelo está destinado a uso de investigación y educativo conforme a las Responsible Use Guidelines de Ai2; conviene revisar esas directrices antes de un despliegue comercial.
- Sin cifras de benchmarks publicadas en la información disponible: la evaluación cuantitativa debe consultarse en el artículo y el informe técnico antes de adoptarlo en producción.
- El etiquetado del conjunto de entrenamiento depende de modelos (ModernBERT, zerank-2, GPT-6.1), lo que puede introducir sesgos heredados de esos profesores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/specter3-late
- Colección SPECTER3: https://huggingface.co/collections/allenai/specter3
- Artículo: https://allenai.org/papers/specter3
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b
- Base de SPECTER3-small: https://huggingface.co/microsoft/harrier-oss-v1-270m
- Base de SPECTER3-base: https://huggingface.co/microsoft/harrier-oss-v1-0.6b
- Base de SPECTER3-large: https://huggingface.co/Octen/Octen-Embedding-4B
- Directrices de uso responsable de Ai2: https://allenai.org/responsible-use
