# isaxtsystems/isaxt-quiz-embeddings-v5

## Resumen

iSAXT Quiz Embeddings v5 es un codificador de recuperación (retrieval encoder) desarrollado por iSAXT Systems, diseñado específicamente para búsqueda semántica sobre corpus de trivia y cuestionarios. No es un modelo generativo: recibe una pregunta y devuelve un vector de 128 dimensiones que debe compararse contra embeddings previamente almacenados para recuperar la pregunta más cercana y servir su respuesta verificada. Está construido sobre `prajjwal1/bert-tiny`, un transformer BERT de 2 capas y 2 cabezas de atención con dimensión oculta de 128, lo que da un total de 4.385.920 parámetros.

El modelo resuelve un problema muy acotado: dado un sistema de quiz con miles de preguntas conocidas, permite mapear una paráfrasis de una pregunta del usuario a la entrada correcta del corpus sin generar texto ni alucinar respuestas. El entrenamiento se realizó íntegramente en CPU (30,23 minutos) sobre 106.873 tripletas contrastivas construidas a partir de un corpus de 11.172 filas, con un objetivo InfoNCE y temperatura 0,05. Su relevancia actual reside en que es un componente ligero y desplegable en entornos sin GPU, aunque su licencia CC-BY-NC-4.0 restringe el uso comercial.

La versión v5 corrige un problema metodológico de la v4a: se retiraron 265 filas del corpus que filtraban su propia respuesta o eran circulares, lo que hace que las métricas de recuperación sean más bajas pero más fiables. El modelo se distribuye en formato safetensors para transformers y en ONNX (fp32 e INT8 dinámico) para inferencia en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BertModel (2 capas, 2 cabezas de atencion, hidden 128, intermediate 512) |
| Parametros totales | 4.385.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de secuencia) |
| Tipos de cuantizacion | FP32 y INT8 dinamico (ONNX); safetensors en FP32 |
| Idiomas soportados | Ingles (tag `en` en la model card; campo de idiomas no disponible en la ficha de HF) |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | safetensors, ONNX (fp32 con sidecar externo, e INT8 dinamico) |

## Arquitectura y entrenamiento

El modelo es un `BertModel` de 2 capas y 2 cabezas de atención con dimensión oculta de 128 e intermedia de 512, heredada directamente de `prajjwal1/bert-tiny` sin cabeza de proyección adicional. La salida es un vector de 128 dimensiones obtenido mediante mean-pooling sobre la máscara de atención y normalización L2, de modo que la similitud coseno equivale al producto escalar. El objetivo de entrenamiento es InfoNCE contrastivo con temperatura 0,05, con currículum activado, 2 épocas, batch size 8, learning rate 1e-5 con warmup lineal del 10 %, semilla 20260915 y early stopping con paciencia 2 que nunca se disparó. El entrenamiento se ejecutó exclusivamente en CPU durante 30,23 minutos, sin ruta de código para GPU en el trainer.

Los datos de entrenamiento consisten en 106.873 tripletas contrastivas (pregunta + negativos duros) generadas a partir de un corpus de 11.172 filas, de las cuales 11.167 pertenecen al tenant de entrenamiento. La generación se realizó sin llamadas a APIs: cada pregunta se redactó a partir de un pool de hechos locales verificados. El corpus se declara 100 % limpio tras retirar 265 filas que filtraban su propia respuesta o eran circulares (51 en ambas clases), y se aplicó deduplicación exacta, difusa (Dice > 0,95) y semántica (coseno > 0,98). Las filas procedentes de Open Trivia DB conservan licencia CC-BY-SA 4.0 y la procedencia está registrada por fila.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación (pipeline `sentence-similarity`).
- Codificación de preguntas de trivia o paráfrasis en vectores de 128 dimensiones normalizados L2.
- Recuperación del vecino más cercano por similitud coseno sobre un corpus preindexado.
- Inferencia en CPU con soporte ONNX e INT8 dinámico para despliegues ligeros.
- Compatibilidad con Text Embeddings Inference (`text-embeddings-inference`) y endpoints compatibles.
- Soporte de batching en el encoder de `transformers` (el grafo ONNX exportado solo admite batch size 1).
- No genera texto, no responde preguntas directamente, no selecciona opciones A/B/C/D y no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Sistemas de quiz y trivia con corpus conocido: se embeben las preguntas del catálogo y, ante una paráfrasis del usuario, se recupera la pregunta más cercana y se devuelve su respuesta verificada almacenada, evitando cualquier generación.
- Atención al cliente basada en FAQ: indexar preguntas frecuentes y recuperar la respuesta canónica más próxima para preguntas reformuladas, con la ventaja de que la respuesta siempre procede del corpus y no se inventa.
- Enrutamiento de consultas en pipelines RAG: usar el embedding de 128 dimensiones como primer filtro para decidir a qué base de conocimiento dirigir una consulta antes de invocar un modelo mayor.
- Deduplicación semántica de catálogos de preguntas: comparar embeddings para detectar preguntas duplicadas o casi idénticas (el autor reporta deduplicación con umbral coseno > 0,98).
- Despliegue en dispositivos sin GPU: al ser un modelo de 4,4 M de parámetros con variante ONNX INT8, cabe en entornos de CPU modestos, contenedores ligeros o edge.
- Búsqueda de preguntas similares en aplicaciones educativas: sugerir preguntas relacionadas de un banco existente para práctica o generación de tests, siempre dentro del corpus indexado.
- Clasificación y agrupación de preguntas por similitud: usar los vectores para clustering temático de un banco de trivia existente.

