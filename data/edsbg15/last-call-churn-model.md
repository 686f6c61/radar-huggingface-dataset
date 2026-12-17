# edsbg15/last-call-churn-model

## Resumen

`edsbg15/last-call-churn-model` es un modelo de clasificación tabular para predicción de churn (abandono de clientes) en el sector de telecomunicaciones. Lo desarrolla el equipo EDSB 2026 Group 15 de NOVA IMS (Gonçalo Costa Santos, Diogo Rato, Manuel Ricciardi Gomes y Simão Prazeres) como pieza central de la demo de retención "Last Call", donde los clientes se ordenan por valor en riesgo, calculado como P(churn) × CLTV.

El modelo es un `HistGradientBoostingClassifier` de scikit-learn con calibración sigmoide, empaquetado en un pipeline de scikit-learn y serializado en formato `joblib`. Se entrenó sobre el dataset público IBM Telco Customer Churn (7.043 clientes ficticios de un trimestre, cinco tablas unidas en una fila por cliente) con 31 características (14 numéricas, 17 categóricas) y un split estratificado 80/20 con semilla 42 (5.271 clientes de entrenamiento).

Su relevancia es práctica: demuestra un flujo de trabajo completo de MLOps ligero, con control de versiones semántico (v1.0), un quality gate automatizado en GitHub que exige ROC-AUC ≥ 0,85 en clientes con 4 o más meses y superioridad frente a una regla heurística simple, y una calibración verificada que permite multiplicar la probabilidad por CLTV para priorizar acciones de retención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HistGradientBoostingClassifier (scikit-learn) con calibración sigmoide, dentro de un pipeline de scikit-learn |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, una fila por cliente con 31 columnas) |
| Tipos de cuantizacion | no disponible (formato joblib, sin cuantización) |
| Idiomas soportados | no disponible (modelo tabular, sin procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | joblib (`churn_model.joblib`) |
| Version de scikit-learn | 1.9.1 |
| Version de Python | 3.11 |
| Entradas | 31 columnas (14 numéricas, 17 categóricas) |
| Salida | probabilidad de churn (clase 1) vía `predict_proba` |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El modelo emplea un `HistGradientBoostingClassifier` de scikit-learn con configuración por defecto, envuelto en calibración sigmoide y empaquetado como un pipeline único de scikit-learn. No hay red neuronal ni transformer: es un modelo de gradient boosting sobre características tabulares, adecuado para datasets de tamaño medio con mezcla de variables numéricas y categóricas.

Los datos provienen del sample ficticio IBM Telco Customer Churn: 7.043 clientes de un trimestre, unidos desde cinco tablas (demografía, localización, población, servicios y estado) en una fila por cliente. Se excluyeron los clientes "Joined" (altas del trimestre) y se usó un split estratificado 80/20 por churn con semilla 42, entrenando sobre 5.271 clientes. El conjunto de test se usó una sola vez para las métricas finales.

Las características excluidas por fuga de información fueron: Satisfaction Score, Churn Category y Churn Reason (solo conocidas tras el abandono; Satisfaction Score separa a los churners casi perfectamente), Churn Score (modelo propio de IBM sobre el mismo resultado), CLTV (se usa para ordenar, no para predecir) y columnas redundantes o de alta cardinalidad (Under 30, Senior Citizen, Total Revenue, City, Zip Code). El pipeline de GitHub del equipo entrena, testea y valida cada versión, publicándola solo si supera el quality gate: ROC-AUC ≥ 0,85 en clientes con 4 o más meses y mejor que la regla simple.

## Capacidades

- Clasificación binaria tabular: estima la probabilidad de que un cliente abandone en el trimestre actual.
- Predicción calibrada: la probabilidad media predicha (20,8%) coincide con la tasa real de churn (20,2%) en clientes con 4 o más meses, lo que permite multiplicarla por CLTV.
- Ranking por valor en riesgo: P(churn) × CLTV para priorizar qué clientes contactar primero.
- Integración directa con `joblib.load` y `predict_proba` sobre un DataFrame de 31 columnas.
- Versionado semántico (v1.0, ...) con quality gate automatizado en GitHub.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es un modelo tabular puro.

## Casos de uso

- Priorización de retención con presupuesto limitado: el equipo de retención ordena a los clientes por P(churn) × CLTV y contacta primero al 10% superior, donde el modelo captura el 39,7% de los churners con una tasa de acierto del 80,5% (clientes con 4 o más meses).
- Campañas de fidelización segmentadas: al multiplicar la probabilidad calibrada por CLTV, se puede asignar un presupuesto de oferta proporcional al valor en riesgo de cada cliente.
- Scoring trimestral en producción: el modelo se ejecuta al inicio del trimestre sobre el snapshot de clientes con 4 o más meses para generar una lista ordenada de riesgo.
- Detección de clientes de alto riesgo con contrato mes a mes y fibra: la regla simple (contrato mes a mes + fibra) obtiene ROC-AUC 0,78 frente a 0,906 del modelo, lo que justifica su uso como filtro previo a la acción humana.
- Integración en pipelines de CI/CD de datos: el quality gate (ROC-AUC ≥ 0,85 y superioridad sobre la regla simple) permite reentrenar y publicar automáticamente nuevas versiones si superan el umbral.
- Evaluación de campañas mediante A/B testing: el modelo identifica a quién contactar; el efecto de la oferta (uplift) debe validarse con un test A/B antes de desplegarlo.
- Base para modelos de uplift: al separar la predicción de churn de la respuesta a la oferta, sirve como punto de partida para experimentos de uplift modeling en retención.

## Benchmarks y rendimiento

| Clientes | ROC-AUC | PR-AUC | Tasa de acierto, top 10% | Churners capturados, top 10% |
|---|---|---|---|---|
| 4+ meses (los que se ordenan) | 0,906 | 0,733 | 80,5% | 39,7% |
| Todos | 0,940 | 0,887 | 100% | 35,0% |

Calibración: riesgo medio predicho del 20,8% frente a un churn real del 20,2% en los clientes de test con 4 o más meses.

Regla simple de comparación (contrato mes a mes + fibra): ROC-AUC 0,78 en los mismos clientes de test con 4 o más meses (0,80 en validación cruzada).

## Requisitos de hardware

- VRAM: no aplica; el modelo es un `HistGradientBoostingClassifier` de scikit-learn que se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y el modelo se carga con `joblib.load` en memoria RAM convencional.
- Opciones de despliegue: carga directa con `joblib` en Python 3.11 y scikit-learn 1.9.1, o descarga vía `huggingface_hub.hf_hub_download` con una revisión concreta (por ejemplo, `revision="v1.0"`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI, que son servidores de modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo de gradient boosting sobre 31 columnas, la inferencia es de milisegundos por fila en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| edsbg15/last-call-churn-model | HistGradientBoostingClassifier (scikit-learn) | no disponible | no aplica (tabular) | ROC-AUC 0,906 en clientes 4+ meses | no disponible | Hugging Face, formato joblib |
| Regla simple (contrato mes a mes + fibra) | Heurística | no aplica | no aplica | ROC-AUC 0,78 en clientes 4+ meses | no aplica | Definida en la model card |
| Churn Score de IBM (referencia) | Modelo propio de IBM sobre el mismo resultado | no disponible | no aplica | no disponible | no disponible | Incluido como columna de referencia en el dataset IBM Telco |

No se dispone de información sobre otros modelos comparables de clasificación de churn en la información proporcionada.

## Limitaciones y advertencias

- Clientes con 1 a 3 meses: todos aparecen como churners en estos datos (los nuevos que se quedan se etiquetan como Joined), por lo que el modelo les asigna un riesgo cercano al 100%. Debe usarse solo con clientes de 4 o más meses.
- Un solo trimestre y un solo snapshot: no hay historial, así que el ranking refleja el estado al inicio del trimestre.
- No modela uplift: el modelo indica quién es probable que se vaya, no si una oferta cambiará su decisión. Cualquier campaña debe validarse con un test A/B antes de desplegarse.
- Datos ficticios: el dataset IBM Telco Customer Churn es un sample sintético; hay que reentrenar y revalidar con datos reales antes de cualquier uso en producción.
- Sin información de licencia: no se puede confirmar si el uso comercial está permitido; conviene verificar con el autor antes de desplegarlo.
- Dependencia de versiones: el modelo se construyó con scikit-learn 1.9.1 y Python 3.11; cargarlo con otras versiones puede fallar o producir resultados inconsistentes.
- Sesgos: no se han documentado sesgos específicos, pero el dataset es ficticio y no representa poblaciones reales.
- Riesgo de alucinación: no aplica; es un modelo tabular determinista en su salida probabilística.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edsbg15/last-call-churn-model
- Dataset IBM Telco Customer Churn: no disponible en la información proporcionada
- Repositorio GitHub del equipo: no disponible en la información proporcionada
- Paper o blog asociado: no disponible en la información proporcionada
