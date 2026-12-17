# Hamusssss12/indobertweet-sentiment-onnx-quantized

## Resumen

IndoBERTweet Indonesian Sentiment Analysis (ONNX, INT8) es una conversión a formato ONNX con cuantización dinámica INT8 del modelo `Aardiiiiy/indobertweet-base-Indonesian-sentiment-analysis`, publicado por el usuario Hamusssss12. Se trata de un clasificador de sentimiento en indonesio basado en la arquitectura BERT (IndoBERTweet, un BERT preentrenado sobre textos de Twitter en indonesio) con tres clases de salida: negativo, neutro y positivo. El modelo original deriva de IndoBERTweet base, un transformer encoder de aproximadamente 124 millones de parámetros.

El objetivo de esta versión es el despliegue ligero en producción: al exportarse a ONNX y cuantizarse a INT8 con `QUInt8`, el modelo se ejecuta con ONNX Runtime y la librería `tokenizers` sin necesidad de PyTorch ni de la librería `transformers`, lo que reduce el peso del repositorio a unos 0,1 GB y permite inferencia en CPU. Está pensado para aplicaciones de monitorización y scraping de opiniones en redes sociales, según indica el propio autor en la model card.

Su relevancia radica en que ofrece una alternativa de bajo coste computacional para análisis de sentimiento en indonesio en entornos con recursos limitados, manteniendo la licencia MIT del modelo base y una interfaz de inferencia sencilla (entradas `input_ids` y `attention_mask`, salida `logits` de tres clases).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (IndoBERTweet base, transformer encoder) |
| Parametros totales | no disponible (el modelo base IndoBERTweet base tiene del orden de 124 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncado recomendado en la model card) |
| Tipos de cuantizacion | INT8 dinamica (QUInt8) sobre ONNX |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias basado en IndoBERTweet, una variante de BERT preentrenada específicamente sobre corpus de Twitter en indonesio. La arquitectura es un transformer encoder con atención bidireccional completa, y la cabeza de clasificación produce tres logits correspondientes a las clases Negative (0), Neutral (1) y Positive (2). Esta versión concreta no ha sido reentrenada: es una conversión del checkpoint `Aardiiiiy/indobertweet-base-Indonesian-sentiment-analysis` a ONNX con cuantización dinámica INT8, de modo que los datos de entrenamiento y el proceso de ajuste fino (fine-tuning) son los del modelo base, no detallados en la información disponible.

La innovación técnica de esta ficha es el pipeline de optimización para despliegue: exportación a ONNX con entradas dinámicas (`input_ids` y `attention_mask` en int64, con batch y longitud de secuencia variables) y cuantización dinámica a INT8 (`QUInt8`). Esto permite ejecutar el modelo con ONNX Runtime usando únicamente el proveedor de CPU (`CPUExecutionProvider`) y la librería `tokenizers`, eliminando la dependencia de PyTorch y `transformers`. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Clasificación de sentimiento en indonesio en tres clases: negativo, neutro y positivo.
- Procesamiento de texto de hasta 128 tokens por muestra, con truncado configurable mediante `tokenizers`.
- Inferencia con batch y longitud de secuencia dinámicos (según la model card).
- Ejecución en CPU mediante ONNX Runtime, sin requerir PyTorch ni `transformers`.
- Compatibilidad declarada con Text Embeddings Inference y endpoints compatibles (según los tags del repositorio).
- No soporta generación de texto, razonamiento multi-paso, tool calling, agentes, visión ni audio: es un modelo exclusivamente de clasificación.

## Casos de uso

- Monitorización de redes sociales: el modelo clasifica tuits y comentarios en indonesio como positivos, neutros o negativos, integrándose en pipelines de scraping para detectar crisis de reputación o picos de quejas en tiempo real.
- Análisis de opiniones de productos: en comercio electrónico, se puede procesar en lote el texto de reseñas de usuarios indonesios para agregar métricas de satisfacción por producto o categoría.
- Atención al cliente automatizada: como componente de enrutamiento, clasifica los mensajes entrantes de usuarios indonesios para priorizar los negativos hacia agentes humanos y desviar los neutros a respuestas automáticas.
- Análisis de encuestas abiertas: procesa respuestas de texto libre en indonesio (NPS, estudios de mercado) y las agrupa por polaridad sin necesidad de revisión manual.
- Moderación de contenido: detecta comentarios con carga negativa en foros o plataformas comunitarias para su revisión, aprovechando la inferencia en CPU para desplegar en servidores sin GPU.
- Investigación en ciencias sociales: análisis de corpus de Twitter en indonesio para estudios de opinión pública, con la ventaja de que el formato ONNX permite ejecutar el modelo en portátiles y entornos sin acelerador.
- Despliegue en dispositivos de borde: al pesar unos 0,1 GB en INT8 y ejecutarse con ONNX Runtime en CPU, es adecuado para aplicaciones locales o contenedores ligeros con presupuesto de memoria reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en GPU; el modelo está pensado para ejecución en CPU con ONNX Runtime. El repositorio ocupa aproximadamente 0,1 GB en disco con la cuantización INT8.
- GPU recomendadas: no disponibles ni necesarias; el proveedor documentado es `CPUExecutionProvider`.
- Cabe en cualquier equipo consumer: al ser un BERT base cuantizado a INT8, puede ejecutarse en CPU de portátiles y servidores modestos, así como en GPUs de gama baja si se usa un proveedor CUDA de ONNX Runtime (no documentado en la model card).
- Opciones de despliegue: ONNX Runtime (documentado), `tokenizers` para el preprocesado; los tags indican compatibilidad con Text Embeddings Inference y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Hamusssss12/indobertweet-sentiment-onnx-quantized | no disponible (base IndoBERTweet base, ~124 M no confirmado) | 128 tokens | Clasificación de sentimiento (3 clases, indonesio) | MIT | ONNX INT8 |
| Aardiiiiy/indobertweet-base-Indonesian-sentiment-analysis | no disponible | no disponible | Clasificación de sentimiento (3 clases, indonesio) | MIT | PyTorch/safetensors (no confirmado) |
| IndoBERTweet base (modelo preentrenado) | ~124 M (no confirmado en la informacion) | 512 tokens típico en BERT base (no confirmado) | Preentrenamiento de lenguaje enmascarado (indonesio) | no disponible | no disponible |

La comparativa se limita a los modelos referenciados en la información disponible; no se han encontrado otros clasificadores de sentimiento en indonesio en los datos proporcionados.

## Limitaciones y advertencias

- El modelo está entrenado y orientado exclusivamente al indonesio; el rendimiento en otros idiomas no está garantizado.
- La longitud de contexto práctica es de 128 tokens según la model card; textos más largos se truncan, lo que puede perder información relevante en documentos extensos.
- Al derivar de un modelo preentrenado en Twitter, puede heredar sesgos del dominio (lenguaje informal, jerga, temas virales) y mostrar menor precisión en registros formales o técnicos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en textos ambiguos, sarcásticos o con negación compleja, habitual en redes sociales.
- La cuantización INT8 dinámica puede introducir una ligera degradación de precisión frente al modelo original en PyTorch; no se han publicado métricas comparativas en la información disponible.
- La licencia MIT permite uso comercial, pero se recomienda verificar la licencia y las condiciones del modelo base `Aardiiiiy/indobertweet-base-Indonesian-sentiment-analysis` antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de validación comunitaria ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/Hamusssss12/indobertweet-sentiment-onnx-quantized
- Modelo base: https://huggingface.co/Aardiiiiy/indobertweet-base-Indonesian-sentiment-analysis
