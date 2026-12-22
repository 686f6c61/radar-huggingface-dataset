# HanzuRana/news-popularity-models

## Resumen

`HanzuRana/news-popularity-models` es un paquete de modelos de clasificación tabular entrenados con scikit-learn para predecir si un artículo de noticias online alcanzará al menos 1.400 compartidos sociales. Se basa en el conjunto de datos UCI *Online News Popularity* (39.644 artículos, 58 características) y lo publica el autor HanzuRana (trabajo de Muhammad Hanzala Rana y Muhammad Yawar Abbas) bajo licencia MIT.

No es un modelo de lenguaje ni una red neuronal profunda: es un bundle serializado en `joblib` que contiene varios clasificadores clásicos (Random Forest, AdaBoost, regresión logística, árbol de decisión, KNN y Naive Bayes), junto con el escalador, las medianas de entrenamiento y una proyección PCA 3D para visualización. Su relevancia es práctica y acotada: sirve como referencia reproducible de un flujo de clasificación tabular con métricas publicadas y comparación frente a dos trabajos académicos previos.

El rendimiento es modesto pero coherente con el problema: el mejor modelo (Random Forest) obtiene 0,665 de accuracy y 0,724 de AUC en un split estratificado 80/20 con 7.929 artículos de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificadores tabulares de scikit-learn (Random Forest, AdaBoost, regresión logística, árbol de decisión, KNN, Naive Bayes); no es una red neuronal |
| Parametros totales | No disponible (modelos tabulares clásicos; el tamaño del repo es 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular de 58 características por artículo) |
| Tipos de cuantizacion | No aplica; el bundle se distribuye en `joblib` sin cuantización |
| Idiomas soportados | No disponible (el dataset es de noticias en inglés, pero el modelo opera sobre características numéricas) |
| Licencia | MIT |
| Formato de pesos | `joblib` (`sklearn_bundle.joblib`), más `metrics.json`, `results.csv`, `config.json` y `requirements.txt` |

## Arquitectura y entrenamiento

El paquete agrupa varios clasificadores supervisados de scikit-learn entrenados sobre el dataset UCI *Online News Popularity*, con 39.644 artículos y 58 características. La tarea es binaria: predecir si un artículo superará el umbral de 1.400 compartidos sociales. El bundle incluye la lista de características, las medianas de entrenamiento para imputación, un `StandardScaler` y una proyección PCA 3D de los puntos de artículos.

La evaluación se realizó con un split estratificado 80/20 (7.929 artículos de test). No se documenta en la información disponible el uso de validación cruzada, búsqueda de hiperparámetros, técnicas de reequilibrado de clases ni selección de características más allá de lo que implica el pipeline de scikit-learn. Tampoco se indica el número exacto de árboles o la profundidad de los modelos de conjunto.

## Capacidades

- Clasificación binaria tabular: predice si un artículo alcanzará ≥ 1.400 compartidos sociales a partir de 58 características.
- Inferencia con modelos clásicos de scikit-learn: Random Forest, AdaBoost, regresión logística, árbol de decisión (profundidad 6), KNN (k = 25) y Naive Bayes.
- Preprocesado integrado: escalado con `StandardScaler` e imputación con medianas de entrenamiento incluidas en el bundle.
- Proyección PCA 3D incluida para visualización de los artículos.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Priorización editorial: estimar antes de publicar si un artículo tiene probabilidad alta de superar 1.400 compartidos, para decidir si se promociona en portada o en boletines.
- Planificación de recursos de difusión: usar la probabilidad de viralidad para asignar presupuesto de promoción en redes sociales a los artículos con mayor puntuación.
- Análisis retrospectivo de rendimiento: aplicar el modelo a archivos históricos de noticias para identificar qué combinaciones de características (categoría, día de la semana, número de imágenes, etc.) se asocian con mayor difusión.
- Docencia y reproducción académica: el bundle incluye métricas y comparación con Fernandes et al. (2015) y Tsai y Wu (2022), lo que lo hace útil como ejemplo reproducible de un flujo de clasificación tabular.
- Integración en un panel interno: cargar `sklearn_bundle.joblib` con `joblib` y exponer las predicciones mediante una API ligera o un Space de Gradio (el autor publica uno).
- Visualización exploratoria: la proyección PCA 3D incluida permite construir visualizaciones interactivas de los artículos y sus etiquetas, como en el Space Three.js del autor.
- Filtro de contenidos de bajo rendimiento: descartar o reescribir borradores cuya probabilidad estimada de alcanzar el umbral sea muy baja.

