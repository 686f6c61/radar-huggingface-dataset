# jayson00/b2b-saas-churn-prediction

## Resumen

El modelo `jayson00/b2b-saas-churn-prediction` es un clasificador tabular de tipo Random Forest, entrenado con scikit-learn, cuyo objetivo es predecir el riesgo de baja (churn) de clientes empresariales en un contexto B2B SaaS. Lo publica el usuario jayson00 en Hugging Face y se apoya en un conjunto de datos sintético de 50.000 filas generado por MP Synthetics y publicado en Kaggle. No es un modelo de lenguaje ni una red neuronal: es un artefacto de machine learning clásico serializado en formato joblib, pensado para integrarse en flujos de trabajo de retención de clientes.

El problema que aborda es el de la clasificación binaria desbalanceada: detectar cuentas con probabilidad de cancelar la suscripción en un entorno donde solo el 1,83 % de los casos son positivos. El modelo transforma 15 atributos de perfil y actividad del cliente en 37 columnas de características mediante ingeniería de variables (tenencia en días, tasa de utilización de asientos, etc.) y produce una probabilidad de churn que los equipos de Customer Success pueden usar para priorizar intervenciones.

Su relevancia es acotada y práctica: sirve como ejemplo reproducible de pipeline de churn con scikit-learn, pero sus métricas reales son modestas (F1 de 0,2597 y recall de 0,2186 para la clase churn en el umbral 0,50), lo que lo sitúa como una herramienta de ranking de riesgo más que como un sistema de decisión automática. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Classifier (scikit-learn 1.6.1) |
| Parametros totales | no disponible (100 árboles de decisión; número de nodos no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (id), inglés (en) |
| Licencia | no disponible |
| Formato de pesos | joblib (artefactos: modelo, scaler, feature_names, metadata) |

## Arquitectura y entrenamiento

El modelo es un Random Forest Classifier de scikit-learn optimizado mediante Grid Search con validación cruzada. Los hiperparámetros finales son `n_estimators=100`, `max_depth=None`, `min_samples_leaf=5` y `class_weight='balanced'`. El pipeline incluye un escalador (`scaler.joblib`) y un transformador de características que convierte 15 atributos de entrada en 37 columnas: 7 numéricas tras ingeniería de variables (MRR, asientos activos, asientos permitidos, tickets de soporte en 30 días, tasa de adopción de funcionalidades, tenencia en días y tasa de utilización de asientos) y 8 categóricas codificadas como variables dummy (industria, país, tamaño de empresa, gestor de cuenta, nivel de plan, ciclo de facturación, estado de pago y puntuación de riesgo de churn).

El entrenamiento se realizó sobre el dataset sintético `MP_Synthetics_50000_Rows.csv`, con una división estratificada 80:20 (40.000 filas de entrenamiento y 10.000 de prueba, `random_state=42`). No se documenta el uso de RLHF, DPO ni técnicas de aprendizaje profundo; el ajuste se limita a la búsqueda de hiperparámetros y al balanceo de clases mediante `class_weight='balanced'`. La innovación técnica es limitada: se trata de un pipeline clásico de preprocesado y clasificación supervisada, sin decodificación especulativa ni mecanismos de atención.

## Capacidades

- Clasificación binaria tabular: predice la probabilidad de churn (`predict_proba`) para una cuenta B2B SaaS a partir de su perfil y actividad.
- Ingeniería de variables integrada: calcula tenencia en días, tasa de utilización de asientos y normaliza la tasa de adopción de funcionalidades.
- Codificación de variables categóricas: transforma 8 atributos categóricos en columnas dummy alineadas con el conjunto de entrenamiento.
- Soporte de inferencia por lotes: al ser un artefacto de scikit-learn, puede aplicarse sobre DataFrames completos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- Capacidades multilingües limitadas a etiquetas de datos en indonesio e inglés; el modelo no procesa texto libre.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Priorización de intervenciones de Customer Success: el equipo puede ordenar las cuentas por `predict_proba` y concentrar llamadas y revisiones en el percentil superior de riesgo, dado que el modelo está pensado como herramienta de ranking y no de decisión automática.
- Alertas tempranas en cuentas Enterprise: combinando `Payment_Status_Failed` y `Support_Tickets_30d`, el modelo señala cuentas con impagos y alta carga de soporte para que el gestor de cuenta actúe antes de la renovación.
- Segmentación de carteras para campañas de retención: agrupar clientes por probabilidad de churn permite diseñar acciones diferenciadas (descuentos, formación, revisión de plan) según el nivel de riesgo estimado.
- Análisis de cohortes por industria y país: al incluir variables categóricas de industria, país y tamaño de empresa, el modelo permite comparar el riesgo relativo entre segmentos y orientar la estrategia comercial.
- Monitorización de adopción de producto: la tasa de adopción de funcionalidades y la utilización de asientos son predictores directos, por lo que el modelo puede alimentar paneles de salud del cliente en herramientas de BI.
- Prototipado y docencia: sirve como ejemplo reproducible de pipeline de churn con scikit-learn para equipos que quieran construir su propio modelo con datos reales, sustituyendo el dataset sintético por su histórico.
- Evaluación de riesgo en renovaciones: para cuentas con contrato anual, la probabilidad de churn puede integrarse en el CRM como campo calculado y disparar flujos de aprobación de descuentos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de prueba de 10.000 muestras:

| Metrica | Antes de tuning (default) | Despues de tuning (modelo final) |
|---|---|---|
| Accuracy | 0,9824 | 0,9772 |
| Precision (churn) | 0,6667 | 0,3200 |
| Recall (churn) | 0,0765 | 0,2186 |
| F1-score (churn) | 0,1373 | 0,2597 |
| ROC-AUC | 0,8222 | 0,8403 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU y su tamaño es inferior a 0,1 GB.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo de consumo: portátil, Raspberry Pi o contenedor con 512 MB de RAM.
- Opciones de despliegue: carga directa con `joblib` en Python, servicio REST con FastAPI o Flask, integración en pipelines de scikit-learn, exportación a ONNX no documentada.
- Latencia y throughput estimados: no disponibles; para un Random Forest de 100 árboles sobre 37 características, la inferencia por fila suele ser del orden de microsegundos a milisegundos en CPU, aunque el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| jayson00/b2b-saas-churn-prediction | Random Forest (scikit-learn) | 100 árboles | no aplica | F1 churn 0,2597; ROC-AUC 0,8403 | no disponible | Hugging Face |
| XGBoost / LightGBM (genéricos) | Gradient boosting | Configurable | no aplica | No disponible en esta ficha | Apache 2.0 / MIT | Bibliotecas públicas |
| Regresión logística (baseline) | Modelo lineal | Configurable | no aplica | No disponible en esta ficha | BSD | scikit-learn |

No se dispone de comparaciones directas publicadas con alternativas sobre el mismo dataset.

## Limitaciones y advertencias

- Recall bajo en la clase minoritaria: con el umbral por defecto de 0,50 solo detecta el 21,86 % de los churns reales; debe usarse como ranking de prioridad y no como decisión automática.
- Precisión limitada: la precisión para churn es de 0,32, por lo que aproximadamente dos de cada tres alertas son falsos positivos.
- Desbalanceo extremo: la proporción de churn es del 1,83 %, lo que condiciona cualquier métrica de accuracy (0,9772 engañosa por el desbalanceo).
- Validez poblacional restringida: el modelo solo es válido para negocios, planes y periodos similares a los del dataset sintético MP Synthetics.
- Asociación estadística, no causalidad: variables como `Payment_Status_Failed` o `Churn_Risk_Score` correlacionan con el churn pero no demuestran relación causal.
- Licencia no especificada: no se indica licencia, por lo que el uso comercial queda sin marco legal explícito.
- Idiomas limitados a indonesio e inglés en las etiquetas de datos; no procesa texto libre.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí existe riesgo de sobreajuste a patrones del dataset sintético.
- Artefacto dependiente de versión: requiere `scikit-learn==1.6.1` para cargar los ficheros joblib correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/jayson00/b2b-saas-churn-prediction
- Dataset en Kaggle: https://www.kaggle.com/datasets/mpsynthetics/b2b-saas-churn-dataset/data
- Documentación de scikit-learn: https://scikit-learn.org/stable/
- Documentación de joblib: https://joblib.readthedocs.io/
