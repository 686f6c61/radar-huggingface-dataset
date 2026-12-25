# HanzuRana/news-popularity-models

## Resumen

`HanzuRana/news-popularity-models` es un paquete de modelos de clasificación tabular supervisada que predice si un artículo de noticias online alcanzará la mediana de 1.400 compartidos sociales en el dataset Online News Popularity de la UCI. Lo desarrollan Muhammad Hanzala Rana y Muhammad Yawar Abbas como proyecto académico, y el repositorio agrupa varias alternativas de clasificadores clásicos de scikit-learn (Gradient Boosting, Random Forest, Logistic Regression, AdaBoost, Decision Tree, KNN, Naive Bayes) entrenados sobre un split estratificado 80/20 con 7.929 artículos de test.

No es un modelo de lenguaje ni una red neuronal profunda: es un conjunto de clasificadores tabulares binarios que operan sobre las 61 características numéricas del dataset (métricas de palabras, enlaces, imágenes, día de publicación, etc.). Su relevancia es práctica y docente: sirve como referencia reproducible para tareas de predicción de viralidad en medios digitales y como ejemplo de comparación de algoritmos clásicos con manejo de desbalanceo mediante SMOTE y selección de las 20 características más relevantes.

El modelo con mejor rendimiento reportado es Gradient Boosting (accuracy 0,669, AUC 0,730, F1 0,700), seguido muy de cerca por Random Forest (0,665 / 0,724 / 0,700). El repositorio incluye además una demo interactiva en 3D publicada como Space de Hugging Face y código de entrenamiento y despliegue en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificadores tabulares clásicos de scikit-learn (Gradient Boosting, Random Forest, Logistic Regression, AdaBoost + RF, Decision Tree, KNN k=25, SMOTE + Logistic Regression, Naive Bayes) |
| Parametros totales | no disponible (modelos basados en árboles y regresiones, sin recuento de parámetros publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 61 características por artículo) |
| Tipos de cuantizacion | no aplica (no son redes neuronales) |
| Idiomas soportados | no disponible (la tarea es numérica y el dataset está en inglés) |
| Licencia | MIT |
| Formato de pesos | no disponible (pesos de modelos scikit-learn, presumiblemente pickle/joblib; el repo reporta 0,0 GB) |

## Arquitectura y entrenamiento

El paquete agrupa ocho clasificadores binarios entrenados sobre el dataset Online News Popularity (UCI Machine Learning Repository, doi:10.24432/C5NS3V), con la etiqueta derivada de si el número de compartidos supera la mediana de 1.400. El split es 80/20 estratificado, con 7.929 artículos en test. Se aplican técnicas de preprocesado inspiradas en la literatura: recorte de outliers para los modelos basados en árboles (adaptando el enfoque de Dipali et al., 2025), SMOTE junto con selección de las 20 características principales para la regresión logística (siguiendo a Lou et al., 2023), y Gradient Boosting como clasificador principal (inspirado en Hosseini et al., 2022).

Los autores advierten explícitamente de que sus implementaciones son adaptaciones propias y no réplicas exactas de los papers citados, por lo que las cifras publicadas en esos trabajos no son directamente comparables con las de este repositorio. No se documenta búsqueda de hiperparámetros, validación cruzada, ni calibración de probabilidades.

## Capacidades

- Clasificación binaria tabular: predice si un artículo superará el umbral de 1.400 compartidos sociales a partir de sus 61 características numéricas.
- Comparación interna entre ocho algoritmos con métricas de accuracy, AUC y F1 sobre el mismo split.
- Manejo de desbalanceo mediante SMOTE en la variante de regresión logística.
- Selección de características (top 20) en la variante SMOTE + Logistic Regression.
- Visualización de resultados en una demo 3D publicada como Space de Hugging Face.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: no es un modelo de lenguaje.
- No hay soporte multilingüe declarado; el pipeline es `tabular-classification` y las entradas son numéricas.

## Casos de uso

- Priorización editorial en medios digitales: dado un borrador con sus métricas estructurales (número de palabras, enlaces, imágenes, palabras clave en título, día de la semana), el clasificador estima la probabilidad de superar 1.400 compartidos y permite ordenar la cola de publicación.
- Planificación de campañas en redes sociales: usar la probabilidad de viralidad como señal previa para decidir si se promociona un artículo con presupuesto pagado o se reserva para distribución orgánica.
- Filtrado en agregadores de noticias: clasificar automáticamente feeds entrantes y destacar en portada los candidatos con mayor probabilidad de tracción social.
- Investigación académica reproducible: base de comparación para trabajos sobre predicción de popularidad de noticias, con código de entrenamiento y métricas públicas para replicar o superar.
- Docencia en machine learning tabular: ejemplo completo de pipeline con split estratificado, SMOTE, selección de características y comparación de ocho clasificadores clásicos.
- Análisis retrospectivo de audiencia: aplicar los modelos a archivos históricos de un medio para identificar patrones de características asociados a artículos virales y alimentar informes de contenido.
- Demo interactiva para comunicación interna: el Space 3D permite a equipos no técnicos explorar el paisaje de 2.500 artículos reales y entender el umbral de decisión.

