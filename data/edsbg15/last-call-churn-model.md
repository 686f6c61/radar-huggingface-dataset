# edsbg15/last-call-churn-model

## Resumen

Last Call churn model es un modelo de clasificación tabular publicado en Hugging Face por el usuario edsbg15, desarrollado por el Grupo 15 de EDSB 2026 en NOVA IMS. Estima la probabilidad de que un cliente de telecomunicaciones cause baja (churn) durante el trimestre, y sirve como motor del demo de retención "Last Call", donde los clientes se ordenan por valor en riesgo mediante el producto P(churn) × CLTV. No es un modelo de lenguaje ni una red neuronal: es un `HistGradientBoostingClassifier` de scikit-learn con calibración sigmoide, empaquetado en un pipeline y serializado en formato joblib.

El modelo se entrena sobre el sample ficticio IBM Telco Customer Churn (7.043 clientes, cinco tablas unidas en una fila por cliente) y expone 31 features (14 numéricas, 17 categóricas) sobre demografía, localización, servicios, cargos y contrato. Su relevancia es práctica: demuestra un flujo completo de clasificación tabular con control de leakage (excluye Satisfaction Score, Churn Category, Churn Reason, Churn Score y CLTV) y con calibración verificada, de modo que la probabilidad predicha puede multiplicarse directamente por el valor de vida del cliente.

El repositorio es de tamaño 0.0 GB, sin descargas ni likes en el momento de la consulta, y la licencia no está declarada. Es un artefacto académico reproducible, no un modelo listo para producción sin reentrenamiento sobre datos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting sobre árboles de decisión (`HistGradientBoostingClassifier` de scikit-learn) con calibración sigmoide, dentro de un pipeline de scikit-learn |
| Parametros totales | no disponible (no aplica; modelo de árboles, no de pesos densos) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (entrada tabular de 31 columnas, una fila por cliente) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | joblib (`churn_model.joblib`), con metadatos en `churn_model.json` |

## Arquitectura y entrenamiento

El modelo es un `HistGradientBoostingClassifier` de scikit-learn con ajustes por defecto, envuelto en un pipeline que incluye calibración sigmoide. Se construyó con scikit-learn 1.9.1 y Python 3.11, y la model card advierte de que debe cargarse con esas mismas versiones. La entrada es una matriz de 31 columnas por cliente (14 numéricas y 17 categóricas) que combina cinco tablas del dataset IBM Telco Customer Churn: demografía, localización, población, servicios y estado.

El entrenamiento usa 5.271 clientes de un split 80/20 estratificado por churn con semilla 42; el conjunto de test se utilizó una sola vez para las métricas finales. Se excluyeron deliberadamente las variables con fuga de información (Satisfaction Score, Churn Category, Churn Reason), el Churn Score de IBM (usado solo como referencia), el CLTV (empleado para ordenar, no para predecir) y columnas redundantes o de alta cardinalidad (Under 30, Senior Citizen, Total Revenue, City, Zip Code). Los clientes etiquetados como "Joined" (nuevos del trimestre) quedan fuera del conjunto de población.

## Capacidades

- Clasificación binaria tabular: estima P(churn) por cliente a partir de 31 features.
- Probabilidades calibradas: la media predicha (20,8%) se aproxima al churn real (20,2%) en el subconjunto de 4+ meses, lo que permite multiplicar por CLTV para priorizar.
- Ranking de clientes por valor en riesgo (P(churn) × CLTV) para asignar presupuesto de retención.
- Manejo nativo de variables categóricas y numéricas dentro del pipeline.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo generativo.
- No procesa visión, audio ni texto libre.

## Casos de uso

