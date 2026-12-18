# amazon/chronos-bolt-small

## Resumen

Chronos-Bolt (Small) es un modelo fundacional de predicción de series temporales desarrollado por Amazon Science y publicado en Hugging Face bajo el identificador `amazon/chronos-bolt-small`. Se trata de un modelo preentrenado para forecasting zero-shot, es decir, capaz de predecir series temporales sin necesidad de entrenamiento específico sobre el dominio objetivo. Está basado en la arquitectura encoder-decoder de T5 y cuenta con aproximadamente 48 millones de parámetros (47.718.016 según los metadatos del Hub).

El modelo se entrenó sobre cerca de 100.000 millones de observaciones de series temporales y utiliza una estrategia de troceado en parches (patching) del contexto histórico, que se introducen en el encoder; el decoder genera directamente pronósticos por cuantiles para múltiples pasos futuros (direct multi-step forecasting). Frente a los modelos Chronos originales del mismo tamaño, Chronos-Bolt es hasta 250 veces más rápido y 20 veces más eficiente en memoria, manteniendo o mejorando la precisión.

Su relevancia actual radica en que ofrece forecasting probabilístico de alta calidad con un coste computacional muy bajo, lo que lo hace desplegable incluso en CPU. No obstante, la model card indica que en diciembre de 2026 se publicó Chronos-3 (`amazon/chronos-3-base`), que el autor recomienda como reemplazo por ser más preciso, más eficiente y con mayor contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder-decoder (variante t5-efficient-small) |
| Parametros totales | 47.718.016 (~48M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los ejemplos de rendimiento usan contexto de 512 observaciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica / no disponible (modelo numerico de series temporales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Chronos-Bolt emplea la arquitectura T5 encoder-decoder, en concreto la variante `t5-efficient-small` de Google. El contexto histórico de la serie temporal se divide en parches de múltiples observaciones que se alimentan al encoder; el decoder produce de forma directa pronósticos por cuantiles para varios pasos futuros, lo que se conoce como direct multi-step forecasting. Esta combinación evita el coste de la generación autorregresiva paso a paso que caracteriza a los Chronos originales.

El preentrenamiento se realizó sobre aproximadamente 100.000 millones de observaciones de series temporales. La model card no detalla la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no procede en un modelo de forecasting numérico). La innovación principal es el diseño eficiente en cómputo: hasta 250 veces más rápido y 20 veces más eficiente en memoria que los Chronos originales del mismo tamaño, y con mejor precisión. En concreto, Chronos-Bolt (Base) supera al Chronos (Large) original en precisión siendo más de 600 veces más rápido.

## Capacidades

- Predicción de series temporales univariadas en modo zero-shot, sin entrenamiento específico sobre el dominio.
- Forecasting probabilístico mediante cuantiles, no solo predicción puntual.
- Predicción directa multi-paso (direct multi-step forecasting) sobre horizontes configurables.
- Manejo de contexto histórico troceado en parches de múltiples observaciones.
- Integración con AutoGluon para fine-tuning, incorporación de covariables y ensamblado con otros modelos.
- Despliegue en Amazon SageMaker JumpStart (CPU y GPU), con soporte para covariables.
- No dispone de capacidades de generación de texto, razonamiento, código, visión ni tool calling; su ámbito es exclusivamente numérico y de series temporales.
- Capacidades multilingües: no aplica.

## Casos de uso

- Planificación de demanda en retail: el modelo puede predecir ventas futuras por producto y tienda en modo zero-shot, sin entrenar un modelo por serie, gracias a su preentrenamiento sobre 100.000 millones de observaciones.
- Gestión de inventario y reposición: forecasting probabilístico por cuantiles para estimar no solo la demanda esperada sino también escenarios de percentiles altos y bajos, útil para políticas de stock de seguridad.
- Monitorización de infraestructura y capacidad: predicción de métricas como uso de CPU, tráfico de red o latencia para anticipar saturación en sistemas cloud, aprovechando la eficiencia en memoria del modelo.
- Predicción de consumo energético: forecasting horario o diario de consumo eléctrico con contexto de 512 observaciones, desplegable en instancias CPU de SageMaker.
- Planificación financiera y presupuestaria: proyección de ingresos, gastos o flujos de caja a corto plazo mediante predicciones puntuales y por cuantiles.
- Detección temprana de anomalías en telemetría: comparar valores observados con las predicciones del modelo para identificar desviaciones significativas en sensores industriales o IoT.
- Ensamblado en pipelines de AutoGluon: combinación de Chronos-Bolt con modelos estadísticos y de machine learning clásicos para mejorar la precisión final en problemas de forecasting empresarial.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card incluye gráficas (no tablas con cifras) que comparan Chronos-Bolt frente a Chronos original en WQL (Weighted Quantile Loss) y MASE (Mean Absolute Scaled Error) agregados sobre 27 datasets, y afirman que los modelos Chronos-Bolt superan en zero-shot a modelos estadísticos y de deep learning entrenados específicamente en esos datasets, así como a otros modelos fundacionales. No se proporcionan los valores concretos de WQL ni MASE en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~48M de parámetros, el modelo en precisión completa (fp32) ocupa aproximadamente 190 MB de pesos; en fp16/bf16, unos 95 MB. La memoria total dependerá del tamaño del lote y de la longitud de contexto.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo es apto para GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090, así como para A100, H100 o L4 en entornos de servidor.
- Cabe en GPU de consumo: sí, con amplio margen, e incluso puede ejecutarse en CPU.
- Opciones de despliegue: AutoGluon (vía `TimeSeriesPredictor`), Amazon SageMaker JumpStart (CPU y GPU), y la librería `chronos-forecasting`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: la model card indica que Chronos-Bolt es hasta 250 veces más rápido que Chronos original del mismo tamaño; el ejemplo de la gráfica de velocidad usa 1024 series, contexto de 512 observaciones y horizonte de 64 pasos, pero no se proporcionan cifras absolutas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| chronos-bolt-small | ~48M | no disponible (ejemplos con 512 obs.) | Apache 2.0 | Hugging Face | Modelo de este análisis |
| chronos-bolt-tiny | 9M | no disponible | Apache 2.0 | Hugging Face | Misma familia, menor tamaño |
| chronos-bolt-mini | 21M | no disponible | Apache 2.0 | Hugging Face | Misma familia, tamaño intermedio |
| chronos-bolt-base | 205M | no disponible | Apache 2.0 | Hugging Face | Misma familia, mayor tamaño y precisión |
| Chronos (original) | no disponible | no disponible | Apache 2.0 | Hugging Face | Generación anterior, hasta 250x más lento según el autor |
| chronos-3-base | no disponible | mayor que Chronos-Bolt | no disponible | Hugging Face | Sucesor recomendado por el autor (dic. 2026) |

## Limitaciones y advertencias

- El autor recomienda migrar a `amazon/chronos-3-base`, que es más preciso, más eficiente, tiene mayor contexto y soporta condicionamiento opcional en texto; Chronos-Bolt queda como generación anterior.
- El rendimiento es zero-shot; para dominios muy específicos puede requerir fine-tuning con AutoGluon para igualar a modelos entrenados en el dominio.
- Riesgo de alucinación en el sentido de predicciones poco fiables fuera de la distribución de los datos de entrenamiento; no se documentan garantías de calibración de los cuantiles.
- No se especifica la longitud máxima de contexto soportada en la información disponible; los ejemplos usan 512 observaciones, pero no se confirma si es un límite duro.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar los términos completos.
- No es un modelo de lenguaje: no procesa texto ni idiomas, por lo que no aplican evaluaciones de sesgo lingüístico, pero sí posibles sesgos en los datos de series temporales de entrenamiento (no documentados).
- El tamaño del repositorio es de 0,2 GB, lo que facilita su despliegue, pero no se documentan opciones de cuantización para reducir aún más el consumo.

## Enlaces

- Hugging Face: https://huggingface.co/amazon/chronos-bolt-small
- Modelo sucesor recomendado: https://huggingface.co/amazon/chronos-3-base
- chronos-bolt-tiny: https://huggingface.co/amazon/chronos-bolt-tiny
- chronos-bolt-mini: https://huggingface.co/amazon/chronos-bolt-mini
- chronos-bolt-base: https://huggingface.co/amazon/chronos-bolt-base
- Paper T5 (arquitectura base): https://arxiv.org/abs/1910.10683
- Paper Chronos: https://arxiv.org/abs/2403.07815
- Repositorio chronos-forecasting: https://github.com/amazon-science/chronos-forecasting
- Notebook de despliegue en SageMaker: https://github.com/amazon-science/chronos-forecasting/blob/v1.5.3/notebooks/deploy-chronos-bolt-to-amazon-sagemaker.ipynb
- Documentación de AutoGluon: https://auto.gluon.ai/stable/index.html
- Tutorial de Chronos en AutoGluon: https://auto.gluon.ai/stable/tutorials/timeseries/forecasting-chronos.html
- Métricas WQL y MASE en AutoGluon: https://auto.gluon.ai/stable/tutorials/timeseries/forecasting-metrics.html
