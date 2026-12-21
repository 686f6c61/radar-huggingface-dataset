# balllvin/crystal-perf-beta

## Resumen

Crystal Perf Beta es un modelo de series temporales orientado a prediccion de retornos de precios de acciones y ETF, desarrollado por el usuario balllvin y publicado en Hugging Face. Se trata de una version beta de vista previa construida sobre el modelo base mistralai/Timestral-209M, un modelo de Mistral AI especializado en series temporales, y distribuido en formato ONNX Runtime con cuantizacion INT8 para ejecucion en CPU.

El modelo estima la distribucion completa de retornos probables para horizontes de 1 a 20 barras, incluyendo escenarios conservadores a la baja, mediana esperada, escenarios al alza, probabilidad de cierre positivo y una puntuacion de entrada ajustada por riesgo. Se entreno de forma universal sobre 1.071 acciones estadounidenses, listados internacionales y ETF importantes con historiales que se remontan a 1990, y puede funcionar con tan solo 30 precios de cierre recientes, incluso para tickers no vistos durante el entrenamiento.

Su relevancia actual radica en que ofrece inferencia en CPU a unos 17,9 ms por accion (paquete INT8 de 273,5 MB) sin necesidad de GPU, con un indice compuesto de 106,7 frente a 96,1 de LightGBM y 97,2 de Random Walk en los benchmarks beta publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en mistralai/Timestral-209M (modelo de series temporales); detalles internos no disponibles |
| Parametros totales | 209.312.256 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (acepta desde 30 precios de cierre recientes; horizontes de prediccion de 1 a 20 barras) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | no disponibles (modelo numerico de series temporales, no linguistico) |
| Licencia | mistral-modified-mit (etiquetada como "other" en metadatos) |
| Formato de pesos | ONNX, safetensors |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Timestral-209M, un modelo de Mistral AI disenado para series temporales, y se ha adaptado y cuantizado a INT8 para su despliegue con ONNX Runtime en CPU. No se dispone de informacion detallada sobre la arquitectura interna (tipo de transformer, mecanismos de atencion o capas) mas alla de su origen en Timestral.

El entrenamiento se realizo sobre un archivo historico previo al 30 de junio de 2024 con 991 tickers (excluyendo 80 tickers reservados como no vistos), cubriendo 7,33 millones de ventanas de entrenamiento. Los baselines se entrenaron sobre una submuestra de 250.000 ventanas. El modelo se evaluo en ventanas fuera de muestra entre el 1 de agosto de 2025 y el 9 de diciembre de 2026, sobre 79.163 ventanas de prediccion en 1.067 acciones y ETF, incluyendo 80 tickers no vistos, en intervalos de 5m, 15m, 1h, 1d y 1W. No se menciona el uso de RLHF ni DPO, algo esperable en un modelo de series temporales.

## Capacidades

- Prediccion de retornos de precios para acciones y ETF en horizontes de 1 a 20 barras.
- Estimacion de distribucion completa: escenarios a la baja, mediana, escenarios al alza, probabilidad de cierre positivo y puntuacion de entrada ajustada por riesgo.
- Soporte multi-timeframe: intervalos de 5m, 15m, 1h, diario, semanal y mensual.
- Funcionamiento zero-shot con tan solo 30 precios de cierre recientes, incluso para tickers no vistos en entrenamiento.
- Deteccion de riesgo de caida (drop warning) para declines del 10% o superiores en las siguientes 20 barras.
- Dimensionamiento de posiciones (position sizing) para limitar drawdowns.
- Inferencia en CPU sin GPU, con numpy y onnxruntime como unicas dependencias de ejecucion.
- Procesamiento en lotes: 115,2 acciones por segundo en lotes de 32 sobre un Intel Xeon W-1250 de 6 nucleos.
- No se indica soporte de tool calling, agentes, vision, audio ni capacidades multilingues.

## Casos de uso

