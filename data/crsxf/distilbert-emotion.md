# crsxf/distilbert-emotion

## Resumen

distilbert-emotion es un modelo de clasificación de texto en inglés especializado en detección de emociones, obtenido mediante fine-tuning de distilbert-base-uncased sobre el dataset `emotion` (tuits en inglés con 6 categorías). Lo desarrolla el usuario crsxf como parte de un experimento académico de la asignatura "Fundamentos de Inteligencia Artificial" (tarea 4 del experimento 2). Resuelve la tarea de asignar una de seis emociones (sadness, joy, love, anger, fear, surprise) a un texto corto, y su relevancia radica en su ligereza (66,9 millones de parámetros, 0,3 GB de repo) y en unos resultados de validación notables para un entrenamiento tan breve.

El modelo es un transformer encoder destilado de BERT, con 6 capas y 66 millones de parámetros, que hereda el tokenizador WordPiece sin distinción de mayúsculas de distilbert-base-uncased. Se entrenó durante una sola época con un learning rate de 2e-5, alcanzando un 93,25 % de accuracy y un F1 macro de 0,9062 en el conjunto de validación. Es un artefacto pequeño y de propósito muy concreto, útil como baseline o para prototipado rápido de análisis de sentimiento a nivel de emoción en textos cortos en inglés.

La licencia Apache 2.0 permite uso comercial sin restricciones significativas, aunque la calidad del modelo está acotada por su dominio de entrenamiento (tuits en inglés) y por un entrenamiento mínimo sin técnicas de mitigación de desbalance de clases. No dispone de datos de benchmarks estándar publicados más allá de las métricas de validación de la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) |
| Parametros totales | 66.958.086 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de DistilBERT; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización a INT8/FP16 posible vía herramientas estándar) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de distilbert-base-uncased, un transformer encoder de 6 capas y 66 millones de parámetros obtenido por destilación de conocimiento de BERT-base. Sobre esta base se añade una cabeza de clasificación de secuencias con 6 etiquetas de salida. El tokenizador es WordPiece sin distinción de mayúsculas, con un vocabulario de aproximadamente 30.000 tokens.

El entrenamiento se realizó sobre el dataset `emotion`, compuesto por 16.000 muestras de entrenamiento, 2.000 de validación y 2.000 de test, todas ellas tuits en inglés etiquetados con seis emociones. Los hiperparámetros fueron: learning rate 2e-5, batch size 8, una sola época, weight decay 0,01, semilla 42 y optimizador AdamW con la configuración por defecto de Trainer. No se aplicaron técnicas de aumento de datos, early stopping ni ponderación de clases, a pesar de que el dataset presenta un desbalance de aproximadamente 9,4x entre la clase mayoritaria (joy, 5.362 muestras) y la minoritaria (surprise, 572). El autor documenta un experimento de control con learning rate 1e-3 en el que el modelo colapsa a la clase mayoritaria (accuracy 35,2 %, F1 macro 0,087), lo que evidencia una alta sensibilidad al learning rate en esta tarea.

## Capacidades

- Clasificación de texto en seis emociones: sadness, joy, love, anger, fear y surprise.
- Detección de emoción a nivel de documento corto o frase, orientada a tuits y textos breves en inglés.
- Salida de etiqueta con puntuación de confianza mediante la pipeline `text-classification` de Transformers.
- Inferencia ligera y rápida, apta para CPU y GPU de gama baja.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un clasificador, no un modelo generativo).
- No soporta visión, audio ni otras modalidades.
- Capacidad multilingüe limitada al inglés; no se ha entrenado ni evaluado en otros idiomas.

## Casos de uso

