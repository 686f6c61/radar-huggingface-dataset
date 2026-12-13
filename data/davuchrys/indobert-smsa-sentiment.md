# davuchrys/indobert-smsa-sentiment

## Resumen

IndoBERT para análisis de sentimiento en indonesio (SmSA) es un modelo de clasificación de texto obtenido mediante fine-tuning de `indobenchmark/indobert-base-p1` sobre el conjunto de datos SmSA (Sentiment Analysis) del benchmark IndoNLU. Lo desarrolla el usuario davuchrys y etiqueta textos en indonesio como `positive`, `neutral` o `negative`. Con 124,4 millones de parámetros, es un BERT base estándar adaptado a una tarea concreta de tres clases, no un modelo generativo.

Su relevancia es práctica: ofrece una alternativa ligera y con licencia MIT para clasificar opiniones y comentarios en indonesio, un idioma con menos recursos que el inglés. El autor reporta un macro-F1 de 88,9 % y una precisión del 91,6 % en el conjunto de test de SmSA (500 textos), muy por encima de una línea base TF-IDF con regresión logística (71,7 % de macro-F1).

El modelo incluye un fichero `temperature.json` con una temperatura ajustada sobre validación para calibrar las confidencias, un detalle poco habitual en modelos de este tamaño y útil en producción cuando se necesita umbralizar probabilidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (IndoBERT base) |
| Parametros totales | 124.443.651 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (máximo de BERT); entrenado con longitud máxima 128 |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Clasificación de texto (3 clases: positive, neutral, negative) |
| Modelo base | indobenchmark/indobert-base-p1 |
| Dataset de entrenamiento | indonlp/indonlu (SmSA) |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder tipo BERT base (12 capas, 768 dimensiones ocultas, 124,4 millones de parámetros) preentrenado en indonesio como IndoBERT base p1 y posteriormente ajustado para clasificación de sentimiento con una cabeza de tres clases. No hay innovaciones arquitectónicas: es un fine-tuning convencional de clasificación.

El entrenamiento usa los splits oficiales de IndoNLU, optimizador AdamW, tasa de aprendizaje 2e-5, tamaño de lote 32, hasta 4 épocas seleccionando la mejor según macro-F1 de validación y longitud máxima de 128 tokens. El autor reporta resultados con semilla 42 y también la media de 5 semillas (89,1 % ± 1,0 de macro-F1, 91,7 % ± 0,8 de precisión), lo que da una idea de la varianza del procedimiento. Se incluye una temperatura ajustada en validación para calibrar las probabilidades de salida.

## Capacidades

- Clasificación de sentimiento en indonesio en tres clases: positiva, neutra y negativa.
- Salida de logits y probabilidades calibrables mediante la temperatura incluida en el repositorio.
- Procesamiento de textos de hasta 512 tokens, aunque el entrenamiento se hizo con 128.
- Integración nativa con la librería transformers y con text-embeddings-inference / endpoints compatibles.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al indonesio; no se documenta rendimiento en malayo ni en otros idiomas.

## Casos de uso

- Moderación y análisis de reseñas de producto: clasificar comentarios de usuarios en indonesio para detectar opiniones negativas y priorizar su revisión por atención al cliente.
- Monitorización de redes sociales: procesar menciones de marca en indonesio y agregar el sentimiento por volumen y periodo para paneles de reputación.
- Enrutamiento de tickets de soporte: usar la etiqueta negativa como señal para escalar una conversación a un agente humano, con umbral sobre la probabilidad calibrada.
- Análisis de encuestas abiertas: clasificar respuestas de texto libre en indonesio y calcular la proporción de sentimiento positivo, neutro y negativo por segmento.
- Filtrado previo en pipelines de datos: descartar o etiquetar grandes volúmenes de comentarios antes de alimentar un modelo mayor o un sistema de generación aumentada.
- Investigación en PLN para indonesio: servir como línea base reproducible con licencia MIT y pesos abiertos para comparar nuevas aproximaciones sobre SmSA.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de test de SmSA (500 textos):

| Modelo | Macro-F1 | Precision |
|---|---|---|
| Este modelo (semilla 42, mejor validación) | 88,9 % | 91,6 % |
| Misma receta, media de 5 semillas | 89,1 % ± 1,0 | 91,7 % ± 0,8 |
| TF-IDF + regresión logística (ajustada) | 71,7 % | 79,4 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un modelo de clasificación.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB de pesos; en FP16 alrededor de 0,25 GB. Con overhead de activaciones, menos de 2 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100 o H100 son innecesarias salvo para lotes muy grandes.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (pipeline de text-classification), text-embeddings-inference (endpoints compatibles), ONNX Runtime y servidores de inferencia estándar. No se documenta soporte específico de vLLM ni llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU y aceptable en CPU para clasificación por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| davuchrys/indobert-smsa-sentiment | 124,4 M | 512 | Sentimiento 3 clases (indonesio) | MIT | Hugging Face |
| indobenchmark/indobert-base-p1 | 124,4 M | 512 | Modelo base preentrenado (indonesio) | no disponible en la información | Hugging Face |
| TF-IDF + regresión logística (línea base del autor) | no aplica | no aplica | Sentimiento 3 clases (indonesio) | no aplica | Implementación propia |

No se dispone de datos de otros modelos de sentimiento en indonesio comparables en la información proporcionada.

## Limitaciones y advertencias

- La clase neutra es la más débil: recall del 68 %. Frases neutras sobre sucesos tristes o que contienen la negación *tidak* se etiquetan a menudo como negativas.
- Los datos de entrenamiento provienen de reseñas y comentarios de alrededor de 2018; el rendimiento con jerga reciente u otros dominios no está evaluado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas fuera de la distribución de entrenamiento.
- El modelo solo cubre indonesio; no se documenta comportamiento en otros idiomas.
- El autor advierte explícitamente de no usarlo como única base para decisiones sobre personas individuales.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset IndoNLU.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davuchrys/indobert-smsa-sentiment
- Modelo base: https://huggingface.co/indobenchmark/indobert-base-p1
- Dataset IndoNLU (SmSA): https://huggingface.co/datasets/indonlp/indonlu
- Paper IndoNLU (Wilie et al., AACL-IJCNLP 2020): no disponible en la información proporcionada
- Paper del dataset SmSA (Purwarianti y Crisdayanti, ICAICTA 2019): no disponible en la información proporcionada
