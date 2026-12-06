# funara/ts-ara

## Resumen

ts-ara es una distribución de pesos y runtime de inferencia para pronóstico probabilístico de series temporales, derivada del modelo fundacional `theforecastingcompany/t0-gamma` mediante cuantización. Desarrollado por el usuario funara bajo licencia Apache-2.0, empaqueta el modelo base (~256 millones de parámetros, 21 cuantiles nativos entre 0.01 y 0.99) en formato ONNX listo para ejecución sin PyTorch, tanto en CPU como en CUDA.

El modelo resuelve el problema del pronóstico zero-shot de series temporales univariantes y multivariantes, incluyendo soporte para covariables pasadas y covariables futuras conocidas, lo que lo hace útil en escenarios como previsión de demanda, precios de energía o generación renovable. Su relevancia actual radica en que reduce a la mitad el peso de los pesos originales (488 MB frente a 975 MB) manteniendo la precisión del modelo completo, y ofrece una variante INT8 de 257 MB para despliegue en entornos con poca memoria.

La propuesta incluye además una caja de herramientas de producción con soporte para DataFrames de pandas, polars y pyarrow, alineamiento de calendario, protección de covariables y calibración conformal adaptativa en NumPy puro. El repositorio tiene 83 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para series temporales (modelo base t0-gamma); distribución en ONNX |
| Parametros totales | 255.614.293 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 horas de contexto (según el ejemplo de la model card) |
| Tipos de cuantizacion | ONNX FP16 (ts-ara), ONNX Mixed INT8 (ts-ara-small), PyTorch FP32 (maestro) |
| Idiomas soportados | No disponible (modelo de series temporales, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (maestro PyTorch), ONNX (FP16 e INT8) |

## Arquitectura y entrenamiento

El modelo base `t0-gamma` es un transformer fundacional para series temporales con aproximadamente 256 millones de parámetros, diseñado para pronóstico probabilístico mediante 21 cuantiles nativos en el rango 0.01–0.99. ts-ara no modifica los pesos preentrenados: los exporta a grafos ONNX trazados limpiamente, preservando la precisión del modelo original mientras elimina la dependencia del runtime de PyTorch.

La distribución incluye dos niveles de artefacto: `ts-ara` en ONNX FP16 (488 MB, latencia p50 de 178,6 ms en CPU, RAM pico de 1731,2 MB) y `ts-ara-small` en ONNX Mixed INT8 (256,9 MB, latencia p50 de 91,8 ms, RAM pico de 542,0 MB). El maestro en PyTorch FP32 pesa 975,1 MB y presenta una latencia p50 de 256,3 ms con 2201,8 MB de RAM pico. La model card no detalla la composición del dataset de entrenamiento ni si hubo RLHF o DPO; se citan varios papers en los tags (arXiv:2609.24559, 1905.03222, 2106.00170, 2208.08401, 2211.10438, 2509.26468) sin especificar su rol.

La innovación técnica principal es el empaquetado como runtime libre de PyTorch con soporte nativo de DataFrames vía narwhals, junto con un calibrador conformal adaptativo (CQR + ACI + DtACI) implementado en NumPy puro que mantiene la cobertura empírica de los intervalos bajo cambios de distribución y rollouts largos.

## Capacidades

- Pronóstico probabilístico zero-shot de series temporales univariantes y multivariantes.
- Generación de 21 cuantiles nativos (0.01–0.99) por paso de pronóstico.
- Soporte de covariables pasadas (`past_covariate_cols`) y covariables futuras conocidas (`covariate_cols`).
- Procesamiento de paneles de datos en pandas, polars y pyarrow mediante narwhals.
- Alineamiento periódico de calendario opcional (`add_calendar_features`) con señales sin/cos deterministas.
- Protección de covariables (`guard_covariates=True`) para filtrar drivers exógenos ruidosos o no informativos.
- Calibración conformal adaptativa post-hoc (CQR + ACI + DtACI) con feedback diferido multi-horizonte.
- Ejecución en CPU y CUDA sin runtime de PyTorch.
- Batching con agrupación por longitud irregular (ragged length-bucketed batching).
- No dispone de tool calling, capacidades de agente ni procesamiento de lenguaje natural.

## Casos de uso

- Previsión de precios de energía: el modelo puede pronosticar series como `epf_de` a 168 horas con intervalos de predicción del 80% y contexto de 512 horas, adecuado para mercados eléctricos donde la incertidumbre debe cuantificarse.
- Pronóstico de generación solar: con covariables meteorológicas futuras conocidas (`solar_with_weather_1H`), el modelo genera distribuciones predictivas útiles para planificación de despacho y gestión de red.
- Planificación de demanda minorista: usando `predict_df` con paneles multivariantes y `group_ids`, se pueden pronosticar miles de SKUs simultáneamente con covariables de calendario y promociones.
- Despliegue en edge o entornos con poca memoria: la variante `ts-ara-small` (257 MB, 542 MB de RAM pico) permite inferencia en CPUs de bajo consumo sin GPU, con latencia p50 de 91,8 ms.
- Monitorización industrial: series de sensores multivariantes con covariables pasadas pueden procesarse en lotes con agrupación por longitud para detectar desviaciones con intervalos calibrados.
- Investigación en pronóstico probabilístico: la calibración conformal (DtACI) y las métricas SQL/MASE facilitan la evaluación reproducible frente a otros modelos fundacionales en `fev-bench`.
- Integración en pipelines de datos: el soporte de pandas, polars y pyarrow permite insertar el modelo en flujos ETL existentes sin conversiones manuales.

## Benchmarks y rendimiento

Resultados en `fev-bench` (mini, 20 tareas oficiales), métrica SQL (Scaled Quantile Loss) y MASE:

| Modelo | SQL Skill Score ↑ | MASE Skill Score ↑ | SQL Win Rate ↑ |
|---|---|---|---|
| Timestral-209M | 0.5619 | 0.4625 | 72.5% |
| timesfm-3 | 0.5496 | 0.4517 | 61.9% |
| t0-gamma | 0.5460 | 0.4452 | 68.8% |
| ts-ara | 0.5 (dato truncado en la información disponible) | No disponible | No disponible |

El dato de ts-ara en la tabla aparece truncado en la model card proporcionada; no se dispone del valor completo de SQL Skill Score, MASE Skill Score ni SQL Win Rate para ts-ara.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 1731,2 MB de RAM pico para `ts-ara` (FP16) y 542,0 MB para `ts-ara-small` (INT8) en CPU.
- GPU recomendadas: compatible con CUDA; la model card no especifica modelos concretos de GPU (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, dado el tamaño reducido (488 MB FP16 / 257 MB INT8), aunque no se detallan modelos concretos.
- Opciones de despliegue: ONNX Runtime (CPU y CUDA), paquete Python `ts-ara` con extra `[onnx,dataframe]`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: p50 de 178,6 ms (ts-ara FP16 en CPU), 91,8 ms (ts-ara-small INT8 en CPU) y 256,3 ms (maestro PyTorch FP32 en CPU). No se proporcionan datos de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SQL Skill Score | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ts-ara | 255,6 M | 512 h (según ejemplo) | No disponible (truncado) | Apache-2.0 | Hugging Face (funara/ts-ara) |
| t0-gamma | ~256 M | No disponible | 0.5460 | No disponible en la información | Hugging Face (theforecastingcompany/t0-gamma) |
| Timestral-209M | 209 M | No disponible | 0.5619 | No disponible | No disponible |
| timesfm-3 | No disponible | No disponible | 0.5496 | No disponible | No disponible |

ts-ara se posiciona como una distribución cuantizada de t0-gamma con menor huella de memoria y runtime sin PyTorch, mientras que Timestral-209M y timesfm-3 son alternativas con puntuaciones SQL ligeramente superiores en `fev-bench`, aunque se desconoce su licencia y disponibilidad a partir de la información proporcionada.

## Limitaciones y advertencias

- El dato de rendimiento de ts-ara en `fev-bench` está truncado en la información disponible, por lo que no puede confirmarse su posición exacta frente a los competidores.
- No se detalla la composición del dataset de entrenamiento ni posibles sesgos del modelo base t0-gamma.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de pronósticos mal calibrados fuera de la distribución de entrenamiento; la calibración conformal mitiga parcialmente este riesgo.
- El contexto está limitado a 512 horas según el ejemplo de la model card; no se especifica si admite ventanas mayores.
- No soporta idiomas ni tareas de lenguaje natural; su ámbito es exclusivamente series temporales.
- La licencia Apache-2.0 permite uso comercial, pero se desconoce la licencia del modelo base t0-gamma, lo que podría introducir restricciones adicionales.
- La latencia y el uso de memoria se han medido en CPU; el rendimiento en CUDA no se cuantifica en la información disponible.
- El paquete descarga pesos automáticamente en el primer uso, lo que requiere conectividad o configuración de `exports_dir` para entornos aislados.

## Enlaces

- Hugging Face: https://huggingface.co/funara/ts-ara
- Modelo base: https://huggingface.co/theforecastingcompany/t0-gamma
- Papers citados en tags: arXiv:2609.24559, arXiv:1905.03222, arXiv:2106.00170, arXiv:2208.08401, arXiv:2211.10438, arXiv:2509.26468
- Métrica SQL (AutoGluon): https://auto.gluon.ai/dev/tutorials/timeseries/forecasting-metrics.html#autogluon.timeseries.metrics.SQL
