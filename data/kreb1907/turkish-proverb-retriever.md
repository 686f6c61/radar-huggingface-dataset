# Kreb1907/turkish-proverb-retriever

## Resumen

Turkish-proverb-retriever es un modelo de embeddings de frases especializado en la recuperación semántica de refranes (atasözü) y expresiones idiomáticas (deyim) turcas a partir de la descripción de una situación cotidiana. Lo desarrolla el usuario Kreb1907 y se construye mediante fine-tuning del modelo emrecan/bert-base-turkish-cased-mean-nli-stsb-tr, un BERTurk entrenado con datos NLI/STS en turco. El modelo resuelve un problema concreto: los embedding genéricos fallan al emparejar lenguaje figurado, porque los refranes dicen una cosa y significan otra, y los modelos multilingües tienden a emparejar por palabras superficiales.

Arquitectónicamente es un transformer BERT base (110,6 millones de parámetros, embeddings de 768 dimensiones) adaptado con SentenceTransformers. Proyecta cada texto a un espacio vectorial donde una descripción de situación queda próxima a la expresión figurada que la describe, permitiendo búsqueda semántica mediante similitud coseno sobre un corpus fijo de 250 expresiones.

Su relevancia actual reside en la demostración de que un fine-tuning pequeño y ligero (400 pares, unos 3 minutos en CPU) puede superar ampliamente a modelos multilingües mucho mayores en una tarea culturalmente específica: un +66 % de mejora relativa en Acc@1 frente a su modelo base y un +67 % en refranes nunca vistos durante el entrenamiento. La inclusión de pesos ONNX cuantizados (int8, 111 MB) permite ejecutarlo en el navegador con transformers.js sin pérdida de precisión en el benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT base (encoder), adaptado con SentenceTransformers |
| Parametros totales | 110.617.344 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (BERT base, típicamente 512 tokens) |
| Tipos de cuantizacion | ONNX fp32 y ONNX int8 (q8) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo parte de emrecan/bert-base-turkish-cased-mean-nli-stsb-tr, un BERTurk entrenado con datos de inferencia de lenguaje natural y similitud semántica en turco. Sobre esa base se aplica un fine-tuning con SentenceTransformers usando pooling de media y normalización de embeddings, produciendo vectores de 768 dimensiones comparables por similitud coseno.

El entrenamiento utiliza 400 pares (situación, refrán con su significado), correspondientes a 200 refranes e idioms con dos situaciones cada uno. La función de pérdida es MultipleNegativesRankingLoss con negativos en el propio lote (in-batch negatives), y se emplea un muestreador NO_DUPLICATES para garantizar que las dos situaciones de un mismo refrán nunca compartan lote, evitando falsos negativos. Se entrenaron 5 épocas con learning rate 2e-5, batch de 32 y un 10 % de warmup, todo ello en CPU en aproximadamente 3 minutos. Además, 50 refranes e idioms se reservaron por completo (estratificados por tipo) para medir la generalización a expresiones nunca vistas.

## Capacidades

- Generación de embeddings de frases en turco para búsqueda semántica y similitud textual.
- Recuperación de refranes e idioms a partir de descripciones de situaciones cotidianas (tarea situation → proverb retrieval).
- Manejo de lenguaje figurado: empareja por significado y no por coincidencia léxica superficial.
- Generalización a expresiones no vistas durante el entrenamiento (Acc@1 de 0,367 en el subconjunto unseen).
- Extracción de características (feature-extraction) mediante pooling de media y normalización.
- Ejecución en navegador mediante transformers.js con pesos ONNX int8.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- Capacidades multilingües: no disponibles (modelo monolingüe en turco).

## Casos de uso

- Búsqueda semántica de refranes en aplicaciones educativas: el usuario describe una situación y el sistema devuelve el top-5 de expresiones candidatas, aprovechando el Recall@5 de 0,697 para ofrecer sugerencias relevantes.
- Asistentes de escritura en turco: sugerir un refrán o idiom adecuado al contexto de un párrafo para enriquecer el texto, usando la similitud coseno sobre el corpus de 250 expresiones.
- Aplicaciones de aprendizaje de idiomas: dado un escenario en turco, mostrar la expresión figurada correspondiente y su significado, con el modelo como motor de recuperación.
- Chatbots y agentes conversacionales en turco: enriquecer respuestas con expresiones culturalmente apropiadas recuperando el refrán más cercano a la situación descrita por el usuario.
- Herramientas de traducción asistida: al traducir del turco, identificar la expresión figurada empleada y ofrecer su significado en inglés (el dataset incluye significados TR/EN).
- Demos web sin backend: desplegar el modelo int8 (111 MB) en el navegador con transformers.js para una aplicación de "encuentra el refrán" completamente client-side.
- Análisis de corpus y humanidades digitales: indexar textos turcos y detectar qué refranes o idioms resuenan con cada pasaje mediante búsqueda vectorial.

