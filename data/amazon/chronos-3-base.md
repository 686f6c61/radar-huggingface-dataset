# amazon/chronos-3-base

## Resumen

Chronos-3 es una familia de modelos fundacionales de predicción de series temporales desarrollada por Amazon Science. El modelo aquí descrito, `chronos-3-base`, es la variante intermedia de una familia de cinco tamanos (25M, 46M, 156M, 473M y 1.5B parametros). Resuelve el problema del forecasting zero-shot: predecir series temporales sin entrenamiento especifico sobre el dominio objetivo, cubriendo escenarios univariantes, multivariantes y con covariables.

La relevancia de Chronos-3 frente a su predecesor Chronos-2 es sustancial: amplia la longitud maxima de contexto de 8.192 a 32.768 pasos, incrementa los niveles de cuantil de 21 a 103 (de 0.001 a 0.999), anade previsiones agregadas (suma, maximo, minimo sobre el horizonte) y, de forma novedosa, permite dirigir el pronostico mediante texto en lenguaje natural. Segun la model card, alcanza precision zero-shot estado del arte en fev-bench, GIFT-Eval y TIME.

`chronos-3-base` ofrece una precision cercana a la variante grande (1.5B) a aproximadamente la mitad del coste computacional, lo que lo situa como el punto de equilibrio recomendado para despliegues en produccion con GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de series temporales (detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 473.358.766 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 pasos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de series temporales); el control por texto depende de un LLM externo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,9 GB |
| Niveles de cuantil | 103 (de 0.001 a 0.999) |
| Modalidades de forecasting | Univariante, multivariante, con covariables |
| Libreria | chronos-forecasting >= 3.0 |
| Pipeline | time-series-forecasting |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna (tipo de transformer, mecanismo de atencion o diseno del tokenizador de series). Lo que si se documenta es el conjunto de datos de preentrenamiento, compuesto por `autogluon/chronos_datasets`, `Salesforce/GiftEvalPretrain`, `Datadog/BOOM`, `Dingdong-Inc/FreshRetailNet-50K` y `hq-bench/quito-corpus`. No se especifica el numero total de tokens ni la composicion exacta del dataset.

La innovacion tecnica mas destacable es el control mediante texto: un LLM traductor (en el ejemplo, Claude via Amazon Bedrock) convierte una descripcion en lenguaje natural de eventos futuros en sentencias que el modelo lee para ajustar el pronostico. El mecanismo de agregacion permite ademas pronosticar directamente la suma, el maximo o el minimo de la serie sobre el horizonte de prediccion. No se menciona en la informacion disponible si hubo RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Prediccion zero-shot de series temporales univariantes.
- Prediccion multivariante sobre multiples series simultaneas.
- Forecasting informado por covariables, incluyendo valores futuros conocidos de las covariables.
- Pronostico probabilistico con 103 niveles de cuantil (0.001 a 0.999).
- Previsiones agregadas: suma, maximo y minimo sobre el horizonte de prediccion.
- Control del pronostico mediante texto en lenguaje natural (requiere LLM traductor externo).
- Manejo de contextos largos de hasta 32.768 pasos.
- API basada en pandas (`predict_df`) con soporte de columnas de identificador, timestamp y target.
- Integracion con los leaderboards de evaluacion GIFT-Eval, fev-bench y TIME.

## Casos de uso

- Prevision de demanda energetica: el modelo puede pronosticar precios de la electricidad o carga de red con covariables como temperatura o calendario, usando ventanas de contexto largas para capturar estacionalidad anual.
- Planificacion de capacidad en infraestructura cloud: forecasting de demanda de CPU o memoria por despliegue, con la posibilidad de incorporar por texto eventos planificados (por ejemplo, retorno de trafico tras un failover) para ajustar el pronostico.
- Gestion de inventario en retail: prediccion de ventas por producto y tienda con series multivariantes y covariables de promociones, apoyandose en los 103 cuantiles para dimensionar stock con niveles de servicio granulares.
- Monitorizacion y alerta temprana: deteccion de desviaciones frente al pronostico probabilistico en metricas operativas, usando los cuantiles extremos (0.001 y 0.999) como umbrales de anomalia.
- Prevision de picos para planificacion de recursos: uso de la agregacion `max` para estimar la demanda maxima del dia siguiente en una sola pasada, sin necesidad de postprocesar la serie completa.
- Evaluacion comparativa de modelos de forecasting: servir como baseline zero-shot de referencia en pipelines de investigacion sobre GIFT-Eval o fev-bench, gracias a su licencia permisiva y su tamano contenido.

