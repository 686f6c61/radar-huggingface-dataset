# jjordana/telco-churn-rf

## Resumen

TelcoNova es un modelo tabular de clasificación binaria que estima la probabilidad de baja (churn) de un cliente de telecomunicaciones para el mes siguiente. Lo publica el usuario jjordana en Hugging Face como material didáctico para la asignatura "Automatización y Optimización con IA en la Empresa" (UNIE), con licencia MIT.

Técnicamente no es una red neuronal sino un `sklearn.pipeline.Pipeline` serializado con skops: un `ColumnTransformer` que aplica `OneHotEncoder(handle_unknown="ignore")` a las columnas categóricas y deja pasar las numéricas, seguido de un `RandomForestClassifier` de 300 árboles con `min_samples_leaf=10` y `max_features="sqrt"`. Se entrenó sobre el dataset público Telco Customer Churn de IBM (5.634 clientes) y devuelve `predict_proba(X)[:, 1]`.

Su interés es práctico y acotado: demuestra cómo empaquetar un pipeline completo con preprocesado reproducible para scoring de churn en entornos tabulares modestos, con ROC-AUC de 0,847 en validación cruzada de 5 pliegues y probabilidades sin ponderación de clases para usarlas en cálculos económicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn: `ColumnTransformer` (OneHotEncoder para categóricas) + `RandomForestClassifier` (300 árboles, `min_samples_leaf=10`, `max_features="sqrt"`) |
| Parametros totales | No aplica en el sentido de redes neuronales; 300 árboles de decisión entrenados sobre 5.634 muestras (el tamaño del repo es de 0,0 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | No aplica; no se publican variantes cuantizadas |
| Idiomas soportados | No disponible (modelo tabular; los valores categóricos están en inglés) |
| Licencia | MIT |
| Formato de pesos | `.skops` (serialización con skops; requiere `scikit-learn==1.10.0` y `skops==0.16.0`) |

## Arquitectura y entrenamiento

El modelo es un pipeline de dos pasos completamente clásico, sin componentes neuronales ni deep learning. El paso `preprocesado` es un `ColumnTransformer` que mantiene tal cual las cuatro variables numéricas (`senior_citizen`, `tenure`, `monthly_charges`, `total_charges`) y codifica con `OneHotEncoder(handle_unknown="ignore")` las quince variables categóricas (`gender`, `partner`, `dependents`, `phone_service`, `multiple_lines`, `internet_service`, `online_security`, `online_backup`, `device_protection`, `tech_support`, `streaming_tv`, `streaming_movies`, `contract`, `paperless_billing`, `payment_method`). Cualquier otra columna, incluida `customer_id`, se descarta antes de llegar al clasificador.

El segundo paso es un `RandomForestClassifier` con 300 estimadores, `min_samples_leaf=10` y `max_features="sqrt"`. El entrenamiento se realizó sobre el dataset Telco Customer Churn de IBM (5.634 clientes históricos), usando el 80 % de los datos de forma estratificada con `random_state=42`. No se aplicó `class_weight` deliberadamente: las probabilidades se emplean en cálculos económicos y el autor prefiere que estén calibradas en lugar de optimizadas para la clase minoritaria. No se documenta ajuste por RLHF, DPO ni ninguna técnica iterativa de refinamiento; es un ajuste supervisado estándar de bosque aleatorio.

## Capacidades

- Clasificación binaria tabular: devuelve `predict_proba(X)[:, 1]` como probabilidad de baja del cliente.
- Ingeniería de características integrada: codificación one-hot automática de 15 columnas categóricas y paso directo de columnas numéricas.
- Robustez a categorías no vistas en entrenamiento en el lado categórico (`handle_unknown="ignore"`).
- Inferencia determinista y ligera, sin dependencias de GPU ni librerías de deep learning.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No es multimodal: no procesa texto libre, imágenes ni audio.
- Salida probabilística apta para umbralización configurable y cálculo de valor esperado.

## Casos de uso

- Scoring de riesgo de baja en una base de clientes de telecomunicaciones: se pasa un DataFrame con las columnas originales y el modelo devuelve la probabilidad de churn por cliente para priorizar campañas de retención.
- Segmentación por valor económico esperado: al estar las probabilidades sin `class_weight` y con Brier score de 0,135, son adecuadas para multiplicar por el margen anual del cliente y ordenar acciones de retención por coste-beneficio.
- Material docente y formación universitaria: el pipeline serializado sirve para enseñar el ciclo completo de un modelo tabular (preprocesado, entrenamiento, serialización con skops, carga segura con `get_untrusted_types`).
- Prototipado rápido de un flujo de scoring en un notebook: al vivir en un único archivo `.skops` y no requerir GPU, se despliega en cualquier entorno con scikit-learn 1.10.0.
- Integración en un pipeline batch mensual: el modelo puede ejecutarse sobre lotes en un script de CI/CD o un cron de Python para generar una lista de clientes de alto riesgo cada mes.
- Referencia y línea base para comparaciones: útil como baseline interpretable y de bajo coste frente a modelos más complejos de churn sobre el mismo dataset público de IBM.
- Validación de infraestructura de modelos tabulares en Hugging Face: ejemplo mínimo para probar descargas con `hf_hub_download` y carga segura con skops.

## Benchmarks y rendimiento

Las métricas publicadas en la model card corresponden a validación cruzada estratificada de 5 pliegues sobre el histórico de entrenamiento:

| Métrica | Valor |
|---|---|
| ROC-AUC | 0.847 ± 0.009 |
| Precision (umbral 0,5) | 0.677 |
| Recall (umbral 0,5) | 0.491 |
| Brier score | 0.135 |

No se publican comparativas frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; es un modelo de scikit-learn que se ejecuta en CPU.
- CPU: cualquier procesador moderno; el bosque tiene 300 árboles sobre 5.634 muestras de entrenamiento, por lo que la inferencia es muy rápida (milisegundos por lote pequeño).
- GPU: no necesaria ni soportada por el formato de serialización skops.
- Opciones de despliegue: Python con `scikit-learn==1.10.0` y `skops==0.16.0`; puede exponerse vía FastAPI, Flask o cualquier servicio que cargue el archivo `.skops`. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la model card; por la naturaleza del modelo se espera del orden de microsegundos a milisegundos por predicción en CPU.
- Cabe en cualquier máquina, incluido un portátil de gama baja o un contenedor sin GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| jjordana/telco-churn-rf | Random Forest sobre pipeline sklearn | 300 árboles (5.634 muestras) | No aplica | MIT | ROC-AUC 0.847, Brier 0.135 |
| Alternativas de churn tabular en Hugging Face | Varían (XGBoost, LightGBM, Regresión Logística, MLP) | No disponible | No aplica | No disponible | No se dispone de datos verificables en la información proporcionada |
| Modelos de churn sobre el dataset Telco de IBM en Kaggle | Varían | No disponible | No aplica | No disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- Dataset público y antiguo (Telco Customer Churn de IBM): el rendimiento puede degradarse con datos reales actuales cuyo esquema o distribución difiera.
- Uso exclusivamente docente según el autor; no se recomienda su despliegue en producción sin reentrenamiento y validación.
- Predice riesgo de baja, no el efecto de una acción de retención: no es un modelo de uplift, por lo que no permite estimar el impacto causal de una campaña.
- Precision 0.677 y recall 0.491 con umbral 0,5 indican un rendimiento moderado: conviene ajustar el umbral según el coste de falsos positivos y falsos negativos.
- Dependencia estricta de `scikit-learn==1.10.0` y `skops==0.16.0`; cargar con versiones distintas puede romper la deserialización.
- La carga con skops requiere revisar los tipos no confiables mediante `get_untrusted_types` antes de usar `trusted`, un riesgo de seguridad si se descargan archivos de origen no verificado.
- No soporta categóricas nuevas distintas de las vistas en entrenamiento (se ignoran, no se extrapolan) ni columnas adicionales más allá de las quince documentadas.
- No hay información sobre sesgos demográficos; el dataset incluye variables como `gender`, `senior_citizen`, `partner` y `dependents`, que podrían inducir tratamientos desiguales si se usa en decisiones sobre personas.

## Enlaces

- Hugging Face: https://huggingface.co/jjordana/telco-churn-rf
- Dataset de referencia: Telco Customer Churn (IBM) — no se incluye enlace en la información proporcionada.
- Documentación de skops: no se incluye enlace en la información proporcionada.
