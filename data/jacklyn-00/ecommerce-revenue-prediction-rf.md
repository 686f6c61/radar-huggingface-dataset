# Jacklyn-00/ecommerce-revenue-prediction-rf

## Resumen

El modelo `ecommerce-revenue-prediction-rf` es un regresor tabular basado en Random Forest desarrollado por el usuario Jacklyn-00 y publicado en Hugging Face. Su objetivo es predecir el importe total de ingresos (`revenue`) de una transaccion de venta en un comercio electronico a partir de trece variables de entrada que describen cantidad, precio unitario, descuento, dias de entrega, valoracion del cliente, categoria de producto, region y metodo de pago.

No se trata de un modelo de lenguaje ni de una red neuronal: es un artefacto de scikit-learn serializado con `joblib` que incluye el propio bosque aleatorio, un `StandardScaler` para las variables numericas y la lista de columnas esperadas tras aplicar One-Hot Encoding. Fue ajustado mediante Grid Search Cross-Validation sobre un conjunto de datos de 5.000 transacciones denominado E-commerce Sales Analytics.

Su relevancia es acotada y practica: sirve como ejemplo reproducible de pipeline de regresion tabular con preprocesamiento integrado, y como componente de estimacion de ingresos en prototipos analiticos. El repositorio ocupa aproximadamente 0,1 GB, tiene licencia MIT y esta etiquetado para el idioma indonesio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Regressor (scikit-learn), con StandardScaler y One-Hot Encoding en preprocesamiento |
| Parametros totales | no disponible (300 arboles, profundidad maxima 20; numero de nodos no publicado) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (no se publican variantes cuantizadas; el artefacto es un `.joblib`) |
| Idiomas soportados | indonesio (`id`) en la documentacion y en el dominio de los datos |
| Licencia | MIT |
| Formato de pesos | `joblib` (serializacion de scikit-learn: `best_rf_model.joblib`, `scaler.joblib`, `feature_columns.joblib`) |

## Arquitectura y entrenamiento

El modelo es un `RandomForestRegressor` de scikit-learn con `n_estimators=300`, `max_depth=20` y `min_samples_leaf=1`, hiperparametros seleccionados mediante Grid Search con validacion cruzada. El pipeline aplica `StandardScaler` a las cinco variables numericas (`quantity`, `unit_price`, `discount`, `delivery_days`, `customer_rating`) y One-Hot Encoding a las variables categoricas (`product_category`, `region`, `payment_method`), dando como resultado trece columnas de entrada.

El entrenamiento se realizo sobre el dataset E-commerce Sales Analytics, con 5.000 muestras de transacciones, alojado en un repositorio de GitHub del autor. No se documenta el numero de tokens (no aplica), la composicion detallada del dataset ni procesos de RLHF o DPO, que no tienen sentido en este tipo de modelo. La innovacion tecnica destacable es minima: se limita a la integracion del escalador y del orden de columnas en artefactos separados para garantizar la coherencia entre entrenamiento e inferencia.

## Capacidades

- Prediccion de regresion sobre datos tabulares: estima un valor continuo de ingresos (`revenue`) a partir de trece features.
- Preprocesamiento integrado: incluye escalado de variables numericas y codificacion One-Hot de categoricas, con la lista de columnas canonicas exportada aparte.
- Inferencia por lotes o por fila mediante `pandas.DataFrame` y `joblib.load`.
- Reproducibilidad del pipeline: los tres artefactos (`model`, `scaler`, `columns`) permiten reconstruir el flujo exacto de entrenamiento.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.
- Capacidad multilingue: no aplica; el modelo no procesa lenguaje natural, solo valores numericos y categoricos.

## Casos de uso

