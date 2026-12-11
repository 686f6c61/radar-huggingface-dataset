# Minee12/ds-salary-gradient-boosting

## Resumen

`ds-salary-gradient-boosting` es un modelo de regresión tabular publicado por el usuario Minee12 en Hugging Face. No es un modelo de lenguaje ni una red neuronal: es un `GradientBoostingRegressor` de scikit-learn serializado con joblib que predice el salario anual en dólares estadounidenses de un profesional del sector de datos a partir de variables categóricas y numéricas como el nivel de experiencia, el puesto, el país de residencia, el país de la empresa, el tamaño de la empresa, el tipo de empleo y el porcentaje de trabajo remoto.

El modelo se desarrolló como trabajo de evaluación final de la asignatura MN1135 Business Data Science (autora: Jasmine Liu, NIM 2025121076) y se entrenó sobre el conjunto de datos público Data Science Salaries 2023 de Kaggle, tras eliminar 1.171 filas duplicadas, quedando 2.584 registros divididos en 2.067 de entrenamiento y 517 de prueba. El artefacto incluye el pipeline completo (imputación, codificación one-hot y estimador), de modo que acepta datos crudos sin preprocesamiento manual.

Su relevancia es acotada y de carácter didáctico: sirve como ejemplo reproducible de un flujo completo de machine learning tabular (tuning de hiperparámetros, evaluación con RMSE, MAE y R², empaquetado con joblib y demo en Gradio), no como componente listo para producción. El rendimiento es moderado (R² ≈ 0,3985 en test), lo que refleja tanto la simplicidad del modelo como la limitación intrínseca del conjunto de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de árboles de decisión (`GradientBoostingRegressor` de scikit-learn, loss `squared_error`) |
| Parametros totales | No aplica (modelo de árboles; 324 estimadores, profundidad máxima 4). No se reporta el número de nodos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular de 8 características) |
| Tipos de cuantizacion | No disponible (no aplica; artefacto joblib) |
| Idiomas soportados | Indonesio (`id`) según metadatos; las categorías internas del dataset están en inglés |
| Licencia | MIT |
| Formato de pesos | `.joblib` (scikit-learn 1.6.1), más `preprocessing_config.json`, `model_columns.json` y `feature_names.joblib` |

Hiperparámetros del estimador reportados en la model card:

| Hiperparámetro | Valor |
|---|---|
| `n_estimators` | 324 |
| `learning_rate` | 0,02335 |
| `max_depth` | 4 |
| `max_features` | 0,7 |
| `min_samples_leaf` | 4 |
| `min_samples_split` | 14 |
| `subsample` | 0,799432733244268 |
| `loss` | `squared_error` |

## Arquitectura y entrenamiento

El modelo es un ensamblado de boosting por gradiente sobre árboles de regresión CART, implementado en scikit-learn. Cada uno de los 324 árboles se ajusta secuencialmente sobre el residuo del anterior, con una tasa de aprendizaje de 0,02335 y submuestreo estocástico del 79,9 % de las filas por iteración (`subsample`). La profundidad máxima de 4 y el mínimo de 4 muestras por hoja actúan como regularización para evitar sobreajuste en un conjunto de datos pequeño. El preprocesamiento es un `Pipeline` que encadena un imputador y un `OneHotEncoder` sobre las variables categóricas (`experience_level`, `employment_type`, `job_title`, `employee_residence`, `company_location`, `company_size`); no se aplica `StandardScaler` porque los modelos basados en árboles son invariantes a la escala.

El entrenamiento se realizó sobre 2.067 filas del dataset Data Science Salaries 2023 (Kaggle, autor Arnab Chaki), con partición 80:20 y `random_state=42`. No se documenta búsqueda de hiperparámetros más allá de indicar que el modelo es «hasil tuning» (resultado de un ajuste), sin especificar el método (grid, random o bayesiano) ni el espacio explorado. No hay fases de RLHF, DPO ni ajuste por preferencias, al no tratarse de un modelo generativo. No se reporta el número de tokens ni composición de corpus, por la misma razón.

## Capacidades

- Regresión tabular: predice un valor continuo (`salary_in_usd`) a partir de 8 características de entrada.
- Acepta datos crudos: el pipeline interno gestiona imputación y codificación one-hot, por lo que el usuario no necesita preprocesar manualmente.
- Validación de categorías: el archivo `preprocessing_config.json` define `kategori_valid`; los valores fuera de ese conjunto generan un error explícito.
- Inferencia por lotes: la función `prediksi_gaji` acepta una lista de diccionarios y devuelve una predicción por fila.
- Demo interactiva: incluye `app.py`, una interfaz Gradio con `launch(share=True)` que genera un enlace público.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un regresor tabular, no un modelo generativo.
- Capacidad multilingüe: no aplica; las categorías del dataset están en inglés y la documentación en indonesio.

## Casos de uso

