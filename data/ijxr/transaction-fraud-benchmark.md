# IJXR/transaction-fraud-benchmark

## Resumen

`IJXR/transaction-fraud-benchmark` es un clasificador tabular de deteccion de fraude en transacciones, publicado por el usuario IJXR como artefacto de portfolio y aprendizaje. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un `HistGradientBoostingClassifier` de scikit-learn entrenado sobre el conocido dataset `creditcard` de OpenML (ID 1597), procedente del benchmark de fraude de tarjetas de credito de ULB / Worldline, con 284.807 transacciones y 492 etiquetas de fraude.

El repositorio incluye el modelo serializado (`model.joblib`), un informe de evaluacion (`evaluation.json`), el script de entrenamiento (`train.py`) y una interfaz ligera para Hugging Face Spaces (`app.py`). Su relevancia es metodologica: ilustra un flujo reproducible de clasificacion con clases extremadamente desbalanceadas, con particion cronologica sin mezcla temporal y seleccion de umbral por F2 en validacion.

El autor declara explicitamente que no debe usarse para tomar decisiones sobre personas o pagos reales. La licencia es la Database Contents License 1.0 (DbCL-1.0), heredada de los terminos del dataset de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HistGradientBoostingClassifier (scikit-learn, arboles de decision con boosting por histogramas) |
| Parametros totales | no disponible (no se reporta numero de arboles, profundidad ni nodos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; entrada de 30 caracteristicas: V1-V28, Time, Amount) |
| Tipos de cuantizacion | no aplica; serializacion en joblib |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | DbCL-1.0 (Database Contents License 1.0) |
| Formato de pesos | joblib (`model.joblib`) |

## Arquitectura y entrenamiento

El modelo es un `HistGradientBoostingClassifier` de scikit-learn, un algoritmo de gradient boosting sobre arboles de decision que discretiza las variables continuas en histogramas para acelerar el entrenamiento. La entrada son 30 caracteristicas: 28 componentes PCA anonimizadas (`V1`-`V28`) mas `Time` y `Amount`. El orden exacto de las caracteristicas se documenta en `evaluation.json`.

El entrenamiento usa el dataset `creditcard` de OpenML (ID 1597), con 284.807 transacciones recogidas durante dos dias de septiembre de 2013 y 492 etiquetas de fraude. La particion es cronologica y sin barajado: el primer 70% entrena, el siguiente 15% se usa para seleccionar el umbral maximizando F2 en validacion y el ultimo 15% constituye el conjunto de test. El entrenamiento usa una semilla fija; el autor advierte de que pueden aparecer pequenas diferencias de metricas entre versiones de scikit-learn. No se documenta ningun esquema de reequilibrado de clases, regularizacion, calibracion ni ajuste de hiperparametros mas alla del umbral.

## Capacidades

- Clasificacion binaria tabular de fraude sobre vectores de 30 caracteristicas numericas.
- Salida de probabilidad de fraude mediante `predict_proba`, lo que permite aplicar umbrales ajustables.
- Evaluacion con metricas apropiadas para clases raras: average precision, ROC AUC, precision, recall, F1 y matriz de confusion.
- Flujo reproducible de seleccion de umbral sobre validacion (criterio F2).
- Interfaz ligera para puntuar un vector de caracteristicas anonimizado en un Space.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Estudio de tecnicas para clases desbalanceadas: el repositorio sirve como referencia para comparar average precision frente a accuracy en problemas con menos del 0,2% de positivos.
- Docencia y formacion en evaluacion temporal: la particion cronologica 70/15/15 sin barajado permite explicar por que no se debe mezclar aleatoriamente en datos con dependencia temporal.
- Seleccion de umbral operativo: el flujo de elegir el umbral en validacion maximizando F2 y congelarlo antes de test es un patron reutilizable en pipelines de deteccion.
- Prototipado de un Space de demostracion: `app.py` permite mostrar como se puntua un vector de caracteristicas anonimizado sin exponer datos reales.
- Baseline interno para nuevos modelos de fraude: su average precision de 0,700 y ROC AUC de 0,984 sobre el ultimo 15% cronologico sirven como punto de partida para comparar alternativas.
- Auditoria de reproducibilidad: al incluir `train.py`, `evaluation.json` y semilla fija, se puede verificar el informe de metricas y la matriz de confusion de forma independiente.
- Analisis de deriva temporal limitada: al separar el ultimo 15% como test, permite observar cuanto cae el rendimiento cuando el modelo solo ha visto datos anteriores.

