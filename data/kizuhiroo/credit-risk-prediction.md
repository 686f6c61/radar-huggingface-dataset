# kizuhiroo/credit-risk-prediction

## Resumen

`kizuhiroo/credit-risk-prediction` es un modelo de clasificación tabular binaria entrenado con `scikit-learn` (concretamente un `RandomForestClassifier`) para predecir el riesgo de impago (`default`) en solicitudes de préstamo. Lo publica el usuario kizuhiroo en Hugging Face y no se trata de un modelo de lenguaje, sino de un artefacto serializado en formato `joblib` que debe cargarse con la misma versión de `scikit-learn` (1.6.1) con la que fue entrenado. Su pipeline declarado en el Hub es `tabular-classification`.

El modelo resuelve un problema clásico de scoring crediticio: dado el perfil demográfico, financiero y de historial de un solicitante, estima la probabilidad de que incurra en impago. Se entrenó sobre un dataset público de 32.581 filas y 12 columnas (11 variables de entrada y la etiqueta `loan_status`), con 7 variables numéricas y 4 categóricas. La etiqueta positiva (`1`) significa impago.

Es relevante como ejemplo didáctico de extremo a extremo de un modelo tabular de riesgo, pero conviene subrayar que no es un modelo fundacional ni de lenguaje: no tiene arquitectura transformer, no procesa texto libre, no soporta tool calling ni razonamiento multi-paso. El repositorio ocupa 0,0 GB según el Hub y no registra descargas ni likes en el momento de la consulta. La licencia no está declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RandomForestClassifier (scikit-learn 1.6.1), conjunto de árboles de decisión |
| Parametros totales | no disponible (no se publica número de árboles ni profundidad máxima) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, entrada de 11 variables) |
| Tipos de cuantizacion | no aplica; serialización nativa `joblib` |
| Idiomas soportados | no disponible (no procesa lenguaje natural; etiquetas de variables en inglés) |
| Licencia | no disponible |
| Formato de pesos | `joblib` (`model_credit_risk.joblib`, `fitur_kolom.joblib`, `scaler_credit_risk.joblib`) |

## Arquitectura y entrenamiento

El modelo es un `RandomForestClassifier` de `scikit-learn` versión 1.6.1, es decir, un ensamblado de árboles de decisión entrenados con bagging y selección aleatoria de subconjuntos de características en cada división. No se especifican en la model card el número de estimadores, la profundidad máxima, el criterio de impureza ni los hiperparámetros de regularización, por lo que esos detalles no están disponibles.

El entrenamiento se realizó sobre el dataset `credit_risk_dataset.csv` (32.581 filas, 12 columnas), alojado en un repositorio de GitHub de un tercero. La model card indica explícitamente que el modelo se entrenó sin escalado (`StandardScaler`) y sin transformación `log1p`, de modo que las entradas deben pasarse en su escala original. El preprocesamiento categórico se resuelve con codificación dummy para `person_home_ownership` y `loan_intent`, codificación binaria para `cb_person_default_on_file` y un mapeo ordinal A–G para `loan_grade`. No se documenta ningún proceso de validación cruzada, búsqueda de hiperparámetros, calibración de probabilidades ni tratamiento del desbalanceo de clases más allá de lo que se deduce de las métricas.

## Capacidades

- Clasificación binaria tabular: predice la probabilidad de impago (`predict_proba`) y la clase (`predict`) a partir de 11 variables de entrada.
- Interpretabilidad por importancia de características: al ser un bosque aleatorio, permite extraer `feature_importances_` (no documentado en la model card, pero inherente al estimador).
- Procesamiento por lotes: admite `DataFrame` con múltiples filas para scoring masivo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión ni audio.
- No procesa texto libre ni documentos: solo vectores de características tabulares con el esquema exacto de columnas esperado.

## Casos de uso

