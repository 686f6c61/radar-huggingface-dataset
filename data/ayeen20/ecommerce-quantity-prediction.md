# ayeen20/ecommerce-quantity-prediction

## Resumen

`ayeen20/ecommerce-quantity-prediction` es un modelo de regresion tabular publicado en Hugging Face por el usuario ayeen20. No se trata de un modelo de lenguaje ni de una red neuronal profunda: es un `HistGradientBoostingRegressor` de scikit-learn serializado con joblib, entrenado para predecir el numero de unidades (`Quantity`) de una linea de transaccion en un comercio electronico. El modelo se enmarca en el pipeline `tabular-regression` y esta orientado a equipos de operaciones y gestion de retail online.

El problema que aborda es la estimacion de demanda a corto plazo y la planificacion de inventario a partir de seis variables de entrada: precio unitario, mes, dia, hora, dia de la semana y pais del comprador. Tras codificar la variable categorica mediante one-hot encoding, el vector de entrada resultante tiene 42 columnas. El modelo se entreno sobre una version limpia del dataset publico "E-Commerce Data (Actual transactions from UK retailer)" de Kaggle, con 514.959 filas tras eliminar duplicados, cantidades y precios no positivos y valores atipicos por encima del percentil 99.

Es relevante como ejemplo de publicacion de modelos tabulares ligeros en Hugging Face mas que por su rendimiento predictivo: el coeficiente de determinacion R² sobre el conjunto de prueba es de 0,2054, lo que indica una capacidad explicativa limitada. Su interes practico esta en la simplicidad del artefacto (tres ficheros joblib, sin GPU, sin dependencias de inferencia pesadas) y en que documenta de forma explicita sus limitaciones y su dominio de validez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HistGradientBoostingRegressor (scikit-learn) |
| Parametros totales | no disponible (modelo de arboles; el numero de arboles e hiperparametros no se documenta) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 42 columnas) |
| Tipos de cuantizacion | no aplica (serializacion joblib nativa) |
| Idiomas soportados | id (indonesio) en la documentacion; los datos de entrenamiento son de un retailer del Reino Unido |
| Licencia | no disponible |
| Formato de pesos | joblib (`model_saya.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib`) |

## Arquitectura y entrenamiento

El modelo es un `HistGradientBoostingRegressor`, el algoritmo de gradient boosting sobre arboles de decision con binning historico que implementa scikit-learn. No hay transformer, ni mecanismo de atencion, ni capas neuronales: la prediccion se obtiene por agregacion de arboles entrenados de forma secuencial sobre residuos. El preprocesado incluye un escalador (`scaler.joblib`) aplicado a las cinco variables numericas y una codificacion one-hot de la variable `Country` (38 categorias), que eleva la dimensionalidad de entrada a 42 columnas.

El entrenamiento se realizo sobre el dataset de Kaggle de transacciones de un retailer britanico. El autor indica 541.909 filas brutas y 514.959 tras limpieza, con filtrado de `Quantity > 0`, `UnitPrice > 0` y eliminacion de outliers por encima del percentil 99. La evaluacion se hizo sobre un 20 % de los datos reservado de forma cronologica, no aleatoria, lo que es una decision metodologica correcta para series temporales. No se documentan hiperparametros, numero de arboles, profundidad maxima, tasa de aprendizaje ni proceso de validacion cruzada. La version de scikit-learn empleada es la 1.9.1 y el autor advierte que es obligatorio usar la misma version al cargar los ficheros `.joblib`.

## Capacidades

- Prediccion de regresion sobre datos tabulares: estima una cantidad continua positiva de unidades por linea de transaccion.
- Entrada de seis variables: `UnitPrice`, `Month`, `Day`, `Hour`, `DayOfWeek` y `Country`.
- Integracion directa en Python mediante `joblib.load` y `huggingface_hub.hf_hub_download`.
- Preprocesado empaquetado: el escalador y la lista de nombres de features se distribuyen junto al modelo, lo que facilita la reproducibilidad del pipeline.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplica; es un modelo numerico sin componente linguistico.

## Casos de uso

- Planificacion de inventario a corto plazo: dado el precio unitario, la fecha y el pais de un pedido, el modelo devuelve una estimacion de unidades que puede alimentar un sistema de reposicion para SKUs con patron de demanda estable.
- Simulacion de escenarios de precio: variando `UnitPrice` y manteniendo el resto de variables fijas se puede observar como cambia la cantidad predicha, util para analisis de sensibilidad preliminar antes de fijar un precio de catalogo.
- Priorizacion de pedidos en almacen: la prediccion de cantidad por linea permite clasificar pedidos por volumen esperado y asignar recursos de picking en funcion de la carga prevista.
- Analisis estacional por franja horaria: las variables `Month`, `Hour` y `DayOfWeek` permiten generar curvas de demanda esperada por momento del dia y epoca del ano para dimensionar turnos de atencion o logistica.
- Segmentacion por pais: la codificacion one-hot de las 38 categorias de `Country` permite comparar la cantidad media esperada entre mercados y detectar paises con patrones atipicos.
- Prototipado rapido en cuadernos de ciencia de datos: al ser un artefacto joblib de pocos kilobytes, se puede cargar y ejecutar en cualquier entorno Python sin GPU, lo que lo hace util como baseline en pruebas de concepto de sistemas de prevision.
- Docencia y ejemplos de despliegue de modelos tabulares: sirve como caso de referencia para mostrar el ciclo completo de serializacion, publicacion en Hugging Face y consumo via `hf_hub_download`.

