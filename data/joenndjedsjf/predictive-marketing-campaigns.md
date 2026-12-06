# joenndjedsjf/predictive-marketing-campaigns

## Resumen

Predictive Marketing Campaigns es un modelo de regresion tabular publicado en Hugging Face por el usuario joenndjedsjf. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un `RandomForestRegressor` de la libreria scikit-learn (version 1.6.1) serializado con joblib, entrenado para predecir la variable continua `market_reach` (jangkauan pasar, alcance de mercado) de campanas de marketing en el sector retail y comercio electronico.

El modelo toma como entrada nueve caracteristicas: presupuesto publicitario (`ad_spend`), precio del producto (`price`), tasa de descuento (`discount_rate`), ano y mes de la campana extraidos de la fecha (`campaign_year`, `campaign_month`), region geografica (`region`), canal publicitario (`channel`), categoria de producto (`product_category`) y segmento de cliente (`customer_segment`). Las cuatro ultimas son variables categoricas que scikit-learn debe codificar antes de la inferencia.

Su relevancia es limitada y muy acotada: es un artefacto de referencia (baseline) para un problema de regresion tabular concreto, con cero descargas y cero likes en el momento de la consulta. No debe confundirse con un modelo generativo ni usarse fuera del esquema de caracteristicas para el que fue entrenado. La model card esta redactada en indonesio y el modelo declara el idioma `id`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RandomForestRegressor (scikit-learn 1.6.1), ensamble de arboles de decision |
| Parametros totales | no disponible (no se documenta numero de arboles ni profundidad maxima) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no aplica (no hay pesos neuronales; serializacion joblib) |
| Idiomas soportados | `id` (indonesio), segun la model card |
| Licencia | MIT |
| Formato de pesos | joblib (serializacion de scikit-learn) |

## Arquitectura y entrenamiento

La arquitectura es un bosque aleatorio de regresion (`RandomForestRegressor`) implementado en scikit-learn 1.6.1. Se trata de un ensamble de arboles de decision entrenados sobre submuestras bootstrap del conjunto de datos, con agregacion por media de las predicciones de cada arbol. Es un modelo clasico de aprendizaje automatico supervisado, no un transformer ni un modelo de lenguaje.

No se proporciona informacion sobre el numero de arboles, la profundidad maxima, el numero de caracteristicas consideradas por division, el tamano del conjunto de entrenamiento, la composicion del dataset ni el proceso de validacion o ajuste de hiperparametros. Tampoco se documenta ninguna innovacion tecnica: es un baseline estandar. Las variables categoricas (`region`, `channel`, `product_category`, `customer_segment`) requieren codificacion previa (por ejemplo, one-hot o target encoding) que no se detalla en la model card, lo que implica que el pipeline de preprocesado no esta incluido ni descrito.

## Capacidades

- Regresion tabular: predice un valor numerico continuo (`market_reach`) a partir de nueve caracteristicas estructuradas.
- Manejo de variables categoricas y numericas mixtas, siempre que se aplique la codificacion adecuada antes de la inferencia.
- Inferencia local rapida y de bajo coste computacional, al ser un modelo de arboles serializado con joblib.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplica; el modelo no procesa texto libre, solo el idioma declarado en la model card (`id`) como metadato.

## Casos de uso

- Planificacion de presupuesto publicitario: dado un `ad_spend` propuesto, un precio y una tasa de descuento, estimar el alcance de mercado esperado antes de lanzar la campana, para comparar escenarios de inversion.
- Priorizacion de canales: evaluar como varia la prediccion de `market_reach` al cambiar `channel` manteniendo el resto de variables fijas, lo que permite ordenar canales por alcance esperado.
- Segmentacion geografica: comparar el alcance previsto entre distintas `region` para decidir donde concentrar la inversion de una campana de retail o comercio electronico.
- Analisis de sensibilidad a descuentos: cuantificar el efecto marginal de `discount_rate` sobre el alcance estimado y fijar umbrales de descuento rentables.
- Estimacion estacional: usar `campaign_month` y `campaign_year` para anticipar el alcance segun la epoca del ano y planificar el calendario de campanas.
- Evaluacion por categoria de producto: estimar el alcance esperado para cada `product_category` y `customer_segment`, apoyando decisiones de surtido y de mensaje.
- Baseline en experimentacion interna: servir como referencia minima contra la que comparar modelos mas complejos (gradient boosting, redes tabulares) en un pipeline de marketing analytics.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de error (MAE, RMSE, R2), ni tamanos de train/test, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU.
- GPU recomendadas: ninguna; scikit-learn con `RandomForestRegressor` no aprovecha GPU de forma nativa.
- Cabe en cualquier maquina consumer: el tamano del repositorio es de 0.0 GB y el modelo es un artefacto joblib de arboles de decision.
- Opciones de despliegue: carga directa con `joblib.load` en Python, empaquetado en un servicio FastAPI o Flask, o integracion en un pipeline de scikit-learn. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos neuronales.
- Latencia y throughput: no disponibles; dependen del numero de arboles y de la profundidad, que no se documentan.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (regresion tabular para alcance de campanas de marketing) con los que establecer una comparacion de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Modelo de regresion tabular, no generativo: no puede responder preguntas, generar texto ni razonar. Cualquier uso fuera del esquema de nueve caracteristicas producira resultados invalidos.
- Sesgos desconocidos: no se documenta la procedencia ni la distribucion del dataset de entrenamiento, por lo que no es posible evaluar sesgos por region, canal o segmento de cliente.
- Riesgo de sobreajuste y de extrapolacion: un bosque aleatorio no extrapola fuera del rango de valores visto en entrenamiento; predicciones con `ad_spend` o `price` fuera de ese rango no son fiables.
- Preprocesado no incluido: la codificacion de las variables categoricas no esta descrita ni empaquetada, lo que exige reconstruir el pipeline para que las predicciones sean coherentes con el entrenamiento.
- Cero validacion externa: sin descargas ni likes, no hay evidencia de uso real ni de reproducibilidad por terceros.
- Ambito idiomatico y geografico limitado: la model card y el idioma declarado son indonesios, y el modelo se entreno presumiblemente sobre datos de ese mercado; su aplicacion a otros mercados no esta validada.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias de ningun tipo sobre el rendimiento.
- No apto para produccion sin validacion previa: al no publicarse metricas de error, cualquier despliegue requiere una evaluacion propia sobre datos representativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joenndjedsjf/predictive-marketing-campaigns
- Documentacion de scikit-learn sobre `RandomForestRegressor`: https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestRegressor.html
- Documentacion de joblib: https://joblib.readthedocs.io/