- Triaje previo de solicitudes de préstamo: el modelo devuelve una probabilidad de impago que un analista puede usar como primera criba para priorizar revisiones manuales, dado su recall del 73,55 % sobre la clase positiva.
- Scoring por lotes en un pipeline de originación: cargando el `joblib` en un servicio interno, se pueden puntuar miles de solicitudes al día construyendo el `DataFrame` con el esquema de `fitur_kolom.joblib`.
- Segmentación de cartera para campañas de cobranza: ordenando la cartera por probabilidad predicha, el equipo de riesgo puede concentrar esfuerzos en los clientes con mayor propensión a impago.
- Prueba de concepto y docencia: sirve como ejemplo reproducible de un flujo completo (carga de datos, codificación, entrenamiento, evaluación y despliegue) para cursos de machine learning aplicado a finanzas.
- Baseline para comparación de modelos: cualquier modelo posterior (gradient boosting, redes tabulares) puede medirse contra estas métricas de referencia (accuracy 0,9372; F1 0,8367).
- Simulación de políticas de crédito: modificando umbrales sobre `predict_proba` se puede estudiar el compromiso entre aprobaciones y tasa de impago esperada antes de desplegar una política real.
- Integración en un sistema de reglas: combinado con reglas de negocio (por ejemplo, rechazo automático por `loan_percent_income` alto), el modelo aporta una señal adicional de riesgo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de prueba:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9372 |
| Precision | 0,9702 |
| Recall | 0,7355 |
| F1-Score | 0,8367 |

No se han publicado resultados comparativos con otros modelos (regresión logística, XGBoost, LightGBM) en la información disponible. Tampoco se especifica el tamaño del conjunto de prueba ni la semilla de partición, lo que limita la reproducibilidad de estas cifras.

## Requisitos de hardware

- VRAM: no aplica. La inferencia se ejecuta en CPU; el modelo es un `joblib` de tamaño muy reducido (el repositorio ocupa 0,0 GB según el Hub).
- GPU: no necesaria. Cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo consumer, incluidos portátiles de gama baja y entornos serverless con poca memoria.
- Despliegue: servicio Python con `scikit-learn==1.6.1`, `joblib`, `pandas` y `numpy`; puede exponerse vía FastAPI, Flask o como función serverless. No aplican vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; en la práctica, un bosque aleatorio de este tamaño suele responder en milisegundos por fila en CPU, pero no se aportan mediciones.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables publicados con el mismo dataset y esquema. Como referencia cualitativa, cabría comparar con clasificadores tabulares estándar (regresión logística, XGBoost, LightGBM) entrenados sobre el mismo `credit_risk_dataset.csv`, pero no se han publicado resultados de esos modelos en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kizuhiroo/credit-risk-prediction | no disponible | no aplica | Accuracy 0,9372; F1 0,8367 | no disponible | Hugging Face |
| Alternativas tabulares | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Validez poblacional y temporal: el modelo solo es válido para poblaciones de prestatarios y condiciones económicas similares a las del dataset de entrenamiento, que según la propia model card imita datos de buró de crédito y no proviene de una entidad real.
- Recall imperfecto: el 73,55 % sobre la clase de impago implica que aproximadamente una de cada cuatro solicitudes que acabarían en default no se detectan (falsos negativos), con el coste financiero que ello conlleva.
- Correlación, no causalidad: las relaciones aprendidas son asociativas; la decisión final de concesión debe pasar por verificación humana.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de extrapolación silenciosa si se introducen valores fuera del rango de entrenamiento o categorías no vistas.
- Dependencia estricta de versión: cargar el `joblib` con una versión distinta de `scikit-learn` 1.6.1 puede fallar o producir resultados inconsistentes.
- Esquema de entrada frágil: el orden y los nombres de columnas de `fitur_kolom.joblib` deben respetarse; un error en la codificación dummy o en el mapeo ordinal de `loan_grade` altera la predicción sin aviso.
- Sin escalado: aplicar `StandardScaler` o `log1p` a las entradas degrada el resultado, según advierte la model card.
- Licencia no declarada: la ausencia de licencia impide asumir derechos de uso comercial; debe contactarse con el autor antes de cualquier despliegue en producción.
- Sin datos de sesgo: no se documenta análisis de equidad por edad, género u origen, lo que es especialmente sensible en un contexto de crédito sujeto a normativa antidiscriminación.
- Sin mantenimiento aparente: 0 descargas y 0 likes en el momento de la consulta, sin garantías de soporte ni actualizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kizuhiroo/credit-risk-prediction
- Dataset de entrenamiento (GitHub): https://raw.githubusercontent.com/stanleysugiarto4/Credit_Risk_Analysis/main/credit_risk_dataset.csv
- Repositorio del dataset (GitHub): https://github.com/stanleysugiarto4/Credit_Risk_Analysis
- Documentación de scikit-learn: https://scikit-learn.org/stable/
- Documentación de joblib: https://joblib.readthedocs.io/
