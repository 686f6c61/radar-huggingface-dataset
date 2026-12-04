# Madelika/employee-attrition-model

## Resumen

Employee attrition model es un clasificador binario tabular desarrollado por Madelika como proyecto de la asignatura Business Data Science (MN1135) del Programa de Estudios de Management. Su objetivo es estimar la probabilidad de que un empleado abandone la empresa (attrition) a partir de 30 variables de perfil y trayectoria laboral, para que los equipos de recursos humanos puedan priorizar conversaciones de retencion. No es un modelo de lenguaje: es un pipeline de scikit-learn con regresion logistica serializado en formato joblib.

El modelo se entrena sobre el dataset publico IBM HR Analytics Employee Attrition & Performance (1.470 filas, 30 caracteristicas de entrada tras descartar cuatro columnas constantes o identificativas), con una tasa de abandono del 16,1 por ciento. Tras aplicar One-Hot Encoding con `drop_first=True` el espacio de entrada queda en 44 columnas, de las cuales 14 variables numericas continuas se estandarizan con `StandardScaler`. La clase positiva (1) representa la salida del empleado.

Es relevante como ejemplo didactico de pipeline tabular reproducible con artefactos separados (modelo, scaler, lista de caracteristicas y metadatos) y una aplicacion Gradio de demostracion. No obstante, su rendimiento en la clase minoritaria es limitado (F1 de 0,4667 y recall de 0,4468) y el propio autor advierte que debe usarse como herramienta de priorizacion, nunca como filtro automatico de decisiones laborales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (scikit-learn) sobre pipeline tabular con One-Hot Encoding y StandardScaler |
| Parametros totales | no disponible (el autor no publica el numero de coeficientes; con 44 caracteristicas de entrada y clasificacion binaria el modelo tiene del orden de decenas de coeficientes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, una fila por inferencia) |
| Tipos de cuantizacion | no aplica (pesos en joblib, sin cuantizacion) |
| Idiomas soportados | no disponible (el modelo no procesa texto; las etiquetas de categoria estan en ingles, p. ej. `BusinessTravel`, `JobRole`) |
| Licencia | MIT |
| Formato de pesos | joblib (`model_attrition.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib`) |

## Arquitectura y entrenamiento

La arquitectura es un clasificador lineal de regresion logistica implementado con scikit-learn, precedido de un preprocesamiento tabular fijo: One-Hot Encoding con eliminacion de la primera categoria para las 7 variables categoricas (BusinessTravel, Department, EducationField, Gender, JobRole, MaritalStatus, OverTime) y estandarizacion con `StandardScaler` de las 14 columnas numericas continuas, resultando en 44 caracteristicas de entrada. El modelo se serializa junto con el scaler, la lista ordenada de nombres de columna y un diccionario de metadatos (columnas, opciones de categoria, rangos de entrada, metricas y version de scikit-learn), lo que permite reconstruir el vector de entrada de forma consistente en produccion.

El entrenamiento se realiza sobre el dataset IBM HR Analytics (1.470 filas, 30 caracteristicas utiles, 16,1 por ciento de clase positiva) con busqueda en rejilla de 5 folds. Los hiperparametros seleccionados son `C=5` y `class_weight={0: 1, 1: 2}`, es decir, se duplica el peso de la clase minoritaria para compensar el desbalanceo. No se documenta uso de tecnicas de aumento de datos, validacion cruzada anidada ni recalibracion de probabilidades. El autor reconoce que el `StandardScaler` se ajusto sobre el conjunto completo antes de la particion train/test, lo que constituye una fuga metodologica menor.

## Capacidades

