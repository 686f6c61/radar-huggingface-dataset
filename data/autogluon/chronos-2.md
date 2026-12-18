# autogluon/chronos-2

## Resumen

Chronos-2 es un modelo fundacional de series temporales de 120 millones de parámetros desarrollado por Amazon Science y distribuido a través del ecosistema AutoGluon. Se trata de un modelo encoder-only inspirado en la arquitectura del encoder de T5, diseñado para realizar pronósticos zero-shot sin necesidad de entrenamiento específico por dominio. Su principal novedad es que unifica en una sola arquitectura tareas de forecasting univariante, multivariante y con covariables (pasadas y futuras), algo que sus predecesores Chronos y Chronos-Bolt no cubrían de forma nativa.

El modelo produce pronósticos cuantílicos multi-paso y emplea un mecanismo de atención por grupos para el aprendizaje en contexto entre series relacionadas y covariables. Según la documentación del autor, alcanza precisión zero-shot de referencia entre los modelos públicos en los benchmarks fev-bench, GIFT-Eval y Chronos Benchmark II, y destaca por su eficiencia: más de 300 pronósticos de series por segundo en una única GPU A10G, con soporte tanto de inferencia en GPU como en CPU.

Es relevante ahora porque consolida el cambio de los modelos de forecasting de univariante a "universal" (multivariante + covariables) con una ventana de contexto de 8192 pasos y un horizonte de predicción de hasta 1024 pasos, muy superiores a los de Chronos-Bolt (2048/64) y Chronos original (512/64). No obstante, el propio autor recomienda migrar a Chronos-3 (amazon/chronos-3-base), publicado en diciembre de 2026, por ser más preciso, eficiente y con contexto más largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only inspirado en T5, con atención por grupos |
| Parametros totales | 119.477.664 (~120 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 pasos |
| Longitud maxima de prediccion | 1024 pasos |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo ocupa 0,5 GB) |
| Idiomas soportados | No aplica (modelo numerico de series temporales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Chronos-2 es un transformer encoder-only de ~120 M de parámetros inspirado en el encoder de T5. A diferencia de los modelos de lenguaje, opera sobre tokens de series temporales y genera pronósticos multi-paso con niveles cuantílicos (por ejemplo, cuantiles 0,1, 0,5 y 0,9) para ofrecer incertidumbre calibrada. La innovación clave es un mecanismo de atención por grupos que permite el aprendizaje en contexto (in-context learning) entre múltiples series relacionadas y sus covariables dentro de una misma ventana, lo que habilita el cross-learning entre ítems y el tratamiento nativo de variables exógenas pasadas y futuras, tanto reales como categóricas.

El entrenamiento combina datos reales y sintéticos a gran escala: un subconjunto de Chronos Datasets (excluyendo las porciones de test que solapan con GIFT-Eval), un subconjunto de GIFT-Eval Pretrain y datos sintéticos univariantes y multivariantes. La model card no detalla el número exacto de tokens ni si se emplearon técnicas de RLHF o DPO, remitiendo al informe técnico (arXiv:2510.15821) para más detalles. El modelo está pensado para uso zero-shot, es decir, sin fine-tuning específico por serie.

## Capacidades

- Forecasting univariante zero-shot con pronósticos cuantílicos multi-paso.
- Forecasting multivariante nativo dentro de una sola arquitectura.
- Cross-learning entre múltiples series relacionadas (aprendizaje en contexto).
- Covariables pasadas reales y categóricas (past-only covariates).
- Covariables futuras conocidas reales y categóricas (known future covariates).
- Ventana de contexto de hasta 8192 pasos y horizonte de predicción de hasta 1024 pasos.
- Inferencia tanto en GPU como en CPU.
- API de alto nivel basada en pandas (`predict_df`) mediante el paquete `chronos-forecasting>=2.0`.
- Despliegue gestionado en Amazon SageMaker vía JumpStart.
- No soporta generación de texto, visión, audio, tool calling ni razonamiento multi-paso en el sentido de los LLM: es un modelo puramente numérico de series temporales.

## Casos de uso

- Pronóstico de demanda energética: el modelo puede predecir el consumo eléctrico a 24 horas usando el histórico de la serie y covariables futuras conocidas (temperatura prevista, calendario laboral, festivos) gracias a su soporte nativo de covariables futuras y su contexto de 8192 pasos.
- Predicción de precios de electricidad: el ejemplo oficial de la model card carga un dataset de precios de electricidad y genera pronósticos con cuantiles 0,1/0,5/0,9 para 24 pasos, integrando covariables pasadas y futuras; útil para trading y gestión de carteras energéticas.
- Planificación de inventario y cadena de suministro: con cross-learning entre SKUs relacionados y covariables como promociones o festivos, el modelo produce pronósticos probabilísticos que alimentan políticas de reposición y buffers de seguridad.
- Monitorización de infraestructura y capacidad: forecasting multivariante de métricas de CPU, memoria y tráfico de red por servicio, aprovechando la atención por grupos para compartir información entre series correlacionadas.
- Predicción financiera y de riesgo: pronóstico de series de tipos de interés, volatilidad o flujos de caja con cuantiles para construir intervalos de confianza y escenarios de estrés.
- Detección temprana de anomalías en series industriales: comparar los valores observados con los pronósticos cuantílicos del modelo; desviaciones fuera de la banda predicha señalan comportamiento anómalo.
- Despliegue en producción en AWS: mediante SageMaker JumpStart (`pytorch-forecasting-chronos-2` en instancias `ml.g5.2xlarge`) se expone un endpoint JSON que acepta series y parámetros de predicción, adecuado para pipelines de forecasting gestionados.
- Evaluación comparativa de modelos de forecasting: usar el paquete `chronos-forecasting` para reproducir resultados en fev-bench y GIFT-Eval y comparar con Chronos-Bolt o Chronos original.

## Benchmarks y rendimiento

La model card afirma que Chronos-2 alcanza precisión zero-shot de referencia entre los modelos públicos en fev-bench, GIFT-Eval y Chronos Benchmark II, pero no incluye tablas con cifras numéricas concretas en la información proporcionada.

No se han publicado resultados de benchmarks numéricos en la información disponible. Para cifras detalladas, consultar el informe técnico (arXiv:2510.15821) y los leaderboards enlazados.

Dato de rendimiento sí disponible: más de 300 pronósticos de series por segundo en una única GPU A10G.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~120 M de parámetros y el repositorio ocupa 0,5 GB; en FP32 serían ~0,5 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o más de VRAM. No se publican cifras exactas de VRAM en la información disponible.
- GPU recomendadas: A10G (rendimiento de referencia declarado, >300 pronósticos/s), y por tamaño, cualquier GPU moderna (RTX 3060/4090, L4, A100, H100) es sobrada.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~2-4 GB de VRAM; también funciona en CPU.
- Opciones de despliegue: paquete `chronos-forecasting>=2.0` (API pandas `Chronos2Pipeline`), Amazon SageMaker JumpStart (`pytorch-forecasting-chronos-2`), y despliegue en instancias `ml.g5.2xlarge` como ejemplo oficial. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a este tipo de modelo).
- Latencia y throughput estimados: >300 forecasts de series por segundo en una A10G; latencia por serie no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto max. | Prediccion max. | Multivariante | Covariables | Licencia |
|---|---|---|---|---|---|---|
| Chronos-2 | ~120 M | 8192 | 1024 | Si (nativo) | Si (pasadas y futuras, nativo) | Apache 2.0 |
| Chronos-Bolt | No disponible | 2048 | 64 | No | Parcial (via regresores externos) | Apache 2.0 |
| Chronos (original) | No disponible | 512 | 64 | No | Parcial (via regresores externos) | Apache 2.0 |
| Chronos-3 (amazon/chronos-3-base) | No disponible | Mayor que Chronos-2 (segun autor) | No disponible | No disponible | Si, con condicionamiento opcional en texto | No disponible en la informacion |

