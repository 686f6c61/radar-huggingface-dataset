# autogluon/chronos-bolt-mini

## Resumen

Chronos-Bolt Mini es un modelo fundacional de prediccion de series temporales desarrollado por Amazon (equipo AutoGluon) y publicado en Hugging Face bajo el identificador `autogluon/chronos-bolt-mini`. Se trata de un modelo encoder-decoder basado en la arquitectura T5-efficient-mini, con 21 millones de parametros, entrenado sobre cerca de 100.000 millones de observaciones de series temporales. Su proposito es realizar predicciones zero-shot, es decir, sin necesidad de reentrenamiento especifico para cada serie.

La innovacion clave de la familia Chronos-Bolt frente a los Chronos originales es el enfoque de prediccion directa multi-paso: el contexto historico se divide en parches (patches) de multiples observaciones que se introducen en el encoder, y el decoder genera directamente pronosticos cuantilicos para multiples pasos futuros. Segun la model card, esto lo hace hasta 250 veces mas rapido y 20 veces mas eficiente en memoria que los Chronos originales del mismo tamano.

Es relevante ahora porque la prediccion de series temporales es una necesidad transversal en industria, finanzas, energia y operaciones, y los modelos fundacionales zero-shot eliminan la necesidad de ajustar modelos estadisticos o de deep learning por cada serie. Ademas, el modelo tiene una version sucesora recomendada por el propio autor: Chronos-3 (`amazon/chronos-3-base`), publicada en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder-decoder (t5-efficient-mini) |
| Parametros totales | 21.236.096 (~21M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Chronos-Bolt Mini emplea una arquitectura T5 encoder-decoder, concretamente derivada de `google/t5-efficient-mini`. El pipeline de inferencia divide el contexto historico de la serie temporal en parches de multiples observaciones, que se procesan en el encoder; el decoder genera directamente pronosticos cuantilicos para multiples pasos futuros mediante prediccion directa multi-paso (direct multi-step forecasting).

Segun la model card, el modelo fue entrenado con cerca de 100.000 millones de observaciones de series temporales. No se detalla en la informacion disponible la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en modelos de series temporales). La innovacion tecnica destacable es la generacion directa de cuantiles multi-paso, que sustituye el enfoque autoregresivo de los Chronos originales y reduce drasticamente el coste computacional: hasta 250 veces mas rapido y 20 veces mas eficiente en memoria que los Chronos originales del mismo tamano.

## Capacidades

- Prediccion de series temporales zero-shot, sin reentrenamiento por serie.
- Generacion de pronosticos probabilisticos mediante cuantiles.
- Prediccion directa multi-paso (multiples pasos futuros en una sola pasada).
- Soporte de fine-tuning (segun la documentacion de AutoGluon referenciada).
- Soporte de prediccion con covariables (forecasting with covariates).
- Despliegue como endpoint en Amazon SageMaker (CPU y GPU).
- Integracion nativa con AutoGluon TimeSeriesPredictor.
- No es un modelo linguistico: no genera texto, codigo ni razonamiento en lenguaje natural.

## Casos de uso

- Prediccion de demanda en retail: el modelo puede pronosticar ventas por producto y tienda a partir de series historicas sin entrenamiento especifico, gracias a su capacidad zero-shot y a la generacion de cuantiles que permite estimar intervalos de confianza para planificacion de inventario.
- Gestion de energia y prevision de carga electrica: con 21M de parametros y despliegue en CPU, puede ejecutarse en entornos de produccion para pronosticar consumo horario y picos de demanda, integrándose en sistemas de despacho.
- Monitorizacion de infraestructura y capacidad: prediccion de metricas como uso de CPU, memoria o trafico de red para planificacion de escalado, aprovechando la rapidez de inferencia de Chronos-Bolt.
- Prevision financiera y de flujos de caja: generacion de escenarios probabilisticos (cuantiles) para series economicas, util para analisis de riesgo y presupuestacion.
- Planificacion de operaciones y mantenimiento predictivo: pronostico de series de sensores (temperatura, vibracion) para detectar desviaciones futuras y programar mantenimiento.
- Forecasting en pipelines de AutoGluon: integracion directa como hiperparametro `Chronos` en `TimeSeriesPredictor`, util para equipos que ya usan AutoGluon y quieren anadir un modelo fundacional sin infraestructura adicional.
- Despliegue serverless en SageMaker: uso del endpoint JumpStart para servir predicciones via JSON en aplicaciones empresariales sin gestionar infraestructura GPU.

