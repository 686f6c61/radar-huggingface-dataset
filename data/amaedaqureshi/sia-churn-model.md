# amaedaqureshi/sia-churn-model

## Resumen

SIA Churn Model (v2.0.0) es un clasificador tabular de riesgo de abandono de clientes publicado por el usuario amaedaqureshi bajo el paraguas del proyecto SIA Retention Engine. Se trata de un modelo XGBoost calibrado con regresión isotónica, entrenado sobre el conjunto de datos público Telco Customer Churn de IBM/Kaggle, remapeado al esquema interno `Subscriber` del sistema SIA. No es un modelo de lenguaje ni una red neuronal profunda: es un artefacto de machine learning clásico serializado con joblib y orientado a clasificación binaria tabular.

El modelo resuelve un problema acotado y bien definido: estimar la probabilidad de que un suscriptor abandone el servicio, con probabilidades calibradas de forma que un valor de 0,30 corresponda aproximadamente a una tasa real de abandono del 30 %. Su relevancia radica en la ingeniería de características y en la calibración, no en la escala: el autor documenta explícitamente que la mejora frente al modelo legado de dos características proviene de reconstruir el conjunto de variables, no de cambiar el algoritmo base.

El repositorio es de tamaño despreciable (0,0 GB reportados) y no contiene pesos en formato tensorial: los ficheros son `model.joblib`, `calibrator.joblib`, `feature_columns.json` y `metrics.json`. La licencia es CC-BY-4.0, lo que permite uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XGBoost (gradient boosting sobre árboles de decisión) con calibración isotónica |
| Parámetros totales | no disponible (no aplica; modelo de árboles, no de pesos densos) |
| Parámetros activos | no aplica |
| Longitud de contexto | no aplica (entrada tabular de columnas fijas) |
| Tipos de cuantización | no disponible (no aplica; serialización joblib) |
| Idiomas soportados | no disponible (no procesa texto libre) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | joblib (`model.joblib`, `calibrator.joblib`) |

## Arquitectura y entrenamiento

El modelo es un clasificador XGBoost entrenado sobre el dataset público Telco Customer Churn de IBM/Kaggle, con las columnas originales remapeadas al esquema `Subscriber` del sistema SIA. El autor afirma que todas las características de entrada son reales y remite a la dataset card para la procedencia columna a columna. Sobre el conjunto de variables se derivan características de ingeniería como `lifetime_spend`, `spend_per_tenure_month` y `spend_trend_ratio`, que aparecen entre las de mayor importancia según SHAP.

La innovación técnica principal es la calibración de probabilidades mediante regresión isotónica ajustada sobre el split de validación. El Brier score mejora de 0,1495 en crudo a 0,1348 tras calibrar, lo que hace que las probabilidades sean interpretables como tasas observadas de abandono. No se documentan en la información disponible el número de estimadores, la profundidad máxima, la tasa de aprendizaje ni el esquema de validación cruzada del XGBoost.

## Capacidades

- Clasificación binaria tabular de riesgo de abandono (churn) con salida de probabilidad calibrada.
- Probabilidades interpretables: un riesgo reportado de 0,30 corresponde aproximadamente a un 30 % de abandono observado.
- Explicabilidad por características mediante valores SHAP (el autor publica el ranking de importancia media absoluta).
- Integración con el agente Monitor de SIA para puntuación de riesgo de suscriptores.
- Conversión de probabilidad a decisión de contacto mediante el módulo `backend/economics.py`, que pondera el valor del cliente.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: es un estimador tabular puro.

## Casos de uso