## Benchmarks y rendimiento

La información proporcionada menciona que las métricas de v5 son inferiores a las de v4a y "más fiables", y cita un `acc@1 0.9975` de v4a que no debe citarse por estar contaminado, pero el texto se corta antes de presentar los resultados numéricos de v5. No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (4,4 M de parámetros); en la práctica puede ejecutarse en RAM de CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer sirve si se desea, pero el modelo está pensado para CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU; el entrenamiento se realizó íntegramente en CPU en 30,23 minutos.
- Opciones de despliegue: `transformers` (encoder con batching), ONNX Runtime con `CPUExecutionProvider` (INT8 dinámico o FP32, solo batch size 1), Text Embeddings Inference y endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada; el grafo ONNX limita a batch size 1, por lo que el throughput depende de iterar consulta a consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| iSAXT Quiz Embeddings v5 | 4,39 M | 128 tokens | 128 dim | CC-BY-NC-4.0 | Especializado en trivia, entrenado en CPU |
| prajjwal1/bert-tiny (base) | 4,39 M | 512 tokens | 128 dim | Apache-2.0 | Modelo base sin fine-tuning de recuperación |
| all-MiniLM-L6-v2 | ~22,7 M | 256 tokens | 384 dim | Apache-2.0 | Encoder de propósito general, más pesado y con más dimensión |
| bge-small-en-v1.5 | ~33 M | 512 tokens | 384 dim | MIT | Encoder de recuperación generalista con mejor calidad esperada |

La comparación de rendimiento numérico no está disponible en la información proporcionada. Las alternativas generalistas citadas no han sido evaluadas en el mismo corpus de trivia, por lo que no se puede afirmar superioridad o inferioridad sin datos.

## Limitaciones y advertencias

- No es un modelo generativo: no responde preguntas, no elige opciones A/B/C/D y no debe usarse como chat.
- Longitud máxima de secuencia de 128 tokens, insuficiente para preguntas o documentos largos.
- El grafo ONNX exportado falla con batch size mayor que 1 por un `dim_value` literal de 1 en el nodo `LayerNormalization`; es necesario iterar consulta a consulta o usar el encoder de `transformers`.
- Entrenado sobre un corpus de trivia en inglés; el soporte multilingüe no está documentado y el campo de idiomas de la ficha de HF está vacío.
- Riesgo de recuperación incorrecta si la pregunta del usuario no tiene una equivalente suficientemente cercana en el corpus indexado; el sistema debe definir un umbral de similitud y un fallback.
- Licencia CC-BY-NC-4.0: prohíbe el uso comercial; para producción comercial es necesario contactar con el autor o sustituir el modelo.
- El corpus incorpora filas de Open Trivia DB bajo CC-BY-SA 4.0, lo que puede imponer obligaciones de atribución y compartir igual sobre datos derivados.
- Al ser un modelo de 4,4 M de parámetros, su capacidad de representación semántica es limitada frente a encoders de decenas de millones de parámetros.
- Las métricas de la versión anterior (v4a) estaban infladas por filas que filtraban su propia respuesta; no deben usarse como referencia de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/isaxtsystems/isaxt-quiz-embeddings-v5
- Modelo base: https://huggingface.co/prajjwal1/bert-tiny
- Open Trivia DB (fuente de parte del corpus): https://opentdb.com/
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
- ONNX Runtime: https://onnxruntime.ai/