- Priorización de campañas de retención: ordenar la cartera por P(churn) × CLTV para que el equipo comercial contacte primero a los clientes de mayor valor en riesgo cuando el presupuesto no cubre a todos.
- Segmentación de cartera para marketing: agrupar clientes por banda de riesgo calibrado y diseñar acciones diferenciadas (descuento, upgrade, llamada proactiva) según la probabilidad estimada.
- Simulación de escenarios de negocio: recalcular el ranking al inicio de cada trimestre con el snapshot disponible para estimar cuánto valor está expuesto.
- Evaluación de políticas de retención: usar el ranking como línea base antes de lanzar un test A/B de ofertas y medir el uplift real frente a la propensión.
- Docencia y reproducción de pipelines tabulares: ejemplo completo de control de leakage, calibración y evaluación con ROC-AUC y PR-AUC sobre un dataset público.
- Integración en un demo o prototipo de dashboard: cargar el joblib y servir predicciones por lotes en un backend Python para alimentar una interfaz de retención.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test:

| Subconjunto | Clientes | ROC-AUC | PR-AUC | Hit rate top 10% | Churners capturados top 10% |
|---|---|---|---|---|---|
| 4+ meses (los que se ordenan) | no disponible | 0,906 | 0,733 | 80,5% | 39,7% |
| Todos | no disponible | 0,940 | 0,887 | 100% | 35,0% |

Referencia comparativa incluida por el autor: una regla simple (contrato month-to-month + fibra) obtiene ROC-AUC 0,78 en el mismo subconjunto de 4+ meses (0,80 en validación cruzada). Calibración: riesgo medio predicho 20,8% frente a churn real 20,2% en test con 4+ meses.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU y el artefacto joblib ocupa una fracción muy pequeña del repositorio (0,0 GB reportados).
- GPU: no necesaria; cualquier CPU moderna sirve para puntuar lotes de miles de clientes.
- Cabe en cualquier equipo consumer, incluidos portátiles básicos y entornos serverless de baja memoria.
- Despliegue: carga directa con `joblib` en Python 3.11 y scikit-learn 1.9.1; también puede servirse tras una API (FastAPI, Flask) o integrarse en pipelines de datos por lotes.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del modelo (árboles con histogramas) el coste por fila es bajo y apto para scoring por lotes.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Métrica principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Last Call churn model | HistGradientBoosting + calibración | 31 features tabulares | ROC-AUC 0,906 (4+ meses) | no disponible | Hugging Face, joblib |
| Regla simple (month-to-month + fibra) | Regla heurística | 2 condiciones | ROC-AUC 0,78 (4+ meses) | no aplica | Definida en la model card |
| Churn Score de IBM | Modelo propietario de referencia | Dataset Telco | no disponible | no disponible | Solo como referencia en el dataset |
| Otros modelos de churn comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Clientes con 1–3 meses: en estos datos todos causaron baja (los nuevos que se quedan se etiquetan "Joined"), así que el modelo les asigna ~100% de riesgo. Solo debe usarse para clientes con 4+ meses.
- Un único trimestre y un único snapshot: no hay histórico, por lo que el ranking asume el estado al inicio del trimestre.
- No modela uplift: no puede indicar si un contacto cambiará la decisión del cliente; hay que validar las ofertas con un test A/B antes de desplegarlas.
- Datos ficticios: el sample de IBM es sintético; es obligatorio reentrenar y revalidar con datos reales antes de cualquier uso productivo.
- El modelo dice quién probablemente se irá, no por qué; no sustituye el análisis causal.
- Licencia no declarada: no hay autorización explícita para uso comercial; conviene contactar con el autor antes de integrarlo en un producto.
- Dependencia estricta de versiones (scikit-learn 1.9.1, Python 3.11): cargarlo con otras versiones puede romper la deserialización del joblib.
- Sin métricas de sesgo por subgrupos (edad, género, región) en la información disponible; habría que auditarlas antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edsbg15/last-call-churn-model
- Dataset de origen (IBM Telco Customer Churn): no disponible en la información proporcionada
- Paper o blog del proyecto: no disponible
- Repositorio de código: no disponible
- Demo "Last Call": no disponible
