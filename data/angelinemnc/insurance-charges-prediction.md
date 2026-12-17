# AngelineMNC/insurance-charges-prediction

## Resumen

`AngelineMNC/insurance-charges-prediction` es un modelo de regresion tabular basado en Random Forest Regressor (scikit-learn) que estima el coste de un seguro medico (`charges`) a partir de ocho variables sociodemograficas y de salud: edad, IMC, numero de hijos, sexo, condicion de fumador y region de residencia. Lo desarrolla Angeline en el marco de un proyecto de la asignatura MN1135 Business Data Science (Universidad Universal, curso 2026/2027) y se publica en Hugging Face bajo licencia MIT.

No es un modelo de lenguaje ni una red neuronal: es un estimador clasico de machine learning serializado con `joblib` que se carga con `joblib.load` y se invoca mediante `predict` sobre un DataFrame de pandas. Su relevancia es practica y acotada: sirve como ejemplo reproducible de pipeline completo (One-Hot Encoding con `drop_first=True`, seleccion de hiperparametros con GridSearchCV y evaluacion sobre un 20 % de test) aplicado al clasico dataset Medical Cost Personal de Kaggle (1.337 filas).

El modelo alcanza un R² de 0,8983 en test con 200 arboles, profundidad maxima 10 y minimo de 5 muestras por hoja, lo que lo hace util como referencia docente y como linea base para tareas de tarificacion sencilla, pero no como componente de produccion en aseguradoras reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Regressor (scikit-learn), ensemble de arboles de decision |
| Parametros totales | no disponible (no aplica: modelo basado en arboles, no en pesos neuronales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada tabular de 8 columnas) |
| Tipos de cuantizacion | no disponible (formato joblib, sin cuantizacion) |
| Idiomas soportados | no disponible (no aplica: entrada numerica y categorica codificada) |
| Licencia | MIT |
| Formato de pesos | joblib (artefactos `model_asuransi.joblib`, `scaler.joblib`, `feature_names.joblib`) |

Parametros del estimador: `n_estimators=200`, `max_depth=10`, `min_samples_leaf=5`.

## Arquitectura y entrenamiento

El modelo es un Random Forest Regressor de scikit-learn, es decir, un ensemble de 200 arboles de decision entrenados con bagging y seleccion aleatoria de subconjuntos de caracteristicas en cada division. Los hiperparametros indicados (`n_estimators=200`, `max_depth=10`, `min_samples_leaf=5`) son el resultado de una busqueda con GridSearchCV segun la model card. El pipeline de preprocesamiento aplica One-Hot Encoding con `drop_first=True` sobre las variables categoricas, dejando la region Northeast como categoria base, y produce un vector de 8 caracteristicas de entrada: `age`, `bmi`, `children`, `sex_male`, `smoker_yes`, `region_northwest`, `region_southeast` y `region_southwest`.

El entrenamiento se realiza sobre el Medical Cost Personal Dataset (`insurance.csv`, 1.337 filas, origen Kaggle) con la columna `charges` como variable objetivo de regresion. La model card indica que el Random Forest se entrena sin escalado, de modo que el `scaler.joblib` incluido en el repositorio no se aplica en inferencia; la evaluacion se hace sobre un 20 % de datos reservados como test. No se documentan tecnicas de regularizacion adicionales, validacion cruzada detallada, ni procesamiento de valores atipicos o faltantes.

## Capacidades

- Regresion tabular sobre 8 caracteristicas numericas y binarias codificadas previamente.
- Prediccion puntual del coste de seguro medico (`charges`) en unidades monetarias del dataset original (USD).
- Carga e inferencia mediante `joblib` y `huggingface_hub.hf_hub_download`, sin dependencias de GPU.
- Integracion directa con pandas: la model card muestra un ejemplo de construccion de DataFrame, reindexado de columnas con `reindex(columns=features, fill_value=0)` y llamada a `predict`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.
- No tiene capacidades multilingues: las entradas son numericas y las categorias se codifican manualmente antes de la inferencia.

## Casos de uso

