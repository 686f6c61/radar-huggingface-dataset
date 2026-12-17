# amazon/chronos-bolt-base

## Resumen

Chronos-Bolt (Base) es un modelo fundacional de predicción de series temporales desarrollado por Amazon Science, diseñado para realizar pronósticos zero-shot sin necesidad de entrenamiento específico sobre el dominio objetivo. Está construido sobre la arquitectura encoder-decoder de T5 (t5-efficient-base) y cuenta con aproximadamente 205 millones de parámetros. El modelo trocea el contexto histórico de la serie temporal en parches de múltiples observaciones que se introducen en el encoder, y el decoder genera directamente pronósticos cuantílicos para múltiples pasos futuros (predicción multi-paso directa).

La relevancia de Chronos-Bolt radica en su eficiencia: según la documentación del autor, es hasta 250 veces más rápido y 20 veces más eficiente en memoria que los modelos Chronos originales del mismo tamaño, manteniendo e incluso superando su precisión. Fue entrenado con cerca de 100.000 millones de observaciones de series temporales. La versión Base supera en precisión al Chronos original (Large) siendo más de 600 veces más rápida, según los datos publicados por Amazon.

El modelo se distribuye bajo licencia Apache 2.0, con 567.369 descargas y 85 likes en Hugging Face en el momento de la consulta. Existe una versión más reciente, Chronos-3, que el autor recomienda como actualización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder-decoder (t5-efficient-base) |
| Parametros totales | 205.292.928 (~205M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de rendimiento usa contexto de 512 observaciones) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de series temporales, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Chronos-Bolt emplea la arquitectura T5 encoder-decoder. El contexto histórico de la serie temporal se divide en parches de múltiples observaciones que se alimentan al encoder; el decoder utiliza esas representaciones para generar directamente pronósticos cuantílicos en múltiples pasos futuros mediante predicción multi-paso directa. El modelo fue entrenado con cerca de 100.000 millones de observaciones de series temporales. La model card no detalla la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente a este tipo de modelo).

La innovación principal es la eficiencia computacional: frente a los Chronos originales, que generan tokens autoregresivamente, Chronos-Bolt produce pronósticos multi-paso de forma directa, lo que reduce drásticamente el tiempo de inferencia y el consumo de memoria. La familia incluye cuatro tamaños: tiny (9M), mini (21M), small (48M) y base (205M), todos basados en variantes t5-efficient.

## Capacidades

- Predicción de series temporales zero-shot sin entrenamiento específico en el dominio.
- Pronósticos probabilísticos mediante cuantiles y pronósticos puntuales.
- Predicción multi-paso directa sobre múltiples horizontes futuros.
- Manejo de contexto histórico troceado en parches de múltiples observaciones.
- Integración con AutoGluon para fine-tuning, uso de covariables mediante regresores y ensamblado con modelos estadísticos y de machine learning.
- Despliegue en Amazon SageMaker JumpStart en instancias CPU y GPU, con soporte de covariables.
- No dispone de capacidades de generación de texto, código, visión, tool calling ni razonamiento multi-paso, al no ser un modelo de lenguaje.

## Casos de uso

- Pronóstico de demanda en retail: el modelo puede predecir ventas futuras a partir del histórico de cada producto sin entrenamiento previo, aprovechando su capacidad zero-shot y su velocidad para procesar miles de series en paralelo.
- Planificación de capacidad en infraestructura cloud: predicción de uso de CPU, memoria o ancho de banda por servicio, integrándose en pipelines de AutoGluon con covariables como festivos o despliegues programados.
- Gestión energética: previsión de consumo eléctrico o generación renovable a partir de series históricas, con pronósticos cuantílicos que permiten estimar intervalos de confianza para la planificación.
- Monitorización de métricas de negocio: predicción de KPIs (tráfico web, ingresos, tickets de soporte) para detectar anomalías cuando los valores reales se desvían de los intervalos pronosticados.
- Mantenimiento predictivo: pronóstico de lecturas de sensores industriales (temperatura, vibración) para anticipar fallos, aprovechando el soporte de covariables para incorporar variables de contexto.
- Finanzas y tesorería: previsión de flujos de caja o series de precios con intervalos cuantílicos, útil para escenarios de planificación financiera.
- Despliegue en producción vía SageMaker: creación de endpoints de inferencia en CPU o GPU con pocas líneas de código mediante SageMaker JumpStart, adecuado para servicios que necesitan pronósticos en tiempo real.

