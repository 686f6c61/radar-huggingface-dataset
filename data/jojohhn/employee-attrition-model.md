# Jojohhn/employee-attrition-model

## Resumen

El modelo Employee Attrition Prediction Model es un clasificador tabular binario desarrollado por el usuario Jojohhn y publicado en Hugging Face bajo licencia MIT. Su objetivo es predecir el riesgo de que un empleado abandone la empresa (attrition) a partir de 27 atributos de entrada que cubren datos personales, condiciones laborales y factores psicológicos como burnout, engagement o riesgo percibido de automatización del puesto. No se trata de un modelo de lenguaje ni de una red neuronal: es un Decision Tree Classifier de scikit-learn optimizado mediante Grid Search con validación cruzada de 5 folds.

El modelo se entrenó sobre el dataset Employee Attrition HR 2026 de Kaggle, compuesto por 5.000 filas. Tras el preprocesado, las 27 características originales se expanden a 60 columnas mediante one-hot encoding de variables nominales y ordinal encoding del nivel educativo. El artefacto se distribuye en formato joblib junto con el scaler, la lista de nombres de características y un fichero de metadatos, lo que obliga a replicar exactamente el pipeline de preprocesado en el momento de la inferencia.

La relevancia de esta ficha es limitada en el contexto de la IA generativa: no hay arquitectura transformer, ni parámetros en el sentido habitual, ni ventana de contexto. Los resultados publicados son modestos (F1 de 0,4102 y ROC-AUC de 0,6879 sobre el conjunto de prueba), y el propio autor reconoce que la precisión del 30,38% genera numerosos falsos positivos. Es, por tanto, un ejemplo de modelo predictivo de RR. HH. de ámbito académico o experimental, no una herramienta lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decision Tree Classifier (scikit-learn), optimizado con Grid Search y validación cruzada de 5 folds |
| Parametros totales | no disponible (modelo basado en árboles; no aplica el concepto de parámetros neuronales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; entrada fija de 60 columnas tras el preprocesado) |
| Tipos de cuantizacion | no disponible (no aplica; artefacto joblib) |
| Idiomas soportados | id (indonesio; etiqueta declarada por el autor) |
| Licencia | MIT |
| Formato de pesos | joblib (modelo, scaler, feature_names y metadata en ficheros separados) |
| Version de scikit-learn | 1.6.1 |
| Version de joblib | 1.4.2 |
| Tamano del repositorio | 0,0 GB |
| Tarea | Clasificación binaria (clase 1 = abandona, clase 0 = permanece) |
| Numero de filas del dataset | 5.000 |
| Numero de caracteristicas de entrada | 27 (60 columnas tras encoding) |

## Arquitectura y entrenamiento

El modelo es un árbol de decisión de scikit-learn, no una red neuronal. La selección de hiperparámetros se realizó mediante Grid Search con validación cruzada de 5 folds, aunque la model card no especifica la rejilla de hiperparámetros explorada ni el criterio de selección final. El preprocesado incluye estandarización de las variables numéricas (edad, ingresos, años en la empresa, horas extra, burnout, engagement, etc.) mediante un scaler persistido aparte, ordinal encoding del nivel educativo (0 = High School, 1 = Bachelors, 2 = Masters, 3 = PhD) y one-hot encoding de género, estado civil, departamento, rol y modalidad de trabajo. La variable booleana `uses_ai_tools_at_work` se codifica como 0/1.

El conjunto de datos de entrenamiento es el Employee Attrition HR 2026 de Kaggle, con 5.000 registros y 27 características originales. La partición empleada es 80/20 con conjunto de prueba retenido, aunque la model card no detalla si hubo estratificación por clase ni el porcentaje de la clase positiva en el dataset. Tampoco se documenta ningún proceso de RLHF, DPO ni ajuste fino adicional: es un ajuste supervisado clásico sobre datos tabulares. No se describe ninguna innovación técnica más allá del tuning por Grid Search.

## Capacidades

- Clasificación binaria tabular: predice si un empleado abandonará la empresa (clase 1) o permanecerá (clase 0).
- Salida de probabilidad: expone `predict_proba`, lo que permite ordenar empleados por riesgo de attrition.
- Procesamiento de 27 características de entrada agrupadas en numéricas, nominales y booleanas.
- Integración con el ecosistema scikit-learn y pandas para pipelines de preprocesado e inferencia.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües: la etiqueta de idioma declarada es únicamente indonesio y el modelo no procesa texto libre.
- No dispone de modo thinking, visión, audio ni generación de texto.

