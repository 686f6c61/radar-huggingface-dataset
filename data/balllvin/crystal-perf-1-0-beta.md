# balllvin/crystal-perf-1.0-beta

## Resumen

Crystal Perf 1.0 Beta es un modelo de forecasting de series temporales financieras desarrollado por balllvin, afinado a partir de mistralai/Timestral-209M (209,3 millones de parametros). Predice la distribucion completa de retornos de precio de acciones y ETF en horizontes de 1 a 20 barras, ofreciendo escenarios de downside conservador, retorno mediano esperado, escenarios de upside, probabilidad de cierre al alza y una puntuacion de entrada ajustada al riesgo. Funciona sobre cualquier intervalo de grafico (5m, 15m, 1h, diario, semanal o mensual).

El modelo se entreno de forma universal sobre 1.071 acciones estadounidenses, cotizaciones internacionales y ETF principales, con historicos que se remontan a 1990. Acepta tan solo 30 precios de cierre recientes de cualquier ticker, incluso uno no visto en entrenamiento, y devuelve escenarios calibrados de inmediato. La inferencia se ejecuta en CPU estandar en unos 17,9 ms por accion, sin necesidad de GPU.

Es relevante ahora porque demuestra que un modelo de 209M afinado sobre una base Mistral puede competir con baselines clasicos (Random Walk, LightGBM) en tareas de forecasting cuantitativo con un coste computacional minimo y despliegue en CPU. La version es una beta previa; los modelos completos Crystal Perf 1.0 entrenados sobre datos multi-regimen y benchmarks multi-periodo y multi-mercado estan en desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (afinado sobre mistralai/Timestral-209M) |
| Parametros totales | 209.312.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (acepta al menos 30 precios de cierre recientes) |
| Tipos de cuantizacion | INT8 (runtime onnxruntime) |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | mistral-modified-mit |
| Formato de pesos | safetensors, ONNX (onnxruntime) |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Timestral-209M, una base Mistral adaptada a series temporales, y se afina para forecasting cuantilico de retornos financieros. La inferencia se distribuye como grafo ONNX en precision INT8, ejecutable con onnxruntime sobre CPU. El paquete INT8 ocupa 273,5 MB y el repositorio completo 2,0 GB.

El entrenamiento se realizo sobre 1.071 tickers (acciones estadounidenses, cotizaciones internacionales y ETF principales) con historicos desde 1990, usando 7,33 millones de ventanas de entrenamiento con datos previos al 2024-06-30. Los baselines (LightGBM y Random Walk) se evaluaron sobre una submuestra de 250.000 ventanas. El modelo no se ajusto por benchmark: es un forecaster general entrenado una sola vez. No se detalla en la informacion disponible si hubo RLHF, DPO ni la composicion exacta del dataset mas alla de la cobertura de tickers y el rango temporal.

## Capacidades

- Forecasting de retornos de precio en horizontes de 1 a 20 barras.
- Estimacion de distribucion completa: downside conservador, mediana esperada, upside, probabilidad de cierre al alza y puntuacion de entrada ajustada al riesgo.
- Soporte multi-timeframe: 5m, 15m, 1h, diario, semanal y mensual.
- Generalizacion zero-shot a tickers no vistos en entrenamiento (evaluado sobre 80 tickers retenidos).
- Deteccion de riesgo de caida (drop warning) para declines del 10% o mas en las siguientes 20 barras.
- Dimensionamiento de posiciones (position sizing) para acotar drawdowns mensuales.
- Ejecucion de ordenes limitadas intraday y multi-dia (same-day buy, dip buy).
- Inferencia en CPU sin GPU, con throughput de 115,2 acciones por segundo en lotes de 32 sobre Intel Xeon W-1250 de 6 nucleos.
- No soporta tool calling, agentes ni capacidades linguisticas o multimodales; es un modelo numerico de series temporales.

## Casos de uso

- Gestion de riesgo de cartera: el modelo estima la probabilidad de caidas del 10% o mas en 20 barras, permitiendo ajustar exposiciones antes de eventos de tail risk. En benchmarks detecto el 76,9% de las caidas del 10% o mas (79,5% en barras diarias).
- Dimensionamiento de posiciones: dado un presupuesto de perdida (por ejemplo, 1.000 USD sobre 10.000 USD), el modelo calcula el tamano de posicion que acota el drawdown mensual al 10%. En el benchmark 20-Day Sizing se desvio solo 2 USD del objetivo frente a 35 USD de LightGBM.
- Ejecucion de ordenes limitadas intraday: decide si colocar una orden limitada o comprar a mercado, con una tasa de ejecucion del 49,9% frente al 22,5% de LightGBM en el benchmark Same-Day Buy.
- Estrategias de compra en pullback multi-dia: evalua si esperar una correccion de hasta 5 dias antes de entrar, con tasa de ejecucion del 63,4%. El modelo recomienda cancelar las ordenes no ejecutadas en lugar de perseguir el precio.
- Screening de oportunidades en universos amplios: con 115,2 acciones por segundo en CPU, permite puntuar miles de tickers en segundos para priorizar candidatos por score de entrada ajustado al riesgo.
- Analisis de tickers nuevos o poco cubiertos: al aceptar solo 30 precios de cierre y generalizar zero-shot, sirve para valores sin historico de entrenamiento, con rangos del 21,1% de anchura que capturan el 87,8% de los movimientos realizados.
- Backtesting y validacion de estrategias: la salida distribucional (intervalos del 90%) permite simular escenarios de retorno en lugar de un unico precio objetivo, mejorando la robustez de los backtests.

## Benchmarks y rendimiento

