# ma-pmo/sprint-delivery-baseline

## Resumen

Sprint Delivery Baseline es un modelo de clasificación tabular publicado por el usuario ma-pmo en Hugging Face. Su tarea concreta es estimar la probabilidad de que una incidencia comprometida al inicio de un sprint de Jira esté terminada cuando el sprint se cierra. Se distribuye como un clasificador de `scikit-learn` (HistGradientBoostingClassifier con calibración isotónica) serializado en formato `skops`, no como un modelo de lenguaje ni una red neuronal profunda.

El modelo se entrena sobre el dataset `ma-pmo/jira-sprint-delivery`, derivado del Public Jira Dataset (Montgomery, Lüders y Maalej, Zenodo v7) y adaptado para la predicción de entrega de sprints. Incluye dos variantes: una para el inicio del sprint y otra para el punto medio (`model_midpoint.skops`), además de una estimación agregada a nivel de sprint. Es relevante como línea base reproducible para investigación en gestión ágil y para equipos que quieran señalar compromisos en riesgo desde el primer día.

No es un modelo de propósito general: no genera texto, no razona y no procesa lenguaje natural. Su utilidad se limita a la clasificación binaria sobre características tabulares numéricas extraídas de Jira.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HistGradientBoostingClassifier (scikit-learn) con calibración isotónica (3 folds) |
| Parametros totales | no disponible (árboles de decisión; no se publica recuento de parámetros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (no aplica; modelo tabular serializado en skops) |
| Idiomas soportados | no disponibles (no procesa texto) |
| Licencia | CC BY 4.0 para el modelo; scripts del repositorio bajo AGPL-3.0-or-later |
| Formato de pesos | skops (`model.skops`, `model_midpoint.skops`) |

## Arquitectura y entrenamiento

El modelo es un `HistGradientBoostingClassifier` de scikit-learn 1.9 con hiperparámetros fijados antes de mirar el conjunto de test: learning rate 0.05, 31 hojas, mínimo 100 muestras por hoja, regularización L2 de 1.0 y 300 iteraciones. Se aplica calibración isotónica con 3 folds y semilla 0. El entrenamiento usa el 70% más temprano de los sprints del dataset `ma-pmo/jira-sprint-delivery`.

El conjunto de test cubre sprints iniciados entre mayo de 2020 y diciembre de 2021, nunca vistos en entrenamiento. La variante de punto medio (`model_midpoint.skops`) responde a la misma pregunta para incidencias aún abiertas en la mitad del sprint, usando solo la información disponible en ese momento. Existe también una estimación agregada a nivel de sprint que promedia las probabilidades del modelo de inicio sobre las incidencias comprometidas.

## Capacidades

- Clasificación binaria tabular: estima P(incidencia comprometida al inicio del sprint terminada al cierre).
- Variante de punto medio: estima P(terminada al cierre) para incidencias aún abiertas en la mitad del sprint.
- Estimación agregada a nivel de sprint: porcentaje esperado de incidencias completadas, mediante la media de probabilidades del modelo de inicio.
- Calibración de probabilidades mediante regresión isotónica, con ECE de 0.058 en el modelo de inicio y 0.028 en el de punto medio.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.
- No tiene capacidades multilingües: opera sobre variables numéricas y categóricas tabulares.

## Casos de uso

- Señalización temprana de compromisos en riesgo: al inicio del sprint, el modelo asigna a cada incidencia una probabilidad de no completarse, permitiendo al equipo revisar las de mayor riesgo antes de que sea tarde.
- Revisión de mitad de sprint: con `model_midpoint.skops`, los equipos pueden recalcular probabilidades para incidencias aún abiertas y priorizar intervenciones con la información disponible en ese momento.
- Planificación de capacidad: agregando las probabilidades por sprint se obtiene una estimación del porcentaje de compromisos que se cerrarán, útil para ajustar la carga del siguiente sprint.
- Investigación en gestión ágil: sirve como línea base reproducible (semilla 0, hiperparámetros fijados) para comparar nuevos modelos de predicción de entrega de sprints.
- Auditoría de tableros Jira: detectar patrones de tableros con tasas de finalización sistemáticamente sobrestimadas comparando la probabilidad predicha con la tasa histórica del tablero.
- Integración en pipelines de reporting: el modelo se carga con `skops` y se aplica sobre un DataFrame de pandas, por lo que puede incorporarse a un job periódico que marque incidencias en riesgo en un panel interno.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test (sprints iniciados entre 2020-05 y 2021-12). PR-AUC con intervalo bootstrap del 95% por sprint.

Modelo de inicio:

| Scorer | PR-AUC [IC 95%] | ROC-AUC | Brier | ECE |
|---|---|---|---|---|
| Tasa base | 0.371 | 0.500 | 0.236 | 0.052 |
| Trabajo iniciado al arrancar el sprint | 0.396 [0.382, 0.408] | 0.548 | 0.250 | 0.110 |
| Tasa histórica del tablero | 0.460 [0.447, 0.476] | 0.609 | 0.226 | 0.022 |
| Menos arrastres previos | 0.426 [0.412, 0.441] | 0.598 | 0.342 | 0.235 |
| **Este modelo** | **0.604** [0.592, 0.618] | **0.730** | **0.203** | 0.058 |

Frente a la mejor referencia (tasa histórica del tablero), emparejado sobre los mismos sprints: PR-AUC +0.144 [+0.131, +0.156]. Por organización (PR-AUC): MongoDB 0.678 (15.950 filas), Red Hat 0.551 (19.363), Qt 0.548 (5.934); el resto con menos de 1.000 filas de test.

Modelo de punto medio (23,0% de incidencias terminadas en test):

| Scorer | PR-AUC [IC 95%] | ROC-AUC | Brier | ECE |
|---|---|---|---|---|
| Tasa base | 0.230 | 0.500 | 0.179 | 0.036 |
| Trabajo iniciado | 0.268 [0.255, 0.281] | 0.588 | 0.176 | 0.046 |
| Tasa histórica del tablero | 0.310 [0.293, 0.326] | 0.602 | 0.197 | 0.150 |
| Progreso del sprint hasta el momento | 0.274 [0.259, 0.288] | 0.570 | 0.184 | 0.074 |
| Modelo de inicio, mismas incidencias | 0.378 [0.362, 0.394] | 0.691 | 0.188 | 0.155 |
| **Modelo de punto medio** | **0.454** [0.435, 0.471] | **0.733** | **0.155** | **0.028** |

El modelo de punto medio supera al de inicio en +0.076 [+0.064, +0.089] PR-AUC sobre las mismas incidencias.

Estimación agregada de sprint: la media de probabilidades del modelo de inicio obtiene MAE 0.158 [0.152, 0.164] y Spearman 0.49 sobre 1.536 sprints de test. Un regresor con gradient boosting sobre el resumen del sprint obtuvo peor resultado (MAE 0.162), por lo que no se distribuye.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un conjunto de árboles tabular que se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere aceleración por hardware.
- Cabe en cualquier CPU consumer; el coste dominante es la carga del `skops` y el tamaño del DataFrame de entrada.
- Despliegue: carga mediante `skops.io.load` en Python con `scikit-learn` y `pandas`. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la información proporcionada. Como referencias internas del propio autor, el modelo supera a la tasa base, al indicador de trabajo iniciado, a la tasa histórica del tablero y al indicador de arrastres previos, según la tabla de benchmarks.

## Limitaciones y advertencias

- Las probabilidades tienden a ser ligeramente altas: el periodo de test completa menos que el de entrenamiento (37% frente a 42%), con ECE de 0.058 en el modelo de inicio. El autor recomienda recalibrar con algunos sprints propios antes de confiar en las probabilidades.
- Es una tarea más difícil que la predicción de retraso de release (ROC-AUC 0.73 frente a 0.87): lo que ocurre dentro de dos semanas depende de factores que un tracker no registra, como la disponibilidad del personal.
- El rendimiento varía por organización: MongoDB 0.678, Red Hat 0.551, Qt 0.548; el resto de organizaciones tiene menos de 1.000 filas de test y está marcado como "small" en `metrics.json`.
- El modelo no procesa texto libre ni identificadores de usuario; solo variables tabulares numéricas y categóricas.
- Licencia del modelo: CC BY 4.0, heredada de los datos de entrenamiento. Los scripts del repositorio están bajo AGPL-3.0-or-later, no CC BY 4.0.
- MA-PMO es AGPL-3.0 con licencia comercial disponible (contacto: mjinttt@gmail.com).
- El modelo es un conjunto de árboles numérico: no almacena filas ni identificadores, y los datos de entrenamiento no contienen identificadores de usuario ni texto libre.
- Jira es una marca de Atlassian; los nombres de instancia pertenecen a sus propietarios y se usan solo para indicar la procedencia de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ma-pmo/sprint-delivery-baseline
- Dataset de entrenamiento: https://huggingface.co/datasets/ma-pmo/jira-sprint-delivery
- Colección MA-PMO: https://huggingface.co/collections/ma-pmo/ma-pmo-all-datasets-and-models-6b00ecf0a34e42bafa2866a6
- Public Jira Dataset (Zenodo v7): https://doi.org/10.5281/zenodo.15719919
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/legalcode
