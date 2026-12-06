# Avnay/Food_not_food_classificer-distilbert-base-uncased

## Resumen

Food_not_food_classificer-distilbert-base-uncased es un modelo de clasificación de texto obtenido mediante fine-tuning de distilbert-base-uncased, publicado por el usuario Avnay en Hugging Face. Su propósito, tal como indica el nombre, es clasificar texto en dos categorías: contenido relacionado con comida y contenido que no lo está. Se trata de un clasificador binario de propósito muy específico, construido sobre una arquitectura transformer encoder compacta.

El modelo base, DistilBERT, es una versión destilada de BERT que reduce el número de capas a la mitad (6 capas frente a 12) manteniendo aproximadamente el 97 % del rendimiento de BERT en tareas de comprensión del lenguaje, con una huella de 66,9 millones de parámetros. Esto lo hace adecuado para inferencia de baja latencia y despliegue en hardware modesto.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de fine-tuning sin documentación sustancial. La model card está generada automáticamente por el Trainer de Hugging Face, no incluye descripción de la tarea, del dataset ni resultados de evaluación, y el model-index declara una lista de resultados vacía. Cualquier evaluación de su calidad debe hacerse empíricamente antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de distilbert-base-uncased) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | no disponible (el modelo base es principalmente inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de distilbert-base-uncased, un transformer encoder de 6 capas con 768 dimensiones ocultas y 12 cabezas de atención, entrenado originalmente mediante destilación de conocimiento desde BERT-base. Sobre esta base se añade una cabeza de clasificación de secuencias para la tarea binaria de comida / no comida.

Los hiperparámetros declarados en la model card son: learning rate de 3e-5, batch size de 8 (tanto en entrenamiento como en evaluación), semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal y 10 épocas. El dataset de entrenamiento aparece como "None" en la model card, por lo que se desconoce su composición, tamaño y procedencia. No se documenta ningún proceso de RLHF, DPO ni evaluación intermedia. Las versiones de framework empleadas son Transformers 5.16.1, PyTorch 2.11.0+cu128, Datasets 5.0.1 y Tokenizers 0.23.1.

## Capacidades

- Clasificación binaria de texto en las categorías comida / no comida, con salida de logits y probabilidades por clase.
- Procesamiento de secuencias de hasta 512 tokens, suficiente para frases, titulares, descripciones de producto o párrafos cortos.
- Inferencia rápida y de bajo coste computacional gracias al tamaño reducido del encoder.
- Compatible con la pipeline `text-classification` de Transformers y con Text Embeddings Inference (etiqueta `text-embeddings-inference` en el repo).
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe no documentada; el vocabulario del modelo base es WordPiece en inglés, por lo que el rendimiento fuera del inglés es incierto.

## Casos de uso

- Filtrado de contenidos en plataformas de recetas: clasificar automáticamente titulares, descripciones o comentarios de usuarios para decidir si pertenecen a la categoría gastronómica antes de indexarlos o mostrarlos en un feed temático.
- Moderación y enrutado en foros de cocina: separar mensajes relacionados con comida de los que abordan otros temas, derivando estos últimos a moderadores o a otras secciones del foro.
- Etiquetado previo de datasets gastronómicos: usar el modelo como preanotador en un pipeline de anotación humana, reduciendo el coste de revisar grandes volúmenes de texto y reservando la intervención manual para los casos de baja confianza.
- Clasificación de reseñas de restaurantes y productos alimentarios: distinguir reseñas que describen experiencia culinaria de reseñas que tratan logística, precio o atención al cliente, útil para segmentar analítica de opinión.
- Prefiltrado en motores de búsqueda verticales de recetas: descartar consultas o documentos no gastronómicos antes de aplicar un ranker más costoso, reduciendo la carga del sistema de recuperación.
- Enrutado en asistentes conversacionales de dominio alimentario: decidir si la consulta del usuario debe ir a un flujo de recetas y nutrición o a un flujo genérico, usando la probabilidad de la clase comida como señal de confianza.
- Detección de spam o contenido fuera de tema en comunidades gastronómicas: marcar publicaciones que no tratan de comida para revisión, con un umbral de probabilidad ajustable según la tolerancia a falsos positivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del repositorio declara una lista de resultados vacía y la model card no incluye métricas de evaluación (accuracy, F1, precisión o recall) sobre ningún conjunto de validación o test.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB para los pesos (66,9 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, menos de 1 GB en total.
- VRAM estimada en fp16: alrededor de 135 MB para los pesos, con un consumo total por debajo de 500 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior ejecuta el modelo con holgura. Para despliegues de alto throughput, una T4, L4 o A10 resulta adecuada; A100 y H100 están sobredimensionadas para este tamaño.
- Cabe en GPU consumer de gama baja e incluso en CPU: la inferencia en CPU es viable para volúmenes moderados gracias a los 6 capas del encoder.
- Opciones de despliegue: pipeline de Transformers, Text Embeddings Inference (el repo incluye la etiqueta correspondiente), ONNX Runtime, TorchScript y cuantización dinámica con PyTorch. También es posible exportarlo a formatos ligeros para entornos serverless.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera latencia de milisegundos por lote en GPU y throughput alto con batching, pero no hay cifras medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Observaciones |
|---|---|---|---|---|---|
| Food_not_food_classificer-distilbert-base-uncased | 66,9 M | 512 tokens | Clasificación binaria comida / no comida | apache-2.0 | Sin métricas publicadas; documentación mínima |
| distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base general (MLM) | apache-2.0 | Requiere fine-tuning para clasificación; referencia de partida |
| bert-base-uncased | 110 M | 512 tokens | Modelo base general (MLM) | apache-2.0 | Mayor capacidad pero casi el doble de parámetros y más latencia |
| Modelos de clasificación zero-shot (p. ej. enfoques NLI) | variable (100 M - 1 B) | variable | Clasificación flexible por etiquetas | variable | No requieren entrenamiento específico, pero mayor coste por inferencia |

La comparación directa con otros clasificadores de comida / no comida no está disponible: no se han identificado en la información proporcionada alternativas públicas equivalentes con métricas comparables.

## Limitaciones y advertencias

- Ausencia total de métricas: no hay accuracy, F1 ni matriz de confusión publicadas, por lo que se desconoce si el modelo funciona correctamente o si ha sufrido sobreajuste tras 10 épocas con batch size 8.
- Dataset de entrenamiento no documentado: se desconoce el volumen, la procedencia y la distribución de clases, lo que impide evaluar sesgos de dominio o desbalance.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza; conviene calibrar umbrales con datos propios.
- Sesgos potenciales derivados del corpus de entrenamiento (posiblemente en inglés y centrado en ciertos tipos de comida), no evaluados ni declarados.
- Limitación de idioma: el vocabulario del modelo base es inglés; el comportamiento en castellano u otros idiomas no está documentado y probablemente degradado.
- Límite de 512 tokens: textos más largos deben truncarse o segmentarse, lo que puede perder información relevante.
- Licencia apache-2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; la responsabilidad del despliegue recae en el integrador.
- Model card generada automáticamente y sin revisión: no debe considerarse documentación fiable de las intenciones del autor ni de las condiciones de uso previstas.
- Repositorio de 2,7 GB frente a un modelo de 67 M de parámetros: sugiere la presencia de artefactos de entrenamiento (checkpoints u optimizador) que conviene inspeccionar antes de descargar en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avnay/Food_not_food_classificer-distilbert-base-uncased
- Modelo base DistilBERT: https://huggingface.co/distilbert-base-uncased
- Documentación de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentación de la pipeline text-classification de Transformers: https://huggingface.co/docs/transformers/main/en/tasks/sequence_classification
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