## Benchmarks y rendimiento

Habilidad de pronostico probabilistico en porcentaje relativo al baseline Seasonal Naive (mayor es mejor). SQL en fev-bench, WQL en GIFT-Eval y TIME.

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| chronos-3-large | 53,5 | 56,9 | 48,5 |
| chronos-3-base | 53,1 | 56,4 | 48,4 |
| chronos-3-small | 52,6 | 55,9 | 48,1 |
| chronos-3-mini | 51,2 | 54,9 | 47,2 |
| chronos-3-tiny | 49,9 | 53,8 | 46,3 |
| chronos-2 | 47,3 | 51,5 | 44,4 |

La model card incluye ademas resultados de metricas puntuales (point metrics) en una seccion colapsada que no se ha reproducido completa en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa 947 MB en safetensors a precision completa; con cuantizacion a 8 bits rondaria los 0,5 GB y a 4 bits unos 0,25 GB, aunque los tipos de cuantizacion soportados no se detallan en la informacion disponible.
- GPU recomendadas: la model card indica que `chronos-3-base` requiere GPU, a diferencia de las variantes tiny, mini y small, que pueden ejecutarse en CPU. No se especifican modelos concretos de GPU.
- Cabe en GPU de consumo: si, dado su tamano inferior a 1 GB, cabe holgadamente en cualquier GPU consumer moderna (RTX 3060 en adelante), aunque este dato no se confirma explicitamente en la model card.
- Opciones de despliegue: libreria `chronos-forecasting >= 3.0` con `Chronos3Pipeline.from_pretrained` y `device_map="cuda"`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto max. | Cuantiles | fev-bench | GIFT-Eval | TIME | Licencia |
|---|---|---|---|---|---|---|---|
| chronos-3-base | 473M | 32.768 | 103 | 53,1 | 56,4 | 48,4 | Apache 2.0 |
| chronos-3-large | 1.5B | 32.768 | 103 | 53,5 | 56,9 | 48,5 | Apache 2.0 |
| chronos-3-small | 156M | 32.768 | 103 | 52,6 | 55,9 | 48,1 | Apache 2.0 |
| chronos-2 | 28M / 120M | 8.192 | 21 | 47,3 | 51,5 | 44,4 | No disponible en la informacion |

No se dispone en la informacion proporcionada de datos de otros modelos de forecasting de terceros (por ejemplo, TimesFM, Moirai o Lag-Llama) para ampliar la comparativa.

## Limitaciones y advertencias

- El ajuste fino (fine-tuning) no esta disponible en Chronos-3 segun la model card; figura como "proximamente". Chronos-2 si lo soportaba.
- El control por texto requiere un LLM externo (Claude via Amazon Bedrock en el ejemplo), credenciales de AWS y la dependencia opcional `chronos-forecasting[text]`, lo que anade coste y latencia.
- La model card no documenta sesgos especificos ni tasas de alucinacion; al tratarse de un modelo de series temporales, el riesgo se traslada a pronosticos mal calibrados en regimenes no vistos.
- El rendimiento zero-shot puede degradarse en dominios muy alejados de los datos de preentrenamiento (retail, energia, cloud); se recomienda validar con datos propios antes de produccion.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de preentrenamiento si se redistribuyen derivados.
- No se especifican los tipos de cuantizacion soportados, lo que limita la planificacion de despliegues de bajo consumo energetico.
- El modelo no procesa lenguaje natural de forma autonoma; el soporte multilingue del control por texto depende enteramente del LLM traductor elegido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amazon/chronos-3-base
- Repositorio GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rapido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-quickstart.ipynb
- Notebook de control por texto: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-text.ipynb
- Blog de Amazon Science: https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
- Variante tiny: https://huggingface.co/amazon/chronos-3-tiny
- Variante mini: https://huggingface.co/amazon/chronos-3-mini
- Variante small: https://huggingface.co/amazon/chronos-3-small
- Variante large: https://huggingface.co/amazon/chronos-3-large
