# amazon/chronos-bolt-tiny

## Resumen

Chronos-Bolt Tiny es un modelo fundacional de predicción de series temporales desarrollado por Amazon Science, diseñado para realizar forecasting zero-shot sin necesidad de entrenamiento específico sobre el dominio objetivo. Forma parte de la familia Chronos-Bolt, basada en la arquitectura T5 encoder-decoder (t5-efficient-tiny) y entrenada sobre cerca de 100.000 millones de observaciones de series temporales. Con 8,65 millones de parámetros, es la variante más pequeña de la familia, que también incluye versiones mini (21M), small (48M) y base (205M).

El modelo resuelve el problema de la predicción de series temporales fragmentando el contexto histórico en parches de múltiples observaciones que se introducen en el encoder; el decoder genera directamente pronósticos por cuantiles para múltiples pasos futuros (forecasting directo multi-paso). Según la documentación del autor, los modelos Chronos-Bolt son hasta 250 veces más rápidos y 20 veces más eficientes en memoria que los Chronos originales del mismo tamaño, y superan en precisión a modelos estadísticos y de deep learning entrenados específicamente en los datasets de evaluación.

Su relevancia actual radica en que ofrece forecasting probabilístico zero-shot con un coste computacional mínimo, lo que lo hace desplegable en CPU y adecuado para entornos de producción con requisitos de latencia estrictos. El autor recomienda migrar a Chronos-3 (amazon/chronos-3-base), lanzado en diciembre de 2026, por su mayor precisión y eficiencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder-decoder (t5-efficient-tiny) |
| Parametros totales | 8.652.672 (~9M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de rendimiento usa contexto de 512 observaciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Chronos-Bolt emplea una arquitectura T5 encoder-decoder con el backbone t5-efficient-tiny. El contexto histórico de la serie temporal se divide en parches (patches) de múltiples observaciones consecutivas que se alimentan al encoder; el decoder utiliza esas representaciones para generar directamente pronósticos por cuantiles en varios horizontes futuros mediante forecasting directo multi-paso, en lugar de la generación autorregresiva token a token del Chronos original.

El entrenamiento se realizó sobre aproximadamente 100.000 millones de observaciones de series temporales. La model card no detalla la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables habitualmente a este tipo de modelo). La innovación técnica principal es la combinación de tokenización por parches con predicción directa multi-paso por cuantiles, que reduce drásticamente el coste de inferencia frente al enfoque autorregresivo de Chronos: hasta 250 veces más rápido y 20 veces menos memoria para el mismo tamaño.

## Capacidades

- Predicción de series temporales zero-shot sin entrenamiento específico en el dominio objetivo.
- Forecasting probabilístico mediante cuantiles, lo que permite construir intervalos de predicción.
- Forecasting directo multi-paso en un único pase del decoder.
- Manejo de contexto histórico de al menos 512 observaciones (según el ejemplo de rendimiento publicado).
- Integración con AutoGluon para fine-tuning, incorporación de covariables mediante regresores y ensamblado con otros modelos.
- Despliegue en Amazon SageMaker JumpStart, tanto en instancias CPU como GPU, con soporte de covariables.
- No dispone de capacidades de generación de texto, código, visión, tool calling ni razonamiento multi-paso; es un modelo puramente numérico de forecasting.

## Casos de uso

- Predicción de demanda en retail: el modelo puede generar pronósticos probabilísticos de ventas por producto y tienda sin entrenamiento previo, usando el contexto histórico de la serie y los cuantiles para dimensionar stock de seguridad.
- Planificación de capacidad en infraestructura cloud: forecasting de métricas de uso (CPU, memoria, tráfico de red) a partir de series históricas, aprovechando la inferencia rápida para recalcular predicciones con frecuencia.
- Gestión energética: predicción de consumo eléctrico o generación renovable en horizontes de 48-64 pasos, con intervalos de confianza derivados de los cuantiles para programar despacho y almacenamiento.
- Monitorización de series financieras: detección temprana de anomalías comparando valores observados con los intervalos de predicción generados por el modelo.
- Forecasting en producción con AutoGluon: integración como hiperparámetro dentro de TimeSeriesPredictor para combinarlo en ensamblado con modelos estadísticos y de machine learning, incorporando covariables cuando estén disponibles.
- Despliegue serverless en SageMaker: publicación de un endpoint de forecasting en instancias CPU para aplicaciones de baja latencia y coste contenido, gracias al reducido tamaño del modelo (9M de parámetros).
- Predicción de series IoT: forecasting local en dispositivos con recursos limitados, dado que el modelo cabe en memoria muy reducida y no requiere GPU.

## Benchmarks y rendimiento

La model card publica gráficas (no tablas numéricas) que comparan Chronos-Bolt con los Chronos originales y con modelos estadísticos, de deep learning y otros modelos fundacionales sobre 27 datasets, usando Weighted Quantile Loss (WQL) y Mean Absolute Scaled Error (MASE). Los resultados cualitativos reportados por el autor son:

