# AngelineMNC/insurance-charges-prediction

## Resumen

`AngelineMNC/insurance-charges-prediction` es un modelo de regresion supervisada publicado en Hugging Face por el usuario AngelineMNC. No se trata de un modelo de lenguaje ni de una red neuronal: es un `RandomForestRegressor` de scikit-learn serializado con joblib, entrenado para predecir el coste anual de un seguro medico (`charges`) a partir de variables demograficas y de estilo de vida del asegurado. El problema que aborda es la tarificacion individualizada de primas sanitarias, un caso clasico de regresion tabular.

El modelo se entrena sobre el dataset publico Medical Cost Personal Dataset (`insurance.csv`), compuesto por 1.337 filas y seis variables originales (edad, IMC, numero de hijos, sexo, condicion de fumador y region), que tras el preprocesado se expanden a 8 features de entrada. Los hiperparametros reportados son 200 arboles, profundidad maxima 10 y minimo de 5 muestras por hoja, seleccionados mediante GridSearchCV.

Su relevancia es limitada y de caracter didactico o de prototipado: no es un modelo fundacional, no soporta generacion de texto ni tool calling, y su interes practico reside en servir como ejemplo reproducible de pipeline de regresion tabular con scikit-learn y de publicacion de artefactos joblib en el Hub. La licencia MIT permite reutilizacion comercial sin restricciones, aunque el rendimiento debe validarse antes de cualquier uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Regressor (scikit-learn), ensemble de 200 arboles de decision |
| Parametros totales | no disponible (no aplica; modelo basado en arboles, no en pesos neuronales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (serializacion joblib; sin cuantizacion) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | joblib (`model_asuransi.joblib`, `feature_names.joblib`) |

## Arquitectura y entrenamiento

La arquitectura es un bosque aleatorio de regresion compuesto por 200 estimadores, con `max_depth=10` y `min_samples_leaf=5`. Cada arbol se entrena sobre submuestras bootstrap del conjunto de datos y divide los nodos maximizando la reduccion de error cuadratico medio. La prediccion final es la media de las salidas de los 200 arboles, lo que aporta robustez frente a ruido y reduce la varianza respecto a un arbol unico.

El entrenamiento se realiza sobre el Medical Cost Personal Dataset (1.337 filas), con un preprocesado que codifica `sex` como `sex_male`, `smoker` como `smoker_yes` y aplica one-hot encoding a `region` tomando Northeast como categoria base. La seleccion de hiperparametros se lleva a cabo mediante GridSearchCV. No se documenta ni validacion cruzada detallada, ni semilla, ni particion train/test concreta, ni tecnicas de regularizacion adicionales. No hay RLHF, DPO ni fases de ajuste fino propias de modelos neuronales.

## Capacidades

- Regresion tabular: predice el coste anual de seguro medico (`charges`) a partir de 8 features numericas y binarias.
- Inferencia sobre lotes: acepta un `DataFrame` de pandas con multiples filas y devuelve un vector de predicciones.
- Reindexado de columnas: el artefacto `feature_names.joblib` permite alinear los datos de entrada al orden esperado por el modelo.
- Reproducibilidad del pipeline: el codigo de ejemplo de la model card cubre carga desde el Hub, construccion del `DataFrame` y prediccion.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Prototipado de tarificacion de primas: estimar el coste esperado de un asegurado a partir de edad, IMC, tabaquismo y region para validar rapidamente una hipotesis de negocio antes de invertir en un modelo mas complejo.
- Educacion y demostracion: servir como ejemplo completo de pipeline de regresion con scikit-learn, GridSearchCV y publicacion de artefactos joblib en Hugging Face.
- Baseline en competiciones o proyectos de analitica: usar el R² de 0,8983 como referencia contra la que comparar modelos mas sofisticados (gradient boosting, redes tabulares).
- Analisis de sensibilidad de primas: variar una feature (por ejemplo, `smoker_yes`) manteniendo el resto constante para cuantificar su impacto en la prediccion.
- Segmentacion preliminar de carteras: agrupar asegurados por coste previsto para priorizar revisiones manuales o campanas de prevencion.
- Integracion en cuadernos y APIs ligeras: al ser un artefacto joblib de pequeno tamano, puede cargarse en un servicio FastAPI o en un notebook sin infraestructura GPU.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de test:

| Metrica | Resultado |
|---|---:|
| MAE | 2444,9311 |
| MSE | 18.688.036,1634 |
| RMSE | 4322,9661 |
| R² | 0,8983 |

No se han publicado comparaciones con otros modelos en la informacion disponible. Los valores absolutos de MAE y RMSE estan en la misma unidad que la variable objetivo (`charges`), presumiblemente dolares estadounidenses, aunque la model card no lo explicita.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU.
- GPU: innecesaria. Cualquier CPU moderna es suficiente para inferencia.
- Memoria RAM: unos pocos cientos de MB para cargar scikit-learn, pandas y el artefacto joblib (el repositorio ocupa 0,0 GB).
- Despliegue: scripts Python con `joblib` y `scikit-learn`; opcionalmente un servicio FastAPI, Flask o un notebook Jupyter. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos neuronales.
- Latencia y throughput: no disponibles en la informacion proporcionada; para 200 arboles de profundidad 10 la inferencia por fila es del orden de microsegundos a milisegundos en CPU, pero no se aporta medicion oficial.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | R² reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AngelineMNC/insurance-charges-prediction | Random Forest (scikit-learn) | no aplica | no aplica | 0,8983 | MIT | Hugging Face |
| Gradient Boosting / XGBoost sobre `insurance.csv` | Ensemble de arboles con boosting | no aplica | no aplica | no disponible | segun implementacion | multiples repositorios publicos |
| Regresion lineal multiple sobre `insurance.csv` | Modelo lineal | no aplica | no aplica | no disponible | segun implementacion | multiples repositorios publicos |

No se dispone de resultados de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa no puede completarse.

## Limitaciones y advertencias

- El dataset es muy pequeno (1.337 filas) y de origen estadounidense; la generalizacion a otras poblaciones o sistemas sanitarios no esta garantizada.
- No se documenta la particion train/test ni la semilla, lo que dificulta reproducir exactamente las metricas reportadas.
- Riesgo de sobreajuste moderado: `max_depth=10` con 200 arboles sobre 1.337 filas puede memorizar patrones espurios; conviene validar con validacion cruzada propia.
- No hay analisis de sesgos por sexo, edad o region; el modelo podria producir predicciones discriminatorias si se usa para decisiones reales de tarificacion.
- La condicion de fumador es la variable dominante en el dataset original; el modelo puede infravalorar el efecto de interacciones complejas entre variables.
- Uso comercial permitido por la licencia MIT, pero sin garantias de idoneidad; el autor advierte explicitamente de que las predicciones pueden diferir de los costes reales.
- No apto para produccion en entornos regulados (seguros, salud) sin auditoria, calibracion y validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AngelineMNC/insurance-charges-prediction
- Dataset de origen (Medical Cost Personal Dataset): no se proporciona enlace en la model card; el archivo referenciado es `insurance.csv`
- Documentacion de scikit-learn sobre RandomForestRegressor: https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestRegressor.html
- Documentacion de joblib: https://joblib.readthedocs.io/
- Documentacion de huggingface_hub para descarga de artefactos: https://huggingface.co/docs/huggingface_hub
