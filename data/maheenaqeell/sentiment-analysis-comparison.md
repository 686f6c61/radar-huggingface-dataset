# maheenaqeell/sentiment-analysis-comparison

## Resumen

`sentiment-analysis-comparison` es un repositorio de investigación publicado por el usuario `maheenaqeell` en Hugging Face que no contiene una red neuronal, sino dos clasificadores clásicos de machine learning entrenados con scikit-learn para análisis de sentimiento en reseñas de clientes: un SVM lineal y un modelo híbrido K-Means + regresión logística. El proyecto compara ambos enfoques sobre un subconjunto de 58.648 reseñas de Amazon de teléfonos móviles desbloqueados, clasificando cada texto en tres categorías (positivo, negativo y neutro) a partir de características TF-IDF de 10.000 dimensiones.

El interés del repositorio es metodológico y educativo: documenta de forma reproducible el pipeline completo (preprocesado, vectorización, entrenamiento, evaluación y benchmarking de latencia), con resultados medidos sobre un conjunto de test de 11.730 reseñas. Los artefactos serializados ocupan apenas 610 KiB (SVM + vectorizador) y 1.029 KiB (híbrido + vectorizador), lo que permite inferencia en CPU con latencias de 1,37 ms y 3,88 ms por reseña respectivamente. Es relevante como línea base ligera frente a modelos transformer para tareas de clasificación de texto en inglés con requisitos de recursos mínimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal: SVM lineal (Modelo A) y K-Means (k=3) + regresión logística (Modelo B), ambos sobre TF-IDF |
| Parametros totales | No disponible (modelos lineales/clustering serializados con Joblib; tamaño en disco: 235,28 KiB SVM y 653,84 KiB K-Means+LR) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: TF-IDF con n-gramas (1, 2) y max_features=10.000, sin ventana de contexto |
| Tipos de cuantizacion | No aplica (artefactos Joblib `.pkl`, no hay pesos en safetensors ni GGUF) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Joblib (`.pkl`): `svm_model.pkl`, `kmeans_model.pkl`, `logistic_regression_model.pkl`, `tfidf_vectorizer.pkl` |

## Arquitectura y entrenamiento

El Modelo A es un SVM lineal con C=1,0, `class_weight=balanced`, máximo de 5.000 iteraciones y semilla 42, entrenado sobre vectores TF-IDF de 10.000 características (n-gramas de 1 a 2, `min_df=2`, frecuencia de término sublineal activada). El Modelo B combina las 10.000 características TF-IDF con tres características adicionales de distancia a los centroides de un K-Means (k=3, 10 inicializaciones, 300 iteraciones, semilla 42), dando 10.003 entradas para la regresión logística. Tanto el vectorizador como el K-Means se ajustaron exclusivamente sobre el conjunto de entrenamiento para evitar fuga de datos.

El dataset de origen es "Amazon Reviews - Unlocked Mobile Phones" de Kaggle (licencia CC0), con 413.840 reseñas originales de las que se muestrearon 60.000 y quedaron 58.648 tras el preprocesado (eliminación de nulos, duplicados, URL, caracteres no alfabéticos y espacios sobrantes, más conversión a minúsculas). El split estratificado 80/20 resultó en 46.918 muestras de entrenamiento y 11.730 de test. Las etiquetas se derivan de la puntuación: 1-2 negativo, 3 neutro, 4-5 positivo, con distribución 37.088 positivas, 16.286 negativas y 5.274 neutras. No hubo RLHF ni DPO; el proyecto se inspira en dos papers (Özmen y Gündüz, 2025, sobre SVM; Hassan et al., 2023, sobre K-Means + regresión logística) sin reproducirlos exactamente.

## Capacidades

- Clasificación de texto en inglés en tres clases de sentimiento (positivo, negativo, neutro) sobre reseñas de productos.
- Extracción de características TF-IDF con n-gramas (1, 2) y 10.000 dimensiones.
- Inferencia muy rápida en CPU: 1,37 ms por reseña (SVM) y 3,88 ms (híbrido), incluyendo preprocesado y transformación.
- Manejo de desbalance de clases mediante `class_weight=balanced` en el SVM.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (solo inglés).
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Análisis de reseñas de productos en e-commerce: el SVM procesa cada reseña en 1,37 ms, lo que permite clasificar catálogos completos de decenas de miles de opiniones en minutos sobre CPU sin GPU.
- Monitorización de satisfacción de clientes en tiempo casi real: el modelo híbrido, con mayor recall macro (71,79 %), es preferible cuando interesa no perder casos de sentimiento neutro o negativo en un panel de alertas.
- Línea base para proyectos de investigación: sirve como referencia cuantitativa (accuracy 82,41 % en SVM) frente a la que medir modelos transformer en tareas de clasificación de sentimiento en inglés.
- Aplicaciones web ligeras de análisis de sentimiento: los artefactos de 610 KiB (SVM + vectorizador) caben en cualquier servidor o incluso en funciones serverless con límites de memoria muy bajos.
- Filtrado previo en pipelines de datos: clasificar automáticamente reseñas antes de pasarlas a un LLM más costoso, reduciendo el volumen de texto que llega a etapas caras.
- Demostraciones educativas de machine learning clásico: el repositorio documenta de forma reproducible el flujo completo (preprocesado, TF-IDF, entrenamiento, evaluación), útil para enseñar comparación de modelos.
- Detección de quejas en soporte postventa: con F1 de 80,74 % (SVM) y 81,00 % (híbrido) en la clase negativa, es viable para triaje inicial de reseñas con quejas hacia un equipo humano.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 11.730 reseñas de test:

