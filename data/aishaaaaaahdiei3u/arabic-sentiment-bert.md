# Aishaaaaaahdiei3u/arabic-sentiment-bert

## Resumen

Arabic-sentiment-bert es un modelo de clasificación de texto en árabe desarrollado por el usuario de Hugging Face Aishaaaaaahdiei3u como parte de un trabajo práctico de la plataforma. Se trata de un BERT base afinado para clasificar reseñas y opiniones en tres clases (positivo, negativo y neutro), construido sobre el modelo preentrenado AraBERTv02 de aubmindlab y entrenado con un dataset propio que combina reseñas de libros (LABR) y reseñas generales en árabe (arabic_100k_reviews).

El modelo cuenta con 135 millones de parámetros y una ventana de contexto máxima de 64 tokens en el proceso de afinado, lo que lo limita a textos cortos como opiniones individuales, comentarios o titulares. La relevancia actual reside en su carácter reproducible y abierto (licencia Apache 2.0, pesos en safetensors y ONNX, compatibles con transformers y text-embeddings-inference), que facilita su integración en pipelines de análisis de sentimiento en árabe sin necesidad de recursos de entrenamiento propios.

El modelo todavía no registra descargas ni valoraciones en el Hub y procede de una iniciativa didáctica, por lo que debe evaluarse como una base experimental más que como una solución de producción contrastada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder, 12 capas) sobre AraBERTv02 |
| Parametros totales | 135.195.651 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 64 tokens en el entrenamiento (contexto nativo de BERT base: 512 tokens) |
| Tipos de cuantizacion | no disponible (repo incluye safetensors y ONNX) |
| Idiomas soportados | árabe (ar) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (también transformers) |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura BERT estándar de 12 capas, heredada de aubmindlab/bert-base-arabertv02, un modelo preentrenado sobre corpus masivos en árabe. Sobre esa base se realizó un ajuste fino supervisado para clasificación en tres clases (negative, neutral, positive). Los detalles exactos del preentrenamiento de AraBERTv02 no están documentados en la información disponible.

El ajuste se realizó sobre 8.956 ejemplos balanceados (aproximadamente 2.983 por clase) extraídos de dos fuentes: LABR, con reseñas de libros puntuadas de 1 a 5 convertidas a negativo (1-2), neutro (3) y positivo (4-5), y arabic_100k_reviews, con reseñas generales etiquetadas como Positive, Mixed o Negative. La partición fue estratificada (7.164 de entrenamiento, 894 de validación y 898 de test), aunque el entrenamiento efectivo se hizo sobre una muestra de 3.000 ejemplos (1.000 por clase) por limitaciones de tiempo en CPU. Se aplicaron dos épocas, tasa de aprendizaje 2e-5, tamaño de lote 32 y longitud máxima de 64 tokens.

## Capacidades

- Clasificación de sentimiento en árabe en tres categorías (positive, neutral, negative).
- Análisis de opiniones y reseñas de libros y productos.
- Compatible con el pipeline `sentiment-analysis` de transformers y con text-embeddings-inference.
- No soporta tool calling, razonamiento multi-paso ni generación de texto abierta.
- No tiene capacidades multimodales (visión ni audio).
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Análisis de opiniones de productos en comercio electrónico: procesar reseñas cortas de usuarios en árabe y agregar la polaridad para monitorizar la satisfacción por producto o vendedor.
- Monitorización de marcas en redes sociales: clasificar comentarios breves en árabe que habitualmente no superan los 64 tokens, detectando crisis de reputación a partir de la proporción de clases negativas.
- Análisis de reseñas de libros y editoriales: el modelo está entrenado específicamente con LABR, por lo que resulta adecuado para extraer la opinión dominante sobre obras en árabe.
- Moderación de contenido en foros: identificar comentarios claramente negativos antes de revisiones manuales, aunque con la cautela de que la precisión ronda el 61%.
- Estudio académico o docente: modelo reproducible con dataset, scripts y métricas documentadas, útil para prácticas sobre afinado de BERT y evaluación en NLP árabe.
- Prototipado rápido de clasificación: con ONNX y text-embeddings-inference, sirve de punto de partida en entornos con recursos limitados, aunque las métricas no recomiendan pasar directamente a producción.

## Benchmarks y rendimiento

| Conjunto | Accuracy | F1-Macro |
|---|---|---|
| Validación | 61,6 % | 0,609 |
| Test | 61,8 % | 0,607 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores figuran en el archivo `training_summary.json` y en el informe de clasificación incluido en el repositorio.

## Requisitos de hardware

- Con 135 millones de parámetros, el modelo ocupa alrededor de 540 MB en float32, unos 270 MB en float16 y en torno a 140 MB en int8.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4070, RTX 4090, así como en CPU con tiempos de inferencia aceptables para lotes pequeños.
- Para producción con alto volumen se recomienda A10, L4 o A100, aunque el tamaño real no exige aceleradores de gama alta.
- Opciones de despliegue: transformers (pipeline de text-classification), text-embeddings-inference, ONNX Runtime y servidores compatibles con endpoints del Hub. No se indica soporte explícito de vLLM, llama.cpp u Ollama.
- No se han publicado medidas de latencia ni de throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aishaaaaaahdiei3u/arabic-sentiment-bert | 135 M | 512 (entrenado a 64) | Clasificación de sentimiento en árabe (3 clases) | Apache 2.0 | Hub de Hugging Face |
| aubmindlab/bert-base-arabertv02 | 136 M | 512 | Modelo base en árabe (preentrenamiento) | Apache 2.0 | Hub de Hugging Face |
| marbert / CAMeLBERT | ~110-136 M | 512 | Modelos base en árabe / marroquí | variable (verificar) | Hub de Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada. Las alternativas de la misma categoría (clasificación de sentimiento en árabe) no han sido cuantificadas aquí.

## Limitaciones y advertencias

- Precisión moderada: 61,8 % en el conjunto de test, insuficiente para tareas críticas sin una capa adicional de validación humana o mejora del modelo.
- El entrenamiento efectivo se realizó sobre solo 3.000 ejemplos (de los 7.164 disponibles), lo que limita la generalización.
- La longitud máxima de 64 tokens durante el afinado restringe el uso a textos cortos; los documentos extensos deben segmentarse antes.
- El modelo se entrenó con reseñas escritas y puede degradarse con dialectos árabes muy coloquiales o textos extremadamente breves.
- Existe riesgo de alucinación en las etiquetas cuando la confianza es baja, por lo que se recomienda revisar la puntuación devuelta, especialmente en los límites entre neutral y las clases polares.
- El modelo procede de un trabajo práctico, no registra descargas ni valoraciones y no hay evidencia de validación independiente.
- Licencia Apache 2.0 permite uso comercial, pero no se detalla el origen de los datos de entrenamiento en profundidad; conviene revisar los términos de LABR y arabic_100k_reviews.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aishaaaaaahdiei3u/arabic-sentiment-bert
- Dataset asociado: https://huggingface.co/datasets/Aishaaaaaahdiei3u/arabic-sentiment-reviews
- Modelo base: https://huggingface.co/aubmindlab/bert-base-arabertv02
- Aplicación interactiva (Space): https://huggingface.co/spaces/Aishaaaaaahdiei3u/arabic-sentiment-gradio
