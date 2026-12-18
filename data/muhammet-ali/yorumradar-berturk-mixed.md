# Muhammet-Ali/yorumradar-berturk-mixed

## Resumen

YorumRadar BERTurk (mixed split) es un modelo de clasificación de texto en turco obtenido mediante fine-tuning de `dbmdz/bert-base-turkish-cased`, un encoder BERT con 110,6 millones de parámetros y vocabulario en turco. Lo desarrolla el usuario Muhammet-Ali como proyecto de fin de asignatura (CIF425) y su propósito es clasificar reseñas de comercio electrónico en seis categorías: incidencias de envío, defectos de calidad del producto, devoluciones y atención al cliente, precio y valoración general, neutro y positivo.

El modelo se entrena únicamente con el texto de la reseña, sin utilizar la puntuación por estrellas como entrada, lo que lo hace útil cuando la valoración numérica no está disponible o no es fiable. La arquitectura es un transformer encoder estándar con longitud de contexto de 512 tokens (aunque el entrenamiento se realizó con `max_length=128`), pesos en formato safetensors y licencia CC BY-SA 4.0.

Su relevancia es acotada: se trata de un modelo pequeño, especializado en un dominio concreto (reseñas turcas de e-commerce) y con etiquetas generadas por un LLM sin verificación humana. Es adecuado como punto de partida o baseline para tareas de análisis de opiniones en turco, no como modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), base turca con cased |
| Parámetros totales | 110.621.958 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (entrenado con `max_length=128`) |
| Tipos de cuantización | no disponible (pesos en safetensors; admite cuantización dinámica estándar de transformers) |
| Idiomas soportados | turco (tr) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | dbmdz/bert-base-turkish-cased |
| Tamaño del repositorio | 0,4 GB |
| Dataset de entrenamiento | turkish-nlp-suite/MusteriYorumlari |
| Clases | 0 shipping_delivery, 1 product_quality_defect, 2 return_customer_service, 3 price_general, 4 neutral, 5 positive |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de `dbmdz/bert-base-turkish-cased`, un BERT base con 12 capas, atención multi-cabeza y tokenizador WordPiece en turco. La cabeza de clasificación es la estándar de `AutoModelForSequenceClassification` con 6 etiquetas. No hay innovaciones arquitectónicas: es un encoder clásico sin decodificación especulativa, atención lineal ni mecanismos híbridos.

El entrenamiento se realizó sobre reseñas del dataset `turkish-nlp-suite/MusteriYorumlari` (CC BY-SA 4.0), con etiquetas generadas por ChatGPT siguiendo una guía escrita (v3) y sin verificación humana. El split es group-aware, de modo que ninguna reseña aparece en dos particiones. El reparto es: 3.250 filas de entrenamiento (máximo 573 por clase, la clase 2 tiene 414), 480 de validación (80 por clase) y 600 de test (100 por clase). Hiperparámetros: learning rate 2e-5, 4 épocas, batch size 16, `max_length=128`, warmup 0.1, weight decay 0.01, semilla 42, sin pesos de clase. La mejor época se eligió por macro F1 de validación (época 3, macro F1 0,8275). El entrenamiento se ejecutó en una Colab T4 en 231 segundos. La pérdida de validación subió ligeramente en la época 4 (de 0,4987 a 0,5102).

## Capacidades

- Clasificación de reseñas de comercio electrónico en turco en seis categorías mutuamente excluyentes.
- Uso exclusivo del texto de la reseña: no requiere ni utiliza la puntuación por estrellas.
- Predicción con probabilidades por clase (salida estándar de `text-classification` con `top_k=None`), apta para aplicar umbrales de confianza.
- No incluye clase "uncertain": las predicciones de baja confianza deben gestionarse en la aplicación con un umbral.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (ni visión, ni audio) ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al turco; no se ha evaluado en otros idiomas.

## Casos de uso

- Enrutado de quejas en atención al cliente: clasificar cada reseña entrante en `shipping_delivery`, `product_quality_defect`, `return_customer_service` o `price_general` para dirigirla al equipo correspondiente, aplicando un umbral de confianza y marcando para revisión humana las predicciones dudosas.
- Análisis de sentimiento agregado en paneles de e-commerce: separar reseñas `positive` de `neutral` y del resto de quejas para calcular tasas de satisfacción por producto o vendedor.
- Monitorización de incidencias logísticas: detectar automáticamente reseñas de `shipping_delivery` para activar alertas con el transportista cuando aumente su frecuencia en una ventana temporal.
- Priorización de tickets de devolución: usar la clase `return_customer_service` para enrutar solicitudes de devolución antes que quejas de precio o calidad.
- Etiquetado asistido de datasets: pre-anotar grandes volúmenes de reseñas turcas y revisar manualmente solo las predicciones de baja confianza, reduciendo el coste de anotación.
- Filtrado de reseñas en pipelines de moderación: descartar o marcar reseñas clasificadas como `product_quality_defect` o `return_customer_service` para revisión antes de publicarlas en la ficha del producto.
- Baseline en investigación: servir como referencia reproducible (macro F1 0,832 en test) frente a la cual comparar modelos más grandes o enfoques con LLM en tareas de clasificación de reseñas turcas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (600 filas):