Resultados out-of-sample entre 2025-08-01 y 2026-12-09 sobre 79.163 ventanas de forecasting en 1.067 acciones y ETF (incluidos 80 tickers retenidos), en barras de 5m, 15m, 1h, 1d y 1W.

| Modelo | Error global (CRPS) | Error en tickers vistos | Error en 80 tickers no vistos | Cobertura del rango 90% | Tiempo de inferencia (Xeon CPU) | Tamano del paquete |
|---|---:|---:|---:|---:|---:|---:|
| Random Walk (historico empirico) | 1,91462 | 1,90164 | 1,98943 | 89,0% | baseline | baseline |
| LightGBM Quantile (250k filas) | 1,90699 | 1,89136 | 1,99712 | 88,6% | CPU | baseline |
| Crystal Perf 1.0 Beta | 1,87954 | 1,87020 | 1,93343 | 88,6% | 17,9 ms (1 accion, 6t) | 273,5 MB (INT8) |

Indice compuesto de benchmarks beta:

| Benchmark | Metrica | Crystal Perf 1.0 Beta | LightGBM | Random Walk |
|---|---|---:|---:|---:|
| Same-Day Buy | Save / 10k USD (alto mejor) | +3,19 USD | +4,24 USD | +3,53 USD |
| 5-Day Dip Buy | Save / 10k USD (alto mejor) | -21,55 USD | -23,02 USD | -22,75 USD |
| 20-Day Sizing | Miss vs 1k USD (bajo mejor) | 2 USD | 35 USD | 14 USD |
| Drop Warning | Caidas detectadas (alto mejor) | 76,9% | 74,6% | 76,5% |
| Unseen Stocks | Anchura del rango (bajo mejor) | 21,1% | 22,2% | 25,0% |
| Indice global | Compuesto (alto mejor) | 106,7 | 96,1 | 97,2 |

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta disenado para inferencia en CPU con onnxruntime.
- GPU recomendadas: no disponibles ni necesarias; el modelo no requiere GPU.
- Cabe en GPU consumer: si, aunque el despliegue previsto es CPU.
- CPU de referencia: Intel Xeon W-1250 de 6 nucleos; 17,9 ms por accion y 115,2 acciones por segundo en lotes de 32.
- Opciones de despliegue: onnxruntime sobre CPU (dependencias: numpy y onnxruntime). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo de texto.
- Latencia: aproximadamente 18 ms por accion en CPU estandar.
- Tamano en disco: 273,5 MB en INT8; repositorio completo de 2,0 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CRPS global | Cobertura 90% | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Crystal Perf 1.0 Beta | 209,3M | no disponible | 1,87954 | 88,6% | mistral-modified-mit | Hugging Face |
| LightGBM Quantile | no disponible (arboles) | no aplica | 1,90699 | 88,6% | no disponible | baseline del benchmark |
| Random Walk (empirico) | no aplica | no aplica | 1,91462 | 89,0% | no aplica | baseline del benchmark |

## Limitaciones y advertencias

- Version beta: los benchmarks corresponden a Beta Benchmarks; los modelos completos Crystal Perf 1.0 con datos multi-regimen y benchmarks multi-periodo y multi-mercado estan en desarrollo.
- Entradas solo de precio: no anticipa gaps por resultados no programados; la tasa de breach diaria en Drop Warning es del 11,4%.
- Cobertura imperfecta: el 12,2% de los movimientos en tickers no vistos cae fuera del rango del 90% (frente al 10,2% de LightGBM), y el error mediano es similar (6,28%).
- En el benchmark Same-Day Buy queda por detras de LightGBM en ahorro medio (+3,19 USD frente a +4,24 USD) por el coste de las ordenes limitadas no ejecutadas al cierre (42,15 USD de media).
- En el benchmark 5-Day Dip Buy todos los modelos pierden dinero cuando se fuerza la compra al cierre del dia 5; el modelo recomienda cancelar las ordenes no ejecutadas.
- En 20-Day Sizing, el 10,0% de las operaciones pierde mas del 10% (hasta -13,2% en el percentil 1 de 20).
- Riesgo de alucinacion no aplica en el sentido linguistico, pero las predicciones financieras son inherentemente inciertas y no constituyen asesoramiento de inversion.
- Sesgos conocidos: no documentados en la informacion disponible; la cobertura se limita a acciones estadounidenses, cotizaciones internacionales y ETF principales.
- Licencia mistral-modified-mit: conviene revisar el archivo LICENSE del repositorio antes de uso comercial, dado que es una licencia modificada de MIT con posibles restricciones adicionales.
- Idiomas soportados: no disponible; el modelo opera sobre datos numericos, no texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/crystal-perf-1.0-beta
- Modelo base: https://huggingface.co/mistralai/Timestral-209M
- Dataset benchmark Same-Day Buy: https://huggingface.co/datasets/balllvin/crystal-perf-bench-same-day-buy-beta
- Dataset benchmark 5-Day Dip Buy: https://huggingface.co/datasets/balllvin/crystal-perf-bench-dip-limit-beta
- Dataset benchmark 20-Day Sizing: https://huggingface.co/datasets/balllvin/crystal-perf-bench-20d-sizing-beta
- Dataset benchmark Drop Warning: https://huggingface.co/datasets/balllvin/crystal-perf-bench-crash-guard-beta
- Dataset benchmark Unseen Stocks: https://huggingface.co/datasets/balllvin/crystal-perf-bench-unseen-stocks-beta
- Licencia: https://huggingface.co/balllvin/crystal-perf-1.0-beta/blob/main/LICENSE