## Benchmarks y rendimiento

Resultados en el split de test estratificado 80/20 (7.929 artículos), según la model card:

| Modelo | Accuracy | AUC | F1 |
|---|---:|---:|---:|
| Random Forest | 0,665 | 0,724 | 0,700 |
| AdaBoost | 0,662 | 0,721 | 0,693 |
| Logistic Regression | 0,655 | 0,708 | 0,684 |
| Decision Tree (depth 6) | 0,638 | 0,687 | 0,662 |
| KNN (k = 25) | 0,637 | 0,685 | 0,651 |
| Naive Bayes | 0,511 | 0,673 | 0,229 |

Referencias publicadas citadas en la model card:

| Trabajo | Modelo | Accuracy | AUC |
|---|---|---:|---:|
| Fernandes, Vinagre y Cortez (2015) | Random Forest | 0,67 | 0,73 |
| Tsai y Wu (2022) | One-Class SVM + Autoencoder | 0,88 | No disponible |

## Requisitos de hardware

- VRAM: no aplica; son modelos tabulares de scikit-learn que se ejecutan en CPU.
- GPU recomendadas: no aplica; no se requiere GPU para la inferencia. El Space de Gradio del autor usa ZeroGPU, pero el bundle en sí no necesita aceleración.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y la carga con `joblib` es inmediata.
- Opciones de despliegue: scripts de Python con `scikit-learn` y `joblib`, API ligera (FastAPI, Flask), Gradio o Space de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de modelos clásicos sobre 58 características, la inferencia por artículo es del orden de milisegundos en CPU, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Datos | Accuracy | AUC | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| HanzuRana/news-popularity-models (Random Forest) | Clasificador tabular scikit-learn | UCI Online News Popularity (39.644 artículos, 58 características) | 0,665 | 0,724 | MIT | Hugging Face |
| Fernandes, Vinagre y Cortez (2015) | Random Forest | Mismo dataset UCI | 0,67 | 0,73 | No disponible | Publicación académica (EPIA 2015) |
| Tsai y Wu (2022) | One-Class SVM + Autoencoder | Mismo dataset UCI | 0,88 | No disponible | No disponible | Publicación académica (Computers & Electrical Engineering) |

No se dispone de información sobre otros paquetes comparables publicados en Hugging Face para esta tarea.

## Limitaciones y advertencias

- Rendimiento limitado: el mejor modelo alcanza 0,665 de accuracy y 0,724 de AUC, lejos del 0,88 reportado por Tsai y Wu (2022); no es adecuado para decisiones de alto impacto sin validación adicional.
- Naive Bayes muestra un F1 de 0,229, muy inferior al resto, lo que indica un desequilibrio de clases mal gestionado en ese modelo concreto.
- Sesgos del dataset: el UCI *Online News Popularity* procede de Mashable y refleja patrones de una plataforma y un período concretos; el modelo puede no generalizar a otros medios, idiomas o épocas.
- Riesgo de sobreajuste a las características del dataset: no se documenta validación cruzada ni búsqueda de hiperparámetros en la información disponible.
- Idiomas: el modelo opera sobre características numéricas, pero el dataset subyacente es de noticias en inglés; no hay evidencia de validez para otros idiomas.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Documentación escasa: no se detallan hiperparámetros, número de árboles, profundidad máxima ni proceso de selección de características.
- No es un modelo de lenguaje: no debe usarse para generación de texto, razonamiento ni tareas fuera de la clasificación tabular descrita.

## Enlaces

- Hugging Face: https://huggingface.co/HanzuRana/news-popularity-models
- Space Gradio API (ZeroGPU): https://huggingface.co/spaces/HanzuRana/News_popularity
- Space 3D Website (Three.js): https://huggingface.co/spaces/HanzuRana/news-popularity-3d
- Dataset UCI Online News Popularity: https://archive.ics.uci.edu/ml/datasets/Online+News+Popularity
- Fernandes, Vinagre y Cortez (2015), EPIA 2015: no disponible en los enlaces proporcionados
- Tsai y Wu (2022), Computers & Electrical Engineering: no disponible en los enlaces proporcionados