## Casos de uso

- Priorización de entrevistas de retención: el equipo de RR. HH. puede usar la probabilidad de salida para ordenar a los empleados y enfocar las conversaciones individuales en los perfiles de mayor riesgo, asumiendo que la precisión del 30,38% obliga a validar cada caso manualmente.
- Análisis exploratorio de factores de riesgo: dado que el modelo es un árbol de decisión, permite inspeccionar las divisiones y detectar qué variables (burnout, horas extra, soporte del manager) concentran las particiones asociadas a la renuncia.
- Simulación de escenarios de política laboral: modificando variables como `overtime_hours_per_week` o `manager_support_score` en la entrada se puede observar cómo cambia la predicción, útil para discutir hipótesis de retención antes de implantar cambios.
- Docencia y prototipado de analítica de RR. HH.: sirve como ejemplo reproducible de pipeline completo (encoding, escalado, tuning, evaluación) para cursos o pruebas de concepto internas.
- Filtro preliminar en dashboards de people analytics: el modelo puede alimentar un panel que marque empleados candidatos a revisión, siempre como señal de alerta y nunca como decisión automática.
- Investigación sobre sesgos en modelos predictivos de RR. HH.: el repositorio permite auditar cómo variables demográficas (género, estado civil) y proxies como `perceived_ai_job_risk` influyen en la predicción, un caso de estudio útil para discutir equidad algorítmica.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el 20% de datos de prueba retenidos:

| Metrica | Valor |
|---|---|
| F1-Score (clase 1) | 0,4102 |
| Recall (clase 1) | 0,6313 |
| Precision (clase 1) | 0,3038 |
| Accuracy | 0,6750 |
| ROC-AUC | 0,6879 |

Matriz de confusión sobre el conjunto de prueba:

| | Predicho positivo | Predicho negativo |
|---|---|---|
| Real positivo | TP = 113 | FN = 66 |
| Real negativo | FP = 259 | TN = 562 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un árbol de decisión serializado en joblib y se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere aceleración por hardware.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y la inferencia es prácticamente instantánea en CPU.
- Opciones de despliegue: script Python con scikit-learn 1.6.1 y joblib 1.4.2, o bien exponerlo mediante un microservicio (FastAPI, Flask) que cargue los cuatro artefactos (`model`, `scaler`, `feature_names`, `metadata`).
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del modelo se espera latencia de microsegundos a milisegundos por muestra en CPU.
- Requisito crítico: la versión de scikit-learn debe coincidir (1.6.1) para evitar incompatibilidades al deserializar el artefacto joblib.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, dentro de la categoría de clasificación tabular para attrition podrían citarse alternativas como regresión logística, Random Forest o Gradient Boosting (XGBoost, LightGBM), pero no se han publicado métricas de estos modelos sobre el mismo dataset en la información disponible, por lo que no se incluye tabla comparativa con cifras.

## Limitaciones y advertencias

- Precisión baja: con un 30,38% de precisión, el modelo genera 259 falsos positivos frente a 113 verdaderos positivos; etiquetar a un empleado como riesgo de salida sin confirmación puede generar desconfianza.
- Sesgos demográficos: el modelo usa género, estado civil y edad como entradas, lo que puede reproducir sesgos estructurales del dataset de origen.
- Generalización limitada: entrenado con una encuesta interna de 2026 con características demográficas y culturales específicas; el autor advierte que probablemente no sea preciso en otras industrias, organizaciones o geografías.
- Correlación no implica causalidad: variables como `burnout_score` u horas extra muestran asociación con la renuncia, pero el modelo no demuestra relaciones causales.
- Dependencia estricta del pipeline: la inferencia exige replicar el mismo orden de columnas, el mismo scaler y las mismas codificaciones; cualquier desviación invalida las predicciones.
- Idiomas: la etiqueta declara únicamente indonesio; el modelo no procesa texto y no es multilingüe.
- Licencia MIT: permite uso comercial y modificación, pero no exime de las obligaciones legales de protección de datos al tratar información de empleados (RGPD si se aplica en la UE).
- Uso previsto: el autor lo posiciona explícitamente como herramienta de cribado o indicador inicial, nunca como base para decisiones automáticas de retención o despido.
- Fecha de creación futura: el repositorio figura creado el 2026-11-18, dato a verificar antes de citarlo como referencia estable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jojohhn/employee-attrition-model
- Dataset de origen (Kaggle): https://www.kaggle.com/datasets/uditjain13/employee-attrition-and-hr-analytics-2026/data
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
