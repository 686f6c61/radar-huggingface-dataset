# amazon/chronos-bolt-mini

## Resumen

Chronos-Bolt (Mini) es un modelo fundacional de predicción de series temporales desarrollado por Amazon y publicado bajo licencia Apache 2.0. Forma parte de la familia Chronos-Bolt, una evolución de los modelos Chronos originales que permite realizar forecasting zero-shot, es decir, predecir series temporales sin necesidad de entrenamiento específico sobre el dominio objetivo. El modelo está construido sobre la arquitectura T5 encoder-decoder (t5-efficient-mini) y cuenta con aproximadamente 21 millones de parámetros.

La innovación principal de Chronos-Bolt reside en su enfoque de predicción directa multi-paso: en lugar de generar token a token como los Chronos originales, divide el contexto histórico en parches de múltiples observaciones que se introducen en el encoder, y el decoder genera directamente pronósticos cuantílicos para múltiples pasos futuros. Según la documentación del autor, esto lo hace hasta 250 veces más rápido y 20 veces más eficiente en memoria que los Chronos originales del mismo tamaño.

El modelo fue entrenado con cerca de 100.000 millones de observaciones de series temporales. Es relevante ahora porque el ecosistema de modelos fundacionales para series temporales está madurando rápidamente, y Chronos-Bolt ofrece una alternativa ligera (21M de parámetros, repo de 0,1 GB) que puede desplegarse tanto en CPU como en GPU, integrándose con AutoGluon y SageMaker JumpStart. Existe una versión más reciente, Chronos-3, que el autor recomienda como actualización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder-decoder (t5-efficient-mini) |
| Parametros totales | 21.236.096 (aproximadamente 21M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los ejemplos de rendimiento usan contexto de 512 observaciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo opera sobre series numericas, no texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Chronos-Bolt se basa en la arquitectura T5 encoder-decoder, concretamente en la variante t5-efficient-mini. El modelo recibe el contexto histórico de una serie temporal dividido en parches (patches) de múltiples observaciones, que se procesan en el encoder. El decoder genera directamente pronósticos cuantílicos para múltiples pasos futuros mediante predicción directa multi-paso (direct multi-step forecasting), en lugar de la generación autorregresiva token a token empleada por los Chronos originales. Este diseño es la causa de la mejora de velocidad (hasta 250 veces más rápido) y eficiencia de memoria (hasta 20 veces menor) respecto a los Chronos del mismo tamaño.

El entrenamiento se realizó sobre cerca de 100.000 millones de observaciones de series temporales. La model card no detalla la composición exacta del dataset, el uso de RLHF/DPO ni otros detalles del proceso de entrenamiento. El modelo está diseñado para funcionar en modo zero-shot, sin exposición previa a los datasets de evaluación.

## Capacidades

- Predicción de series temporales zero-shot: genera pronósticos sin entrenamiento específico sobre el dominio.
- Forecasting probabilístico: produce pronósticos cuantílicos, no solo predicciones puntuales.
- Predicción directa multi-paso: genera múltiples pasos futuros de forma directa desde el decoder.
- Soporte de covariables: según la model card, a través de AutoGluon y los endpoints de SageMaker JumpStart se pueden incorporar covariables en el pronóstico mediante regresores de covariables.
- Fine-tuning: la model card indica que AutoGluon permite el ajuste fino de los modelos Chronos.
- Ensamblado: compatible con el ensamblado de AutoGluon junto a otros modelos estadísticos y de machine learning.
- No es un modelo de texto: no tiene capacidades de generación de lenguaje, tool calling, agentes ni multilingüismo.

## Casos de uso

- Predicción de demanda en retail: el modelo puede pronosticar ventas futuras a partir del histórico de una serie, en modo zero-shot, sin entrenar un modelo específico por producto. Su tamaño (21M de parámetros) permite ejecutarlo en CPU para grandes volúmenes de series.
- Planificación de capacidad en infraestructura: predecir métricas como uso de CPU, tráfico de red o consumo de energía a partir de series históricas, generando pronósticos cuantílicos que permiten dimensionar con intervalos de confianza.
- Previsión financiera y de inventario: forecasting de series con horizonte multi-paso usando predicción directa, adecuado para planificación de compras y stock.
- Detección temprana de anomalías en series: al disponer de pronósticos probabilísticos, se pueden comparar valores observados con los intervalos predichos para identificar desviaciones.
- Integración en pipelines de AutoGluon: usar Chronos-Bolt como componente dentro de un `TimeSeriesPredictor` para combinarlo con otros modelos y covariables, aprovechando el ensamblado para máxima precisión.
- Despliegue en producción con SageMaker JumpStart: la model card documenta el despliegue de endpoints de Chronos-Bolt tanto en instancias CPU como GPU, con soporte de covariables, para servir predicciones vía API.
- Procesamiento masivo de series: con hasta 250 veces más velocidad que Chronos original, es adecuado para escenarios con miles de series (el ejemplo de rendimiento usa 1024 series con contexto de 512 y horizonte de 64).

## Benchmarks y rendimiento

La model card reporta resultados agregados sobre 27 datasets en términos de Weighted Quantile Loss (WQL) y Mean Absolute Scaled Error (MASE), pero los valores numéricos están en gráficos (SVG) no incluidos en la información proporcionada. La model card afirma que los modelos Chronos-Bolt zero-shot superan a modelos estadísticos y de deep learning entrenados en esos datasets, así como a otros modelos fundacionales, y que Chronos-Bolt (Base) supera en precisión a Chronos (Large) siendo más de 600 veces más rápido.

No se han publicado valores numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 21M de parámetros, el modelo es muy ligero (el repo ocupa 0,1 GB), por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican en la información proporcionada. Dado su tamaño, cualquier GPU (incluidas RTX consumer) es suficiente; la model card menciona despliegue en instancias CPU y GPU de SageMaker.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño de 21M de parámetros.
- Opciones de despliegue: AutoGluon (vía `TimeSeriesPredictor`), SageMaker JumpStart (endpoints CPU y GPU), y la librería `chronos-forecasting`.
- Latencia y throughput: la model card indica que Chronos-Bolt es hasta 250 veces más rápido y 20 veces más eficiente en memoria que Chronos original del mismo tamaño, pero no proporciona cifras absolutas de latencia o throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chronos-bolt-mini | 21M | no disponible (ejemplos con 512 obs.) | Zero-shot; supera a modelos entrenados según model card | Apache 2.0 | Hugging Face, AutoGluon, SageMaker |
| chronos-bolt-tiny | 9M | no disponible | Inferior al mini por tamaño (no detallado) | Apache 2.0 | Hugging Face |
| chronos-bolt-small | 48M | no disponible | Superior al mini (no detallado) | Apache 2.0 | Hugging Face |
| chronos-bolt-base | 205M | no disponible | Supera a Chronos (Large) en precisión, >600x más rápido | Apache 2.0 | Hugging Face |
| Chronos original | mismo orden de tamaño | no disponible | Inferior en precisión y hasta 250x más lento | Apache 2.0 | Hugging Face |
| chronos-3-base | no disponible | mayor que Bolt | "mucho más preciso y eficiente" según el autor | no disponible | Hugging Face |

No se dispone en la información proporcionada de datos comparativos frente a modelos fundacionales de series temporales de otros autores (por ejemplo, TimesFM o Moirai).

## Limitaciones y advertencias

- Modelo especializado exclusivamente en series temporales: no procesa texto ni tiene capacidades de lenguaje, visión o tool calling.
- Riesgo de alucinación en el sentido de pronósticos inexactos: como todo modelo de forecasting, puede producir predicciones erróneas, especialmente en series con cambios de régimen o patrones no vistos durante el entrenamiento.
- La model card no detalla la composición del dataset de entrenamiento ni posibles sesgos derivados de los dominios cubiertos.
- Longitud de contexto no especificada en la información disponible; los ejemplos de rendimiento usan contexto de 512 observaciones, por lo que contextos mucho mayores podrían no estar soportados.
- El autor recomienda migrar a Chronos-3 (amazon/chronos-3-base), más preciso, más eficiente, con contexto más largo y condicionamiento opcional en texto; Chronos-Bolt Mini puede considerarse una generación anterior.
- Licencia Apache 2.0: permite uso comercial con obligaciones de atribución y aviso de licencia; no se identifican restricciones adicionales en la información proporcionada.
- Para producción se recomienda usar AutoGluon, que añade fine-tuning, covariables y ensamblado; el uso directo del modelo ofrece solo forecasting zero-shot sin esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/amazon/chronos-bolt-mini
- Chronos-3 (versión recomendada): https://huggingface.co/amazon/chronos-3-base
- chronos-bolt-tiny: https://huggingface.co/amazon/chronos-bolt-tiny
- chronos-bolt-small: https://huggingface.co/amazon/chronos-bolt-small
- chronos-bolt-base: https://huggingface.co/amazon/chronos-bolt-base
- t5-efficient-mini: https://huggingface.co/google/t5-efficient-mini
- Paper T5: https://arxiv.org/abs/1910.10683
- Paper Chronos: https://arxiv.org/abs/2403.07815
- AutoGluon: https://auto.gluon.ai/stable/index.html
- Tutorial AutoGluon Chronos: https://auto.gluon.ai/stable/tutorials/timeseries/forecasting-chronos.html
- Repositorio chronos-forecasting: https://github.com/amazon-science/chronos-forecasting
- Notebook de despliegue en SageMaker: https://github.com/amazon-science/chronos-forecasting/blob/v1.5.3/notebooks/deploy-chronos-bolt-to-amazon-sagemaker.ipynb
- Metricas WQL: https://auto.gluon.ai/stable/tutorials/timeseries/forecasting-metrics.html#autogluon.timeseries.metrics.WQL
- Metricas MASE: https://auto.gluon.ai/stable/tutorials/timeseries/forecasting-metrics.html#autogluon.timeseries.metrics.MASE