- Gestion de riesgo en carteras: el modelo puede integrarse en un pipeline que evalue diariamente el riesgo de caida de cada posicion usando la funcion de drop warning, que detecto el 76,9% de las caidas del 10% o superiores en los benchmarks beta, permitiendo reducir exposicion antes de movimientos adversos.
- Dimensionamiento de posiciones para trading sistematico: con la funcion de position sizing, un gestor puede calcular el tamano de posicion que limita un drawdown mensual de 1 en 10 al 10%; en el benchmark, Crystal Perf Beta logro un error de solo 2 dolares frente a 35 de LightGBM sobre un presupuesto de perdida de 1.000 dolares.
- Ejecucion de ordenes limitadas intradia: para estrategias de compra con orden limitada el mismo dia, el modelo ofrece la mayor tasa de ejecucion (49,9% frente a 22,5% de LightGBM), util para mesas de ejecucion que buscan precios de entrada mejores que el mercado.
- Analisis de tickers nuevos sin reentrenamiento: gracias a su funcionamiento zero-shot con 30 precios de cierre, un analista puede obtener intervalos de retorno calibrados al 90% para acciones no vistas en entrenamiento, con un ancho medio de rango del 21,1% que captura el 87,8% de los movimientos realizados.
- Screening multi-timeframe: el soporte de intervalos desde 5m hasta mensual permite construir un screener que compare senales de distintos horizontes temporales para el mismo activo, identificando alineaciones o divergencias entre timeframes.
- Servicio de forecasting en produccion sin GPU: con 17,9 ms por accion en CPU y 115,2 acciones por segundo en lotes de 32, el modelo puede desplegarse en servidores estandar para generar predicciones bajo demanda para cientos o miles de tickers sin infraestructura de GPU.
- Backtesting y simulacion de estrategias: los intervalos de retorno calibrados y las probabilidades de cierre positivo pueden alimentar simulaciones Monte Carlo de estrategias de inversion para estimar distribuciones de resultados.

## Benchmarks y rendimiento

Resultados beta publicados por el autor, medidos fuera de muestra entre el 1 de agosto de 2025 y el 9 de diciembre de 2026 sobre 79.163 ventanas en 1.067 acciones y ETF:

| Modelo | Error global (CRPS) | Error tickers vistos | Error 80 tickers no vistos | Cobertura rango 90% | Tiempo de inferencia (CPU Xeon) | Tamano del paquete |
|---|---:|---:|---:|---:|---:|---:|
| Random Walk (historial empirico) | 1,91462 | 1,90164 | 1,98943 | 89,0% | baseline | baseline |
| LightGBM Quantile (250k filas) | 1,90699 | 1,89136 | 1,99712 | 88,6% | CPU | baseline |
| Crystal Perf Beta | 1,87954 | 1,87020 | 1,93343 | 88,6% | 17,9 ms (1 accion, 6t) | 273,5 MB (INT8) |

Resultados por benchmark beta (indice compuesto: Crystal Perf Beta 106,7; LightGBM 96,1; Random Walk 97,2):