## Benchmarks y rendimiento

La model card indica que Chronos-Bolt supera a los Chronos originales en precision (WQL y MASE agregados sobre 27 datasets) y que Chronos-Bolt (Base) supera a Chronos (Large) siendo mas de 600 veces mas rapido. Sin embargo, no se proporcionan cifras numericas concretas de benchmarks en la informacion disponible; solo se referencian graficas (WQL y MASE) sin valores tabulados.

No se han publicado resultados de benchmarks numericos detallados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 21M de parametros, el peso en precision completa (fp32) ronda los 85 MB; en fp16/bf16 unos 42 MB. El repo ocupa 0.1 GB.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Para lotes grandes de series, cualquier GPU consumer (RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: AutoGluon (`TimeSeriesPredictor`), Amazon SageMaker (JumpStart), y el repositorio `amazon-science/chronos-forecasting`. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a este tipo de modelo).
- Latencia y throughput: la model card indica que es hasta 250 veces mas rapido que Chronos original del mismo tamano, pero no se proporcionan cifras absolutas de latencia o throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| chronos-bolt-mini | 21M | no disponible | Apache 2.0 | Hugging Face |
| chronos-bolt-tiny | 9M | no disponible | Apache 2.0 | Hugging Face |
| chronos-bolt-small | 48M | no disponible | Apache 2.0 | Hugging Face |
| chronos-bolt-base | 205M | no disponible | Apache 2.0 | Hugging Face |
| Chronos-3 (amazon/chronos-3-base) | no disponible | mayor que Chronos-Bolt (segun model card) | no disponible | Hugging Face |

La model card recomienda migrar a Chronos-3 (`amazon/chronos-3-base`), que segun el autor es mas preciso, mas eficiente, con contexto mas largo y condicionamiento opcional en texto. No se dispone de datos numericos de comparacion entre Chronos-Bolt Mini y Chronos-3 en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en series temporales: no soporta texto, codigo, vision ni razonamiento general.
- No se detalla la composicion del dataset de entrenamiento, por lo que no se pueden evaluar sesgos de dominio concretos.
- Riesgo de alucinacion en el sentido de pronosticos poco fiables fuera de la distribucion de los datos de entrenamiento; la naturaleza zero-shot implica que el modelo no conoce la serie concreta.
- La longitud de contexto no esta documentada en la informacion disponible, lo que limita la planificacion de casos con historicos muy largos.
- Existe una version sucesora (Chronos-3) recomendada por el propio autor; Chronos-Bolt Mini puede considerarse una generacion anterior.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero deben respetarse las condiciones de la licencia.
- Para produccion, conviene validar el rendimiento en la serie concreta del usuario, ya que las metricas publicadas son agregadas sobre 27 datasets y no garantizan el rendimiento en dominios especificos.

## Enlaces

- Hugging Face: https://huggingface.co/autogluon/chronos-bolt-mini
- Chronos-3 (version recomendada): https://huggingface.co/amazon/chronos-3-base
- chronos-bolt-tiny: https://huggingface.co/autogluon/chronos-bolt-tiny
- chronos-bolt-small: https://huggingface.co/autogluon/chronos-bolt-small
- chronos-bolt-base: https://huggingface.co/autogluon/chronos-bolt-base
- Paper Chronos: https://arxiv.org/abs/2403.07815
- Paper T5: https://arxiv.org/abs/1910.10683
- Repositorio chronos-forecasting: https://github.com/amazon-science/chronos-forecasting
- Notebook de despliegue en SageMaker: https://github.com/amazon-science/chronos-forecasting/blob/v1.5.3/notebooks/deploy-chronos-bolt-to-amazon-sagemaker.ipynb
- Tutorial de AutoGluon: https://auto.gluon.ai/stable/tutorials/timeseries/forecasting-chronos.html
- Metricas WQL: https://auto.gluon.ai/stable/tutorials/timeseries/forecasting-metrics.html#autogluon.timeseries.metrics.WQL
- Metricas MASE: https://auto.gluon.ai/stable/tutorials/timeseries/forecasting-metrics.html#autogluon.timeseries.metrics.MASE