- Chronos-Bolt supera en precisión a los Chronos originales del mismo tamaño.
- Los modelos Chronos-Bolt zero-shot superan a modelos estadísticos y de deep learning entrenados específicamente en los datasets del benchmark.
- Chronos-Bolt (Base) supera a Chronos (Large) en precisión siendo más de 600 veces más rápido.
- En inferencia de 1024 series con contexto de 512 observaciones y horizonte de 64 pasos, Chronos-Bolt es hasta 250 veces más rápido y 20 veces más eficiente en memoria que Chronos del mismo tamaño.

No se han publicado valores numéricos concretos de WQL o MASE por modelo en la información disponible; las gráficas enlazadas en la model card contienen los datos detallados.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el modelo de 9M de parámetros; el tamaño del repositorio en el Hub es de 0,0 GB (menos de 100 MB).
- GPU recomendadas: cualquier GPU moderna es sobrada; el modelo está pensado para ejecutarse incluso en CPU. En GPU, cualquier RTX o superior ofrece latencia mínima.
- Cabe holgadamente en cualquier GPU consumer, e incluso en CPU y dispositivos embebidos.
- Opciones de despliegue: librería chronos-forecasting, AutoGluon (TimeSeriesPredictor), Amazon SageMaker JumpStart (instancias CPU y GPU). No se mencionan soportes específicos de vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: la model card reporta que Chronos-Bolt es hasta 250 veces más rápido que Chronos del mismo tamaño en el escenario de 1024 series, contexto de 512 y horizonte de 64; no se publican cifras absolutas de latencia o throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chronos-bolt-tiny | 9M | no disponible (ejemplo con 512 obs.) | Base de la familia; supera a Chronos original same-size según autor | Apache 2.0 | Hugging Face, AutoGluon, SageMaker |
| chronos-bolt-mini | 21M | no disponible | Superior a tiny según gráficas del autor | Apache 2.0 | Hugging Face, AutoGluon, SageMaker |
| chronos-bolt-small | 48M | no disponible | Superior a mini según gráficas del autor | Apache 2.0 | Hugging Face, AutoGluon, SageMaker |
| chronos-bolt-base | 205M | no disponible | Supera a Chronos (Large) siendo >600x más rápido | Apache 2.0 | Hugging Face, AutoGluon, SageMaker |
| Chronos original (familia) | varios | no disponible | Inferior en precisión y hasta 250x más lento que Bolt | Apache 2.0 | Hugging Face |
| chronos-3-base | no disponible | mayor que Bolt según autor | "Mucho más preciso y eficiente" según el autor | no disponible en la información | Hugging Face |

No se dispone de datos de otros modelos fundacionales de series temporales (por ejemplo, de otros proveedores) en la información proporcionada.

## Limitaciones y advertencias

- Modelo obsoleto en la práctica: el autor recomienda explícitamente migrar a Chronos-3 (amazon/chronos-3-base), lanzado en diciembre de 2026, por ser más preciso, más eficiente y con contexto más largo y condicionamiento opcional en texto.
- Al ser la variante tiny (9M), su capacidad de representación es la más limitada de la familia; para series complejas o dominios difíciles conviene evaluar mini, small o base.
- Es un modelo numérico de forecasting: no procesa texto, imágenes ni audio, y no dispone de capacidades lingüísticas ni de tool calling.
- Riesgo de predicciones poco fiables fuera de la distribución de entrenamiento o con series con patrones atípicos; el forecasting zero-shot no garantiza calibración de los cuantiles en dominios nuevos.
- La model card no documenta sesgos específicos ni análisis de robustez ante series anómalas o con valores faltantes.
- La longitud máxima de contexto no está especificada en la información disponible; el ejemplo publicado usa 512 observaciones, pero no se confirma como límite duro.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar los términos completos antes de redistribuir.
- Para producción se recomienda el uso vía AutoGluon o SageMaker, que añaden fine-tuning, covariables y ensamblado; el uso directo de la librería chronos-forecasting ofrece menos funcionalidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amazon/chronos-bolt-tiny
- Chronos-3 (versión recomendada): https://huggingface.co/amazon/chronos-3-base
- Paper de Chronos: https://arxiv.org/abs/2403.07815
- Paper de T5: https://arxiv.org/abs/1910.10683
- Backbone t5-efficient-tiny: https://huggingface.co/google/t5-efficient-tiny
- Documentación de AutoGluon: https://auto.gluon.ai/stable/index.html
- Tutorial de Chronos en AutoGluon: https://auto.gluon.ai/stable/tutorials/timeseries/forecasting-chronos.html
- Repositorio chronos-forecasting: https://github.com/amazon-science/chronos-forecasting
- Notebook de despliegue en SageMaker: https://github.com/amazon-science/chronos-forecasting/blob/v1.5.3/notebooks/deploy-chronos-bolt-to-amazon-sagemaker.ipynb
- Métricas WQL y MASE en AutoGluon: https://auto.gluon.ai/stable/tutorials/timeseries/forecasting-metrics.html
- Gráfica de velocidad de Chronos-Bolt: https://autogluon.s3.amazonaws.com/images/chronos_bolt_speed.svg
- Gráfica de precisión de Chronos-Bolt: https://autogluon.s3.amazonaws.com/images/chronos_bolt_accuracy.svg