- Estimacion de ingresos por transaccion en un prototipo de analitica comercial: dado un pedido con cantidad, precio, descuento y categoria, el modelo devuelve una proyeccion de ingresos que puede compararse con el valor real para detectar anomalias.
- Simulacion de escenarios de pricing: modificando `unit_price` y `discount` sobre el mismo conjunto de features se pueden generar curvas de sensibilidad de ingresos, util para explorar politicas de descuento antes de desplegarlas.
- Priorizacion de pedidos de alto valor: en un flujo de logistica, el modelo puede puntuar transacciones entrantes y marcar aquellas con ingresos proyectados por encima de un umbral para revision manual.
- Enriquecimiento de dashboards internos: integrado como endpoint de scikit-learn o como funcion en un job batch, alimenta informes de ingresos esperados por region, categoria o metodo de pago.
- Docencia y demostracion de pipelines tabulares: sirve como ejemplo completo de Grid Search, escalado, One-Hot Encoding y serializacion con `joblib` en cursos de machine learning aplicado.
- Baseline para modelos mas complejos: al ser un Random Forest con R2 de 0,9988 sobre el test set, constituye una referencia rapida contra la que comparar gradient boosting, XGBoost o LightGBM en el mismo dataset.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas del autor sobre el conjunto de test del dataset de 5.000 muestras. No se aportan comparaciones con otros modelos.

| Metrica | Valor |
|---|---|
| R2 score | 0,9988 |
| MAE | 18,78 USD por transaccion |
| RMSE | 28,42 USD por transaccion |

No se han publicado resultados de benchmarks frente a modelos alternativos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU. El repositorio ocupa aproximadamente 0,1 GB en disco.
- GPU recomendadas: no aplica; scikit-learn no aprovecha GPU para Random Forest en inferencia.
- Cabe en cualquier equipo consumer: basta con CPU, unos pocos cientos de MB de RAM y Python con `scikit-learn`, `pandas` y `joblib`.
- Opciones de despliegue: script Python con `joblib.load`, API REST con FastAPI o Flask, job batch con pandas, o serializacion a ONNX si se requiere portabilidad (no documentado por el autor).
- Latencia y throughput estimados: no disponibles; para 300 arboles de profundidad 20 sobre una sola fila, la latencia tipica en CPU esta en el orden de milisegundos, pero el autor no publica mediciones.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables publicados por el mismo autor ni sobre alternativas evaluadas en el mismo dataset. Se indica "no disponible".

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ecommerce-revenue-prediction-rf | 300 arboles, profundidad 20 | no aplica | R2 0,9988; MAE 18,78 USD | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dependencia excesiva de `unit_price` y `quantity`: el autor advierte que la relacion de estas variables con el target es casi determinista, por lo que el R2 de 0,9988 puede reflejar una fuga de informacion mas que una capacidad predictiva real. Cualquier cambio en la estructura de precios degradara la precision.
- Ausencia de analisis temporal: la columna `order_date` se elimino en el preprocesamiento, de modo que el modelo no captura estacionalidad, efectos de festivos ni tendencias.
- Sesgo de dominio: entrenado sobre 5.000 transacciones de un unico dataset sintetico o semisintetico; no hay garantia de que generalice a otros comercios, paises o esquemas de pago.
- Riesgo de sobreajuste: con `min_samples_leaf=1` y `max_depth=20` sobre 5.000 muestras, la validacion cruzada reportada por el autor no se detalla; conviene revalidar en produccion.
- Alcance limitado: no procesa texto, imagenes ni audio; no soporta agentes ni tool calling. Solo acepta el esquema exacto de trece columnas.
- Licencia MIT: permite uso comercial y modificacion, pero el dataset de origen no se distribuye con el modelo y su licencia no se especifica en la model card.
- Idioma: la documentacion esta en indonesio; no hay traduccion oficial, lo que puede dificultar su adopcion por equipos no familiarizados con ese idioma.
- Sin mantenimiento documentado: cero descargas y cero likes en el momento de la consulta; no hay issues ni versionado posteriores a la creacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacklyn-00/ecommerce-revenue-prediction-rf
- Dataset de origen (mirror en GitHub): https://raw.githubusercontent.com/jacklyn726-spec/e-commerce-sales/refs/heads/main/ecommerce_sales_analytics_5000-selected-columns.csv
- Repositorio de GitHub del dataset: https://github.com/jacklyn726-spec/e-commerce-sales