| Métrica | Valor |
|---|---|
| Macro F1 (test, 600 filas) | 0,832 (IC bootstrap 95 %: 0,802-0,863) |
| Accuracy (test, 600 filas) | 0,832 |
| Macro F1 en subconjunto natural (376 filas) | 0,828 (IC 95 %: 0,787-0,864) |
| Peor clase (`product_quality_defect`) | F1 0,712 |
| Baseline TF-IDF + LogReg | macro F1 0,709 |
| Mejora sobre baseline | +0,123 (IC 95 %: 0,086-0,159) |
| Macro F1 de validación (mejor época) | 0,8275 |

No se publican resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) porque el modelo es un clasificador especializado, no un modelo generativo. El macro F1 del subconjunto "model-picked" (224 filas) no se reporta porque contiene solo 2 filas de la clase 1 y 9 de la clase 0.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB para los pesos (110,6 M de parámetros), más overhead de activaciones y tokenizador; en la práctica cabe en cualquier GPU con 2 GB o más.
- En fp16/bf16: alrededor de 0,22 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobrada; también funciona en CPU para lotes pequeños.
- Cabe en GPU consumer sin problema, e incluso en entornos sin GPU (Colab CPU, portátiles).
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (el tag `text-embeddings-inference` está presente), endpoints compatibles de Hugging Face, y exportación a ONNX o cuantización dinámica para reducir latencia en CPU.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento completo en una T4 tardó 231 segundos para 4 épocas sobre 3.250 filas, lo que da una idea del orden de magnitud del coste de cómputo, pero no se reportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YorumRadar BERTurk (mixed) | 110,6 M | 512 tokens | Clasificación de reseñas turcas (6 clases) | CC BY-SA 4.0 | Hugging Face |
| dbmdz/bert-base-turkish-cased | 110,6 M | 512 tokens | Modelo base turco (sin cabeza de clasificación) | MIT (según el repositorio original) | Hugging Face |
| Muhammet-Ali/yorumradar-berturk (stage-1) | 110,6 M | 512 tokens | Clasificación de reseñas turcas (versión anterior, superada) | CC BY-SA 4.0 | Hugging Face |
| Baseline TF-IDF + LogReg | no aplica | no aplica | Clasificación de reseñas turcas | no disponible | Referencia interna del autor |

El modelo supera al baseline TF-IDF + LogReg en +0,123 de macro F1 (IC 95 %: 0,086-0,159). Frente al modelo base `dbmdz/bert-base-turkish-cased`, la diferencia es que este último no está fine-tuneado para la tarea y requiere una cabeza de clasificación entrenada. La versión stage-1 queda superada por esta versión mixed. No se dispone de comparativas con otros clasificadores turcos de reseñas en la información proporcionada.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento fueron generadas por ChatGPT, no por anotadores humanos, por lo que heredan los sesgos y errores del modelo generador.
- Parte de las filas de validación y test se seleccionaron mediante patrones regex o un modelo baseline, por lo que pueden ser más fáciles que datos reales del mundo.
- El modelo no se ha evaluado en datos externos al dataset de entrenamiento.
- La clase `product_quality_defect` es la menos fiable (F1 0,712) y se confunde a menudo con las otras clases de queja.
- No existe clase "uncertain": las predicciones de baja confianza deben filtrarse con un umbral en la aplicación; sin ese umbral, el modelo forzará una de las seis clases.
- La licencia CC BY-SA 4.0 impone compartir bajo la misma licencia las obras derivadas y exige atribución; conviene revisar las implicaciones antes de uso comercial propietario.
- El contexto efectivo de entrenamiento fue de 128 tokens, aunque la arquitectura soporte 512; reseñas más largas pueden degradar la precisión si no se truncan adecuadamente.
- Solo soporta turco; no hay evaluación multilingüe.
- El modelo tiene 53 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- Los scripts de entrenamiento se escribieron con asistencia de IA (Claude) y fueron revisados y ejecutados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muhammet-Ali/yorumradar-berturk-mixed
- Versión anterior (stage-1): https://huggingface.co/Muhammet-Ali/yorumradar-berturk
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Dataset de entrenamiento: https://huggingface.co/datasets/turkish-nlp-suite/MusteriYorumlari
