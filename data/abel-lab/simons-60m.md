# abel-lab/Simons-60M

## Resumen

Simons-60M es un modelo fundacional de series temporales desarrollado por Abel AI Lab, disenado especificamente para pronostico probabilistico. Con 60,3 millones de parametros, aborda el problema de la prediccion de series temporales univariantes y multivariantes con covariables de futuro conocido, un escenario comun en demanda energetica, ventas o planificacion de capacidad donde se dispone de informacion exogena sobre el horizonte de prediccion.

El modelo emplea una arquitectura de transformer causal que opera sobre parches de 32 pasos temporales, seguida de una capa de atencion entre las variables de una serie. Soporta hasta 16.384 pasos de historia y genera 9 cuantiles (0,1 a 0,9), lo que lo posiciona como una alternativa ligera y abierta frente a modelos fundacionales de series temporales de mayor tamano. Su licencia OpenMDW-1.1 y su integracion con librerias como GluonTS y TimeCopilot facilitan su adopcion en pipelines de produccion.

Es relevante ahora porque los modelos fundacionales de series temporales estan consolidandose como sustitutos de los metodos estadisticos clasicos en entornos con muchas series heterogeneas, y Simons-60M ofrece un equilibrio entre tamano reducido (0,2 GB de pesos), capacidades multivariantes con covariables y resultados competitivos en los leaderboards publicos GIFT-Eval, fev-bench y TIME.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal sobre parches de 32 pasos + capa de atencion entre variables; 8 capas, anchura 704, 11 cabezas |
| Parametros totales | 60.319.008 (60,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 16.384 pasos temporales de historia; 512 pasos por forward pass, horizontes mayores por bloques |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales, no linguistico) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (libreria `simons`, PyTorch) |

## Arquitectura y entrenamiento

El modelo es un transformer causal que tokeniza la serie temporal en parches de 32 pasos temporales y aplica 8 capas de atencion con anchura 704 y 11 cabezas. Tras el procesamiento temporal, una capa de atencion adicional opera sobre las variables (variates) de la serie, permitiendo modelar dependencias multivariantes. Acepta hasta 32 variables y hasta 16 covariables de futuro conocido por serie, tanto numericas como categoricas, usando NaN para marcar valores ausentes; las covariables solo pasadas se aceptan y se descartan.

El entrenamiento consta de cuatro etapas, desde preentrenamiento sintetico hasta post-entrenamiento sobre datos reales. Los pesos publicados son la media uniforme de las dos continuaciones finales (model soups). El corte de conocimiento de los datos reales de entrenamiento es octubre de 2026, con la mayoria de datasets terminando antes. El dataset de preentrenamiento es abel-lab/Simons-Pretrain, y el modelo se construye sobre el proyecto nanoTSFM.

## Capacidades

- Pronostico probabilistico: genera 9 cuantiles (0,1, 0,2, ..., 0,9) por paso temporal, permitiendo intervalos de prediccion y metricas como CRPS.
- Series univariantes y multivariantes: hasta 32 variables por serie con atencion entre variates.
- Covariables de futuro conocido: hasta 16 por serie, numericas o categoricas, utiles para calendarios, precios o promociones.
- Manejo de valores ausentes mediante NaN.
- Contexto largo: hasta 16.384 pasos de historia, con generacion por bloques de 512 pasos para horizontes largos.
- Pronostico multi-paso: horizontes superiores a 512 pasos mediante decodificacion por bloques.
- Integracion con ecosistema: paquete `simons` (PyPI `simons-forecasting`), GluonTS (`SimonsPredictor`) y TimeCopilot (`FoundationForecast`).
- Inferencia en CPU o GPU con PyTorch.

## Casos de uso

