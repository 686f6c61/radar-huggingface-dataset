# fareladithya/sales-order-risk-prediction

## Resumen

`fareladithya/sales-order-risk-prediction` es un clasificador binario tabular basado en `RandomForestClassifier` de scikit-learn, entrenado para predecir si un pedido de venta acabara en estado problematico (cancelado o en disputa) frente a un estado exitoso o enviado. Lo desarrolla el usuario fareladithya en el marco de la asignatura MN1135 Business Data Science del programa de Management de la Universitas Universal, por lo que se trata de un proyecto academico y no de un modelo de proposito general.

El modelo no es una red neuronal ni un modelo de lenguaje: es un artefacto serializado con joblib que opera sobre 31 caracteristicas tabulares derivadas del dataset publico Sample Sales Data (2.823 filas). Resuelve un problema acotado de scoring de riesgo de pedidos, util como ejemplo de pipeline de clasificacion desbalanceada en entornos docentes o como punto de partida para prototipos de deteccion de churn operativo.

Su relevancia es limitada fuera del ambito academico: no hay publicacion de paper, no hay demo, no tiene descargas ni likes en el momento de la consulta y el repositorio ocupa 0.0 GB (artefactos ligeros). Aun asi, documenta de forma transparente metricas de test y limitaciones, lo que lo hace util como referencia metodologica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RandomForestClassifier (scikit-learn), ensemble de arboles de decision |
| Parametros totales | no disponible (no aplica; modelo de arboles, no red neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (entrada tabular de 31 columnas) |
| Tipos de cuantizacion | no disponible (artefacto joblib; no se publican variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto; features categoricas codificadas con One-Hot Encoding) |
| Licencia | MIT |
| Formato de pesos | joblib (`model_churn.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib`) |

## Arquitectura y entrenamiento

El modelo es un `RandomForestClassifier` de scikit-learn con hiperparametros ajustados (tuning), serializado junto a un `StandardScaler` ajustado sobre el conjunto de entrenamiento. El pipeline transforma las variables categoricas (`PRODUCTLINE`, `COUNTRY`, `DEALSIZE`) mediante One-Hot Encoding hasta obtener 31 columnas de entrada, y estandariza las numericas (`QUANTITYORDERED`, `PRICEEACH`, `MSRP`, `MONTH_ID`, `YEAR_ID`) con el scaler guardado.

El entrenamiento se realizo sobre el dataset Sample Sales Data (2.823 filas), con un split del 80/20 (565 filas de test). La variable objetivo `STATUS` se binariza: 1 para Cancelled/Disputed y 0 para Shipped/Success. No se documenta el numero exacto de arboles, la profundidad maxima, el criterio de impureza ni la estrategia de balanceo de clases; la model card solo indica que hubo tuning y que persiste un fuerte desbalance (~2,6 % de transacciones problematicas). No hay RLHF, DPO ni tecnicas de aprendizaje profundo implicadas.

## Capacidades

- Clasificacion binaria tabular de pedidos en riesgo (cancelado o en disputa frente a exitoso o enviado).
- Inferencia sobre 31 caracteristicas numericas y categoricas codificadas con One-Hot Encoding.
- Salida de probabilidad calibrada implicitamente por el ensemble de arboles (utilizable como score de riesgo).
- Persistencia reproducible del pipeline completo (modelo, scaler, orden de features y metadatos).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues, de vision, audio ni modo thinking.
- No expone API ni endpoint; el uso es mediante carga local con joblib.

## Casos de uso

- Scoring de riesgo de pedidos en un ERP o CRM: el modelo recibe las 31 features de un pedido entrante y devuelve una probabilidad de cancelacion o disputa, permitiendo priorizar la revision manual de los casos con score alto.
- Priorizacion de colas de atencion al cliente: los pedidos con mayor probabilidad de conflicto se enrutan a agentes especializados antes de que el cliente escale la incidencia.
- Prototipado docente de pipelines de clasificacion desbalanceada: sirve como ejemplo reproducible de preprocesado con One-Hot Encoding, escalado y serializacion con joblib en asignaturas de ciencia de datos.
- Baseline para modelos de churn operativo: al estar entrenado sobre un dataset publico de ventas, puede usarse como referencia inicial antes de sustituirlo por un modelo entrenado con datos propios.
- Analisis de sensibilidad de politicas comerciales: evaluando como cambia el score de riesgo al variar `DEALSIZE`, `PRODUCTLINE` o `COUNTRY`, se pueden identificar segmentos con mayor tasa de disputa.
- Integracion en un batch nocturno: el modelo es lo bastante ligero como para puntuar el historico completo de pedidos en segundos dentro de un job programado.
- Deteccion temprana en el momento de la compra: incorporado a la logica de checkout, puede marcar pedidos para verificacion adicional (por ejemplo, confirmacion de direccion o metodo de pago) cuando el score supera un umbral.

## Benchmarks y rendimiento

Metricas reportadas por el autor sobre el 20 % de test (565 filas):

| Metrica | Valor |
|---|---|
| F1-score | 0,8148 |
| Recall | 0,7333 |
| Precision | 0,9167 |
| ROC-AUC | 0,9925 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. El ROC-AUC de 0,9925 debe interpretarse con cautela dado el fuerte desbalance (~2,6 % de positivos) y el tamano reducido del conjunto de test.

## Requisitos de hardware

- VRAM: no aplica; es un modelo de arboles ejecutado en CPU.
- GPU recomendadas: ninguna; no se beneficia de aceleracion por GPU.
- Cabe en cualquier maquina consumer: el repositorio ocupa 0.0 GB y los artefactos joblib son de tamano reducido (kilobytes o pocos megabytes).
- Opciones de despliegue: carga directa con `joblib.load` en Python, integracion en servicios FastAPI o Flask, o uso dentro de pipelines de scikit-learn. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no publicados; por la naturaleza del modelo (RandomForest sobre 31 features) se espera inferencia en el orden de microsegundos a pocos milisegundos por muestra en CPU, aunque no hay medicion oficial.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la busqueda realizada. Como referencia generica de la categoria, podrian considerarse alternativas como XGBoost, LightGBM o regresion logistica sobre el mismo dataset, pero no se han publicado resultados de esos modelos en la informacion disponible, por lo que no se incluye tabla comparativa con cifras.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sales-order-risk-prediction | no aplica (RandomForest) | no aplica (31 features) | F1 0,8148; ROC-AUC 0,9925 | MIT | Hugging Face |
| Alternativas (XGBoost, LightGBM, regresion logistica) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Desbalance severo: solo ~2,6 % de las transacciones del dataset son problematicas, lo que puede inflar el ROC-AUC y reducir la fiabilidad del recall en produccion.
- Correlacion, no causalidad: el modelo captura asociaciones estadisticas, no relaciones causales; un score alto no implica que el pedido vaya a fallar por esa causa.
- Ambito limitado al dataset Sample Sales Data: las 31 features y sus categorias estan fijadas por el One-Hot Encoding; cualquier pedido con categorias nuevas o columnas distintas requerira reentrenamiento o transformacion adicional.
- Sin validacion externa: las metricas provienen de un unico split 80/20 sobre 565 filas; no hay validacion cruzada ni conjunto de test independiente reportado.
- Sin soporte de texto ni lenguaje natural: no puede procesar notas libres, correos ni descripciones; solo features tabulares predefinidas.
- Licencia MIT permite uso comercial y modificacion, pero el modelo se distribuye sin garantias y el autor no ofrece soporte.
- Proyecto academico sin mantenimiento declarado: creado y actualizado el mismo dia (2026-12-09), sin descargas ni likes, lo que sugiere ausencia de validacion por parte de la comunidad.
- No apto para decisiones automaticas de cancelacion: por el bajo recall (0,7333), un porcentaje relevante de pedidos problematicos no se detectaria; debe usarse como apoyo a la decision humana.

## Enlaces

- Hugging Face: https://huggingface.co/fareladithya/sales-order-risk-prediction
