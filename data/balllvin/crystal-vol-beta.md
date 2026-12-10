# balllvin/crystal-vol-beta

## Resumen

Crystal Vol Beta es un modelo de series temporales especializado en la predicción de volatilidad realizada (realized volatility) para acciones y ETF. Lo desarrolla el usuario independiente balllvin y se distribuye como un modelo derivado de mistralai/Timestral-209M, el encoder de series temporales de Mistral AI de 209 millones de parámetros. El modelo toma precios de cierre recientes en cualquier intervalo (5m, 15m, 1h, diario, semanal o mensual) y devuelve la volatilidad anualizada esperada para los próximos 1 a 20 bars, junto con bandas de baja-alta volatilidad y una señal de expansión o enfriamiento respecto al régimen reciente.

El problema que resuelve es concreto: sustituir los estimadores clásicos de volatilidad (persistencia RV20, EWMA, HAR-RV) y los modelos de gradient boosting (LightGBM) por un transformer preentrenado capaz de generalizar a tickers no vistos sin reentrenamiento por activo. Según la model card, se entrenó sobre 1.071 acciones y ETF de EE. UU. e internacionales con datos desde 1990, y se evalúa en ventanas fuera de muestra entre 2025-08-01 y 2026-12-07.

La relevancia actual está en su naturaleza de preview (Beta) y en su enfoque de despliegue: inferencia en CPU en torno a 37 ms por ticker, sin GPU, empaquetado como ONNX Runtime con pesos también en safetensors. Es un modelo de nicho quant-finance, no un LLM conversacional, y su licencia mistral-modified-mit condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de series temporales (derivado de mistralai/Timestral-209M) |
| Parametros totales | 209.312.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrada definida por bars recientes; salida de 1 a 20 bars) |
| Tipos de cuantizacion | FP32 (tamano de paquete 800 MB reportado); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | mistral-modified-mit (license_name: mistral-modified-mit) |
| Formato de pesos | safetensors y ONNX (onnxruntime) |

## Arquitectura y entrenamiento

El modelo parte de Timestral-209M, un encoder transformer de Mistral AI diseñado para series temporales, con 209,3 millones de parámetros. Crystal Vol Beta lo adapta como cabecera de regresión de volatilidad: recibe secuencias de precios de cierre en múltiples timeframes y produce una distribución de volatilidad futura (valor esperado más bandas calibradas al 90%). La librería de despliegue es onnxruntime, y los pesos se publican también en safetensors.

El entrenamiento se realizó una sola vez sobre un archivo histórico con corte en 2024-06-30, compuesto por 991 tickers (excluyendo 80 reservados para evaluación zero-shot) y 7,33 millones de ventanas, frente a las 250.000 ventanas usadas por los baselines. No se documenta en la información disponible el número exacto de tokens ni la composición detallada del dataset, ni si hubo RLHF o DPO (no aplica en un modelo de regresión numérica). La innovación destacable es la generalización cross-ticker sin ajuste por activo y la calibración de bandas de incertidumbre (90,4% de cobertura en la banda del 90%).

## Capacidades

- Predicción de volatilidad anualizada esperada para horizontes de 1 a 20 bars.
- Generación de bandas de volatilidad baja-alta calibradas (banda del 90% con 90,4% de cobertura reportada).
- Señal de expansión o enfriamiento de volatilidad respecto al régimen reciente (detección de spikes del 25% o más).
- Soporte multi-timeframe: 5m, 15m, 1h, diario, semanal y mensual.
- Generalización zero-shot a tickers no vistos (80 tickers reservados en evaluación).
- Inferencia en CPU sin GPU, con latencia reportada de 37,1 ms por ticker en CPU Xeon.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni generación de texto libre; es un modelo numérico de regresión.

## Casos de uso

- Dimensionamiento de posiciones por volatilidad objetivo: el modelo permite fijar el tamaño de posición para mantener la volatilidad anualizada de cartera cerca de un objetivo (por ejemplo, 15%), usando la volatilidad esperada a 20 días como denominador. La benchmark Risk Sizing reporta 72,9% de posiciones dentro de la banda 10-20%.
- Alertas de expansión de volatilidad: integrado en un pipeline de monitorización, el modelo marca tickers con probabilidad alta de sufrir un spike del 25% o más en los próximos 20 días, útil para coberturas o reducción de exposición. La benchmark Vol Spike reporta 69,6% de acierto en el decil superior de alertas.
- Fijación de stops y strikes de opciones: la predicción de volatilidad a 20 días en barras diarias sirve para calibrar niveles de stop y precios de ejercicio, con un error medio de 9,26 puntos en la benchmark Monthly Vol.
- Gestión de riesgo intradía: en barras de 5m y 1h, el modelo estima la volatilidad de los próximos 20 bars, útil para límites de riesgo en trading intradía (error medio de 7,54 puntos, 6,33 en 5m).
- Cobertura de activos nuevos o poco líquidos: al generalizar zero-shot, permite estimar volatilidad de tickers internacionales o small caps sin historial propio suficiente (error medio de 8,05 puntos en 80 tickers no vistos).
- Screening de régimen de mercado: la señal de expansión o enfriamiento de volatilidad agregada por cartera permite ajustar la exposición global antes de eventos macro, sin necesidad de reentrenar por activo.
- Backtesting y simulación de estrategias: la distribución de volatilidad futura con bandas calibradas alimenta simulaciones Monte Carlo de precios y evaluaciones de estrategias con incertidumbre realista.

## Benchmarks y rendimiento