| Benchmark | Metrica | Crystal Perf Beta | LightGBM | Random Walk |
|---|---|---:|---:|---:|
| Same-Day Buy | Ahorro / 10k$ (mayor mejor) | +3,19$ | +4,24$ | +3,53$ |
| 5-Day Dip Buy | Ahorro / 10k$ (mayor mejor) | -21,55$ | -23,02$ | -22,75$ |
| 20-Day Sizing | Desviacion vs 1k$ (menor mejor) | 2$ | 35$ | 14$ |
| Drop Warning | Caidas detectadas (mayor mejor) | 76,9% | 74,6% | 76,5% |
| Unseen Stocks | Ancho de rango (menor mejor) | 21,1% | 22,2% | 25,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo esta disenado para ejecucion exclusiva en CPU con ONNX Runtime.
- GPU recomendadas: no requiere GPU; no se han publicado requisitos de GPU.
- Cabe en consumer GPU: no aplica, ya que la inferencia es en CPU.
- CPU de referencia en benchmarks: Intel Xeon W-1250 de 6 nucleos, con 17,9 ms por accion y 115,2 acciones por segundo en lotes de 32.
- Opciones de despliegue: ONNX Runtime (libreria declarada en el Hub); unicas dependencias de ejecucion: numpy y onnxruntime. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 17,9 ms por accion (1 accion, 6 threads); 115,2 acciones por segundo en lotes de 32.
- Tamano del paquete: 273,5 MB en INT8; el repositorio completo ocupa 2,0 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (CRPS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crystal Perf Beta | 209.312.256 | desde 30 precios de cierre; horizontes 1-20 barras | 1,87954 | mistral-modified-mit | Hugging Face (balllvin/crystal-perf-beta) |
| LightGBM Quantile | no disponible (baseline de arboles) | 250k ventanas de entrenamiento | 1,90699 | no disponible | baseline del autor |
| Random Walk (historial empirico) | no aplica | no aplica | 1,91462 | no disponible | baseline del autor |
| mistralai/Timestral-209M | 209M | modelo base de series temporales | no disponible | no disponible | Hugging Face (modelo base) |

La comparativa con otros modelos de forecasting financiero de terceros no esta disponible en la informacion proporcionada; los unicos puntos de referencia son los baselines publicados por el autor y el modelo base Timestral-209M.

## Limitaciones y advertencias

- Version beta de vista previa: el autor indica que los modelos Crystal Perf 1.0 completos, entrenados con datos multi-regimen curados y benchmarks v1 multi-periodo y multi-mercado, estan en progreso; los resultados actuales deben tratarse como preliminares.
- Los inputs solo contienen precios: no pueden anticipar huecos por resultados empresariales no programados, con una tasa de incumplimiento diaria del 11,4% en el benchmark de drop warning.
- En el benchmark Same-Day Buy, el ahorro medio (+3,19$) queda por detras de LightGBM (+4,24$), aunque la tasa de ejecucion es mayor (49,9% frente a 22,5%); las ordenes limitadas no ejecutadas al cierre cuestan de media 42,15$.
- En el benchmark 5-Day Dip Buy todos los modelos pierden dinero cuando se fuerza la compra al cierre del dia 5 en ordenes no ejecutadas (-21,55$ para Crystal Perf Beta); el autor recomienda cancelar las ordenes no ejecutadas en lugar de perseguir el precio.
- En el benchmark 20-Day Sizing, el 10,0% de las operaciones sigue perdiendo mas del 10% (hasta -13,2% en el percentil 1 en 20).
- En tickers no vistos, el 12,2% de los movimientos cae fuera del intervalo del 90% (frente al 10,2% de LightGBM), y el error mediano es similar (6,28%).
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero las predicciones son estimaciones probabilisticas que pueden fallar; no deben interpretarse como garantias de retorno.
- Restricciones de licencia: licencia mistral-modified-mit, derivada de la licencia del modelo base Mistral; deben revisarse los terminos del archivo LICENSE antes de uso comercial.
- Idiomas soportados: no disponibles; el modelo opera sobre datos numericos de series temporales, no sobre texto.
- No se han publicado datos sobre sesgos, cobertura geografica mas alla de acciones estadounidenses, listados internacionales y ETF importantes, ni sobre el comportamiento en regimenes de mercado extremos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/crystal-perf-beta
- Modelo base: https://huggingface.co/mistralai/Timestral-209M
- Dataset benchmark Same-Day Buy: https://huggingface.co/datasets/balllvin/crystal-perf-bench-same-day-buy-beta
- Dataset benchmark 5-Day Dip Buy: https://huggingface.co/datasets/balllvin/crystal-perf-bench-dip-limit-beta
- Dataset benchmark 20-Day Sizing: https://huggingface.co/datasets/balllvin/crystal-perf-bench-20d-sizing-beta
- Dataset benchmark Drop Warning: https://huggingface.co/datasets/balllvin/crystal-perf-bench-crash-guard-beta
- Dataset benchmark Unseen Stocks: https://huggingface.co/datasets/balllvin/crystal-perf-bench-unseen-stocks-beta
