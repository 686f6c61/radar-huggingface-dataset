# balllvin/crystal-perf-1.0-beta

## Resumen

Crystal Perf Beta es un modelo de previsión de series temporales financieras desarrollado por el usuario balllvin y publicado en Hugging Face. Se construye sobre el modelo base mistralai/Timestral-209M, un transformer especializado en series temporales, y se distribuye como un paquete ONNX (INT8) optimizado para inferencia en CPU. Su objetivo es estimar la distribución completa de retornos de precio futuros (casos bajistas, mediana, casos alcistas, probabilidad de cierre al alza y una puntuación de entrada ajustada al riesgo) para acciones y ETF en horizontes de 1 a 20 barras y en múltiples intervalos temporales (5m, 15m, 1h, diario, semanal, mensual).

El modelo se entrenó de forma universal sobre 1.071 tickers de EE. UU., listados internacionales y ETF principales, con historiales que se remontan a 1990, lo que permite obtener escenarios calibrados con tan solo 30 precios de cierre recientes, incluso para tickers no vistos durante el entrenamiento. Su propuesta diferencial es la eficiencia: aproximadamente 18 ms por acción en una CPU de escritorio estándar, sin necesidad de GPU, con un paquete INT8 de 273,5 MB.

Esta es una versión beta previa, evaluada sobre benchmarks beta; los modelos completos Crystal Perf 1.0, entrenados con datos multi-régimen curados y benchmarks multi-periodo y multi-mercado v1, están en desarrollo. La relevancia actual radica en ofrecer previsiones probabilísticas calibradas de retornos con despliegue trivial en CPU, algo poco habitual en el ecosistema de modelos de series temporales financieras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para series temporales (derivado de mistralai/Timestral-209M), exportado a ONNX |
| Parametros totales | 209.312.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (acepta desde 30 precios de cierre recientes; horizontes de 1 a 20 barras) |
| Tipos de cuantizacion | INT8 (paquete ONNX cuantizado); safetensors disponibles en el repo |
| Idiomas soportados | no disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | mistral-modified-mit |
| Formato de pesos | ONNX (onnxruntime) y safetensors |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Timestral-209M, un transformer de 209 millones de parámetros diseñado para series temporales, y se exporta a ONNX con cuantización INT8 para ejecución en CPU mediante onnxruntime. La arquitectura subyacente es un transformer adaptado a la predicción de distribuciones de retornos, no un modelo de lenguaje: la salida es una distribución calibrada de retornos futuros (intervalos de confianza, mediana, probabilidad direccional y puntuación de riesgo), no texto.

El entrenamiento se realizó de forma universal sobre 1.071 tickers (acciones de EE. UU., listados internacionales y ETF principales) con historiales desde 1990, abarcando múltiples intervalos temporales (5m a mensual). En los benchmarks se indica que el modelo se entrenó una sola vez sobre un archivo previo al 2024-06-30 con 991 tickers (80 excluidos como no vistos) y 7,33 millones de ventanas de entrenamiento, sin ajuste por benchmark. No se detalla en la información disponible la composición exacta del dataset ni si hubo RLHF o DPO (no aplicable a un modelo de series temporales). La innovación destacable es la calibración de intervalos del 90% con cobertura del 88,6% y la inferencia en CPU a 17,9 ms por acción (115,2 acciones por segundo en lotes de 32 sobre un Intel Xeon W-1250 de 6 núcleos).

## Capacidades

- Previsión probabilística de retornos de precio para acciones y ETF en horizontes de 1 a 20 barras.
- Estimación de casos bajistas conservadores, mediana esperada y casos alcistas (intervalos calibrados).
- Cálculo de la probabilidad de que el precio cierre al alza.
- Puntuación de entrada ajustada al riesgo (risk-adjusted entry score).
- Soporte multi-intervalo: 5m, 15m, 1h, diario, semanal y mensual.
- Funcionamiento zero-shot sobre tickers no vistos durante el entrenamiento (con tan solo 30 precios de cierre recientes).
- Detección de riesgo de caída (drop warning) para declines del 10% o más en las próximas 20 barras.
- Dimensionamiento de posiciones (position sizing) para acotar drawdowns mensuales.
- Inferencia en CPU sin GPU, sin necesidad de PyTorch ni drivers de GPU (solo numpy y onnxruntime).
- Soporte de procesamiento por lotes (115,2 acciones por segundo en lotes de 32).
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües (es un modelo numérico de series temporales).

