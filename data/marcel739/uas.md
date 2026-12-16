# marcel739/uas

## Resumen

`marcel739/uas` es un clasificador tabular binario basado en Random Forest y serializado con `joblib`, publicado en Hugging Face por el autor Marcel Ong (usuario `marcel739`) como trabajo de la asignatura MN1135 — Business Data Science. El modelo predice si un empleado permanece en la empresa (`left=0`) o la abandona (`left=1`) a partir de 17 variables numericas derivadas de un dataset de RRHH (HR Analytics / `HR_comma_sep.csv`), incluyendo satisfaccion, ultima evaluacion, numero de proyectos, horas mensuales, antiguedad, accidentes laborales, promociones, salario codificado y variables dummy de departamento.

No se trata de un modelo de lenguaje ni de una red neuronal: es un artefacto de scikit-learn (version 1.6.1) pensado para inferencia tabular offline. Su relevancia es limitada y de caracter academico: el repositorio tiene 0 descargas y 0 likes, y su interes practico se reduce a servir como ejemplo reproducible de un pipeline de clasificacion binaria con preprocesado (escalado y encoding) empaquetado junto al estimador. El modelo reporta metricas muy altas en el conjunto de prueba (accuracy 0,9858; F1 de la clase `left` 0,9558), aunque sin informacion sobre particion, validacion cruzada ni fuga de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (scikit-learn 1.6.1), clasificacion tabular binaria |
| Parametros totales | no disponible (no aplica; modelo basado en arboles, sin parametros neuronales) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; entrada tabular de 17 columnas) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (no aplica; sin entrada ni salida de texto) |
| Licencia | MIT |
| Formato de pesos | `joblib` (`model_final.joblib`, `scaler.joblib`, `feature_names.joblib`) mas `metadata.json` |

## Arquitectura y entrenamiento

El estimador es un Random Forest de scikit-learn entrenado sobre el dataset HR Analytics (`HR_comma_sep.csv`, origen Kaggle), con la variable objetivo `left`. La entrada esperada son 17 columnas numericas ya codificadas: `satisfaction_level`, `last_evaluation`, `number_project`, `average_montly_hours`, `time_spend_company`, `Work_accident`, `promotion_last_5years`, `salary_encoded` y diez columnas dummy de departamento (`sales_RandD`, `sales_accounting`, `sales_hr`, `sales_management`, `sales_marketing`, `sales_product_mng`, `sales_sales`, `sales_support`, `sales_technical` y la categoria base implicita cuando todas las dummy valen cero). El orden de columnas se conserva mediante `feature_names.joblib`.

El pipeline incluye un `StandardScaler` serializado en `scaler.joblib` que, segun `metadata.json`, se aplica solo a las columnas listadas en `scale_columns` cuando `uses_scaling` es verdadero. No se documenta el numero de arboles, la profundidad maxima, el criterio de impureza, el tamano del conjunto de entrenamiento, la particion train/test ni si hubo validacion cruzada o busqueda de hiperparametros, pese a que la model card menciona un "modelo hasil tuning". Tampoco se especifica el tratamiento de valores atipicos ni la estrategia de encoding de `salary`.

## Capacidades

- Clasificacion binaria tabular: predice `left=0` (permanece) o `left=1` (abandona) a partir de 17 features numericas.
- Inferencia offline con `joblib.load` y `predict` de scikit-learn; no requiere GPU ni red.
- Integracion directa con `pandas.DataFrame` respetando el orden de `feature_names`.
- Aplicacion opcional de escalado mediante el `StandardScaler` incluido en el repositorio.
- Sin soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.
- Sin capacidades multilingues: la salida es una etiqueta numerica, no texto.

## Casos de uso

- Analisis exploratorio de rotacion en RRHH: el modelo permite priorizar revisiones humanas sobre empleados con alta probabilidad de salida, usando `predict` sobre un DataFrame con las 17 columnas codificadas.
- Prototipado academico de pipelines de clasificacion: sirve como ejemplo completo de empaquetado de estimador, scaler y lista de features en un mismo repositorio con `metadata.json`.
- Integracion en notebooks de ciencia de datos: carga rapida con `joblib` sin dependencias de deep learning, adecuada para entornos con solo `scikit-learn` y `pandas`.
- Validacion de hipotesis sobre factores de rotacion: al ser un Random Forest, puede inspeccionarse la importancia de variables (aunque el autor no la publica) para contrastar que features como `satisfaction_level` o `number_project` dominan la prediccion.
- Docencia y evaluacion reproducible: el repositorio incluye el scaler y el orden de features, lo que facilita reproducir el flujo de preprocesado en clase o en un examen practico.
- Filtro preliminar en un pipeline batch: puede ejecutarse sobre ficheros CSV de RRHH para generar una columna de probabilidad o etiqueta antes de un analisis mas profundo con modelos mas complejos.

## Benchmarks y rendimiento

Metricas reportadas por el autor en el conjunto de prueba (clase positiva `left=1`):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9858 |
| Precision (clase `left`) | 0,9892 |
| Recall (clase `left`) | 0,9246 |
| F1-score (clase `left`) | 0,9558 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) porque no aplican a un modelo tabular de este tipo. Tampoco se detalla el tamano del conjunto de prueba ni si las metricas provienen de una unica particion.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un Random Forest serializado en `joblib` y se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere aceleracion por hardware.
- Cabe en cualquier equipo consumer: el tamano del repositorio es de 0,0 GB (redondeado), por lo que el artefacto es de pocos kilobytes o megabytes.
- Opciones de despliegue: script de Python con `scikit-learn` 1.6.1, `pandas` y `joblib`; tambien puede servirse mediante FastAPI, Flask o un endpoint batch. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles; en la practica, la inferencia de un Random Forest sobre 17 features es del orden de microsegundos a milisegundos por fila en CPU, pero el autor no publica mediciones.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la informacion proporcionada; se trata de un artefacto academico de un unico autor sin referencias a alternativas ni a lineas base del dataset HR Analytics.

## Limitaciones y advertencias

- Entrenado sobre un unico dataset historico (HR Analytics / `HR_comma_sep.csv`); las predicciones no generalizan necesariamente a otras organizaciones ni a datos actuales.
- Riesgo de sobreajuste o fuga de datos: las metricas (accuracy 0,9858) son muy altas para un problema de rotacion y no se documenta la particion ni la validacion, por lo que deben interpretarse con cautela.
- Sesgos potenciales: el dataset puede contener sesgos de genero, departamento o salario no auditados; el autor no reporta analisis de fairness.
- El modelo no es una certeza de que un empleado vaya a abandonar; el propio autor indica que solo debe usarse como senal inicial para revision humana por parte de RRHH.
- Dependencia estricta del preprocesado: la entrada debe tener exactamente 17 columnas en el orden de `feature_names.joblib` y aplicar el `scaler` solo a las columnas indicadas en `metadata.json`; cualquier desviacion invalida la prediccion.
- Categoria base de departamento implicita: si todas las dummy de departamento valen cero, el modelo asume la categoria de referencia, lo que puede confundir a quien no lea la model card.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero no exime de las responsabilidades eticas y legales del uso de decisiones automatizadas sobre personas.
- Sin soporte de texto, vision ni idiomas: no debe confundirse con un modelo de lenguaje pese a estar alojado en Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/marcel739/uas
- Dataset de origen (Kaggle HR Analytics): https://www.kaggle.com/ludobenistant/hr-analytics/data