| Metrica | SVM | K-Means + LR |
|---|---:|---:|
| Accuracy | 82,41 % | 80,12 % |
| Precision macro | 66,78 % | 67,95 % |
| Recall macro | 67,48 % | 71,79 % |
| F1 macro | 67,11 % | 68,65 % |
| Tiempo de entrenamiento (s) | 10,8682 | 47,7911 |
| Inferencia por reseña (ms) | 1,3660 | 3,8828 |
| Tamano del modelo (KiB) | 235,28 | 653,84 |
| Tamano combinado con TF-IDF (KiB) | 610,30 | 1.028,87 |
| Predicciones correctas | 9.667 | 9.398 |
| Predicciones incorrectas | 2.063 | 2.332 |

F1 por clase:

| Sentimiento | SVM | K-Means + LR |
|---|---:|---:|
| Negativo | 80,74 % | 81,00 % |
| Neutro | 29,65 % | 35,82 % |
| Positivo | 90,95 % | 89,14 % |

El benchmarking de inferencia se realizó con 1.000 reseñas de test y cinco mediciones repetidas en Google Colab; excluye carga del modelo y latencia de red. El SVM es aproximadamente 2,84 veces más rápido en inferencia y requiere menos tiempo de entrenamiento y almacenamiento; el híbrido obtiene mejor precisión, recall y F1 macro, y clasifica mejor el sentimiento neutro.

## Requisitos de hardware

- VRAM: no requiere GPU; los modelos son lineales/clustering sobre TF-IDF y se ejecutan en CPU.
- GPU recomendadas: ninguna; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo consumer, incluidos portátiles y entornos sin acelerador.
- Opciones de despliegue: carga directa con Joblib en Python (scikit-learn), exposición mediante FastAPI, Flask o funciones serverless; no aplica vLLM, llama.cpp, Ollama ni TGI porque no hay pesos en formatos de LLM.
- Latencia estimada: 1,37 ms por reseña (SVM) y 3,88 ms (híbrido) en el entorno de medición del autor (Google Colab), incluyendo preprocesado y predicción.
- Throughput estimado: no disponible de forma explícita; a partir de la latencia por reseña, el SVM procesaría del orden de 700 reseñas por segundo en un solo hilo, aunque el dato no está publicado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Accuracy (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `maheenaqeell/sentiment-analysis-comparison` (SVM) | TF-IDF + SVM lineal | No disponible (235 KiB en disco) | No aplica | 82,41 % | Apache 2.0 | Hugging Face |
| `maheenaqeell/sentiment-analysis-comparison` (K-Means + LR) | TF-IDF + K-Means + regresión logística | No disponible (654 KiB en disco) | No aplica | 80,12 % | Apache 2.0 | Hugging Face |
| Alternativas transformer de clasificación de sentimiento en inglés | Red neuronal preentrenada | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con modelos transformer en la información proporcionada; la comparación entre los dos modelos del propio repositorio es la única disponible.

## Limitaciones y advertencias

- El dataset está desbalanceado (37.088 positivas frente a 5.274 neutras), lo que penaliza la clase neutra: F1 de 29,65 % (SVM) y 35,82 % (híbrido).
- Las etiquetas de sentimiento se derivan de las puntuaciones de estrellas, no de anotación manual del texto, lo que introduce ruido en la supervisión.
- El modelo no captura sarcasmo, ambigüedad contextual ni sentimientos mixtos, según reconoce el propio autor.
- Solo admite inglés; no hay soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero los artefactos son `.pkl` serializados con Joblib, por lo que solo deben cargarse desde fuentes de confianza (riesgo de ejecución de código arbitrario al deserializar).
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño del repo figura como 0,0 GB, lo que sugiere que los artefactos podrían no estar subidos o ser muy pequeños; conviene verificar la disponibilidad real de los `.pkl` antes de integrarlo.
- El rendimiento está medido sobre un único dataset de reseñas de móviles de Amazon; la generalización a otros dominios o productos no está evaluada.

## Enlaces

- Hugging Face: https://huggingface.co/maheenaqeell/sentiment-analysis-comparison
- Dataset de origen (Kaggle): https://www.kaggle.com/datasets/PromptCloudHQ/amazon-reviews-unlocked-mobile-phones
- Paper 1 (Özmen y Gündüz, 2025): no disponible enlace directo en la información proporcionada
- Paper 2 (Hassan et al., 2023): no disponible enlace directo en la información proporcionada