- Análisis de sentimiento a nivel de emoción en redes sociales: el modelo puede clasificar tuits o comentarios cortos en inglés en una de las seis emociones, lo que permite agregar métricas de reacción emocional ante campañas o eventos en tiempo real.
- Moderación de comunidades: integrado en un pipeline de preprocesado, puede señalar mensajes con alta probabilidad de anger o fear para revisión humana, reduciendo el volumen de contenido que los moderadores deben examinar manualmente.
- Monitorización de opinión de marca: clasificar menciones de producto en inglés para detectar picos de emociones negativas (sadness, anger) y activar alertas tempranas en herramientas de escucha social.
- Enriquecimiento de datasets: etiquetar automáticamente grandes volúmenes de texto corto en inglés con emociones para construir corpus de entrenamiento de modelos mayores o para análisis exploratorio de datos.
- Investigación en psicología computacional: usar el modelo como baseline ligero en estudios sobre expresión emocional en texto, dado su bajo coste computacional y su licencia permisiva.
- Prototipado de asistentes conversacionales: detectar la emoción del usuario en cada turno para adaptar el tono de respuesta en un chatbot de atención al cliente en inglés, aprovechando la baja latencia del modelo en CPU.
- Filtrado de reseñas: clasificar reseñas cortas en inglés por emoción dominante para priorizar la revisión de aquellas con carga de anger o fear en plataformas de comercio electrónico.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas de validación de la model card (conjunto de validación de 2.000 muestras):

| Metrica | Valor |
|---|---|
| Accuracy | 93,25 % |
| F1 macro | 0,9062 |
| F1 ponderado | 0,9327 |
| F1 sadness | 0,963 |
| F1 joy | 0,954 |
| F1 anger | 0,924 |
| F1 fear | 0,877 |
| F1 love | 0,876 |
| F1 surprise | 0,843 |

No se han publicado resultados en benchmarks estándar (MMLU, GLUE, etc.) en la información disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (66,9 M de parámetros, ~268 MB de pesos), y en torno a 0,3-0,5 GB con overhead de activaciones para secuencias cortas.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4090, T4, A100 o H100 funcionan sin problema, pero el modelo está sobredimensionado para estas GPU y rinde igual de bien en CPU.
- Cabe holgadamente en cualquier GPU consumer, incluida una GTX 1050 Ti o incluso en Raspberry Pi para inferencia por lotes pequeños.
- Opciones de despliegue: pipeline de Transformers, `text-classification` con PyTorch o TensorFlow, exportación a ONNX, conversión a GGUF para llama.cpp (aunque el soporte de clasificación en llama.cpp es limitado), y despliegue con TGI o vLLM (soporte de clasificación variable).
- Latencia y throughput: no disponibles de forma oficial; por el tamaño del modelo, se espera latencia de milisegundos por muestra en CPU y throughput de miles de muestras por segundo en GPU para lotes grandes, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| crsxf/distilbert-emotion | 66,9 M | 512 (estándar DistilBERT) | Clasificación de emociones (6 clases) | Apache 2.0 | Hugging Face |
| bhadresh-savani/distilbert-base-uncased-emotion | ~67 M | 512 | Clasificación de emociones (6 clases) | Apache 2.0 | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 | Clasificación de emociones (7 clases) | MIT | Hugging Face |
| cardiffnlp/twitter-roberta-base-emotion | ~125 M | 512 | Clasificación de emociones (4 clases) | MIT | Hugging Face |

No se dispone de comparaciones de rendimiento publicadas entre estos modelos y distilbert-emotion en la información proporcionada; las alternativas se listan por categoría y tamaño, no por resultados medidos.

## Limitaciones y advertencias

- Entrenado con una sola época y sin técnicas de mitigación del desbalance de clases, lo que puede favorecer a las clases mayoritarias (joy) frente a las minoritarias (surprise).
- Escasa robustez ante ironía, emociones mixtas y expresiones implícitas: en las pruebas del autor, 4 de 5 muestras adversariales fueron clasificadas incorrectamente (por ejemplo, "Wonderful. The airline lost my bag again." se clasificó como joy con confianza 0,98).
- Solo válido para inglés y para texto de tipo tuit o frase corta; su rendimiento en textos formales, largos o de otros dominios no está evaluado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de sobreconfianza en clasificaciones erróneas, como muestra el ejemplo adversarial.
- No se documentan sesgos demográficos ni de otro tipo; al entrenarse sobre tuits, puede reflejar sesgos presentes en ese corpus.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; es un artefacto académico sin mantenimiento declarado.
- El límite de contexto de 512 tokens no está confirmado explícitamente en la model card y se asume por la arquitectura base.

## Enlaces

- Hugging Face: https://huggingface.co/crsxf/distilbert-emotion
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset emotion: https://huggingface.co/datasets/emotion
- Documentación de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentación de Transformers (pipeline text-classification): https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.TextClassificationPipeline