- Linea base docente para practicas de regresion: el pipeline completo (carga del CSV, One-Hot Encoding, GridSearchCV, evaluacion con MAE/MSE/RMSE/R²) es reproducible y sirve para ensenar validacion y seleccion de hiperparametros en asignaturas de ciencia de datos.
- Estimacion rapida de primas en prototipos academicos: permite obtener una cifra orientativa de `charges` a partir de edad, IMC, hijos, sexo, tabaquismo y region para demostrar el flujo de un modelo de tarificacion.
- Analisis exploratorio de sensibilidad: variando una sola caracteristica (por ejemplo `smoker_yes`) y manteniendo el resto fijas se pueden ilustrar los efectos marginales que el bosque ha aprendido sobre el dataset.
- Comparacion de algoritmos en entornos de investigacion: sirve como referencia frente a regresiones lineales, Gradient Boosting o XGBoost sobre el mismo conjunto de datos para discutir sesgo-varianza.
- Benchmarking de pipelines de despliegue ligeros: al ocupar `joblib` y no requerir GPU, es util para probar flujos de `hf_hub_download` + carga + inferencia en entornos sin acelerador.
- Ejercicios de evaluacion de modelos: los valores de MAE (2444,93), MSE (18.688.036,16), RMSE (4322,97) y R² (0,8983) sobre el 20 % de test permiten practicar la interpretacion de metricas de regresion.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el 20 % de datos de test del Medical Cost Personal Dataset:

| Metrica | Valor |
|---|---:|
| MAE | 2444,9311 |
| MSE | 18.688.036,1634 |
| RMSE | 4322,9661 |
| R² | 0,8983 |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: 0 GB. El modelo es un Random Forest serializado en `joblib` y se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU. Cualquier CPU moderna es suficiente para inferencia puntual.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU dedicada, Raspberry Pi y contenedores de bajo consumo.
- Opciones de despliegue: script Python con `joblib` y `huggingface_hub`; exposicion mediante FastAPI, Flask o Streamlit; integracion en pipelines de scikit-learn. No aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por la naturaleza del estimador (200 arboles de profundidad 10) la inferencia puntual es del orden de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se han publicado comparaciones con otros modelos en la informacion disponible. Como referencia contextual, alternativas habituales para la misma tarea sobre el mismo dataset serian LinearRegression, GradientBoostingRegressor o XGBoost, pero no se dispone de sus metricas en esta ficha para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | R² en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AngelineMNC/insurance-charges-prediction | no aplica (Random Forest, 200 arboles) | no aplica (8 features) | 0,8983 | MIT | Hugging Face |
| Alternativas (LinearRegression, XGBoost, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado sobre 1.337 filas del Medical Cost Personal Dataset; la model card advierte explicitamente de que los resultados no representan necesariamente a otras poblaciones ni a condiciones de aseguradoras de otras regiones.
- Solo usa las 8 caracteristicas del dataset; factores relevantes en tarificacion real (historial clinico, siniestralidad, antiguedad, coberturas) no se consideran.
- Las predicciones son estimaciones y no garantizan correspondencia con el coste real del seguro.
- No se ha evaluado sobre datos de otros periodos o fuentes; la generalizacion esta sin verificar.
- El modelo captura correlaciones, no relaciones causa-efecto entre las variables y `charges`.
- Riesgo de sesgo: variables como `sex_male`, `smoker_yes` y `region_*` pueden inducir predicciones discriminatorias si se aplican a decisiones reales de tarificacion; no se documenta ninguna auditoria de equidad.
- Licencia MIT: permite uso comercial y modificacion siempre que se conserve el aviso de copyright; aun asi, su uso en produccion aseguradora requeriria reentrenamiento y validacion regulatoria adicional.
- El `scaler.joblib` incluido no se aplica en inferencia segun la model card; quien reutilice el pipeline debe respetar esa indicacion para no introducir discrepancias entre entrenamiento y prediccion.
- No hay informacion sobre tratamiento de valores faltantes, atipicos ni sobre el rango de entrada valido; entradas fuera de la distribucion del dataset pueden producir predicciones poco fiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AngelineMNC/insurance-charges-prediction
- Dataset original (Kaggle): https://www.kaggle.com/datasets/mirichoi0218/insurance
