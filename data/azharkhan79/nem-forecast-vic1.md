# Azharkhan79/nem-forecast-vic1

## Resumen

`nem-forecast-vic1` es un conjunto de modelos LightGBM de regresión cuantílica (cuantiles 0,1 / 0,5 / 0,9) desarrollado por Azharkhan79 dentro del proyecto `nem-forecast`. Su tarea es predecir la demanda eléctrica operativa de la región `VIC1` (Victoria, Australia) en intervalos de media hora, con horizontes que van desde 30 minutos hasta 24 horas, devolviendo una mediana junto con un intervalo entre los percentiles 10 y 90. Se publica como parte del proyecto https://github.com/proxykhan/nem-forecast, que contiene el código de entrenamiento, evaluación y servicio.

No es un modelo de lenguaje: es un regresor tabular entrenado sobre datos públicos de AEMO NEMWeb (dispatch y archivo mensual de precios y demanda). Cada grupo de horizontes (1 | 2-3 | 4-6 | 7-12 | 13-24 | 25-48 medias horas) tiene su propio booster, y todas las características son calculables en el origen del pronóstico. Según su propia model card, su uso previsto es una demostración de sistema de forecasting de estilo productivo para análisis, no para bidding, trading ni despacho operativo.

Es relevante como ejemplo abierto y reproducible de un pipeline de predicción de series temporales con control de deriva de características, puerta de promoción entre versiones y backtest walk-forward documentado, todo con licencia MIT y pesos en formato de texto plano de LightGBM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gradient boosting sobre árboles (LightGBM) con regresión cuantílica en 0,1 / 0,5 / 0,9, un modelo por grupo de horizontes |
| Parámetros totales | No disponible (número de árboles y nodos no publicado en la información disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de horizontes de 1 a 48 medias horas (30 min a 24 h) |
| Tipos de cuantización | No disponible; los boosters se distribuyen en formato de texto plano de LightGBM (`group_*.txt`) |
| Idiomas soportados | No disponible (modelo numérico de series temporales, sin entrada/salida de texto) |
| Licencia | MIT |
| Formato de pesos | Boosters LightGBM en texto plano (`group_*.txt`) más `model.json` con metadatos, lista de características, grupos de horizontes y offsets de intervalo; nada serializado con pickle |

## Arquitectura y entrenamiento

El modelo es un conjunto de boosters LightGBM de regresión cuantílica, uno por grupo de horizontes: h1, h2-3, h4-6, h7-12, h13-24 y h25-48 medias horas. Cada grupo predice los cuantiles 0,1, 0,5 y 0,9 de la demanda operativa `TOTALDEMAND` de VIC1, con la mediana como pronóstico puntual y el intervalo p10-p90 como banda de incertidumbre. Las características son: `horizon`, `half_hour`, `day_of_week`, `month`, `is_public_holiday`, `demand_at_origin`, `same_slot_prev_day`, `same_slot_prev_week`, `same_slot_mean_4w`, `rolling_mean_24h`, `rolling_std_24h`, `rolling_mean_7d`; el pipeline verifica que todas sean computables en el origen del pronóstico.

Los datos de entrenamiento provienen de AEMO NEMWeb (dispatch y archivo mensual de precios y demanda), con el objetivo `TOTALDEMAND` a 5 minutos promediado a medias horas. El rango cubre desde 2023-10-01 00:30 hasta 2026-12-17 07:00 en hora de mercado AEMO (UTC+10). La salida solar en tejados no está incluida en la demanda operativa. La evaluación se hizo mediante backtest walk-forward del 2025-12-17 al 2026-12-17 en hora de mercado, con ventana expansiva, reentrenamiento cada 30 días y pronóstico desde cada origen de media hora. La versión publicada corresponde al release `20261217-0700-d57b167`, entrenada con el código del commit `d57b16734c37`.

## Capacidades

- Pronóstico de demanda eléctrica operativa de VIC1 en intervalos de media hora, de 30 minutos a 24 horas vista.
- Salida probabilística: mediana (p50) y banda de intervalo entre los percentiles 10 y 90.
- Uso de calendario y estacionalidad: hora del día en medias horas, día de la semana, mes y festivos públicos.
- Características de persistencia y memoria: demanda en el origen, mismo tramo del día anterior, mismo tramo de la semana anterior, media del mismo tramo en las últimas 4 semanas, medias y desviación típica móviles de 24 horas y 7 días.
- Entrenamiento por grupos de horizontes con modelos independientes, lo que permite ajustar el comportamiento por rango de horizonte.
- Validación estricta de leakage de características en cada fila del pipeline.
- No dispone de tool calling, agentes, capacidades de visión, audio ni procesamiento de texto libre.

## Casos de uso

- Análisis de demanda a corto plazo en Victoria: generar curvas de pronóstico para las próximas 24 horas a partir de la demanda en el origen y las referencias históricas, útil para cuadros de mando de un operador o investigador.
- Estudio de picos diarios: usar la mediana y la banda p10-p90 para identificar horas de mayor exigencia prevista en un día concreto, como ejercicio de análisis de sensibilidad.
- Evaluación de modelos de predicción: emplear `nem-forecast-vic1` como referencia (baseline entrenado) frente a nuevos modelos de series temporales sobre los mismos datos de AEMO, ya que el proyecto documenta un backtest walk-forward reproducible.
- Monitorización de deriva en producción: el pipeline incluye alertas de `feature_drift` y `prediction_volume`, por lo que sirve como ejemplo de cómo vigilar un modelo de demanda cuando cambia la forma de la curva por crecimiento de solar en tejados y baterías.
- Docencia y reproducción de metodología: el modelo es útil para explicar regresión cuantílica, grupos de horizonte y puerta de promoción entre versiones sobre datos públicos de mercado eléctrico.
- Análisis de días atípicos: medir cuánto se desvía la demanda real de la banda p10-p90 en festivos o episodios de calor, reconociendo las limitaciones de calibración del intervalo.

## Benchmarks y rendimiento

Backtest walk-forward del 2025-12-17 al 2026-12-17 (hora de mercado), con reentrenamiento cada 30 días. MAE en MW por horizonte:

| Modelo | 30 min | 1 h | 2 h | 3 h | 6 h | 12 h | 24 h | Todos |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| `lightgbm_quantile` | 102 | 161 | 246 | 289 | 361 | 376 | 398 | 358 |
| `persistence` | 169 | 321 | 596 | 825 | 1.177 | 1.006 | 503 | 970 |
| `same_weekday_mean_4w` | 507 | 507 | 507 | 507 | 507 | 507 | 507 | 507 |
| `seasonal_naive` | 504 | 504 | 504 | 504 | 504 | 504 | 503 | 503 |
| `weekly_seasonal_naive` | 599 | 599 | 599 | 599 | 599 | 599 | 598 | 599 |

Pinball loss, promedio de q10/q50/q90 en MW, por horizonte:

| Modelo | 30 min | 1 h | 2 h | 3 h | 6 h | 12 h | 24 h | Todos |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| `lightgbm_quantile` | 36 | 54 | 81 | 94 | 118 | 123 | 129 | 116,7 |
| `persistence` | 53 | 101 | 185 | 254 | 358 | 309 | 178 | 299,6 |
| `same_weekday_mean_4w` | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180,0 |
| `seasonal_naive` | 178 | 178 | 178 | 178 | 178 | 178 | 178 | 178,3 |
| `weekly_seasonal_naive` | 212 | 212 | 212 | 212 | 212 | 212 | 212 | 212,0 |

Puerta de promoción frente a la versión anterior `20261124-0930-ef4fae5`, holdout del 2026-12-03 07:00 al 2026-12-17 07:00 (hora de mercado), MAE en MW:

| Horizontes | Pronósticos | Este modelo | 20261124-0930-ef4fae5 | Cambio |
|---|--:|--:|--:|--:|
| h1 | 672 | 93,2 | 96,6 | -3,6 % |
| h2-3 | 1.341 | 180,1 | 184,7 | -2,5 % |
| h4-6 | 2.004 | 283,6 | 285,5 | -0,7 % |
| h7-12 | 3.981 | 375,5 | 384,1 | -2,2 % |
| h13-24 | 7.854 | 412,6 | 422,6 | -2,4 % |
| h25-48 | 15.276 | 445,4 | 456,5 | -2,4 % |

Rendimiento por franja horaria recogido en la model card: 598 MW de MAE en el tramo de día `10-16 solar trough`, frente a 175 MW en el tramo `00-06 overnight`. No se han publicado resultados de MMLU, HumanEval ni GSM8K porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM en GPU: no aplica. Al ser LightGBM en formato de texto plano, la inferencia se ejecuta en CPU y no requiere GPU.
- GPU: no se necesita ninguna; NVIDIA A100, H100 o RTX 4090 no aportan ventaja significativa en un modelo de árboles de este tipo.
- Memoria en CPU: no disponible la cifra exacta de RAM; dependerá del número de árboles por grupo y de la longitud del lote a puntuar.
- Despliegue: carga mediante el paquete del proyecto (`pip install git+https://github.com/proxykhan/nem-forecast`) y `nem_forecast.models.catalog.load_model`, tras descargar el snapshot con `huggingface_hub`. No se indica integración con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Ámbito | MAE global (MW) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nem-forecast-vic1` (este modelo) | LightGBM cuantílico | Demanda VIC1, 30 min a 24 h | 358 (backtest propio) | MIT | Hugging Face, release `20261217-0700-d57b167` |
| `persistence` (baseline incluido) | Persistencia | Demanda VIC1, mismo backtest | 970 | No aplica | Implementado en el proyecto |
| `seasonal_naive` (baseline incluido) | Naive estacional | Demanda VIC1, mismo backtest | 503 | No aplica | Implementado en el proyecto |
| `same_weekday_mean_4w` (baseline incluido) | Media móvil estacional | Demanda VIC1, mismo backtest | 507 | No aplica | Implementado en el proyecto |

No se han identificado en la información disponible otros modelos públicos directamente comparables al mismo nivel de detalle. Los baselines anteriores son los comparadores documentados por el propio autor, evaluados sobre la misma ventana de backtest y los mismos orígenes de pronóstico.

## Limitaciones y advertencias

- No incluye variables meteorológicas: el error más alto aparece en el tramo de día (598 MW de MAE frente a 175 MW por la noche), y la demanda depende de temperatura y nubosidad que el modelo no ve.
- Calibración del intervalo: en el backtest el intervalo p10-p90 cubrió el 68,5 % de la demanda real frente al 80 % nominal, así que la banda es demasiado estrecha; los percentiles 10 y 90 deben tratarse como cotas optimistas y no calibradas.
- Costuras entre grupos de horizontes: al haber un modelo por grupo (1 | 2-3 | 4-6 | 7-12 | 13-24 | 25-48 medias horas), el error puede dar un salto leve en los traspasos entre grupos.
- Días raros: Victoria tiene unos 13 festivos anuales, por lo que el comportamiento en festivos se apoya en pocos ejemplos; eventos como olas de calor, tormentas o intervenciones de mercado tienen aún menos casos de entrenamiento.
- Cambio estructural: el crecimiento de la solar en tejados y de las baterías modifica la curva de demanda; el modelo refleja su ventana de entrenamiento y necesita reentrenamiento periódico. El proyecto monitoriza error en directo y deriva por este motivo.
- Datos revisados: AEMO revisa valores publicados, y el modelo aprendió de los valores tal como estaban en el momento del entrenamiento.
- Uso previsto restringido: el autor indica explícitamente que es una demostración de portfolio y que no debe usarse para bidding de mercado, trading ni decisiones de despacho operativo; no está validado para ninguna región distinta de VIC1.
- Licencia MIT: permite uso comercial y modificación sin restricciones destacadas en la información disponible, pero la responsabilidad sobre resultados operativos recae en el usuario.
- Carga obligatoria a través del paquete del proyecto: el formato de texto plano y `model.json` exigen `nem_forecast.models.catalog.load_model`, no se cargan con una llamada estándar de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Azharkhan79/nem-forecast-vic1
- Repositorio del proyecto: https://github.com/proxykhan/nem-forecast
- Código en el commit de entrenamiento: https://github.com/proxykhan/nem-forecast/tree/d57b16734c37d9218d55c2d53eb66e96c73dd6d4
- Sección de características y backtesting: https://github.com/proxykhan/nem-forecast#features-and-backtesting
- Fuente de datos AEMO NEMWeb: https://www.aemo.com.au/energy-systems/electricity/national-electricity-market-nem/data-nem/market-data-nemweb
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