## Casos de uso

- Previsión de retornos para carteras de acciones y ETF: el modelo genera intervalos de confianza del 90% para los próximos 1 a 20 barras, lo que permite a un gestor cuantitativo estimar el rango de resultados esperados de cada posición sin necesidad de GPU.
- Dimensionamiento de posiciones con control de riesgo: usando la puntuación de riesgo y los intervalos, se puede calcular el tamaño de posición que acota un drawdown mensual del 10% a una probabilidad de 1 entre 10; en el benchmark 20-Day Sizing el modelo se desvió solo 2 dólares de un presupuesto de 1.000 dólares.
- Alertas de riesgo de caída: integrado en un pipeline de monitorización, el modelo marca el 76,9% de las caídas del 10% o más en las próximas 20 barras, útil para sistemas de alerta temprana en mesas de trading.
- Ejecución de órdenes limitadas intradía: la probabilidad direccional y los escenarios permiten decidir si colocar una orden limitada o ejecutar a mercado; en el benchmark Same-Day Buy el modelo logró una tasa de ejecución del 49,9% frente al 22,5% de LightGBM.
- Evaluación zero-shot de nuevos tickers: al aceptar tan solo 30 precios de cierre, se puede aplicar a acciones recién listadas o de mercados internacionales no vistos en entrenamiento, con un ancho de rango medio del 21,1% que captura el 87,8% de los movimientos realizados.
- Backtesting y simulación de estrategias: la distribución calibrada de retornos permite generar escenarios sintéticos realistas para pruebas de estrés y simulaciones Monte Carlo de estrategias de inversión.
- Servicio de previsión en producción de bajo coste: con 273,5 MB en INT8 y 17,9 ms por acción en CPU, se puede desplegar en servidores sin GPU o en entornos edge para ofrecer previsiones bajo demanda.

## Benchmarks y rendimiento

Resultados out-of-sample entre 2025-08-01 y 2026-12-09 sobre 79.163 ventanas de previsión en 1.067 acciones y ETF (incluidos 80 tickers no vistos) en barras de 5m, 15m, 1h, 1d y 1W. Menor error de distribución (CRPS) es mejor; una cobertura del 90% bien calibrada captura aproximadamente el 90% de los movimientos reales.

| Modelo | Error global (CRPS) | Error en tickers vistos | Error en 80 tickers no vistos | Cobertura del rango del 90% | Tiempo de inferencia (CPU Xeon) | Tamano del paquete |
|---|---:|---:|---:|---:|---:|---:|
| Random Walk (historial empírico) | 1,91462 | 1,90164 | 1,98943 | 89,0% | baseline | baseline |
| LightGBM Quantile (250k filas) | 1,90699 | 1,89136 | 1,99712 | 88,6% | CPU | baseline |
| Crystal Perf Beta | 1,87954 | 1,87020 | 1,93343 | 88,6% | 17,9 ms (1 acción, 6t) | 273,5 MB (INT8) |

Benchmarks beta específicos (índice compuesto global 106,7 frente a 96,1 de LightGBM y 97,2 de Random Walk):