- Clasificacion binaria tabular: estima la probabilidad de abandono (`predict_proba`) y la etiqueta (`predict`) para una fila de 30 caracteristicas de empleado.
- Manejo explicito de desbalanceo de clases mediante `class_weight` ajustado por busqueda en rejilla.
- Pipeline reproducible: incluye scaler, orden de columnas y metadatos para garantizar inferencia consistente.
- Aplicacion Gradio de demostracion (`app.py`) para introducir datos de un empleado y obtener la probabilidad.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni procesamiento de lenguaje natural; solo consume variables estructuradas.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Priorizacion de conversaciones de retencion en RRHH: el modelo produce una probabilidad de salida por empleado que permite ordenar la plantilla y dirigir las entrevistas de retencion hacia los casos de mayor riesgo, usando el resultado como senal de priorizacion y no como decision.
- Analisis exploratorio de factores de riesgo: combinando los coeficientes del modelo con los metadatos de columnas se pueden identificar que variables (por ejemplo, horas extra o satisfaccion laboral) pesan mas en la prediccion, para orientar encuestas internas.
- Prototipo docente de pipeline tabular: sirve como plantilla reproducible (modelo + scaler + feature names + metadata) para ensenar buenas practicas de serializacion y despliegue con scikit-learn.
- Integracion en un panel interno de RRHH: la salida `predict_proba` puede alimentar un dashboard que muestre riesgo por departamento o rol, siempre con revision humana y sin automatizar decisiones de promocion o despido.
- Prueba de concepto de clasificacion desbalanceada: util para comparar estrategias de ponderacion de clases (`class_weight`) frente a otras tecnicas de remuestreo en un conjunto pequeno y publico.
- Filtro previo en estudios de rotacion: puede emplearse para generar una variable de riesgo que despues se contraste con datos reales de la empresa, como paso inicial antes de entrenar un modelo propio con datos internos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el 20 por ciento de datos reservados (294 filas, 47 empleados que causaron baja), con estratificacion de clases:

| Metrica | Valor |
|---|---|
| F1-score (clase salida) | 0,4667 |
| Recall | 0,4468 |
| Precision | 0,4884 |
| Accuracy | 0,8367 |
| ROC-AUC | 0,8047 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo es una regresion logistica con 44 caracteristicas de entrada; cabe holgadamente en cualquier CPU moderna y no requiere GPU.
- VRAM estimada: 0 GB (no usa GPU).
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo de consumo: si, en cualquier portatil o servidor con Python y scikit-learn 1.6.1.
- Opciones de despliegue: script Python con `joblib` y `huggingface_hub`, aplicacion Gradio incluida (`app.py`), o servicio HTTP envolviendo el pipeline. No aplican vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del modelo (una multiplicacion matricial de 44 dimensiones) la latencia por peticion es del orden de microsegundos a milisegundos en CPU, aunque el autor no publica mediciones.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia cualitativa, dentro de la misma tarea de prediccion de attrition sobre el dataset IBM HR Analytics existen multiples notebooks y modelos publicos en Kaggle, pero no se han verificado sus metricas ni licencias en esta busqueda, por lo que no se incluyen cifras.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Madelika/employee-attrition-model | no disponible | no aplica | F1 0,4667; ROC-AUC 0,8047 | MIT | Hugging Face |
| Alternativas de la misma tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Recall bajo (0,4468): el modelo solo detecta menos de la mitad de los empleados que finalmente se van; usarlo como unico filtro dejaria fuera a mas de la mitad de los casos reales.
- Conjunto de test muy pequeno (294 filas, 47 positivos): un solo empleado desplaza el recall aproximadamente 2 puntos porcentuales, por lo que las metricas son estimaciones con alta incertidumbre.
- Dataset sintetico de una unica empresa ficticia: los patrones aprendidos pueden no transferirse a otras organizaciones, sectores o periodos.
- Fuga metodologica: el `StandardScaler` se ajusto sobre el conjunto completo antes de la particion train/test, de modo que las metricas publicadas estan ligeramente optimistas.
- Correlacion no implica causalidad: variables como las horas extra aparecen asociadas al abandono, pero eliminarlas no garantiza reducirlo.
- Uso etico restringido: el autor prohibe explicitamente emplear el modelo para decisiones automaticas sobre personas (promociones, despidos, evaluaciones de desempeno).
- Dependencia de version: el pipeline esta fijado a scikit-learn 1.6.1; otras versiones pueden romper la carga de los artefactos joblib.
- Riesgo de error silencioso en el preprocesamiento: aplicar `pd.get_dummies(drop_first=True)` a una sola fila elimina columnas dummy y produce predicciones incorrectas sin lanzar excepcion; debe usarse la lista `feature_names.joblib`.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero no exime de las obligaciones legales y eticas sobre decisiones laborales automatizadas (por ejemplo, normativa de proteccion de datos y no discriminacion).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Madelika/employee-attrition-model
- Dataset IBM HR Analytics Employee Attrition & Performance en Kaggle: https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset
- Repositorio de scikit-learn: https://github.com/scikit-learn/scikit-learn
- Documentacion de scikit-learn: https://scikit-learn.org/stable/
- Documentacion de joblib: https://joblib.readthedocs.io/
- Documentacion de Gradio: https://www.gradio.app/docs
