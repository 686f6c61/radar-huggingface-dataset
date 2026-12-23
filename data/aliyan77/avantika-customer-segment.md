# Aliyan77/Avantika-Customer-Segment

## Resumen

Avantika-Customer-Segment es un artefacto de aprendizaje automático clásico publicado en Hugging Face por Aliyan77 (trabajo atribuido en la model card a Avantika Devi y Laveena). No es un modelo de lenguaje ni una red neuronal profunda: se trata de un conjunto de modelos de clustering entrenados con scikit-learn para segmentar clientes a partir de variables RFM (recency, frequency, monetary). El repositorio empaqueta cuatro ficheros `.joblib` que cubren dos enfoques (k-means y PCA + Gaussian Mixture) y dos granularidades (3 y 5 segmentos).

El problema que resuelve es el de segmentación de clientes sobre datos transaccionales de comercio minorista, usando como base el dataset UCI Online Retail. Su relevancia es limitada en el contexto de IA open source: no hay pesos neuronales, no hay tokenizador, no hay ventana de contexto y no se publican idiomas ni licencia. Es útil como ejemplo reproducible de un pipeline tabular (transformación log1p, escalado, reducción de dimensionalidad y clustering) más que como modelo desplegable en producción.

El tamaño del repositorio es de 0,0 GB (prácticamente vacío o con ficheros de muy pequeño tamaño), con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline tabular de scikit-learn: log1p + escalado + k-means, o log1p + escalado + PCA + Gaussian Mixture |
| Parametros totales | no disponible (no es una red neuronal; los hiperparámetros no se detallan) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (artefactos `.joblib` de scikit-learn) |
| Idiomas soportados | no disponible (entrada numérica: recency en días, frequency en pedidos, monetary en GBP) |
| Licencia | no disponible |
| Formato de pesos | `.joblib` (serialización de scikit-learn / joblib) |

## Arquitectura y entrenamiento

El artefacto contiene dos familias de modelos. La familia A aplica una transformación `log1p` sobre las variables RFM, seguida de escalado y k-means, con variantes para k=3 (`model_A_k3.joblib`) y k=5 (`model_A_k5.joblib`). La familia B aplica la misma etapa de `log1p` y escalado, añade una reducción de dimensionalidad mediante PCA y ajusta un Gaussian Mixture Model, también con variantes para 3 y 5 componentes (`model_B_k3.joblib`, `model_B_k5.joblib`).

El entrenamiento se realizó con scikit-learn 1.9.1 sobre el dataset UCI Online Retail. La model card no detalla el número de muestras, el criterio de selección de componentes de PCA, la inicialización de k-means, el número de reinicios ni la estrategia de validación. Tampoco se documenta si hubo eliminación de valores atípicos o de devoluciones, ni el tratamiento de clientes sin identificador. No hay información sobre ajuste fino, refuerzo o validación cruzada.

## Capacidades

- Segmentación de clientes en 3 o 5 grupos a partir de tres variables numéricas: recency (días), frequency (pedidos) y monetary (GBP).
- Clustering no supervisado mediante k-means, con transformación logarítmica previa para mitigar la asimetría de las variables monetarias y de frecuencia.
- Clustering probabilístico mediante Gaussian Mixture sobre componentes principales (PCA), que permite asignaciones blandas si se exponen las probabilidades posteriores.
- Inferencia por lotes sobre tablas tabulares; no hay soporte de texto, visión, audio ni generación.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No hay capacidades multilingües: la entrada es exclusivamente numérica.

## Casos de uso