| Benchmark | Métrica | Crystal Perf Beta | LightGBM | Random Walk |
|---|---|---:|---:|---:|
| Same-Day Buy | Ahorro / 10k USD (mayor mejor) | +3,19 USD | +4,24 USD | +3,53 USD |
| 5-Day Dip Buy | Ahorro / 10k USD (mayor mejor) | -21,55 USD | -23,02 USD | -22,75 USD |
| 20-Day Sizing | Desviación vs 1k USD (menor mejor) | 2 USD | 35 USD | 14 USD |
| Drop Warning | Caídas detectadas (mayor mejor) | 76,9% | 74,6% | 76,5% |
| Unseen Stocks | Ancho de rango (menor mejor) | 21,1% | 22,2% | 25,0% |
| Índice global | Compuesto (mayor mejor) | 106,7 | 96,1 | 97,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecución en CPU con onnxruntime. El paquete INT8 ocupa 273,5 MB.
- GPU recomendadas: no necesarias; el modelo no requiere GPU. Para despliegues de muy alto volumen podría usarse cualquier GPU compatible con onnxruntime, pero no es el caso de uso previsto.
- Cabe en GPU consumer: no aplica (diseñado para CPU). En CPU de escritorio estándar funciona sin problemas.
- Opciones de despliegue: onnxruntime (runtime principal, solo requiere numpy y onnxruntime); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 17,9 ms por acción (una acción, 6 threads) en un Intel Xeon W-1250 de 6 núcleos; 115,2 acciones por segundo en lotes de 32. Sin GPU, sin drivers de GPU ni PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crystal Perf Beta | 209,3 M | no disponible (30 precios de entrada, 1-20 barras de horizonte) | Transformer de series temporales (ONNX INT8, CPU) | mistral-modified-mit | Hugging Face (46 descargas, 0 likes) |
| LightGBM Quantile (baseline) | no disponible | no disponible | Gradient boosting con cuantiles | no disponible | Baseline de referencia en los benchmarks |
| Random Walk (baseline empírico) | no disponible | no disponible | Modelo naive basado en historial empírico | no disponible | Baseline de referencia en los benchmarks |

Crystal Perf Beta supera a ambos baselines en error global (CRPS 1,87954 frente a 1,90699 y 1,91462), en tickers no vistos (1,93343 frente a 1,99712 y 1,98943) y en el índice compuesto (106,7 frente a 96,1 y 97,2). No se dispone de comparación con otros modelos de series temporales financieras de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una versión beta: los benchmarks son beta y los modelos completos Crystal Perf 1.0 (con datos multi-régimen y benchmarks multi-periodo y multi-mercado v1) están en desarrollo; el rendimiento puede cambiar.
- Los inputs son solo precios: no puede anticipar huecos por resultados no programados (tasa de brecha diaria del 11,4% en Drop Warning).
- En el benchmark 5-Day Dip Buy todos los modelos pierden dinero cuando se ven forzados a comprar al cierre del día 5 en las órdenes no ejecutadas; el modelo recomienda cancelar las órdenes fallidas en lugar de perseguir el precio.
- El 12,2% de los movimientos en tickers no vistos caen fuera del intervalo del 90% (frente al 10,2% de LightGBM), y el error mediano es similar (6,28%).
- En Same-Day Buy, el ahorro medio (+3,19 USD) queda por detrás de LightGBM (+4,24 USD) pese a la mayor tasa de ejecución, porque las órdenes limitadas no ejecutadas al cierre cuestan de media 42,15 USD.
- El 10,0% de las operaciones en 20-Day Sizing siguen perdiendo más del 10% (hasta -13,2% en el percentil 1 entre 20).
- Licencia mistral-modified-mit: es necesario revisar los términos del archivo LICENSE antes de un uso comercial; se etiqueta como "other".
- No es un modelo de lenguaje: no soporta tool calling, agentes, visión, audio ni capacidades multilingües; no debe evaluarse como un LLM.
- Riesgo de alucinación no aplicable en el sentido lingüístico, pero sí existe riesgo de previsiones mal calibradas en regímenes de mercado no representados en el entrenamiento (datos previos al 2024-06-30).
- No se han publicado resultados de benchmarks estándar de LLM (MMLU, HumanEval, GSM8K) porque no es un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/crystal-perf-1.0-beta
- Modelo base: https://huggingface.co/mistralai/Timestral-209M
- Dataset de benchmark Same-Day Buy: https://huggingface.co/datasets/balllvin/crystal-perf-bench-same-day-buy-beta
- Dataset de benchmark 5-Day Dip Limit: https://huggingface.co/datasets/balllvin/crystal-perf-bench-dip-limit-beta
- Dataset de benchmark 20-Day Sizing: https://huggingface.co/datasets/balllvin/crystal-perf-bench-20d-sizing-beta
- Dataset de benchmark Crash Guard: https://huggingface.co/datasets/balllvin/crystal-perf-bench-crash-guard-beta
- Dataset de benchmark Unseen Stocks: https://huggingface.co/datasets/balllvin/crystal-perf-bench-unseen-stocks-beta