## Benchmarks y rendimiento

El autor publica los resultados de evaluacion sobre el 20 % de prueba cronologico:

| Metrica | Valor |
|---|---|
| MAE | 5,9057 |
| MSE | 111,1383 |
| RMSE | 10,5422 |
| R² | 0,2054 |

No se han publicado comparaciones con otros modelos en la informacion disponible. El R² de 0,2054 indica que el modelo explica aproximadamente el 20 % de la varianza de la cantidad de compra, lo que sugiere que las seis variables de entrada tienen un poder predictivo limitado y que gran parte de la variabilidad queda sin capturar.

## Requisitos de hardware

- VRAM: no requiere GPU. El modelo se ejecuta en CPU.
- GPU recomendadas: ninguna; no aplica.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna; el cuello de botella es la RAM necesaria para cargar pandas y scikit-learn, no el modelo.
- Opciones de despliegue: script Python con `joblib`, API REST con FastAPI o Flask, o integracion en un job batch. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no documentados. Por la naturaleza del estimador (arboles con binning historico) la inferencia por fila es del orden de microsegundos a milisegundos en CPU, pero el autor no publica mediciones.
- Dependencia critica: scikit-learn 1.9.1 exacto para poder deserializar los ficheros `.joblib`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ayeen20/ecommerce-quantity-prediction | HistGradientBoostingRegressor | no disponible | no aplica | R² 0,2054 en su test | no disponible | Hugging Face |
| LightGBM (Microsoft) | Gradient boosting | configurable | no aplica | depende del dataset | MIT | GitHub, PyPI |
| XGBoost | Gradient boosting | configurable | no aplica | depende del dataset | Apache 2.0 | GitHub, PyPI |
| CatBoost (Yandex) | Gradient boosting con soporte nativo de categoricas | configurable | no aplica | depende del dataset | Apache 2.0 | GitHub, PyPI |

La comparacion relevante no es con otros modelos publicados sino con las librerias de gradient boosting de proposito general: LightGBM, XGBoost y CatBoost ofrecen el mismo tipo de algoritmo con control completo de hiperparametros, soporte nativo de variables categoricas (CatBoost) y licencias permisivas explicitas. Este modelo aporta valor solo como artefacto ya entrenado y reproducible para el dataset concreto del retailer britanico.

## Limitaciones y advertencias

- Dominio de validez restringido a patrones de retail similares al dataset de entrenamiento (Reino Unido, 2010-2011). Cambios en inflacion, comportamiento del consumidor o nuevos mercados pueden degradar la precision.
- No incluye categoria de producto, promociones, descuentos, stock disponible ni historial del cliente, por lo que no puede capturar picos de demanda asociados a campanas de marketing.
- Excluye transacciones con `Quantity <= 0` (devoluciones) y pedidos mayoristas por encima del percentil 99, de modo que no debe emplearse para predecir pedidos corporativos de gran volumen.
- Las relaciones aprendidas son correlacionales, no causales; no debe usarse para inferir el efecto causal de una variacion de precio sobre la demanda.
- R² de 0,2054: mas del 79 % de la varianza queda sin explicar. Cualquier decision de negocio basada en estas predicciones debe acompanarse de validacion adicional.
- Licencia no especificada: no hay autorizacion explicita para uso comercial. Conviene contactar con el autor antes de integrarlo en produccion.
- Dependencia estricta de scikit-learn 1.9.1; versiones distintas pueden fallar al deserializar los ficheros `.joblib`.
- La documentacion esta en indonesio y el modelo no incluye informacion sobre sesgos demograficos o geograficos mas alla de la advertencia de dominio.
- Riesgo de alucinacion: no aplica, al no ser un modelo generativo. El riesgo equivalente es la extrapolacion fuera de rango, que produce predicciones sin garantia de validez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayeen20/ecommerce-quantity-prediction
- Dataset de origen en Kaggle: https://www.kaggle.com/datasets/carrie1/ecommerce-data
- Documentacion de scikit-learn sobre `HistGradientBoostingRegressor`: https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.HistGradientBoostingRegressor.html
- Documentacion de `huggingface_hub.hf_hub_download`: https://huggingface.co/docs/huggingface_hub/guides/download