- Puntuación de riesgo de abandono en producción: el modelo consume un vector de características del suscriptor (antigüedad, plan activo, gasto medio, complementos contratados) y devuelve una probabilidad calibrada que puede almacenarse por cliente en cada ciclo de facturación.
- Priorización de campañas de retención: combinando la probabilidad con `backend/economics.py`, el equipo puede ordenar los contactos por valor esperado en lugar de aplicar un umbral fijo, contactando antes a clientes de alto valor con riesgo moderado.
- Segmentación por plan y complementos: las variables `active_plan_Flexi`, `active_plan_Premium` y `addon_security_No` figuran entre las de mayor impacto SHAP, lo que permite diseñar acciones específicas por plan (por ejemplo, revisar la propuesta de valor del plan Flexi).
- Análisis de tendencia de gasto: la característica `spend_trend_ratio` permite detectar suscriptores cuyo gasto decrece respecto a su histórico y activar alertas tempranas de insatisfacción.
- Integración en el agente Monitor de SIA: el modelo actúa como componente de scoring dentro de un pipeline de monitorización, alimentando decisiones automatizadas de contacto o escalado a un agente humano.
- Evaluación de cohortes y análisis retrospectivo: al estar calibrado, las probabilidades agregadas por cohorte pueden compararse con las tasas reales de abandono para validar hipótesis de retención.
- Prototipado rápido de motores de retención: al usar un dataset público y un formato joblib ligero, sirve como línea base reproducible para equipos que quieran construir su propio modelo con datos propios.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de test reservado (n=1056):

| Modelo | ROC-AUC | PR-AUC | Brier |
|---|---|---|---|
| SIA Churn Model (calibrado) | 0,8476 | 0,6511 | 0,1348 |
| Modelo legado de 2 características | 0,795 | no disponible | no disponible |
| Regresión logística | 0,8519 | no disponible | no disponible |

El autor señala que la regresión logística supera ligeramente al XGBoost calibrado en ROC-AUC (0,8519 frente a 0,8476), aunque no publica PR-AUC ni Brier para ese modelo de referencia. La comparación con el modelo legado mide el efecto de ampliar el conjunto de características, no el del algoritmo.

## Requisitos de hardware

- VRAM: no aplica. Es un modelo de árboles serializado con joblib; la inferencia se ejecuta en CPU.
- GPU recomendadas: no aplica. XGBoost puede usar GPU para entrenamiento, pero la inferencia de este artefacto no la requiere.
- Cabe en cualquier equipo consumer: el repositorio reporta 0,0 GB y los ficheros son de tamaño reducido (modelo y calibrador joblib).
- Opciones de despliegue: servicio Python con `joblib.load`, integración en el backend de SIA, contenedores ligeros, funciones serverless. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. Por la naturaleza del modelo (árboles de decisión sobre un vector de decenas de características), se espera latencia de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Algoritmo | ROC-AUC | Calibración | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SIA Churn Model | XGBoost + isotónica | 0,8476 | Sí (Brier 0,1348) | CC-BY-4.0 | Hugging Face |
| Regresión logística (referencia del autor) | Regresión logística | 0,8519 | no disponible | no disponible | no disponible |
| Modelo legado de 2 características | XGBoost | 0,795 | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos públicos de churn comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre el dataset público Telco Customer Churn; la generalización a otras bases de clientes o sectores no está validada.
- El propio autor reconoce que una regresión logística obtiene mejor ROC-AUC (0,8519 frente a 0,8476), por lo que la ventaja del XGBoost no es clara en discriminación; su valor está en la calibración y en el conjunto ampliado de características.
- La calibración isotónica se ajustó sobre un split de validación concreto; puede degradarse si la distribución de entrada cambia (deriva de datos).
- Las probabilidades calibradas dependen del esquema `Subscriber` de SIA; cualquier cambio en columnas o en el orden definido en `feature_columns.json` rompe la inferencia.
- No procesa texto libre ni datos no tabulares; no es adecuado para tareas de NLP, visión o generación.
- No hay información sobre sesgos demográficos ni sobre atributos sensibles en el dataset de entrenamiento.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar los términos del dataset original de IBM/Kaggle antes de un despliegue en producción.
- El repositorio no tiene descargas registradas y solo un like, lo que sugiere ausencia de validación externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amaedaqureshi/sia-churn-model
- Dataset de origen (Telco Customer Churn, IBM/Kaggle): no disponible en la información proporcionada (el autor remite a la dataset card, sin enlace explícito)
