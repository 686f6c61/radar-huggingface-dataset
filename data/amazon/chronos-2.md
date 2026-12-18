# amazon/chronos-2

## Resumen

Chronos-2 es un modelo fundacional de series temporales desarrollado por Amazon Science, con 120 millones de parámetros y arquitectura encoder-only inspirada en el encoder de T5. Su propósito es el forecasting zero-shot: predecir valores futuros de series temporales sin necesidad de entrenamiento específico sobre el dominio objetivo. A diferencia de sus predecesores (Chronos y Chronos-Bolt), Chronos-2 unifica en una sola arquitectura el forecasting univariante, multivariante y la incorporación nativa de covariables (pasadas y futuras, reales y categóricas).

El modelo produce pronósticos probabilísticos multi-paso mediante niveles de cuantil y emplea un mecanismo de atención por grupos para el aprendizaje en contexto eficiente entre series relacionadas y covariables. Destaca por su eficiencia: supera las 300 predicciones de series temporales por segundo en una única GPU A10G y soporta inferencia tanto en GPU como en CPU. Según la model card, alcanza precisión zero-shot de estado del arte entre modelos públicos en fev-bench, GIFT-Eval y Chronos Benchmark II.

Es relevante ahora porque Amazon ha publicado Chronos-3 (diciembre de 2026) como sucesor recomendado, más preciso, más eficiente, con mayor contexto y condicionamiento opcional en texto. Chronos-2 sigue siendo una opción madura y ampliamente adoptada (más de 11,8 millones de descargas) para despliegues de forecasting en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-only inspirada en T5, con atención por grupos para aprendizaje en contexto |
| Parametros totales | 119.477.664 (~120M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 |
| Longitud máxima de predicción | 1024 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | chronos-forecasting (>=2.0) |
| Pipeline | time-series-forecasting |
| Tamaño del repositorio | 0.5 GB |

## Arquitectura y entrenamiento

Chronos-2 es un transformer encoder-only de 120M de parámetros inspirado en el encoder de T5. Genera pronósticos multi-paso con cuantiles y utiliza un mecanismo de atención por grupos que permite el aprendizaje en contexto (in-context learning) eficiente entre series relacionadas y covariables. Esta arquitectura unificada soporta tres tipos de tarea en un único modelo: forecasting univariante, multivariante y con covariables (pasadas y futuras, reales y categóricas), algo que ni Chronos ni Chronos-Bolt soportaban de forma nativa.

El entrenamiento combina datos reales y sintéticos a gran escala: un subconjunto de Chronos Datasets (excluyendo la porción de test de datasets que solapan con GIFT-Eval), un subconjunto de GIFT-Eval Pretrain y datos sintéticos univariantes y multivariantes. Los detalles completos de composición del dataset y proceso de entrenamiento están en el informe técnico (arXiv:2510.15821). La model card no especifica si se empleó RLHF o DPO, ni el número exacto de tokens de entrenamiento.

## Capacidades

- Forecasting univariante zero-shot con pronósticos probabilísticos por cuantiles.
- Forecasting multivariante nativo dentro de la misma arquitectura.
- Aprendizaje cruzado entre ítems (cross-learning across items), ausente en Chronos y Chronos-Bolt.
- Covariables pasadas (reales y categóricas) soportadas de forma nativa.
- Covariables futuras conocidas (reales y categóricas) soportadas de forma nativa, sin necesidad de regresores externos.
- Contexto máximo de 8192 pasos y horizonte de predicción de hasta 1024 pasos.
- Pronósticos probabilísticos mediante niveles de cuantil configurables (por ejemplo 0.1, 0.5, 0.9).
- Inferencia en GPU y en CPU.
- API basada en pandas (`predict_df`) con columnas de identificador de serie, timestamp y target.
- Despliegue gestionado en Amazon SageMaker mediante JumpStart.
- No dispone de capacidades de generación de texto, código, visión, audio, tool calling ni razonamiento lingüístico: es un modelo numérico especializado en series temporales.

## Casos de uso

- Predicción de demanda y planificación de inventario: el modelo puede pronosticar ventas por producto y tienda usando covariables futuras conocidas (promociones, festivos) gracias a su soporte nativo de covariables y su contexto de 8192 pasos, sin reentrenar por SKU.
- Previsión de precios de la electricidad: el ejemplo oficial de la model card carga series históricas de precios y covariables futuras para generar pronósticos de 24 pasos con cuantiles, adecuado para mercados con estacionalidad horaria y variables exógenas.
- Gestión de capacidad en infraestructura cloud: forecasting multivariante de métricas de CPU, memoria y tráfico correlacionadas, aprovechando el aprendizaje cruzado entre series para mejorar la precisión en series con poco historial.
- Planificación energética y renovables: predicción de generación solar o eólica incorporando covariables meteorológicas futuras como variables conocidas, con intervalos de confianza vía cuantiles para dimensionar reservas.
- Detección temprana de anomalías en monitorización industrial: los pronósticos con bandas de cuantil permiten marcar lecturas fuera del intervalo esperado en sensores de planta, con inferencia en CPU para despliegues en edge.
- Previsión financiera de tesorería y flujos de caja: series multivariantes de cobros y pagos con covariables de calendario, usando el horizonte de hasta 1024 pasos para planificación trimestral.
- Forecasting a gran escala en producción: con más de 300 predicciones por segundo en una A10G, es adecuado para pipelines que generan pronósticos para miles de series por lotes, desplegable en SageMaker JumpStart con endpoint gestionado.

## Benchmarks y rendimiento

La model card afirma que Chronos-2 alcanza precisión zero-shot de estado del arte entre modelos públicos en fev-bench, GIFT-Eval y Chronos Benchmark II, pero no incluye cifras concretas de esos benchmarks en la información disponible. No se han publicado resultados numéricos de benchmarks en la información proporcionada.

Datos de rendimiento sí disponibles:

| Metrica | Valor |
|---|---|
| Throughput en A10G | >300 pronósticos de series temporales por segundo |
| Contexto máximo | 8192 |
| Horizonte máximo de predicción | 1024 |
| Soporte de inferencia | GPU y CPU |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~120M de parámetros y el repositorio pesa 0.5 GB en safetensors; en precisión completa ocupa aproximadamente 0,5 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: Amazon cita una A10G como referencia de throughput (>300 series/segundo). Cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier RTX o GPU integrada moderna con unos pocos GB de VRAM disponible.
- Opciones de despliegue: paquete `chronos-forecasting>=2.0` con `Chronos2Pipeline.from_pretrained(..., device_map="cuda")`; despliegue gestionado en Amazon SageMaker JumpStart con `model_id="pytorch-forecasting-chronos-2"` (por ejemplo en instancia `ml.g5.2xlarge`).
- Latencia y throughput: más de 300 pronósticos de series temporales por segundo en una sola A10G; la latencia por petición no está publicada en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto max. | Prediccion max. | Multivariante | Covariables nativas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Chronos-2 | ~120M | 8192 | 1024 | Si | Si (pasadas y futuras, reales y categoricas) | Apache 2.0 | Hugging Face, SageMaker JumpStart |
| Chronos-Bolt | No disponible | 2048 | 64 | No | Futuras solo con regresores externos | Apache 2.0 | Hugging Face |
| Chronos (v1) | No disponible | 512 | 64 | No | Futuras solo con regresores externos | Apache 2.0 | Hugging Face |
| Chronos-3-base | No disponible | Mayor que Chronos-2 (segun model card) | No disponible | No disponible | Condicionamiento opcional en texto | No disponible en la informacion | Hugging Face (sucesor recomendado) |

La model card compara explícitamente Chronos-2 con Chronos-Bolt y Chronos: Chronos-2 añade aprendizaje cruzado entre ítems, forecasting multivariante y covariables nativas, y multiplica por 4 el contexto (8192 frente a 2048 y 512) y por 16 el horizonte de predicción (1024 frente a 64). Chronos-3-base se presenta como sucesor recomendado, más preciso y eficiente.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en series temporales: no genera texto, código ni razonamiento lingüístico; no debe evaluarse con benchmarks de LLM.
- Riesgo de alucinación en el sentido de pronósticos poco fiables fuera de la distribución de entrenamiento o con series muy cortas; la model card no cuantifica este riesgo.
- La model card no documenta sesgos conocidos ni limitaciones por idioma (no aplica, al ser un modelo numérico).
- El contexto está limitado a 8192 pasos y el horizonte de predicción a 1024 pasos; series más largas requieren troceado o agregación.
- Licencia Apache 2.0: permite uso comercial con las obligaciones estándar de atribución y aviso de licencia.
- Amazon recomienda migrar a Chronos-3-base (publicado en diciembre de 2026), que es más preciso, más eficiente, con mayor contexto y condicionamiento opcional en texto; Chronos-2 se considera la generación anterior.
- Los datos de entrenamiento excluyen la porción de test de datasets que solapan con GIFT-Eval para evitar fuga de evaluación; conviene tenerlo en cuenta al interpretar resultados en ese benchmark.
- Los tipos de cuantización soportados no están documentados en la información disponible; verificar compatibilidad antes de desplegar en entornos con memoria restringida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amazon/chronos-2
- Documentación: https://amazon-science.github.io/chronos-forecasting/latest/
- Guía de despliegue en SageMaker: https://amazon-science.github.io/chronos-forecasting/latest/chronos-2/deploy-to-aws/
- Informe técnico (arXiv:2510.15821): https://arxiv.org/abs/2510.15821v1
- Paper Chronos Benchmark II (arXiv:2403.07815): https://arxiv.org/abs/2403.07815
- Repositorio GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rápido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-2-quickstart.ipynb
- Blog de Amazon Science: https://www.amazon.science/blog/introducing-chronos-2-from-univariate-to-universal-forecasting
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Dataset Chronos Datasets: https://huggingface.co/datasets/autogluon/chronos_datasets
- Dataset GIFT-Eval Pretrain: https://huggingface.co/datasets/Salesforce/GiftEvalPretrain
- Sucesor recomendado: https://huggingface.co/amazon/chronos-3-base