## Benchmarks y rendimiento

Metricas reportadas por el autor sobre el ultimo 15% cronologico (conjunto de test):

| Metrica | Resultado en test |
|---|---|
| Average precision | 0,700 |
| ROC AUC | 0,984 |
| Precision (umbral seleccionado en validacion) | 0,700 |
| Recall (umbral seleccionado en validacion) | 0,673 |
| F1 (umbral seleccionado en validacion) | 0,686 |
| Casos de fraude en test | 52 |
| Matriz de confusion (TN, FP, FN, TP) | 42.655 / 15 / 17 / 35 |

El autor justifica el uso de average precision por la rareza de la clase positiva. No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo es un gradient boosting tabular de scikit-learn; no requiere GPU.
- VRAM: no aplica. El consumo de memoria depende del numero de arboles y nodos, no documentado, pero es del orden de megabytes.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer, incluido un portatil sin GPU dedicada.
- Despliegue: carga directa con `joblib.load` en Python, o mediante el `app.py` incluido para Hugging Face Spaces.
- Latencia y throughput: no disponibles; el autor indica que no se ha evaluado la latencia operativa.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IJXR/transaction-fraud-benchmark | HistGradientBoosting (scikit-learn) | OpenML creditcard (284.807 filas, 492 fraudes) | 30 caracteristicas | DbCL-1.0 | Hugging Face, 0 descargas |
| Regresion logistica sobre el mismo dataset | Modelo lineal | OpenML creditcard | 30 caracteristicas | segun implementacion | referencia habitual en la literatura |
| Random Forest sobre el mismo dataset | Ensemble de arboles | OpenML creditcard | 30 caracteristicas | segun implementacion | referencia habitual en la literatura |
| XGBoost / LightGBM sobre el mismo dataset | Gradient boosting | OpenML creditcard | 30 caracteristicas | Apache 2.0 / MIT (librerias) | ampliamente disponible |

No se han publicado resultados de benchmarks comparativos en la informacion disponible; la tabla anterior solo contrasta categoria, datos y licencia, no rendimiento.

## Limitaciones y advertencias

- El autor declara que es un artefacto de portfolio y aprendizaje, no un modelo de produccion para pagos.
- Prohibido su uso para aprobar, rechazar, congelar, investigar o decidir sobre personas o pagos reales.
- No se ha evaluado la justicia (fairness), la calibracion de probabilidades, la seguridad ni la latencia operativa.
- El dataset cubre solo dos dias de septiembre de 2013 con tarjetahabientes europeos; no representa patrones de fraude actuales ni transacciones nigerianas.
- La evaluacion cronologica sobre solo dos dias no demuestra robustez frente a deriva temporal de largo plazo.
- Las metricas de precision, recall y F1 dependen del umbral seleccionado en validacion; cambiar el umbral altera el equilibrio entre falsos positivos y falsos negativos.
- La matriz de confusion en test muestra 15 falsos positivos y 17 falsos negativos sobre 52 fraudes reales, lo que implica un recall del 67,3%.
- La licencia DbCL-1.0 restringe la redistribucion del dataset de origen; el repositorio no redistribuye el fichero de transacciones.
- Cargar `model.joblib` con `joblib` implica ejecucion de codigo potencialmente arbitrario: solo deben cargarse artefactos de fuentes de confianza.
- Las pequenas diferencias de metricas entre versiones de scikit-learn impiden garantizar reproducibilidad exacta.

## Enlaces

- Hugging Face: https://huggingface.co/IJXR/transaction-fraud-benchmark
- Dataset de origen en OpenML: https://www.openml.org/search?id=1597&sort=runs&status=active&type=data
- Licencia DbCL-1.0: https://opendatacommons.org/licenses/dbcl/1-0/
- Informe de evaluacion incluido en el repo: `evaluation.json`
- Script de entrenamiento incluido en el repo: `train.py`
- Interfaz de Space incluida en el repo: `app.py`
