# axiomorph-research/Axiomorph-Chronos2-v1

## Resumen

Axiomorph-Chronos2-v1 es un modelo de series temporales para pronostico probabilistico desarrollado por Axiomorph Research. Se trata de un ajuste fino (fine-tuning) del modelo base amazon/chronos-2, que a su vez es un modelo fundacional de Amazon Science construido sobre una arquitectura T5. El modelo resultante mantiene exactamente la misma arquitectura y numero de parametros que el original (119,5 millones), por lo que funciona como un reemplazo directo (drop-in) sin necesidad de codigo adicional ni de `trust_remote_code`.

El problema que aborda es el pronostico probabilistico de series temporales: dado un historico de observaciones, generar una distribucion de futuros valores en lugar de una unica prediccion puntual. Esto es relevante para aplicaciones donde la incertidumbre importa (gestion energetica, finanzas, sanidad, operaciones cloud), ya que permite cuantificar el riesgo de las predicciones.

La relevancia de esta version concreta radica en su metodologia de evaluacion: se ha validado sobre las 97 configuraciones oficiales del benchmark GIFT-Eval de Salesforce, abarcando 7 dominios, 10 frecuencias y horizontes cortos, medios y largos. Segun la model card, mejora al modelo base en CRPS normalizado un 2,01% y en MASE un 0,83%, con una tasa de victoria de 72 de 97 configuraciones en CRPS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (transformer encoder-decoder), base amazon/chronos-2 |
| Parametros totales | 119.477.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 para inferencia) |
| Idiomas soportados | no disponible (modelo de series temporales, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de amazon/chronos-2, un transformer de tipo T5 orientado a series temporales. La model card indica explicitamente que no hay cambios arquitectonicos: cero parametros extra y cero sobrecoste de latencia en inferencia (0,0%). El checkpoint es un `Chronos2Model` estandar cargable con la libreria `chronos-forecasting` y `trust_remote_code=False`.

El ajuste fino se realizo exclusivamente sobre un subconjunto del corpus oficial Salesforce/GiftEvalPretrain, disenado para no solaparse con los 23 conjuntos de test de Salesforce/GiftEval (la model card declara `testdata_leakage: "No"` y 0% de solapamiento). La evaluacion se hizo con un unico checkpoint global, en bfloat16 y con `cross_learning=True`, sin ajuste por conjunto de datos. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en modelos de forecasting).

## Capacidades

- Pronostico probabilistico de series temporales: genera distribuciones predictivas, no solo valores puntuales.
- Soporte de multiples horizontes: evaluado en horizontes cortos (55 configuraciones), medios (21) y largos (21).
- Cobertura de 10 frecuencias distintas y 7 dominios oficiales de GIFT-Eval (economia/finanzas, energia, sanidad, naturaleza, ventas, transporte, web/cloud ops).
- Funciona como reemplazo directo del pipeline oficial `BaseChronosPipeline` de chronos-forecasting.
- Capacidad de pronostico zero-shot sobre series no vistas, al ser un modelo fundacional preentrenado.
- No dispone de tool calling, function calling, agentes, vision, audio ni capacidades multilingues de texto: es un modelo especializado en series temporales.

## Casos de uso

- Pronostico de demanda energetica: el modelo puede predecir la carga electrica por franjas horarias con intervalos de confianza, aprovechando su buen rendimiento en el dominio Energy (25 victorias de 32 configuraciones frente al modelo base).
- Gestion de inventario y ventas: con series de ventas historicas, genera pronosticos probabilisticos para planificacion de stock; el dominio Sales muestra 4 victorias de 4 configuraciones.
- Prediccion de metricas financieras: series de precios o indicadores economicos con cuantificacion de riesgo mediante CRPS; el dominio Econ/Fin obtiene 6 victorias de 6.
- Monitorizacion de infraestructura cloud: pronostico de metricas operativas (latencia, uso de CPU, trafico) para alertas proactivas y autoescalado; dominio Web/CloudOps con 12 victorias de 20.
- Prevision de series clinicas o sanitarias: seguimiento de indicadores de salud con horizontes medios y largos, donde el modelo mejora un 6,22% en CRPS geometrico en el dominio Healthcare.
- Planificacion de transporte y logistica: prevision de flujos o volumenes de trafico con intervalos de incertidumbre para optimizacion de rutas y capacidad.
- Investigacion en forecasting: uso como baseline reproducible sobre GIFT-Eval para comparar metodos, dado que los pesos son verificables de forma independiente con el harness oficial.

