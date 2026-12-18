# Abs6187/ReturnIQ-XGBoost

## Resumen

ReturnIQ-XGBoost es un paquete de modelos de aprendizaje automatico supervisado para prediccion tabular en comercio electronico, publicado por el usuario Abs6187 en Hugging Face. Su componente principal es un clasificador XGBoost que estima la probabilidad de que un pedido sea devuelto en un plazo de 30 dias desde la fecha de compra. El bundle incluye ademas un regresor para estimar el importe del reembolso, un clasificador condicional de motivos de devolucion y los artefactos de preprocesamiento necesarios para la inferencia local.

El modelo se entrena sobre el dataset ReturnIQ-Ecommerce-Returns, una simulacion de comercio electronico indio con 49.000 pedidos distribuidos en seis tablas relacionadas. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un conjunto de arboles con boosting de gradiente serializado con joblib, orientado a un caso de uso muy concreto de analitica operativa y gestion de riesgo en devoluciones.

Su relevancia radica en que ejemplifica el patron de publicacion de modelos tabulares pequenos y desplegables localmente, con artefactos de evaluacion incluidos y un flujo de inferencia reproducible mediante un script `predict.py`. La licencia no esta declarada en la informacion disponible, lo que limita su uso comercial sin aclaracion previa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosted decision trees (XGBoost) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | joblib (serializacion Python) |

## Arquitectura y entrenamiento

El componente principal es un clasificador XGBoost, es decir, un ensamblado de arboles de decision entrenados secuencialmente mediante boosting de gradiente. El bundle incorpora tambien un regresor XGBoost para el importe del reembolso en rupias indias (INR) y un clasificador condicional de motivos de devolucion, junto con los artefactos de preprocesamiento (probablemente codificadores y medianas de entrenamiento para imputacion de valores numericos ausentes).

Los datos de entrenamiento provienen de una simulacion de comercio electronico indio con 49.000 pedidos en seis tablas enlazadas. Las variables de entrada documentadas en el ejemplo de inferencia son: `order_date`, `basket_value`, `payment_method` (con valor de ejemplo `COD`, contra reembolso), `category` (con valor de ejemplo `Apparel`), `item_count`, `customer_prior_orders` y `customer_prior_returns`. El etiquetado requiere unir la tabla `returns` por `order_id` y esperar 30 dias para observar el resultado. La evaluacion se realizo con una particion temporal, con un gap entre entrenamiento y validacion/test para evitar fuga de informacion.

El informe de evaluacion cubre 46.410 pedidos con ventana de resultado completada, de los cuales 9.326 son de test, y excluye 2.590 pedidos pendientes. No se documenta el numero de arboles, profundidad maxima, tasa de aprendizaje ni el numero de rondas de boosting.

## Capacidades

- Prediccion de probabilidad de devolucion de un pedido en un horizonte de 30 dias.
- Regresion del importe del reembolso esperado en INR.
- Clasificacion condicional del motivo de devolucion.
- Preprocesamiento integrado: imputacion de valores numericos ausentes con medianas de entrenamiento.
- Inferencia local mediante script Python (`src/predict.py`) con la clase `Predictor`.
- Entrada tabular con variables conocidas en el momento del scoring (fecha de pedido, valor de cesta, metodo de pago, categoria, numero de articulos, historial del cliente).
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Priorizacion de revision manual de pedidos de alto riesgo: el clasificador permite ordenar pedidos por probabilidad de devolucion y concentrar la inspeccion operativa en el percentil superior, usando el umbral de decision ajustado al coste de cada falsa alarma.
- Provision de reservas financieras: combinando la probabilidad de devolucion con el regresor de reembolso se puede estimar el importe esperado de devoluciones por periodo y dimensionar la provision contable.
- Analisis de riesgo por metodo de pago y categoria: la variable `payment_method` (por ejemplo `COD`) y `category` permiten segmentar tasas de devolucion y detectar combinaciones con riesgo desproporcionado.
- Politicas diferenciadas de contra reembolso: el modelo puede informar la decision de exigir prepago o deposito en pedidos con `payment_method` COD y alta probabilidad estimada.
- Analisis de causas de devolucion: el clasificador condicional de motivos permite agregar las causas mas probables por segmento y orientar acciones de producto o logistica.
- Integracion en pipelines de scoring batch: el bundle joblib se puede cargar en un job programado que puntue los pedidos del dia y escriba resultados en un almacen analitico.
- Evaluacion de campanas y cambios de catalogo: al ser un modelo ligero, se puede reentrenar con datos propios y comparar metricas antes de desplegar cambios de politica.

## Benchmarks y rendimiento

| Metrica | Valor registrado |
|---|---:|
| ROC AUC | 0,8020 |
| PR AUC | 0,4492 |
| Precision a umbral 0,30 | 0,4078 |
| Recall a umbral 0,30 | 0,5566 |
| F1 a umbral 0,30 | 0,4708 |
| MAE del reembolso (INR) | 453,71 |

Los resultados corresponden a 46.410 pedidos con ventana de resultado completada, con 9.326 pedidos de test y particion temporal con gap. No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo es tabular y se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU dedicada.
- Despliegue: inferencia local con Python y joblib mediante `src/predict.py`; tambien es viable servirlo con FastAPI, Flask o como job batch. No aplica vLLM, llama.cpp, Ollama ni TGI, que son runtimes para modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza de XGBoost sobre variables tabulares, se espera latencia de milisegundos por peticion en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ReturnIQ-XGBoost | XGBoost tabular | no disponible | no aplica | ROC AUC 0,8020; PR AUC 0,4492 | no disponible | Hugging Face |
| LightGBM (clasificador tabular generico) | GBDT tabular | no disponible | no aplica | depende del dataset | MIT | open source |
| CatBoost (clasificador tabular generico) | GBDT tabular | no disponible | no aplica | depende del dataset | Apache 2.0 | open source |
| Regresion logistica | Modelo lineal | no disponible | no aplica | depende del dataset | variable | open source |

No se dispone de comparativas publicadas del autor frente a alternativas. La comparacion anterior es estructural (familia de modelo y licencia), no de rendimiento.

## Limitaciones y advertencias

- Los datos de entrenamiento proceden de una simulacion de comercio electronico indio, por lo que la calibracion y los umbrales de decision deben validarse en datos reales de cada minorista antes de uso operativo.
- El PR AUC de 0,4492 indica una precision limitada en la clase positiva; el modelo es util para priorizar, no para decisiones automaticas sin revision.
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de predicciones mal calibradas fuera de la distribucion de entrenamiento.
- Solo deben usarse caracteristicas conocidas en el momento del scoring; el autor advierte explicitamente de no usar texto de resenas posteriores al pedido ni tiempos de entrega reales en el checkout.
- La licencia no esta declarada, lo que impide asumir permisos de uso comercial sin consultar al autor.
- Los archivos joblib deben cargarse solo de fuentes confiables, ya que la deserializacion de joblib puede ejecutar codigo arbitrario.
- No hay informacion sobre sesgos, cobertura idiomatica ni soporte multilingue, al no ser un modelo de lenguaje.
- El repositorio tiene un tamano de 0,0 GB y cero descargas, lo que sugiere un proyecto reciente o de baja adopcion; no hay evidencia de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abs6187/ReturnIQ-XGBoost
- Dataset en Hugging Face: https://huggingface.co/datasets/Abs6187/ReturnIQ-Ecommerce-Returns
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
