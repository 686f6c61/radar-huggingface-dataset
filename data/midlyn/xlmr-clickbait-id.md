# midlyn/xlmr-clickbait-id

## Resumen

`midlyn/xlmr-clickbait-id` es un modelo de clasificación de texto obtenido por fine-tuning de `FacebookAI/xlm-roberta-base` sobre el dataset CLICK-ID, orientado a la detección binaria de titulares de noticias con clickbait en indonesio. El modelo clasifica cada titular en una de dos categorías (`clickbait` o `non-clickbait`) y está pensado, según la propia model card, como trabajo de investigación de fin de grado (skripsi), no como un sistema de producción validado.

Técnicamente se trata de un transformer encoder XLM-RoBERTa en su variante base, con 278.045.186 parámetros, una longitud máxima de entrada de 64 tokens y pesos en formato safetensors. El repositorio ocupa 2,3 GB y la librería de referencia es `transformers`, con pipeline `text-classification`.

Su relevancia es limitada y muy específica: cubre una tarea de moderación y análisis de medios en un idioma con poca cobertura (indonesio) y ofrece métricas publicadas sobre un conjunto de test de 1.496 titulares (accuracy 0,8436, F1 macro 0,8378). No hay información sobre licencia, sesgos medidos ni evaluación fuera del dominio del dataset original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) |
| Parámetros totales | 278.045.186 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantización | no disponible (pesos safetensors en fp32; cuantización posible vía herramientas externas) |
| Idiomas soportados | indonesio (id) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | FacebookAI/xlm-roberta-base |
| Tamaño del repositorio | 2,3 GB |
| Descargas / likes | 20 / 0 |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un transformer encoder multilingüe con 278 millones de parámetros y vocabulario SentencePiece compartido. Sobre esa base se ha aplicado un fine-tuning supervisado para clasificación binaria de secuencias, con una cabeza de clasificación de dos etiquetas. La longitud máxima de entrada declarada es de 64 tokens, suficiente para titulares de prensa pero insuficiente para cuerpos de artículo.

El entrenamiento se realizó sobre el dataset CLICK-ID, con etiquetas asignadas por anotadores humanos que, según la propia model card, no siempre coinciden entre sí. No se especifican en la información disponible el número de ejemplos de entrenamiento, la composición del dataset, la proporción de clases, la configuración de hiperparámetros ni si se aplicaron técnicas de aumento de datos o regularización. Tampoco hay constancia de RLHF, DPO ni de innovaciones arquitectónicas adicionales: es un fine-tuning estándar de clasificación.

## Capacidades

- Clasificación binaria de titulares de noticias en indonesio: `clickbait` frente a `non-clickbait`.
- Procesamiento de secuencias cortas de hasta 64 tokens, adecuado para titulares y encabezados.
- Salida de logits por clase, lo que permite umbralizar la probabilidad de clickbait según la política de cada aplicación.
- Compatible con `transformers` (AutoModelForSequenceClassification) y con Text Embeddings Inference (el repo incluye la etiqueta `text-embeddings-inference`).
- Capacidad multilingüe heredada del modelo base XLM-RoBERTa, aunque no evaluada ni declarada por el autor para idiomas distintos del indonesio.
- No soporta tool calling, function calling, razonamiento multi-paso, generación de texto libre, visión ni audio: es un encoder de clasificación, no un modelo generativo.

## Casos de uso

- Moderación de portales de noticias: filtrar automáticamente titulares con patrones de clickbait antes de su publicación o en la cola de revisión editorial, usando la probabilidad de la clase `clickbait` como señal de priorización.
- Análisis de medios y estudios de comunicación: etiquetar corpus históricos de titulares en indonesio para medir la prevalencia de clickbait por medio, sección o período temporal.
- Señalización en agregadores de noticias: ordenar o marcar titulares en una interfaz de usuario, combinando la predicción con heurísticas de calidad para reducir falsos positivos.
- Investigación académica en PLN indonesio: servir como línea base reproducible para comparar con otros clasificadores de clickbait o con modelos multilingües más grandes.
- Preprocesado de datasets de entrenamiento: usar el modelo para etiquetar de forma débil grandes volúmenes de titulares y luego revisar manualmente una muestra, reduciendo el coste de anotación.
- Detección de patrones en redes sociales o newsletters: aplicar el clasificador a encabezados compartidos en canales de difusión para alertar sobre contenido potencialmente sensacionalista.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los del conjunto de test de CLICK-ID (1.496 titulares):

| Métrica | Valor |
|---|---|
| Accuracy | 0,8436 |
| F1 macro | 0,8378 |
| Conjunto de evaluación | CLICK-ID test, 1.496 titulares |
| Longitud máxima de entrada | 64 tokens |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos alternativos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,1 GB en fp32 (278 M de parámetros × 4 bytes), aproximadamente 0,6 GB en fp16 y alrededor de 0,3 GB en int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una T4, L4, RTX 3060 o superior es más que suficiente. Para lotes grandes, A10G o A100 aportan margen, pero no son necesarias.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060 y prácticamente cualquier tarjeta moderna.
- También puede ejecutarse en CPU con latencias de decenas de milisegundos por titular, suficiente para volúmenes moderados.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, Text Embeddings Inference (etiqueta presente en el repo), ONNX Runtime o TorchScript para optimización, y servidores de inferencia tipo FastAPI o BentoML alrededor del modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un encoder de este tamaño se espera un throughput alto en GPU, pero no hay cifras publicadas que lo confirmen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| midlyn/xlmr-clickbait-id | 278 M | 64 tokens | Clasificación de clickbait en indonesio | no disponible | Hugging Face (20 descargas) |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Modelo base multilingüe, sin fine-tuning para esta tarea | MIT | Hugging Face, ampliamente usado |
| mBERT (bert-base-multilingual-cased) | 178 M | 512 tokens | Modelo base multilingüe, sin fine-tuning para esta tarea | Apache 2.0 | Hugging Face |

La comparación directa con otros clasificadores de clickbait en indonesio no está disponible en la información proporcionada. Frente al modelo base, la diferencia principal es el fine-tuning sobre CLICK-ID y la reducción de la longitud de entrada a 64 tokens; frente a mBERT, XLM-RoBERTa base suele rendir mejor en tareas multilingües, pero no hay datos comparativos publicados aquí.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor; el repositorio no declara términos de uso.
- Modelo creado para un trabajo de fin de grado, sin validación en producción ni mantenimiento declarado.
- Las etiquetas del dataset provienen de anotadores humanos con desacuerdo entre sí, por lo que el techo de rendimiento está acotado y las predicciones no son verdad absoluta.
- Longitud máxima de 64 tokens: no apta para cuerpos de artículo, solo para titulares y textos muy cortos.
- Entrenado y evaluado únicamente en indonesio; el rendimiento en otros idiomas, incluido el castellano, no está medido.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación, especialmente en titulares ambiguos o irónicos.
- Sin información sobre sesgos por medio, temática o estilo editorial; el dataset puede sobrerrepresentar ciertos dominios periodísticos.
- Métricas reportadas solo sobre un conjunto de test de 1.496 ejemplos; no hay validación cruzada ni evaluación externa publicada.
- El umbral de decisión por defecto (0,5) puede no ser adecuado para todas las aplicaciones; conviene calibrarlo según el coste relativo de cada tipo de error.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/midlyn/xlmr-clickbait-id
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper de XLM-RoBERTa: https://arxiv.org/abs/1911.02116
- Documentación de transformers para clasificación de texto: https://huggingface.co/docs/transformers/tasks/sequence_classification
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
