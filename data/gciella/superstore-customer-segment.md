# Gciella/superstore-customer-segment

## Resumen

`Gciella/superstore-customer-segment` es un modelo de clasificación tabular multiklase publicado en Hugging Face por Graciela Angelica Hensen (Universitas Universal) como proyecto final de la asignatura Business Data Science. Su objetivo es predecir el segmento de cliente (`Consumer`, `Corporate` o `Home Office`) a partir de variables transaccionales del conocido dataset Superstore Sales, ampliamente utilizado en docencia y análisis de negocio.

No se trata de un modelo de lenguaje ni de una red neuronal: es un pipeline de scikit-learn serializado con joblib, con un escalador y un codificador one-hot que transforman 18 columnas originales en 28 características de entrada. El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia MIT.

Su relevancia es fundamentalmente educativa y metodológica: sirve como ejemplo reproducible de un flujo completo de clasificación tabular (preprocesado, escalado, one-hot encoding y evaluación estratificada) sobre un dataset de negocio real. Los resultados publicados son modestos (accuracy macro de 0,5066 y ROC-AUC de 0,6028), lo que lo sitúa por encima del azar en un problema de tres clases pero lejos de un rendimiento de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn (clasificador tabular; algoritmo concreto no especificado en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (entrada tabular de 28 caracteristicas) |
| Tipos de cuantizacion | no aplica (artefactos joblib, no pesos de red neuronal) |
| Idiomas soportados | no disponible (las etiquetas de clase estan en ingles: Consumer, Corporate, Home Office) |
| Licencia | MIT |
| Formato de pesos | joblib (`model_churn.joblib`, `scaler.joblib`, `feature_names.joblib`) |

## Arquitectura y entrenamiento

La model card no detalla el algoritmo concreto de clasificación empleado (regresión logística, random forest, gradient boosting u otro), por lo que este dato debe considerarse no disponible. Lo que sí se documenta es el pipeline de preprocesado: partiendo de 18 columnas originales del dataset Superstore Sales, se aplica one-hot encoding a las variables categóricas (`Ship Mode`, `Region`, `Category`, `Sub-Category`) y escalado a las numéricas (`Sales`, `Order Year`, `Order Month`, `Shipping Days`), resultando en 28 características de entrada.

El entrenamiento se realizó sobre el Superstore Sales Dataset (9.800 filas), con una partición estratificada del 80/20: 7.840 filas para entrenamiento y 1.960 para prueba. La variable objetivo es `Segment` con tres clases. No se menciona uso de validación cruzada, búsqueda de hiperparámetros, técnicas de balanceo de clases ni regularización específica. Los outliers de `Sales` se conservaron deliberadamente según el autor.

## Capacidades

- Clasificación multiklase tabular en tres categorías de segmento de cliente: `Consumer`, `Corporate` y `Home Office`.
- Ingesta de características mixtas (numéricas y categóricas) mediante un pipeline reproducible de escalado y one-hot encoding.
- Predicción por lotes sobre DataFrames de pandas, previa alineación de columnas con `feature_names.joblib`.
- Distribución de artefactos independientes (modelo, escalador y lista de características) que permite reutilizar el preprocesado en nuevos datos.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- No dispone de capacidades multilingües ni de modo de razonamiento extendido.

## Casos de uso

- Docencia y aprendizaje de pipelines de machine learning tabular: el repositorio ejemplifica el ciclo completo (carga, preprocesado, escalado, entrenamiento y evaluación estratificada) y puede reproducirse íntegramente con scikit-learn y joblib.
- Prototipado rápido de segmentación de clientes en entornos retail: dado un conjunto de transacciones con las mismas columnas que Superstore, el modelo devuelve una etiqueta de segmento que puede servir como línea base antes de invertir en un modelo más elaborado.
- Análisis exploratorio de negocio: permite etiquetar transacciones históricas y estudiar la distribución de segmentos por región, categoría o modo de envío mediante agregaciones posteriores en pandas.
- Validación de hipótesis sobre datos sintéticos o de práctica: al ser un modelo ligero y de licencia MIT, se puede integrar en cuadernos de análisis sin dependencias pesadas ni GPU.
- Comparación de técnicas de preprocesado: el pipeline serializado permite intercambiar el clasificador subyacente y medir el impacto del escalado y el one-hot encoding en las métricas.
- Ejemplo de publicación de artefactos en Hugging Face Hub: ilustra el patrón de subir modelo, scaler y lista de features por separado y cargarlos con `hf_hub_download`, útil para equipos que quieran replicar la estructura en proyectos internos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el 20% de prueba reservado (1.960 filas, partición estratificada), con media macro:

| Metrica (macro) | Valor |
|---|---|
| Accuracy | 0,5066 |
| Precision | 0,4427 |
| Recall | 0,4243 |
| F1-score | 0,4277 |
| ROC-AUC | 0,6028 |

No se han publicado comparaciones con otros modelos ni resultados por clase en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el pipeline de scikit-learn no requiere GPU; cualquier máquina con Python y las dependencias (`scikit-learn`, `joblib`, `pandas`, `huggingface_hub`) puede ejecutarlo.
- VRAM estimada: 0 GB (no aplica).
- GPU recomendadas: ninguna; no hay aceleración por GPU en el flujo documentado.
- Cabe en cualquier equipo consumer, incluidos portátiles de gama baja y entornos serverless con poca memoria.
- Opciones de despliegue: scripts de Python, notebooks de Jupyter, FastAPI o Flask como envoltorio HTTP, o funciones serverless (AWS Lambda, Cloud Functions). No aplican vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; al tratarse de un clasificador tabular con 28 características, la inferencia por lote es del orden de milisegundos por fila en CPU, aunque el autor no publica mediciones.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables publicados en la misma categoría (clasificación tabular de segmentos de cliente sobre Superstore) en la información proporcionada. Como referencia metodológica, cualquier clasificador de scikit-learn (regresión logística, random forest, gradient boosting) entrenado sobre las mismas 28 características sería un punto de comparación directo, pero no se han publicado resultados de dichos alternativas junto a este modelo.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gciella/superstore-customer-segment | no aplica | no aplica | Accuracy 0,5066; ROC-AUC 0,6028 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento limitado: accuracy macro de 0,5066 en tres clases indica una capacidad discriminativa baja; no es adecuado para decisiones de negocio automatizadas sin supervisión humana.
- Validez restringida al dominio: el autor advierte que el modelo solo es válido para poblaciones y patrones de transacción retail similares a los del dataset de entrenamiento.
- Los outliers de `Sales` se conservaron, lo que puede sesgar las predicciones en distribuciones de ventas muy distintas a la original.
- Relación estadística, no causal: las predicciones no deben interpretarse como relaciones causa-efecto entre variables y segmento.
- El nombre del fichero del modelo (`model_churn.joblib`) no coincide con la tarea declarada (segmentación), lo que puede generar confusión en la integración.
- La model card está redactada en indonesio; no hay documentación en castellano ni en inglés.
- No se especifica el algoritmo subyacente, la versión de scikit-learn ni las semillas, lo que dificulta la reproducibilidad exacta.
- Licencia MIT: permite uso comercial y modificación, pero sin garantías; conviene conservar el aviso de copyright.
- Sin métricas por clase ni matriz de confusión publicadas, no es posible evaluar si el modelo falla sistemáticamente en alguna de las tres categorías.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gciella/superstore-customer-segment
- Dataset original (Kaggle): https://www.kaggle.com/datasets/rohitsahoo/sales-forecasting
- Repositorio de scikit-learn: https://scikit-learn.org
- Documentación de joblib: https://joblib.readthedocs.io
- Documentación de huggingface_hub: https://huggingface.co/docs/huggingface_hub