Resultados fuera de muestra (2025-08-01 a 2026-12-07), 79.163 ventanas de forecast sobre 1.067 acciones y ETF, incluidos 80 tickers no vistos. Menor error CRPS es mejor.

| Modelo | Error global (CRPS) | Error tickers vistos | Error 80 tickers no vistos | Cobertura banda 90% | Tiempo inferencia (CPU Xeon) | Tamano paquete |
|---|---:|---:|---:|---:|---:|---:|
| Trailing Persistence (RV20) | 0,29349 | 0,28630 | 0,33497 | 87,9% | baseline | baseline |
| EWMA (lambda = 0,94) | 0,28281 | 0,27502 | 0,32772 | 87,2% | baseline | baseline |
| HAR RV Leverage Ridge | 0,27588 | 0,26860 | 0,31786 | 86,7% | baseline | baseline |
| LightGBM Quantile (250k filas) | 0,26467 | 0,25932 | 0,29553 | 87,9% | CPU | baseline |
| Crystal Vol Beta | 0,23830 | 0,23641 | 0,24920 | 90,4% | 37,1 ms (1 accion, 4t) | 800 MB (FP32) |

Benchmarks por tarea (índice compuesto global 114,0 frente a 105,3 de LightGBM, 100,8 de HAR RV, 94,1 de EWMA y 85,7 de Persistence):

| Benchmark | Metrica | Crystal Vol Beta | LightGBM | HAR RV | EWMA | Persistence |
|---|---|---:|---:|---:|---:|---:|
| Risk Sizing | On Target (mejor alto) | 72,9% | 70,2% | 68,9% | 66,9% | 63,7% |
| Vol Spike | Top Alerts Hit (mejor alto) | 69,6% | 59,1% | 54,7% | 55,4% | 27,7% |
| Monthly Vol | Avg Error (mejor bajo) | 9,26 pts | 9,89 pts | 10,15 pts | 10,78 pts | 11,76 pts |
| Intraday Vol | Avg Error (mejor bajo) | 7,54 pts | 9,29 pts | 10,32 pts | 12,39 pts | 11,97 pts |
| Unseen Stocks | Avg Error (mejor bajo) | 8,05 pts | 9,38 pts | 10,23 pts | 11,40 pts | 11,72 pts |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el paquete FP32 ocupa 800 MB y la inferencia se ejecuta en CPU.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU. Cualquier GPU compatible con ONNX Runtime podría usarse, pero no se documenta.
- Cabe en cualquier CPU estándar; latencia reportada de 37,1 ms por ticker con 4 hilos en CPU Xeon.
- Opciones de despliegue: ONNX Runtime (librería declarada) y safetensors; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo numérico de este tipo).
- Throughput: no disponible más allá del dato puntual de 37,1 ms por ticker.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Error CRPS global | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Crystal Vol Beta | Transformer series temporales (Timestral-209M) | 209,3 M | no disponible | 0,23830 | mistral-modified-mit | Hugging Face |
| LightGBM Quantile | Gradient boosting | no disponible | no aplica | 0,26467 | no disponible | baseline interno del autor |
| HAR RV Leverage Ridge | Regresión ridge | no disponible | no aplica | 0,27588 | no disponible | baseline interno del autor |
| EWMA (lambda = 0,94) | Media móvil exponencial | no aplica | no aplica | 0,28281 | no disponible | baseline interno del autor |

Las alternativas comparadas son baselines estadísticos y de machine learning clásico, no modelos neuronales de series temporales de terceros; no se dispone de comparación con otros transformers de volatilidad en la información proporcionada.

## Limitaciones y advertencias

- Es una versión Beta (preview) evaluada sobre Beta Benchmarks; la versión Crystal Vol 1.0 con datos multi-régimen y benchmarks multi-periodo y multi-mercado está en progreso.
- El modelo no captura noticias no programadas ni eventos corporativos sorpresa, que la propia model card identifica como causa de outliers.
- En regímenes planos, Persistence (4,02) supera ligeramente a Crystal Vol Beta (4,31) en error; la ventaja se concentra en cambios de régimen de 10 o más puntos.
- El error en barras de 1h es mayor (8,20) que en 5m (6,33) por los gaps nocturnos.
- Un 30,4% de las alertas del decil superior de Vol Spike no se materializaron en spike real.
- La volatilidad realizada media en Risk Sizing fue 16,8% frente al objetivo de 15,0%.
- Licencia mistral-modified-mit: revisar el archivo LICENSE antes de uso comercial; no es una licencia permisiva estándar.
- No se documentan sesgos, idiomas ni comportamiento multilingüe porque el modelo es numérico y opera sobre precios, no sobre texto.
- Riesgo de sobreajuste a los mercados y periodos del archivo de entrenamiento (hasta 2024-06-30); la generalización a mercados no representados no está garantizada.
- No apto para asesoramiento financiero directo sin validación propia; los benchmarks son del autor y no han sido replicados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/crystal-vol-beta
- Modelo base: https://huggingface.co/mistralai/Timestral-209M
- Dataset benchmark Risk Sizing: https://huggingface.co/datasets/balllvin/crystal-vol-bench-risk-sizing-beta
- Dataset benchmark Vol Spike: https://huggingface.co/datasets/balllvin/crystal-vol-bench-storm-alert-beta
- Dataset benchmark Monthly Vol: https://huggingface.co/datasets/balllvin/crystal-vol-bench-month-swings-beta
- Dataset benchmark Intraday Vol: https://huggingface.co/datasets/balllvin/crystal-vol-bench-intraday-chop-beta
- Dataset benchmark Unseen Stocks: https://huggingface.co/datasets/balllvin/crystal-vol-bench-unseen-stocks-beta