## Benchmarks y rendimiento

Resultados reportados por los autores sobre el split 80/20 estratificado (7.929 artículos de test):

| Modelo | Basado en | Accuracy | AUC | F1 |
|---|---|---|---|---|
| Gradient Boosting | Hosseini et al., 2022 | 0,669 | 0,730 | 0,700 |
| Random Forest | baseline | 0,665 | 0,724 | 0,700 |
| Logistic Regression | baseline | 0,655 | 0,708 | 0,684 |
| AdaBoost + Random Forest | Dipali et al., 2025 | 0,644 | 0,686 | 0,682 |
| Decision Tree | baseline | 0,638 | 0,687 | 0,662 |
| KNN (k=25) | baseline | 0,637 | 0,685 | 0,651 |
| SMOTE + Logistic Regression | Lou et al., 2023 | 0,629 | 0,674 | 0,643 |
| Naive Bayes | baseline | 0,511 | 0,673 | 0,229 |

No se han publicado resultados de benchmarks adicionales fuera de los anteriores.

## Requisitos de hardware

- Inferencia en CPU: los clasificadores de scikit-learn (árboles, regresión logística, KNN) se ejecutan en CPU en milisegundos por lote de miles de filas; no requieren GPU.
- VRAM: no aplica; el pipeline es tabular y no usa aceleración por GPU.
- GPU recomendadas: no aplica; cualquier máquina con Python y scikit-learn es suficiente.
- Cabe en cualquier portátil consumer, Raspberry Pi o contenedor pequeño.
- Opciones de despliegue: script Python con scikit-learn, API Space de Hugging Face (los autores mencionan un Space de API reemplazable con `deploy_to_hf.py --replace-old`), servidor HTTP estático para la demo 3D (`python -m http.server -d web`) y despliegue en cualquier entorno que cargue los ficheros de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza de los modelos (árboles y regresiones sobre 61 características) se espera del orden de microsegundos a milisegundos por muestra en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HanzuRana/news-popularity-models (Gradient Boosting) | Clasificador tabular | no disponible | no aplica | Acc 0,669, AUC 0,730, F1 0,700 | MIT | Hugging Face |
| Hosseini et al., 2022 (referencia) | Regresión/clasificación tabular | no disponible | no aplica | no disponible en la información proporcionada | no disponible | Paper IEEE |
| Dipali et al., 2025 (referencia) | Regresión con AdaBoost + RF | no disponible | no aplica | no disponible en la información proporcionada | no disponible | Paper IEEE |
| Lou et al., 2023 (referencia) | Regresión logística reducida | no disponible | no aplica | no disponible en la información proporcionada | no disponible | Paper IEEE |

Los papers de referencia no publican sus métricas en la información disponible y los propios autores advierten de que sus adaptaciones no son réplicas exactas, por lo que la comparación directa no es posible con los datos proporcionados.

## Limitaciones y advertencias

- Rendimiento modesto: el mejor modelo alcanza 0,669 de accuracy y 0,730 de AUC, lo que implica un margen de error sustancial en la predicción de viralidad; no debe usarse como única señal de decisión editorial.
- No es un modelo de lenguaje: no procesa texto libre, solo características tabulares precalculadas del dataset Online News Popularity; no puede aplicarse directamente a artículos sin extraer antes esas 61 variables.
- Sesgo de dominio: entrenado exclusivamente con el dataset UCI (artículos de Mashable de 2013-2015); su comportamiento en medios actuales, otros idiomas u otras plataformas no está validado.
- Naive Bayes muestra un F1 de 0,229, indicativo de un clasificador muy descalibrado para la clase positiva; no se recomienda su uso en producción.
- No se documentan análisis de calibración de probabilidades, intervalos de confianza ni validación cruzada; las métricas provienen de un único split.
- La licencia MIT permite uso comercial, pero el dataset UCI subyacente tiene sus propias condiciones de atribución (doi:10.24432/C5NS3V) que deben respetarse.
- El repositorio reporta un tamaño de 0,0 GB, lo que sugiere que los pesos pueden no estar subidos o son muy pequeños; conviene verificar la disponibilidad real de los ficheros antes de integrarlo.
- Las referencias a un "old API Space" en el script de despliegue indican que puede haber endpoints heredados; comprobar cuál es el vigente.

## Enlaces

- Hugging Face: https://huggingface.co/HanzuRana/news-popularity-models
- Space demo 3D: https://huggingface.co/spaces/HanzuRana/news-popularity-3d
- Código en GitHub: https://github.com/bsai24108174-lang/news-popularity
- Dataset Online News Popularity (UCI): doi:10.24432/C5NS3V
- Referencia 1 (Hosseini et al., 2022): https://ieeexplore.ieee.org/document/9989268
- Referencia 2 (Dipali et al., 2025): https://ieeexplore.ieee.org/document/11379123
- Referencia 3 (Lou et al., 2023): https://ieeexplore.ieee.org/document/10336574
