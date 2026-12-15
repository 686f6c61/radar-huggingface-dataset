# Azharkhan79/nem-forecast-vic1

## Resumen

`nem-forecast-vic1` es un modelo de predicción de series temporales basado en LightGBM con regresión cuantílica (cuantiles 0,1 / 0,5 / 0,9) desarrollado por el usuario Azharkhan79. Predice la demanda eléctrica operativa de la región `VIC1` (Victoria, Australia) en el mercado NEM gestionado por AEMO, con horizontes que van desde 30 minutos hasta 24 horas vista, ofreciendo una mediana junto con un intervalo del percentil 10 al 90.

No es un modelo de lenguaje ni una red neuronal profunda: se trata de un conjunto de boosters de árboles Gradient Boosting (uno por grupo de horizontes) entrenados sobre datos públicos de AEMO NEMWeb. Su relevancia radica en que ejemplifica un sistema de forecasting de producción completo, con backtesting walk-forward, puerta de promoción entre versiones y monitorización de deriva, publicado como demostración de portafolio.

El modelo se distribuye en formato de texto plano de LightGBM (sin pickles), acompañado de un `model.json` con metadatos, lista de características y offsets de intervalo. La carga y la construcción de características requieren el paquete del proyecto `nem-forecast`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient Boosting de árboles (LightGBM) con regresión cuantílica, un booster por grupo de horizontes |
| Parametros totales | No disponible (no se reporta número de árboles ni nodos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de características basada en rezagos de hasta 7 días |
| Tipos de cuantizacion | No aplica (modelos de árboles en texto plano) |
| Idiomas soportados | No disponible (modelo numérico, sin componente lingüístico) |
| Licencia | MIT |
| Formato de pesos | Boosters LightGBM en texto plano (`group_*.txt`) más `model.json` con metadatos |

## Arquitectura y entrenamiento

El modelo emplea regresión cuantílica con LightGBM para estimar los cuantiles 0,1, 0,5 y 0,9 de la demanda operativa de VIC1 (`TOTALDEMAND`). Se entrena un modelo independiente por cada grupo de horizontes: 1 | 2-3 | 4-6 | 7-12 | 13-24 | 25-48 medios horas. Las características son todas computables en el origen del pronóstico: `horizon`, `half_hour`, `day_of_week`, `month`, `is_public_holiday`, `demand_at_origin`, `same_slot_prev_day`, `same_slot_prev_week`, `same_slot_mean_4w`, `rolling_mean_24h`, `rolling_std_24h` y `rolling_mean_7d`.

Los datos provienen de AEMO NEMWeb (despacho y archivo mensual de precio y demanda), con valores de 5 minutos promediados a medias horas, cubriendo desde el 1 de octubre de 2023 a las 00:30 hasta el 24 de noviembre de 2026 a las 09:30 (hora de mercado AEMO, UTC+10). La evaluación se realizó con un backtest walk-forward sobre el periodo 2025-11-24 a 2026-11-24, con ventana expansiva y reentrenamiento cada 30 días, generando un pronóstico desde cada origen de media hora. La versión publicada corresponde al release `20261124-0930-ef4fae5`, entrenada con el código del commit `ef4fae5d7a09`.

## Capacidades

- Predicción de demanda eléctrica operativa de VIC1 con horizontes de 30 minutos a 24 horas.
- Estimación puntual (mediana, cuantil 0,5) y por intervalos (cuantiles 0,1 y 0,9).
- Generación de pronósticos desde cada origen de media hora (48 horizontes distintos).
- Manejo de estacionalidad diaria, semanal y mensual mediante características de calendario y rezagos.
- Incorporación de festivos públicos australianos mediante la característica `is_public_holiday`.
- Backtesting walk-forward reproducible y monitorización de deriva integrada en el flujo del proyecto.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Análisis de demanda eléctrica a corto plazo: el modelo permite generar pronósticos de demanda operativa de VIC1 con horizontes de 30 minutos a 24 horas, útil para estudios de mercado y validación de metodologías de forecasting.
- Demostración de pipelines de producción: el flujo incluye backtesting walk-forward, reentrenamiento periódico y puerta de promoción entre versiones, por lo que sirve como referencia para diseñar sistemas de forecasting con control de calidad.
- Comparación de baselines: al incluir en la evaluación baselines como `persistence`, `seasonal_naive` y `same_weekday_mean_4w`, el modelo sirve para ilustrar cómo se compara un modelo aprendido frente a heurísticas simples en series eléctricas.
- Monitorización de deriva de características: el proyecto detecta alertas como `feature_drift` y `prediction_volume`, lo que permite usar el modelo en ejercicios de MLOps centrados en datos de energía.
- Investigación sobre cuantificación de incertidumbre: la salida por cuantiles permite estudiar la calibración de intervalos de predicción en series con estacionalidad fuerte.
- Educación y formación técnica: el código y los datos son públicos y reproducibles, adecuados para enseñar forecasting de series temporales con LightGBM y evaluación walk-forward.

## Benchmarks y rendimiento

Backtest walk-forward del 24 de noviembre de 2025 al 24 de noviembre de 2026 (hora de mercado). MAE en MW por horizonte:

| Modelo | 30 min | 1 h | 2 h | 3 h | 6 h | 12 h | 24 h | Todos |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| **`lightgbm_quantile`** | 102 | 160 | 243 | 284 | 357 | 369 | 384 | 349 |
| `persistence` | 169 | 322 | 596 | 824 | 1.174 | 1.000 | 504 | 968 |
| `same_weekday_mean_4w` | 502 | 502 | 502 | 502 | 502 | 502 | 502 | 502 |
| `seasonal_naive` | 504 | 504 | 504 | 504 | 504 | 504 | 504 | 504 |
| `weekly_seasonal_naive` | 594 | 594 | 594 | 595 | 595 | 594 | 595 | 594 |

Pinball loss (media de q10/q50/q90, en MW) por horizonte:

| Modelo | 30 min | 1 h | 2 h | 3 h | 6 h | 12 h | 24 h | Todos |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| **`lightgbm_quantile`** | 36 | 54 | 80 | 93 | 117 | 121 | 126 | 114,4 |
| `persistence` | 53 | 101 | 185 | 253 | 357 | 308 | 178 | 299,1 |
| `same_weekday_mean_4w` | 177 | 177 | 177 | 177 | 177 | 177 | 178 | 177,5 |
| `seasonal_naive` | 178 | 178 | 178 | 178 | 178 | 178 | 178 | 178,3 |
| `weekly_seasonal_naive` | 211 | 211 | 211 | 211 | 211 | 211 | 211 | 210,6 |

Puerta de promoción frente a la versión anterior `20261031-0800-7cc9c6b` sobre holdout del 10 al 24 de noviembre de 2026 (MAE en MW):

| Horizontes | Pronósticos | Receta actual | Versión anterior | Cambio |
|---|--:|--:|--:|--:|
| h1 | 671 | 102,3 | 105,2 | -2,7 % |
| h2-3 | 1.339 | 188,5 | 195,4 | -3,5 % |
| h4-6 | 2.001 | 282,4 | 293,7 | -3,9 % |
| h7-12 | 3.975 | 361,2 | 365,5 | -1,2 % |
| h13-24 | 7.842 | 374,7 | 388,8 | -3,6 % |
| h25-48 | 15.252 | 389,7 | 397,8 | -2,0 % |

## Requisitos de hardware

- VRAM: no aplica; el modelo es CPU-only, basado en LightGBM.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier máquina: el tamaño en disco está dominado por los ficheros de texto plano de los boosters, no disponible el tamaño exacto.
- Opciones de despliegue: carga mediante el paquete `nem-forecast` (`pip install git+https://github.com/proxykhan/nem-forecast`) y `huggingface_hub.snapshot_download`; no hay integración documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Horizontes | MAE global (MW) | Licencia | Disponibilidad |
|---|---|---|--:|---|---|
| `nem-forecast-vic1` (lightgbm_quantile) | LightGBM cuantílico | 30 min a 24 h | 349 | MIT | Hugging Face |
| `persistence` (baseline) | Heurística | 30 min a 24 h | 968 | No aplica | Incluido en la evaluación |
| `same_weekday_mean_4w` (baseline) | Heurística | 30 min a 24 h | 502 | No aplica | Incluido en la evaluación |
| `seasonal_naive` (baseline) | Heurística | 30 min a 24 h | 504 | No aplica | Incluido en la evaluación |
| `weekly_seasonal_naive` (baseline) | Heurística | 30 min a 24 h | 594 | No aplica | Incluido en la evaluación |

No se han identificado en la información disponible otros modelos comparables de forecasting de demanda eléctrica para VIC1 con licencia abierta.

## Limitaciones y advertencias

- No incluye variables meteorológicas: el error es mayor en el tramo de valle solar de 10 a 16 h (591 MW MAE frente a 168 MW en la franja nocturna de 00 a 06 h), porque la generación solar en tejado depende de la nubosidad y la demanda de la temperatura.
- Calibración de intervalos deficiente: el intervalo del 10 al 90 % contuvo el 66,9 % de la demanda real en el backtest, frente al 80 % nominal, por lo que los percentiles 10 y 90 deben tratarse como cotas optimistas y no calibradas.
- Costuras entre grupos de horizontes: al entrenar un modelo por grupo (1 | 2-3 | 4-6 | 7-12 | 13-24 | 25-48 medias horas), el error puede dar saltos en las transiciones.
- Días raros: Victoria tiene unos 13 festivos públicos al año, por lo que el comportamiento en festivos se apoya en pocos ejemplos; eventos inusuales (olas de calor, tormentas, intervenciones de mercado) tienen aún menos.
- Cambio estructural: el crecimiento de la solar en tejado y de las baterías remodela continuamente la curva de demanda, por lo que el modelo refleja su ventana de entrenamiento y necesita reentrenamiento periódico.
- Datos revisados: AEMO revisa los valores publicados; el modelo aprendió de los valores tal como estaban en el momento del entrenamiento.
- Uso previsto restringido: es una demostración de portafolio y no debe usarse para pujas de mercado, trading ni decisiones de despacho operativo; no está validado fuera de VIC1.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución; no obstante, la model card desaconseja explícitamente su uso en decisiones operativas.

## Enlaces

- Hugging Face: https://huggingface.co/Azharkhan79/nem-forecast-vic1
- Repositorio del proyecto: https://github.com/proxykhan/nem-forecast
- Código en el commit de entrenamiento: https://github.com/proxykhan/nem-forecast/tree/ef4fae5d7a09086556c0164eecc94d0a6cf4b010
- Sección de características y backtesting: https://github.com/proxykhan/nem-forecast#features-and-backtesting
