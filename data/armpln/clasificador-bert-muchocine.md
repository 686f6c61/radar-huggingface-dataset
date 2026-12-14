# armpln/clasificador-bert-muchocine

## Resumen

clasificador-bert-muchocine es un modelo de clasificación de texto obtenido mediante fine-tuning de nlptown/bert-base-multilingual-uncased-sentiment, un BERT multilingüe sin distinción de mayúsculas y minúsculas. Lo publica el usuario armpln en Hugging Face bajo licencia MIT y está pensado para tareas de clasificación sobre textos de reseñas, presumiblemente del dominio de Muchocine (un conocido corpus español de críticas de cine). El modelo resuelve el problema de asignar una etiqueta categórica o de sentimiento a fragmentos de texto en castellano.

Arquitectura transformer encoder de tipo BERT con 167.360.261 parámetros totales, derivada de un checkpoint multilingüe preentrenado y posteriormente ajustada de forma supervisada. El entrenamiento se realizó con el Trainer de Hugging Face durante 3 épocas, con un learning rate de 5e-05, batch size de 64 y el optimizador AdamW fused, alcanzando una accuracy de 0,9979 y una pérdida de validación de 0,0166 sobre el conjunto de evaluación.

Es relevante ahora por su carácter de ejemplo práctico de fine-tuning ligero sobre un modelo base multilingüe consolidado, con un tamaño manejable (0,7 GB en el repositorio) que permite desplegarlo en infraestructura modesta. No obstante, la model card está generada automáticamente y carece de documentación sobre el dataset, los idiomas y los usos previstos, lo que limita su trazabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base, multilingüe, uncased) |
| Parametros totales | 167.360.261 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT admite 512 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base es multilingüe, pero la model card no lo declara) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning supervisado de nlptown/bert-base-multilingual-uncased-sentiment, que a su vez es un BERT base multilingüe adaptado a análisis de sentimiento. La arquitectura es un transformer encoder bidireccional con tokenización WordPiece sin distinción de mayúsculas. El fine-tuning se realizó con la librería Transformers 5.27.1, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3.

Los hiperparámetros documentados son: learning rate 5e-05, batch size de entrenamiento y evaluación de 64, semilla 42, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler linear y 3 épocas completas (1962 pasos totales). La evolución de la pérdida de validación (0,0783 en época 1, 0,0246 en época 2, 0,0166 en época 3) y de la accuracy (0,9775, 0,9959, 0,9979) sugiere convergencia rápida. No se documenta el dataset de entrenamiento, la composición de los datos ni si hubo técnicas de RLHF o DPO, algo esperable en un modelo de clasificación.

## Capacidades

- Clasificación de texto: asignación de etiquetas a fragmentos de texto, presumiblemente relacionadas con reseñas cinematográficas.
- Análisis de sentimiento: heredado del modelo base nlptown/bert-base-multilingual-uncased-sentiment, orientado a puntuaciones de 1 a 5 estrellas.
- Procesamiento multilingüe: el checkpoint base es multilingüe, aunque la model card no declara idiomas específicos para este fine-tuning.
- Inferencia por lotes: compatible con pipelines de transformers y con text-embeddings-inference y endpoints compatibles según los tags del Hub.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Clasificación de reseñas de cine: el modelo puede etiquetar críticas de películas en castellano con una categoría de sentimiento o puntuación, aprovechando el fine-tuning sobre el dominio de Muchocine y su accuracy de validación de 0,9979.
- Moderación de comentarios en plataformas de contenido: filtrado automático de reseñas negativas o tóxicas en foros y webs de críticas, con inferencia por lotes y bajo coste computacional.
- Enrutamiento de feedback de usuarios: clasificación de opiniones entrantes para dirigirlas a los equipos adecuados (soporte, producto, marketing) según su polaridad.
- Análisis de opinión agregada: procesamiento masivo de reseñas para generar métricas de satisfacción por película, plataforma o período temporal.
- Etiquetado de datasets: uso del modelo como anotador automático para preetiquetar corpus de reseñas antes de una revisión humana, reduciendo el coste de anotación.
- Prototipado rápido de clasificadores de texto: al ser un BERT base de 167 millones de parámetros y 0,7 GB, sirve como punto de partida para fine-tunings adicionales en dominios afines con recursos limitados.
- Integración en pipelines de NLP: despliegue mediante transformers o text-embeddings-inference para clasificar textos en tiempo real en servicios web.

## Benchmarks y rendimiento

La model card declara los siguientes resultados sobre el conjunto de evaluación durante el entrenamiento. El model-index no incluye resultados adicionales.

| Metrica | Epoca 1 (step 654) | Epoca 2 (step 1308) | Epoca 3 (step 1962) |
|---|---|---|---|
| Training loss | 0,5142 | 0,0953 | 0,0287 |
| Validation loss | 0,0783 | 0,0246 | 0,0166 |
| Accuracy | 0,9775 | 0,9959 | 0,9979 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1,5 GB en precisión completa (fp32) para los 167 millones de parámetros; en fp16 alrededor de 0,4-0,7 GB; en cuantización de 8 bits en torno a 0,2-0,4 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas consumer como GTX 1650, RTX 3050, RTX 4060 o superiores son suficientes. Para lotes grandes, A100 o H100 no son necesarias pero aceleran el throughput.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU dedicada moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (pipeline de text-classification), text-embeddings-inference, endpoints compatibles del Hub, y exportación a ONNX o cuantización con herramientas estándar (no documentadas por el autor).
- Latencia y throughput: no disponibles. Por el tamaño del modelo, se espera latencia de milisegundos por muestra en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| clasificador-bert-muchocine | 167,4 M | no disponible | MIT | Fine-tuning sobre Muchocine, accuracy de validación 0,9979 |
| nlptown/bert-base-multilingual-uncased-sentiment | 167,4 M | 512 tokens | MIT | Modelo base; sentimiento multilingüe de 1 a 5 estrellas |
| BERT-base-multilingual-cased (Google) | 177,9 M | 512 tokens | Apache 2.0 | Checkpoint multilingüe original, sin fine-tuning de sentimiento |
| RoBERTa-base (fairseq) | 124,6 M | 512 tokens | MIT | Alternativa encoder monolingüe en inglés, no directamente comparable en castellano |

La comparación con alternativas específicas de clasificación de reseñas en castellano no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el dataset de entrenamiento, los idiomas ni los usos previstos, lo que impide evaluar su generalización fuera del dominio de Muchocine.
- La accuracy de 0,9979 corresponde al conjunto de evaluación del propio entrenamiento; no hay validación en conjuntos externos, por lo que puede reflejar sobreajuste al dominio.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador), pero sí de clasificaciones erróneas en textos fuera de distribución o con ironía y sarcasmo.
- No se declaran sesgos conocidos; al derivar de un modelo multilingüe preentrenado, puede heredar sesgos de género, origen o ideología presentes en los datos de preentrenamiento.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni documentación sobre el rendimiento en producción.
- Limitación de contexto: el modelo base BERT admite 512 tokens; textos más largos deben truncarse o dividirse, aunque este dato no se confirma en la model card.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso; su uso está restringido a clasificación.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026 según los metadatos, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/armpln/clasificador-bert-muchocine
- Modelo base: https://huggingface.co/nlptown/bert-base-multilingual-uncased-sentiment
- Documentación de Transformers: https://huggingface.co/docs/transformers
- Documentación de text-embeddings-inference: https://huggingface.co/docs/text-embeddings-inference