## Benchmarks y rendimiento

Resultados agregados sobre las 97 configuraciones oficiales de GIFT-Eval (model card del autor):

| Metrica | amazon/chronos-2 | Axiomorph-Chronos2-v1 | Delta |
|---|---:|---:|---:|
| CRPS/WQL normalizado vs Seasonal_Naive (menor es mejor) | 0,4859 | 0,4761 | -2,01% |
| MASE[0.5] normalizado vs Seasonal_Naive (menor es mejor) | 0,6980 | 0,6923 | -0,83% |
| WQL/CRPS medio | 0,20840 | 0,20129 | -3,41% |
| WQL/CRPS mediano | 0,11179 | 0,10931 | -2,22% |
| MSIS medio | 19,839 | 18,781 | -5,33% |
| Tasa de victoria (configuraciones) | — | 72/97 CRPS, 66/97 MASE, 55/97 MSIS | — |

Desglose por dominio (delta de CRPS geometrico):

| Dominio | Configuraciones | Victorias/derrotas CRPS | Delta CRPS geometrico |
|---|---:|---|---:|
| Econ/Fin | 6 | 6W / 0L | -3,21% |
| Energy | 32 | 25W / 7L | -2,30% |
| Healthcare | 5 | 4W / 1L | -6,22% |
| Nature | 15 | 9W / 6L | -1,62% |
| Sales | 4 | 4W / 0L | -0,65% |
| Transport | 15 | 12W / 3L | -0,39% |
| Web/CloudOps | 20 | 12W / 8L | -1,87% |

Desglose por horizonte: corto -1,68% CRPS geometrico (40W/15L), medio -2,38% (16W/5L), largo -2,50% (16W/5L). No se han publicado resultados de benchmarks de texto (MMLU, HumanEval, GSM8K) por tratarse de un modelo de series temporales.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa aproximadamente 0,5 GB en el repositorio; con 119,5 millones de parametros en bfloat16 ocupa unos 240 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son mas que suficientes. El modelo puede ejecutarse incluso en CPU para series de tamano moderado.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en hardware integrado.
- Opciones de despliegue: libreria oficial `chronos-forecasting` con `BaseChronosPipeline` (soporta `device_map` y `dtype`); compatible con el harness `gift-eval` de Salesforce.
- Latencia y throughput: la model card declara 0,0% de sobrecoste de latencia frente al modelo base; no se proporcionan cifras absolutas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Notas |
|---|---:|---|---|---|---|
| Axiomorph-Chronos2-v1 | 119,5 M | T5 | no disponible | Apache-2.0 | Fine-tuning de chronos-2; CRPS normalizado 0,4761 |
| amazon/chronos-2 | 119,5 M | T5 | no disponible | Apache-2.0 | Modelo base; CRPS normalizado 0,4859 |
| Otros modelos de forecasting (p. ej. Chronos original, TimesFM, Moirai) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Es un modelo especializado exclusivamente en series temporales; no procesa texto, imagenes ni audio.
- El rendimiento depende de la frecuencia y el dominio: en Web/CloudOps el MASE geometrico empeora (+0,85%) pese a mejorar en CRPS, lo que indica que la mejora no es uniforme.
- Riesgo de pronosticos poco fiables en series con patrones muy distintos a los del corpus GiftEvalPretrain (posible sesgo de distribucion del dataset de entrenamiento).
- La model card no documenta sesgos especificos ni analisis de robustez ante datos anomalos o cambios de regimen.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene verificar las condiciones heredadas de amazon/chronos-2 y de los datos de entrenamiento de Salesforce.
- Al ser un modelo reciente con 0 descargas y 0 likes en el Hub, carece de validacion independiente por parte de la comunidad; las cifras de mejora proceden unicamente del autor.
- No se especifican la longitud de contexto ni los requisitos exactos de preprocesado; es necesario consultar la documentacion de chronos-forecasting.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-v1
- Modelo base: https://huggingface.co/amazon/chronos-2
- Benchmark Hub (repositorio de resultados): https://github.com/axiomorph-research/benchmarks
- Resultados CSV: https://github.com/axiomorph-research/benchmarks/tree/main/time-series
- Dataset de evaluacion: https://huggingface.co/datasets/Salesforce/GiftEval
- Dataset de preentrenamiento: https://huggingface.co/datasets/Salesforce/GiftEvalPretrain
- Harness de evaluacion: https://github.com/SalesforceAIResearch/gift-eval
- Contacto del autor: evals@axiomorph-research.org