Chronos-2 supone un salto claro frente a Chronos-Bolt y Chronos en contexto (8192 frente a 2048 y 512), horizonte de predicción (1024 frente a 64) y soporte nativo de multivariante y covariables. El propio autor recomienda migrar a Chronos-3, publicado en diciembre de 2026, por su mayor precisión, eficiencia y contexto más largo.

## Limitaciones y advertencias

- Modelo especializado en series temporales: no es un LLM y no soporta generación de texto, visión, audio, tool calling ni razonamiento multi-paso.
- Riesgo de alucinación en el sentido de pronósticos mal calibrados: aunque produce cuantiles, la precisión zero-shot puede degradarse en dominios muy alejados de la distribución de entrenamiento (series con estacionalidades atípicas, cambios de régimen o datos escasos).
- La model card no detalla sesgos ni composición exacta del dataset de entrenamiento; el informe técnico es la referencia para evaluar cobertura y posibles sesgos.
- Limitaciones de contexto: la ventana máxima es de 8192 pasos; series más largas requieren truncado o agregación, lo que puede perder información de largo plazo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones conocidas adicionales en la información disponible.
- Caveat importante para producción: el autor recomienda usar Chronos-3 en lugar de Chronos-2 por ser más preciso y eficiente; Chronos-2 se mantiene como versión estable pero no es la recomendación actual.
- El paquete de inferencia requiere `chronos-forecasting>=2.0`; versiones anteriores no son compatibles con la API `Chronos2Pipeline`.
- El despliegue en SageMaker requiere `sagemaker<3` según la documentación oficial.

## Enlaces

- Hugging Face: https://huggingface.co/autogluon/chronos-2
- Documentación: https://amazon-science.github.io/chronos-forecasting/latest/
- Informe técnico: https://arxiv.org/abs/2510.15821
- Paper de Chronos Benchmark II: https://arxiv.org/abs/2403.07815
- GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de ejemplo: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-2-quickstart.ipynb
- Blog de Amazon Science: https://www.amazon.science/blog/introducing-chronos-2-from-univariate-to-universal-forecasting
- Guia de despliegue en AWS: https://amazon-science.github.io/chronos-forecasting/latest/chronos-2/deploy-to-aws/
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Dataset Chronos Datasets: https://huggingface.co/datasets/autogluon/chronos_datasets
- Dataset GIFT-Eval Pretrain: https://huggingface.co/datasets/Salesforce/GiftEvalPretrain
- Version recomendada (Chronos-3): https://huggingface.co/amazon/chronos-3-base