## Benchmarks y rendimiento

Tarea: dada una situación, ordenar los 250 refranes/idioms (cada uno representado como texto más su significado en turco). Conjunto de test: 350 situaciones reservadas del dataset turkish-proverb-situations. El subconjunto "seen" contiene 200 consultas cuyo refrán apareció en entrenamiento; "unseen" contiene 150 consultas cuyo refrán nunca se vio.

| Modelo | Acc@1 | Recall@5 | MRR@10 | Acc@1 (seen) | Acc@1 (unseen) |
|---|---|---|---|---|---|
| intfloat/multilingual-e5-small | 0,129 | 0,289 | 0,197 | 0,140 | 0,113 |
| paraphrase-multilingual-MiniLM-L12-v2 | 0,163 | 0,351 | 0,247 | 0,180 | 0,140 |
| intfloat/multilingual-e5-base | 0,189 | 0,397 | 0,276 | 0,205 | 0,167 |
| paraphrase-multilingual-mpnet-base-v2 | 0,234 | 0,460 | 0,330 | 0,260 | 0,200 |
| paraphrase-multilingual-mpnet-base-v2 fine-tuned con los mismos datos | 0,383 | 0,663 | 0,504 | 0,430 | 0,320 |
| emrecan/bert-base-turkish-cased-mean-nli-stsb-tr (base) | 0,269 | 0,477 | 0,361 | 0,305 | 0,220 |
| turkish-proverb-retriever (este modelo) | 0,446 | 0,697 | 0,560 | 0,505 | 0,367 |

Los resultados son declarados por el autor y no están verificados de forma independiente. El modelo supera a su base en un 66 % relativo de Acc@1 y en un 67 % en refranes nunca vistos. La versión ONNX int8 obtiene el mismo Acc@1 (0,446) que la fp32.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (modelo de 110,6 M de parámetros); unos 111 MB con ONNX int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no requiere A100 ni H100. Funciona correctamente en CPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, GTX 1650, etc.) e incluso en dispositivos de gama baja.
- Opciones de despliegue: sentence-transformers, transformers.js (navegador), text-embeddings-inference, ONNX Runtime, Hugging Face Endpoints.
- Latencia y throughput: no disponibles de forma oficial; el entrenamiento completo en CPU tardó unos 3 minutos, lo que indica una carga computacional muy baja. La inferencia sobre 250 documentos es prácticamente instantánea en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Acc@1 (esta tarea) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| turkish-proverb-retriever | 110,6 M | no disponible | 0,446 | Apache 2.0 | Hugging Face, ONNX |
| emrecan/bert-base-turkish-cased-mean-nli-stsb-tr | 110,6 M (BERT base) | no disponible | 0,269 | no disponible en la información | Hugging Face |
| paraphrase-multilingual-mpnet-base-v2 | no disponible en la información | no disponible | 0,234 | no disponible en la información | Hugging Face |
| intfloat/multilingual-e5-base | no disponible en la información | no disponible | 0,189 | no disponible en la información | Hugging Face |

La comparación se limita a la tarea específica de recuperación de refranes turcos; los modelos multilingües genéricos no están optimizados para lenguaje figurado y obtienen resultados notablemente inferiores.

## Limitaciones y advertencias

- El corpus cubre solo 250 expresiones conocidas; refranes raros o regionales no están incluidos.
- Las situaciones de entrenamiento fueron escritas por un único autor, por lo que la diversidad de formulaciones es limitada y puede haber sesgo de estilo.
- El modelo está pensado para ordenar una lista fija de expresiones; debe tratarse el top-5 como sugerencias, ya que muchas situaciones encajan con más de un refrán.
- Riesgo de alucinación bajo en sentido estricto (es un modelo de embeddings, no generativo), pero puede devolver coincidencias poco adecuadas si la situación se aleja del dominio de entrenamiento.
- Modelo monolingüe en turco: no soporta consultas en otros idiomas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, los resultados del benchmark son declarados por el autor y no han sido verificados de forma independiente.
- El tamaño reducido del conjunto de entrenamiento (400 pares) limita la cobertura semántica frente a dominios muy especializados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kreb1907/turkish-proverb-retriever
- Modelo base: https://huggingface.co/emrecan/bert-base-turkish-cased-mean-nli-stsb-tr
- Dataset de refranes e idioms: https://huggingface.co/datasets/Kreb1907/turkish-proverbs-idioms
- Dataset de situaciones: https://huggingface.co/datasets/Kreb1907/turkish-proverb-situations
- Demo en vivo: https://huggingface.co/spaces/Kreb1907/atasozu-bulucu
