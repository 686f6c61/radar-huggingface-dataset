# Aishaaaaaahdiei3u/thawq-lstm

## Resumen

Thawq · LSTM es un clasificador binario de sentimiento para críticas en árabe, entrenado desde cero con Keras y JAX por el usuario Aishaaaaaahdiei3u. Se apoya en un dataset propio, `Aishaaaaaahdiei3u/thawq-reviews`, derivado de una fuente pública de reseñas árabes (Talabat, publicada por Dheya Mustafa en 2025 bajo CC BY 4.0). El objetivo es discriminar entre polaridad negativa y positiva en textos cortos de opinión sobre servicios, en particular reseñas de comida y entrega.

El modelo es deliberadamente pequeño: 264.386 parámetros, una capa de embedding de 8.000 entradas por 32 dimensiones, una LSTM de 32 unidades que devuelve el estado final, dropout de 0,2 y una capa softmax de dos clases. No parte de ningún modelo base ni de pesos preentrenados, lo que lo convierte en un caso de estudio de entrenamiento ligero y reproducible más que en una alternativa a los grandes modelos multilingües. Su relevancia radica en su simplicidad, su licencia de datos clara y la transparencia del proceso de evaluación y de los fallos documentados por el autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM sobre embedding (Keras), salida softmax binaria |
| Parametros totales | 264.386 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 tokens (truncado duro de palabras) |
| Tipos de cuantizacion | ONNX; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Árabe (ar) |
| Licencia | no disponible (el autor indica que no se ha fijado una licencia nueva para los pesos; los datos de origen son CC BY 4.0) |
| Formato de pesos | Keras y ONNX; tokenizador en JSON |

Otros datos del repositorio: tamaño del repo 0.0 GB, 0 descargas, 0 likes, librería Keras, pipeline `text-classification`, etiquetas `keras`, `onnx`, `arabic`, `sentiment-analysis`, `lstm`, `text-classification`, `ar`.

## Arquitectura y entrenamiento

La arquitectura es un clasificador secuencial clásico: embedding de 8.000 palabras por 32 dimensiones, seguido de una LSTM de 32 unidades cuyo estado final se pasa por dropout de 0,2 y por una capa softmax de dos clases (negativo y positivo). El modelo se entrenó desde cero con Keras y JAX en local, sin modelo base, y según el autor con asistencia de ChatGPT para programación, entrenamiento, evaluación y documentación.

Los datos proceden de una versión del corpus de Talabat (Dheya Mustafa, 2025, CC BY 4.0). El preprocesamiento incluyó eliminación de diacríticos, normalización de letras, normalización Unicode NFC y control de duplicados. La partición fue de 17.752 ejemplos de entrenamiento, 1.973 de validación y 4.931 de prueba; el vocabulario se construyó únicamente con el conjunto de entrenamiento. La selección de pesos se hizo por menor pérdida de validación con un máximo de cuatro épocas. El autor indica que no se usaron técnicas de RES (remuestreo) ni frases sintéticas adicionales.

## Capacidades

- Clasificación binaria de sentimiento (negativo y positivo) en críticas en árabe, con longitud efectiva máxima de 32 palabras.
- Inferencia ligera mediante ONNX Runtime con un diccionario de tokens en JSON.
- Entrada de texto corto normalizado: el script de ejemplo aplica NFC, colapsa variantes de `أ`, `إ`, `آ`, `ى` y `ة`, elimina diacríticos y signos no árabes.
- No dispone de tool calling, ni de generación de texto, ni de modo de razonamiento (*thinking*), ni de capacidades multimodales.
- No gestiona la clase neutra: las salidas son únicamente dos probabilidades.

## Casos de uso

- Filtrado rápido de reseñas negativas en un panel de opiniones árabes: el modelo asigna probabilidad negativa a cada crítica y permite priorizar las que superan un umbral, con coste de inferencia mínimo.
- Enrutamiento de quejas hacia atención al cliente: las reseñas clasificadas como negativas se dirigen a colas de soporte humano en lugar de recibir respuestas automáticas.
- Monitorización de calidad de un catálogo: agrupar por producto o restaurante el volumen de críticas negativas a partir de un flujo de resultados clasificados.
- Prototipado de sistemas de clasificación en entornos docentes: su tamaño (264.386 parámetros) permite entrenar y desplegar en portátil o en CPU, lo que es útil para enseñar pipelines de PLN sin GPU.
- Base de comparación frente a modelos ligeros: el autor lo contrasta con TF-IDF + LinearSVC para ilustrar que un modelo neuronal pequeño no siempre supera a una línea base estadística.
- Etiquetado asistido en la construcción de datasets: pre-etiquetar críticas y revisar solo las predicciones de baja confianza, reduciendo el coste manual.
- Despliegue periférico: ejecución con ONNX Runtime en contenedores pequeños o dispositivos de recursos limitados donde la latencia de un LLM árabe resultaría prohibitiva.

