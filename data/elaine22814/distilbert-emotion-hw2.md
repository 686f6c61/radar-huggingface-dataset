# Elaine22814/distilbert-emotion-hw2

## Resumen

DistilBERT emotion classifier es un modelo de clasificación de texto en inglés desarrollado por Elaine22814 como parte de un trabajo académico (AI Foundations HW2). Se trata de un ajuste fino (fine-tuning) del modelo preentrenado `distilbert/distilbert-base-uncased` para la tarea de clasificación de emociones en textos cortos, con seis categorías posibles: sadness, joy, love, anger, fear y surprise.

El modelo resuelve un problema de clasificación multiclase de emociones sobre texto corto en inglés. Su relevancia práctica radica en que ofrece una alternativa compacta (66,9 millones de parámetros) con una precisión reportada del 94,65 % en el split de validación del dataset de entrenamiento, lo que lo hace adecuado para tareas de moderación de contenido, análisis de sentimiento fino o enrutamiento de conversaciones en entornos con recursos limitados.

Arquitectura transformer encoder basada en DistilBERT (destilación de BERT), con 6 capas y una ventana de contexto de 512 tokens. El checkpoint se distribuye en safetensors en FP16 y la licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) |
| Parametros totales | 66.958.086 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de distilbert-base-uncased) |
| Tipos de cuantizacion | FP16 (checkpoint publicado en safetensors); cuantizacion adicional no documentada |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP16, sharded) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas y 66 millones de parámetros obtenido por destilación de conocimiento de BERT-base. Sobre esta base se realizó un fine-tuning supervisado para clasificación de emociones con una cabeza de clasificación de 6 clases.

El entrenamiento utilizó el split de entrenamiento del dataset `emotion` (16.000 ejemplos), con batch size de 8, learning rate de 5e-5 y 2 épocas. La selección del checkpoint se hizo por weighted F1 sobre el split de validación (2.000 ejemplos). El autor documenta una comparación de hiperparámetros: con learning rate de 1e-3 durante una época el modelo colapsó a la precisión de la clase mayoritaria (0,352), mientras que con 2e-5 durante dos épocas alcanzó 0,9415 de accuracy. No se documenta el uso de RLHF, DPO ni técnicas de alineación adicionales. El checkpoint se almacena en FP16 sharded safetensors, y el autor indica que las predicciones son idénticas a las del checkpoint original en FP32 sobre los 2.000 ejemplos de validación.

## Capacidades

- Clasificación de texto corto en inglés en seis emociones: sadness, joy, love, anger, fear y surprise.
- Salida de etiqueta única por entrada (clasificación multiclase, no multietiqueta).
- Procesamiento de secuencias de hasta 512 tokens, aunque orientado a textos cortos.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidad multilingüe limitada al inglés (entrenado y evaluado solo en `en`).
- No dispone de modo thinking, visión, audio ni otras modalidades.

## Casos de uso

- Moderación de contenido en foros y redes: el modelo clasifica comentarios cortos en categorías emocionales (por ejemplo, anger o fear) para priorizar revisiones humanas o activar respuestas automáticas de contención.
- Análisis de sentimiento fino en encuestas: sustituye la clasificación binaria positivo/negativo por seis emociones, permitiendo segmentar el feedback de clientes con mayor granularidad en textos breves.
- Enrutamiento de conversaciones en atención al cliente: clasificar el tono emocional del primer mensaje del usuario para dirigirlo a un agente especializado o a un flujo automatizado, aprovechando la baja latencia de un modelo de 66 M de parámetros.
- Etiquetado automático de datasets: preanotar grandes volúmenes de texto corto en inglés con emociones para su posterior revisión humana, reduciendo el coste de anotación manual.
- Análisis de reseñas de producto: detectar emociones dominantes (joy, anger, surprise) en reseñas breves para alimentar dashboards de satisfacción o alertas de producto.
- Filtrado previo en pipelines de NLP: actuar como clasificador ligero en la primera etapa de un pipeline que decida si un texto requiere un modelo mayor (por ejemplo, un LLM) para análisis más profundo.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Accuracy (validacion, 2.000 ejemplos) | 0,9465 |
| Weighted F1 (validacion, 2.000 ejemplos) | 0,9462 |

El autor reporta además dos configuraciones alternativas del experimento: learning rate 1e-3 durante 1 época alcanzó accuracy 0,352 (colapso a la clase mayoritaria) y learning rate 2e-5 durante 2 épocas alcanzó 0,9415. No se han publicado resultados en benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (66,9 M de parámetros, aproximadamente 134 MB de pesos); en FP32, unos 268 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere GPU de datacenter (A100, H100) para inferencia.
- Cabe holgadamente en GPU consumer: GTX 1060, RTX 2060, RTX 3060, RTX 4090, e incluso en CPU con latencias aceptables para textos cortos.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, Hugging Face Inference Endpoints, y exportación a llama.cpp/Ollama no aplica de forma nativa (no es un modelo generativo GGUF); puede servirse con TGI o con un servidor FastAPI propio.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU consumer, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Elaine22814/distilbert-emotion-hw2 | 66,9 M | 512 | Clasificacion de emociones (6 clases) | apache-2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 | Analisis de sentimiento (2 clases) | apache-2.0 | Hugging Face |
| roberta-base-go_emotions | 125 M | 512 | Clasificacion de emociones (28 clases) | MIT | Hugging Face |
| bhadresh-savani/bert-base-uncased-emotion | 110 M | 512 | Clasificacion de emociones (6 clases) | apache-2.0 | Hugging Face |

La comparativa se basa en características públicas de modelos de la misma categoría; no se dispone de resultados de benchmarks comparativos directos en la información proporcionada.

## Limitaciones y advertencias

- El modelo puede interpretar erróneamente sarcasmo, negación y emociones dependientes del contexto, según advierte el propio autor.
- Las métricas reportadas corresponden únicamente al split de validación del dataset de entrenamiento; no deben extrapolarse a otros dominios.
- Riesgo de alucinación no aplica en sentido estricto (no es generativo), pero sí de clasificaciones erróneas con alta confianza en textos ambiguos.
- Limitado al inglés; no se ha evaluado su comportamiento en otros idiomas.
- Ventana de contexto de 512 tokens, adecuada para textos cortos pero insuficiente para documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre sesgos del dataset `emotion` subyacente.
- Modelo de trabajo académico (HW2) con 44 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación externa ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/Elaine22814/distilbert-emotion-hw2
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