- Estimación orientativa de bandas salariales en procesos de selección: dado un perfil candidato (nivel, puesto, país, tamaño de empresa), el modelo devuelve una cifra de referencia que puede usarse como punto de partida en una negociación, siempre presentada como rango (± MAE ≈ 38.620 USD) y no como cifra definitiva.
- Herramienta educativa en cursos de ciencia de datos: sirve como ejemplo completo de pipeline de regresión con scikit-learn, desde el EDA hasta el despliegue en Gradio, para ilustrar buenas prácticas de empaquetado con joblib y separación de artefactos.
- Análisis exploratorio de brechas salariales por país: al predecir el mismo perfil con distintos valores de `company_location` y `employee_residence`, permite visualizar la disparidad geográfica que el modelo ha aprendido del dataset.
- Prototipado rápido de una API de estimación salarial: la función `prediksi_gaji` y el archivo `inference.py` permiten envolver el modelo en un endpoint REST en pocas líneas para demos internas o pruebas de concepto.
- Benchmark de referencia para modelos tabulares más complejos: al ser un baseline sencillo y reproducible (R² ≈ 0,3985, RMSE ≈ 51.293 USD), sirve para comparar si técnicas como XGBoost, LightGBM o CatBoost aportan mejora significativa sobre este conjunto de datos.
- Simulación de escenarios de política retributiva: variando `remote_ratio` o `company_size` con el resto de variables fijas, se pueden explorar tendencias cualitativas (no causales) sobre cómo el modelo asocia esas variables con el salario.
- Docencia sobre limitaciones de modelos: el propio modelo y su model card son un buen caso de estudio sobre interpretación de R², MAE, riesgo de reproducir sesgos y necesidad de reentrenamiento periódico.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de prueba (517 filas):

| Metrica | Valor |
|---|---|
| RMSE (metrica principal) | 51.293 USD |
| MAE | 38.620 USD |
| MSE | 2.630.940.303 |
| R² | 0,3985 |

Línea base de comparación (predecir la media de salario):

| Metrica | Valor |
|---|---|
| RMSE | 66.142 USD |
| R² | ≈ 0 |

No se han publicado comparaciones con otros modelos (XGBoost, LightGBM, Random Forest, regresión lineal) sobre el mismo conjunto de datos en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU. El artefacto `.joblib` ocupa menos de 1 MB (tamaño del repositorio reportado: 0,0 GB).
- GPU: no requiere GPU. Cualquier CPU moderna basta para inferencia en milisegundos por fila.
- Memoria RAM: unos pocos cientos de MB son suficientes para cargar scikit-learn, pandas y joblib junto con el modelo.
- Cabe en cualquier portátil, Raspberry Pi o contenedor ligero; no hay requisitos de aceleración.
- Opciones de despliegue: ejecución directa con Python y scikit-learn 1.6.1 (versión con la que se entrenó, según `requirements.txt`), o bien mediante la app Gradio incluida (`python app.py`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no se reportan cifras oficiales; por la naturaleza del estimador (324 árboles de profundidad 4) se espera una latencia del orden de milisegundos por fila en CPU, pero este dato no está confirmado en la información disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables publicados por el mismo autor ni sobre benchmarks cruzados con alternativas como XGBoost, LightGBM o CatBoost aplicadas al mismo dataset. La model card solo incluye la línea base de predicción por media. Por tanto:

| Modelo | Parametros | Contexto | Rendimiento en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Minee12/ds-salary-gradient-boosting` | 324 árboles, profundidad 4 | No aplica (tabular) | RMSE 51.293 USD; R² 0,3985 | MIT | Hugging Face |
| Alternativas comparables (XGBoost, LightGBM, CatBoost sobre el mismo dataset) | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Poder explicativo moderado: R² ≈ 0,3985 implica que cerca del 60 % de la varianza del salario no queda explicada; variables como bonus, equity, industria, habilidades específicas o antigüedad no están en el dataset.
- Error medio elevado: MAE ≈ 38.620 USD; el autor recomienda usar la predicción como rango (± MAE) y no como cifra final.
- Menor fiabilidad en niveles Executive y Entry, por escasez de muestras en esas categorías.
- Datos de 2020–2023 y solo 2.584 filas: los patrones salariales cambian con el tiempo; el modelo requiere reentrenamiento periódico para mantener validez.
- Categorías raras o ausentes en entrenamiento no se predicen de forma fiable; el modelo lanza error ante valores fuera de `kategori_valid`.
- Riesgo de reproducir sesgos: puede reflejar y amplificar brechas salariales geográficas presentes en los datos; no debe usarse como única base para decisiones sobre personas concretas.
- No establece relaciones causales: las asociaciones aprendidas no implican que cambiar una variable provoque un cambio en el salario.
- Dependencia de versión: entrenado con scikit-learn 1.6.1; usar otra versión puede provocar incompatibilidades al deserializar el `.joblib`. La model card recomienda fijar la versión de `requirements.txt`.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías sobre el rendimiento ni sobre la idoneidad para producción.
- El metadato de idioma (`id`) refleja el idioma de la documentación, no una capacidad multilingüe del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Minee12/ds-salary-gradient-boosting
- Dataset original (Kaggle, Arnab Chaki): https://www.kaggle.com/datasets/arnabchaki/data-science-salaries-2023
- Documentación de scikit-learn (`GradientBoostingRegressor`): https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.GradientBoostingRegressor.html
- Documentación de joblib: https://joblib.readthedocs.io/
- Documentación de Gradio: https://www.gradio.app/docs
- Repositorio de Hugging Face Hub (cliente Python): https://huggingface.co/docs/huggingface_hub
