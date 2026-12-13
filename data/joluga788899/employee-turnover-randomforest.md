# Joluga788899/employee-turnover-randomforest

## Resumen

El modelo `employee-turnover-randomforest` es un clasificador binario tabular desarrollado por Joluga788899 como proyecto de fin de curso de la asignatura Business Data Science (MN1135) del Grado en Management de la Universitas Diponegoro. No es un modelo de lenguaje ni una red neuronal: es un `RandomForestClassifier` de scikit-learn serializado con joblib, entrenado para predecir la probabilidad de que un empleado abandone la empresa (`event = 1`) frente a que permanezca (`event = 0`).

El problema que aborda es el de la rotacion de personal (employee turnover): permite a un departamento de recursos humanos priorizar programas de retencion sobre los empleados con mayor riesgo estimado, reduciendo costes de reclutamiento. El modelo se entrena sobre el Employee Turnover Dataset de Kaggle (1.116 filas unicas tras deduplicacion, 16 columnas originales que se expanden a 50 predictores tras One-Hot Encoding) y opera exclusivamente sobre datos tabulares estructurados, no sobre texto.

Es relevante unicamente como referencia docente y como ejemplo reproducible de pipeline tabular (modelo + scaler + feature_names + metadata empaquetados), no como componente de produccion. El repositorio ocupa 0,0 GB, no registra descargas ni likes, y la model card esta redactada en indonesio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Classifier (scikit-learn), hiperparametros optimizados con GridSearchCV |
| Parametros totales | no disponible (numero de arboles y profundidad no publicados; el objeto serializado es un bosque de arboles de decision, no una red neuronal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 50 predictores, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (formato joblib nativo de scikit-learn; no se documentan conversiones a otros formatos) |
| Idiomas soportados | id (indonesio; etiquetas y documentacion en indonesio, los datos son numericos y categoricos) |
| Licencia | MIT |
| Formato de pesos | joblib (artefactos: modelo, scaler, feature_names, metadata) |

## Arquitectura y entrenamiento

Se trata de un ensamblado de tipo bagging sobre arboles de decision (Random Forest) implementado en scikit-learn, con version minima requerida 1.6.1. El pipeline incluye estandarizacion de las variables numericas continuas (`stag`, `age`, `extraversion`, `independ`, `selfcontrol`, `anxiety`, `novator`) mediante un `StandardScaler` ajustado previamente y serializado aparte, y One-Hot Encoding de las variables categoricas (`gender`, `industry`, `profession`, `traffic`, `coach`, `head_gender`, `greywage`, `way`), lo que eleva la dimensionalidad de entrada de 16 a 50 predictores.

El conjunto de entrenamiento procede del Employee Turnover Dataset de Kaggle (autor Davin Wijaya) y queda en 1.116 filas unicas tras eliminar duplicados; la evaluacion se realiza sobre un test set de 224 registros. Los hiperparametros se ajustaron con GridSearchCV, comparando el modelo base con el optimizado. No se documenta el numero de arboles, la profundidad maxima, el criterio de impureza ni la estrategia de validacion cruzada empleada. No hay RLHF, DPO ni fine-tuning: es un ajuste supervisado clasico sobre etiquetas binarias.

## Capacidades

- Clasificacion binaria tabular: devuelve la clase predicha (0 = permanece, 1 = abandona) y la probabilidad asociada mediante `predict_proba`.
- Prediccion de riesgo individual de rotacion a partir de 50 predictores numericos y binarios derivados de 16 columnas originales.
- Integracion directa en Python mediante `joblib.load` y `scikit-learn` (version minima 1.6.1).
- Artefactos auxiliares empaquetados: `scaler.joblib` para estandarizar numericas, `feature_names.joblib` para garantizar el orden de columnas y `metadata.joblib` con la lista `kolom_numerik`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generacion de texto, codigo, matematicas, vision ni audio.
- Capacidad multilingue: no aplica; las entradas son numericas y categoricas, y la unica lengua documentada es el indonesio.

## Casos de uso

- Priorizacion de programas de retencion en RR. HH.: el modelo puntua a cada empleado con una probabilidad de salida y permite ordenar la plantilla para asignar entrevistas de retencion o planes de carrera a los casos de mayor riesgo, usando `predict_proba[:, 1]` como score continuo.
- Estimacion de coste esperado de rotacion: combinando la probabilidad individual con el coste medio de reemplazo por puesto se obtiene una esperanza de coste que justifica o descarta inversiones en retencion.
- Segmentacion de cohortes de riesgo en analitica de personas: agrupar empleados por tramos de probabilidad (por ejemplo, menor de 30 %, 30-60 %, mayor de 60 %) para disenar intervenciones diferenciadas.
- Prueba de escenarios contrafactuales a nivel de feature: modificando variables como `stag` o `traffic` en el vector de entrada se observa como varia la probabilidad estimada, util para explorar palancas de politica interna (con la cautela de que el modelo captura correlacion, no causalidad).
- Docencia y replicacion de pipelines tabulares: sirve como ejemplo completo de empaquetado modelo + scaler + metadata con joblib y de evaluacion con accuracy, F1, recall, precision y ROC-AUC.
- Baseline para modelos mas complejos: al ser un Random Forest con metricas publicadas (ROC-AUC 0,791), sirve de referencia contra la que comparar gradient boosting, regresion logistica o modelos con features dinamicas.
- Integracion en un cuadro de mando de RR. HH.: cargando los cuatro artefactos joblib en un servicio Python, se pueden generar puntuaciones por lotes sobre exportaciones periodicas de la plantilla.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el test set de 224 registros:

| Metrica | Baseline (sin tuning) | Modelo optimizado (GridSearchCV) |
|---|---|---|
| Accuracy | 67,86 % | 70,54 % |
| F1-Score | 66,36 % | 70,00 % |
| Recall | 63,39 % | 68,75 % |
| Precision | 69,61 % | 71,30 % |
| ROC-AUC | 77,99 % | 79,10 % |

Matriz de confusion del modelo optimizado: de 112 empleados que realmente abandonaron en el test set, detecta correctamente 77 (recall 68,75 %) y produce 35 falsos negativos.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no son aplicables a un clasificador tabular.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU. El modelo es un bosque de arboles de scikit-learn, sin uso de GPU.
- GPU recomendadas: ninguna. No hay soporte documentado de aceleracion por GPU para este artefacto joblib.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y el modelo se carga en memoria RAM principal; basta con un entorno Python con scikit-learn 1.6.1 o superior.
- Opciones de despliegue: carga directa con `joblib.load` en un script o servicio Python; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al tratarse de un Random Forest sobre 50 features y 1.116 filas de entrenamiento, la inferencia por registro es de orden de microsegundos a milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| employee-turnover-randomforest (este) | Random Forest tabular | no disponible (1.116 filas de entrenamiento, 50 features) | no aplica | ROC-AUC 0,791; accuracy 70,54 % | MIT | Hugging Face, 0 descargas |
| Baseline sin tuning del mismo autor | Random Forest tabular | mismo dataset | no aplica | ROC-AUC 0,780; accuracy 67,86 % | MIT | Incluido como referencia en la model card |
| Alternativas genericas (XGBoost, LightGBM, regresion logistica) | Gradient boosting / lineal tabular | no disponible | no aplica | no disponible en la informacion proporcionada | segun implementacion | ampliamente disponibles, pero sin resultados comparables publicados para este dataset |

No se dispone de datos publicados de otros modelos sobre el mismo conjunto para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Poblacion limitada: entrenado sobre 1.116 filas con caracteristicas demograficas y psicologicas especificas de un periodo concreto; no generaliza de forma absoluta a industrias con patrones laborales no representados.
- Recall del 68,75 %: aproximadamente el 31,25 % de los empleados que realmente se marchan quedan sin detectar (falsos negativos), lo que limita su uso como unico filtro de decision.
- Correlacion, no causalidad: las features psicologicas (`independ`, `anxiety`, `selfcontrol`, etc.) solo reflejan asociacion estadistica; el modelo no establece relaciones causa-efecto con la decision de dimitir.
- Ausencia de features dinamicas: no incorpora subidas salariales reales, encuestas de satisfaccion periodicas ni horas extra mensuales, variables habitualmente decisivas en salidas repentinas.
- Riesgo de sesgo y equidad: al usar `gender`, `head_gender`, `age`, `industry` y `profession` como predictores, las predicciones pueden reflejar sesgos historicos del dataset; no se documenta ninguna auditoria de fairness.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de sobreinterpretacion de probabilidades calibradas de forma desconocida (no se publica curva de calibracion).
- Idioma y documentacion: la model card esta en indonesio; no hay version en ingles ni en castellano.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el autor no ofrece garantias ni soporte; el uso en produccion para decisiones laborales exigiria revision legal (RGPD, decision automatizada sobre personas).
- Madurez: 0 descargas y 0 likes en el momento de la consulta, sin mantenimiento documentado; tratar como artefacto docente, no como componente validado en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Joluga788899/employee-turnover-randomforest
- Dataset de origen (Kaggle, Davin Wijaya): https://www.kaggle.com/datasets/davinwijaya/employee-turnover
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