## Benchmarks y rendimiento

La model card no presenta una tabla numérica de benchmarks, sino gráficos comparativos. Los datos cualitativos publicados por el autor indican:

| Aspecto | Dato publicado |
|---|---|
| Velocidad frente a Chronos original | Hasta 250 veces más rápido |
| Eficiencia de memoria frente a Chronos original | Hasta 20 veces más eficiente |
| Precisión frente a Chronos original (Large) | Chronos-Bolt (Base) supera a Chronos (Large) siendo más de 600 veces más rápido |
| Métricas evaluadas | Weighted Quantile Loss (WQL) y Mean Absolute Scaled Error (MASE) agregadas sobre 27 datasets |
| Comparación con modelos estadísticos y deep learning entrenados en los datasets | Chronos-Bolt zero-shot los supera |
| Comparación con otros modelos fundacionales | Chronos-Bolt supera a otros FMs con exposición previa a los datasets del benchmark |

No se han publicado valores numéricos concretos de WQL o MASE en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 205M de parámetros en safetensors (repo de 0,8 GB), la inferencia en fp32 requeriría del orden de 1 GB de memoria, aunque el dato no está confirmado en la documentación.
- GPU recomendadas: no especificadas por el autor; el despliegue en SageMaker JumpStart admite tanto instancias CPU como GPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo (205M de parámetros), aunque el autor no lo confirma.
- Opciones de despliegue: AutoGluon (vía recomendada para producción), Amazon SageMaker JumpStart, y la librería chronos-forecasting.
- Latencia y throughput: el autor publica una comparativa gráfica para 1.024 series con contexto de 512 observaciones y horizonte de 64 pasos, pero sin cifras absolutas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chronos-Bolt (Base) | 205M | No disponible (ejemplo con 512 obs.) | Supera a Chronos (Large) siendo >600x más rápido | Apache 2.0 | Hugging Face, SageMaker JumpStart |
| Chronos original (Large) | No disponible | No disponible | Inferior a Chronos-Bolt (Base) según el autor | Apache 2.0 (según tags del proyecto) | Hugging Face |
| Chronos-3 (Base) | No disponible | Contexto más largo según el autor | Más preciso y eficiente que Chronos-Bolt según el autor | No disponible en la información | Hugging Face (amazon/chronos-3-base) |
| Chronos-Bolt (Small) | 48M | No disponible | Inferior a Base por tamaño (no confirmado con cifras) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos ni riesgos específicos de alucinación; al ser un modelo de series temporales, el riesgo principal es la extrapolación incorrecta ante patrones fuera de la distribución de entrenamiento.
- No se especifica la longitud máxima de contexto soportada; el ejemplo de rendimiento usa 512 observaciones, pero no se confirma como límite.
- El modelo está marcado por el autor como versión anterior: se recomienda migrar a Chronos-3, que ofrece mayor precisión, eficiencia, contexto más largo y condicionamiento opcional en texto.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos completos del repositorio.
- No se dispone de información sobre cuantizaciones soportadas ni sobre latencia absoluta en producción.
- El modelo no procesa texto ni idiomas; cualquier expectativa de capacidades lingüísticas es inaplicable.

## Enlaces

- Hugging Face: https://huggingface.co/amazon/chronos-bolt-base
- Chronos-3 (versión recomendada): https://huggingface.co/amazon/chronos-3-base
- Chronos-Bolt tiny: https://huggingface.co/amazon/chronos-bolt-tiny
- Chronos-Bolt mini: https://huggingface.co/amazon/chronos-bolt-mini
- Chronos-Bolt small: https://huggingface.co/amazon/chronos-bolt-small
- Paper Chronos (arXiv:2403.07815): https://arxiv.org/abs/2403.07815
- Paper T5 (arXiv:1910.10683): https://arxiv.org/abs/1910.10683
- AutoGluon: https://auto.gluon.ai/stable/index.html
- Tutorial AutoGluon Chronos: https://auto.gluon.ai/stable/tutorials/timeseries/forecasting-chronos.html
- Repositorio chronos-forecasting: https://github.com/amazon-science/chronos-forecasting
- Notebook de despliegue en SageMaker: https://github.com/amazon-science/chronos-forecasting/blob/v1.5.3/notebooks/deploy-chronos-bolt-to-amazon-sagemaker.ipynb
- Métricas WQL y MASE: https://auto.gluon.ai/stable/tutorials/timeseries/forecasting-metrics.html