- Segmentación de cartera de clientes en comercio electrónico: aplicar el pipeline sobre una tabla RFM exportada del CRM para obtener 3 o 5 grupos y asignar acciones comerciales diferenciadas (por ejemplo, clientes de alto valor con frecuencia baja requieren campañas de reactivación).
- Priorización de campañas de retención: usar la variante k-means con 5 segmentos para identificar el grupo de mayor monetary y menor recency y concentrar presupuesto de fidelización en él.
- Análisis exploratorio en cuadernos de ciencia de datos: cargar los `.joblib` con `joblib.load` y reproducir la comparativa entre k-means y PCA + GMM documentada en la model card.
- Prototipado académico de pipelines tabulares: sirve como referencia de un flujo completo (log1p, escalado, PCA, GMM) para prácticas de aprendizaje no supervisado.
- Segmentación de clientes B2B con datos transaccionales agregados: si se dispone de recency, frequency y monetary en la misma escala, el pipeline se puede reentrenar o reutilizar como punto de partida.
- Evaluación comparativa de métricas de clustering: los valores de silhouette y Davies-Bouldin publicados permiten contrastar implementaciones propias frente a este artefacto.

## Benchmarks y rendimiento

La model card incluye métricas internas de calidad de clustering, no benchmarks de tareas de IA:

| Modelo | Segmentos | Silhouette | Davies-Bouldin |
|---|---|---|---|
| k-means | 3 | 0.337 | 1.048 |
| PCA + GMM | 3 | 0.221 | 1.166 |
| k-means | 5 | 0.316 | 0.988 |
| PCA + GMM | 5 | 0.286 | 1.036 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU sobre tablas tabulares.
- GPU recomendadas: no aplica; scikit-learn ejecuta estos modelos en CPU.
- Cabe en cualquier equipo consumer: el coste de inferencia depende del número de filas a puntuar, no de memoria de GPU.
- Despliegue: carga directa con `joblib.load` en Python; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del tamaño del lote y de la máquina. Para tablas de decenas de miles de filas el coste es de milisegundos a segundos en CPU.
- Dependencias: scikit-learn 1.9.1 (versión indicada en la model card) y joblib; conviene fijar la versión para evitar incompatibilidades de deserialización.

## Comparativa con modelos similares

| Modelo | Tipo | Segmentos | Silhouette | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Avantika-Customer-Segment (k-means) | Clustering tabular | 3 / 5 | 0.337 / 0.316 | no disponible | Hugging Face (0 descargas) |
| Avantika-Customer-Segment (PCA + GMM) | Clustering tabular | 3 / 5 | 0.221 / 0.286 | no disponible | Hugging Face (0 descargas) |
| KMeans de scikit-learn (referencia) | Clustering tabular | configurable | no disponible | BSD-3-Clause (scikit-learn) | PyPI |
| GaussianMixture de scikit-learn (referencia) | Clustering tabular | configurable | no disponible | BSD-3-Clause (scikit-learn) | PyPI |

No se han identificado modelos comparables publicados en Hugging Face con la misma tarea y dataset en la información disponible.

## Limitaciones y advertencias

- No se especifica licencia: no se puede asumir uso comercial sin consultar al autor.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño reportado es 0,0 GB; conviene verificar que los ficheros `.joblib` estén realmente presentes y sean descargables.
- El pipeline está entrenado sobre UCI Online Retail (comercio minorista del Reino Unido) y asume exactamente tres variables de entrada: recency en días, frequency en pedidos y monetary en GBP. Aplicarlo a otros dominios o escalas requiere reentrenamiento.
- La transformación `log1p` y el escalado forman parte del pipeline; si se aplican manualmente antes de cargar el modelo se producirá doble transformación.
- Los valores de silhouette (0,221 a 0,337) indican separación moderada entre clústeres; los segmentos pueden solaparse y no deben interpretarse como categorías discretas fiables.
- No hay documentación sobre tratamiento de valores atípicos, clientes sin identificador ni devoluciones, factores que afectan a la calidad de la segmentación.
- Dependencia de la versión de scikit-learn 1.9.1: cargar los `.joblib` con versiones distintas puede fallar o producir resultados inconsistentes.
- No es un modelo de lenguaje: no admite prompts, texto libre ni razonamiento; cualquier uso que requiera esas capacidades queda fuera de su alcance.

## Enlaces

- Hugging Face: https://huggingface.co/Aliyan77/Avantika-Customer-Segment
- Dataset UCI Online Retail (referenciado en la model card): no se proporciona enlace en la información disponible
- Repositorio o paper adicional: no disponible