## Benchmarks y rendimiento

Los datos publicados por el autor se limitan a la precisión y al F1 macro del conjunto de prueba:

| Método | Accuracy | Macro F1 |
|---|---:|---:|
| LSTM | 90,49 % | 0,9014 |
| TF-IDF + LinearSVC | 90,85 % | 0,9059 |

Matriz de confusión publicada (filas = verdad, primero negativa y luego positiva): `[[1765, 284], [185, 2697]]`. No se han publicado resultados en MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la información proporcionada; por el tamaño (264.386 parámetros y embeddings de 8.000 × 32), el modelo ocupa del orden de unos pocos megabytes y puede ejecutarse en CPU.
- GPU recomendadas: no disponibles; el modelo no requiere GPU, aunque puede ejecutarse en cualquier GPU consumer (por ejemplo, RTX 3060 o superiores) sin saturarla.
- Cabe en GPU consumer y en CPU; la inferencia por lotes con ONNX Runtime es la opción natural.
- Opciones de despliegue: Keras (nativo), ONNX Runtime, y los Spaces publicados por el autor (demo y laboratorio de robustez, enlazados más abajo). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no están orientados a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Notebook de Colab: el autor distribuye `notebook.ipynb` para subirlo a Colab y reproducir el entrenamiento e inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thawq · LSTM | 264.386 | 32 tokens | 90,49 % accuracy / 0,9014 F1 macro | no disponible | HF (modelo, Space demo, Space de robustez, dataset) |
| TF-IDF + LinearSVC (línea base del autor) | no disponible | sin límite de secuencia fijo (bolsa de palabras) | 90,85 % accuracy / 0,9059 F1 macro | no disponible | referencia en la model card, no como artefacto |
| Modelos árabes de sentimiento tipo CAMeLBERT / AraBERT | órdenes de magnitud superiores (cientos de millones de parámetros) | cientos o miles de tokens | no comparados por el autor | disponibles (varias) | Hugging Face |

No hay una comparativa publicada por el autor frente a modelos árabes de clasificación de sentimiento preentrenados, por lo que no se ofrecen cifras para esa comparación.

## Limitaciones y advertencias

- Sesgo de dominio: el modelo puede describir el servicio de entrega más que el sentimiento sobre el producto; el autor advierte que la evaluación puede estar capturando atributos procedimentales de los comentarios.
- No reconoce la clase neutral; todo texto se fuerza a positivo o negativo.
- La ventana se trunca a las primeras 32 palabras: críticas largas pierden matiz y contexto.
- Fallos documentados: un ejemplo con negación compuesta del tipo «الخدمة مش ممتازة» fue clasificado como positivo, lo que indica que el modelo no modela bien las negaciones.
- No hay evidencia de generalización al dialecto yemení según el propio autor.
- Licencia de pesos no fijada: no se puede asumir uso comercial sin aclarar la situación con el autor; los datos de origen son CC BY 4.0 y exigen atribución a Talabat, Dheya Mustafa, 2025, según se indica en la model card.
- Advertencia del autor: no debe usarse de forma autónoma para tomar decisiones sobre personas.
- Riesgo de alucinación: no aplica en sentido generativo (no produce texto), pero sí el riesgo de falsas clasificaciones por truncado y por ausencia de negación.
- El repositorio se publicó con 0 descargas y 0 likes, sin más trazabilidad de uso público que los Spaces del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aishaaaaaahdiei3u/thawq-lstm
- Aplicación (Space demo): https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq-lstm-demo
- Laboratorio de robustez (Space): https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq-lab
- Dataset: https://huggingface.co/datasets/Aishaaaaaahdiei3u/thawq-reviews
- Fuente de datos (Talabat, Dheya Mustafa, 2025): https://doi.org/10.17632/gpg5s6g8s7.2
- Licencia de los datos CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Colab (badge incluido en la model card): https://colab.research.google.com/
- Notebook del modelo: `./notebook.ipynb` dentro del repositorio de Hugging Face