- Prevision de demanda energetica: el modelo puede incorporar covariables de futuro conocido como temperatura prevista o calendario laboral para generar cuantiles de carga horaria con horizontes de varios dias, gracias a su contexto de hasta 16.384 pasos.
- Planificacion de ventas y stock: con series multivariantes de hasta 32 productos por tienda y covariables de promociones conocidas, Simons-60M produce distribuciones de demanda que alimentan politicas de reposicion con niveles de servicio cuantificados.
- Gestion de capacidad en cloud o telecomunicaciones: pronostico de metricas de utilizacion con intervalos de confianza para dimensionar recursos y disparar autoescalado segun percentiles altos (por ejemplo, cuantil 0,9).
- Prediccion de trafico y movilidad: series multivariantes por sensor con covariables de calendario y meteorologia prevista, generando cuantiles para enrutamiento robusto y estimacion de tiempos de llegada.
- Planificacion financiera y tesoreria: prevision de flujos de caja diarios con intervalos de prediccion para escenarios de stress, aprovechando el tratamiento de valores ausentes y la capacidad multivariante.
- Monitorizacion industrial y mantenimiento predictivo: pronostico de sensores de planta con covariables de regimen de operacion conocidas, usando los cuantiles para detectar desviaciones anomalas respecto al rango esperado.
- Investigacion en series temporales: modelo ligero (60 M parametros, 0,2 GB) para experimentacion en CPU o GPU consumer dentro de benchmarks como GIFT-Eval o fev-bench.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Valor | Fuente |
|---|---|---|---|
| GIFT-Eval | MASE (relativo a Seasonal Naive) | 0,6812 | GIFT-Eval leaderboard |
| GIFT-Eval | CRPS (relativo a Seasonal Naive) | 0,4654 | GIFT-Eval leaderboard |
| fev-bench | SQL skill score (%, relativo a Seasonal Naive) | 47,59 | fev-bench leaderboard |
| fev-bench | MASE skill score (%, relativo a Seasonal Naive) | 36,26 | fev-bench leaderboard |
| TIME | MASE (relativo a Seasonal Naive) | 0,6427 | TIME leaderboard |
| TIME | CRPS (relativo a Seasonal Naive) | 0,5394 | TIME leaderboard |

Valores de MASE y CRPS inferiores a 1 indican mejora sobre el baseline Seasonal Naive. En fev-bench, los skill scores positivos (47,59 % en SQL y 36,26 % en MASE) indican la mejora porcentual frente al mismo baseline.

## Requisitos de hardware

- VRAM estimada para inferencia: con 60,3 M parametros, los pesos en fp32 ocupan aproximadamente 0,24 GB; en fp16, unos 0,12 GB. La memoria adicional depende del tamano de lote y de la longitud de contexto (hasta 16.384 pasos), que es el factor dominante.
- GPU recomendadas: cualquier GPU con suficiente memoria para el contexto utilizado; una RTX 4090, A100 o H100 permiten lotes grandes y contextos maximos. Para contextos cortos, una GPU consumer de gama media es suficiente.
- Cabe en GPU consumer: si, con margen amplio; tambien puede ejecutarse en CPU para cargas por lotes.
- Opciones de despliegue: paquete `simons` (PyTorch), GluonTS (`SimonsPredictor`), TimeCopilot (`FoundationForecast`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de parametros, contexto o licencia de modelos comparables de series temporales (por ejemplo, otros modelos fundacionales del leaderboard GIFT-Eval), por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, Simons-60M se posiciona en el segmento de modelos fundacionales ligeros (decenas de millones de parametros) con soporte multivariante y covariables, frente a alternativas de mayor tamano que suelen requerir mas recursos de inferencia.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- El corte de conocimiento de los datos reales de entrenamiento es octubre de 2026; series con cambios estructurales posteriores pueden degradar el rendimiento.
- El modelo no es linguistico: no procesa texto ni idiomas; las etiquetas de idioma no aplican.
- La generacion por bloques de 512 pasos para horizontes largos puede acumular error en predicciones muy extensas.
- Limite de 32 variables y 16 covariables de futuro conocido por serie; series mas anchas requieren agrupacion o modelos alternativos.
- Riesgo de alucinacion en el sentido de predicciones mal calibradas fuera de la distribucion de entrenamiento; conviene validar los cuantiles en datos propios antes de usarlos en produccion.
- La licencia OpenMDW-1.1 debe revisarse para uso comercial; el codigo del paquete es Apache-2.0, pero la licencia de los pesos es distinta.
- No se documentan sesgos especificos; al ser un modelo numerico, los sesgos relevantes serian los presentes en los datasets de entrenamiento (abel-lab/Simons-Pretrain).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abel-lab/Simons-60M
- Dataset de preentrenamiento: https://huggingface.co/datasets/abel-lab/Simons-Pretrain
- Repositorio GitHub: https://github.com/Abel-ai-lab/Simons
- Paquete PyPI: https://pypi.org/project/simons-forecasting/
- Blog de lanzamiento: https://abel.ai/research/introducing-simons/
- Proyecto base nanoTSFM: https://github.com/Abel-ai-lab/nanoTSFM
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-bench
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
- Integracion GluonTS (guia): https://github.com/Abel-ai-lab/Simons/blob/main/docs/GETTING_STARTED.md#options
- Integracion TimeCopilot: https://github.com/TimeCopilot/foundationforecast
