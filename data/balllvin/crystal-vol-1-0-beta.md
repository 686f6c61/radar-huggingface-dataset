# balllvin/crystal-vol-1.0-beta

## Resumen

Crystal Vol Beta es un modelo de prediccion de volatilidad financiera desarrollado por el usuario independiente balllvin. No es un modelo de lenguaje: es un modelo de series temporales especializado en finanzas cuantitativas que, a partir de precios de cierre recientes, predice la volatilidad anualizada esperada de una accion o ETF en un horizonte de 1 a 20 barras, junto con bandas de volatilidad realistas y una indicacion de si la volatilidad se expande o se enfría.

El modelo se construye sobre mistralai/Timestral-209M, un modelo base de Mistral AI orientado a series temporales, y se distribuye principalmente en formato ONNX para ejecucion en CPU. Cuenta con 209.312.256 parametros y esta entrenado sobre datos de 1.071 acciones estadounidenses, listados internacionales y ETFs principales con historico desde 1990, lo que le permite generalizar a tickers no vistos sin reentrenamiento por activo.

Su relevancia actual radica en que ofrece predicciones de volatilidad calibradas (cobertura del 90,4% en bandas del 90%) con latencia inferior a 40 ms por ticker en CPU estandar, superando a lineas base clasicas como HAR-RV, EWMA, persistencia y LightGBM en todos los marcos temporales evaluados. Es una version beta, con modelos completos 1.0 en desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en mistralai/Timestral-209M (modelo de series temporales); detalles internos no disponibles |
| Parametros totales | 209.312.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (horizonte de prediccion de 1 a 20 barras) |
| Tipos de cuantizacion | FP32 (tamano de paquete 800,0 MB); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible (no aplica, modelo numerico de series temporales) |
| Licencia | mistral-modified-mit |
| Formato de pesos | safetensors y ONNX (libreria onnxruntime) |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Timestral-209M, un modelo base de Mistral AI disenado para series temporales, y se adapta como predictor de volatilidad realizada. La arquitectura concreta (transformer, hibrida u otra) no se detalla en la informacion disponible; los tags indican soporte multi-timeframe y ejecucion en CPU mediante ONNX Runtime.

El entrenamiento se realizo sobre un archivo historico previo al 2024-06-30 que cubre 991 tickers (de 1.071 totales, excluyendo 80 reservados para evaluacion zero-shot), con datos de precios desde 1990. Crystal Vol Beta se entreno sobre 7,33 millones de ventanas, frente a las 250.000 usadas por las lineas base LightGBM. No se especifica en la informacion disponible si hubo RLHF, DPO ni la composicion exacta del dataset mas alla de la cobertura de activos y marcos temporales (5m, 15m, 1h, diario, semanal y mensual).

## Capacidades

- Prediccion de volatilidad anualizada esperada para horizontes de 1 a 20 barras.
- Generacion de bandas de volatilidad baja-alta calibradas (cobertura del 90,4% en banda del 90%).
- Deteccion de expansion o enfriamiento de volatilidad respecto al trading reciente.
- Funcionamiento multi-timeframe: intervalos de 5m, 15m, 1h, diario, semanal y mensual.
- Generalizacion zero-shot a tickers no vistos (acciones, ETFs, bonos, nombres internacionales pequenos).
- Ejecucion en CPU estandar sin GPU, con latencia de 37,1 ms por accion (4 hilos en CPU Xeon).
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues: es un modelo numerico de series temporales.

## Casos de uso

- Dimensionamiento de cartera por volatilidad objetivo: el modelo estima la volatilidad a 20 dias para ajustar el tamano de posicion y mantener la volatilidad anualizada cerca del 15%, con un 72,9% de posiciones dentro de la banda del 10% al 20% en las pruebas.
- Alertas de picos de volatilidad: detecta incrementos del 25% o mas en la volatilidad a 20 dias con una tasa de acierto del 69,6% en el decil superior de alertas, util para coberturas o reduccion de riesgo.
- Fijacion de stops y strikes de opciones: la prediccion de volatilidad a 20 dias en barras diarias (error medio de 9,26 puntos) sirve para calibrar niveles de stop y primas de opciones.
- Trading intradia: con barras de 5m y 1h (error medio de 7,54 puntos) permite ajustar riesgo en estrategias de alta frecuencia o day trading.
- Analisis de activos desconocidos: al generalizar zero-shot (error medio de 8,05 puntos en 80 tickers no vistos), permite evaluar volatilidad de acciones internacionales o ETFs sin historico previo de entrenamiento.
- Construccion de carteras y asignacion de capital: las bandas de volatilidad calibradas permiten estimar escenarios de riesgo y ajustar exposiciones en ETFs de bonos, growth de alta beta o nombres internacionales.
- Integracion en pipelines de riesgo en produccion: su ejecucion en CPU con ONNX Runtime y latencia inferior a 40 ms facilita el despliegue en sistemas de gestion de riesgo sin infraestructura GPU.

## Benchmarks y rendimiento

Resultados out-of-sample del 2025-08-01 al 2026-12-09 sobre 79.163 ventanas de prediccion, 1.067 acciones y ETFs (incluidos 80 tickers no vistos), en barras de 5m, 15m, 1h, diario y semanal.

| Modelo | Error global (CRPS) | Error tickers vistos | Error 80 tickers no vistos | Cobertura banda 90% | Tiempo de inferencia (CPU Xeon) | Tamano del paquete |
|---|---:|---:|---:|---:|---:|---:|
| Persistencia (RV20) | 0,29349 | 0,28630 | 0,33497 | 87,9% | linea base | linea base |
| EWMA (lambda = 0,94) | 0,28281 | 0,27502 | 0,32772 | 87,2% | linea base | linea base |
| HAR RV Leverage Ridge | 0,27588 | 0,26860 | 0,31786 | 86,7% | linea base | linea base |
| LightGBM Quantile (250k filas) | 0,26467 | 0,25932 | 0,29553 | 87,9% | CPU | linea base |
| Crystal Vol Beta | 0,23830 | 0,23641 | 0,24920 | 90,4% | 37,1 ms (1 accion, 4 hilos) | 800,0 MB (FP32) |

Resultados por benchmark especifico:

| Benchmark | Metrica | Crystal Vol Beta | LightGBM | HAR RV | EWMA | Persistencia |
|---|---|---:|---:|---:|---:|---:|
| Risk Sizing | On Target (mayor mejor) | 72,9% | 70,2% | 68,9% | 66,9% | 63,7% |
| Vol Spike | Top Alerts Hit (mayor mejor) | 69,6% | 59,1% | 54,7% | 55,4% | 27,7% |
| Monthly Vol | Avg Error (menor mejor) | 9,26 pts | 9,89 pts | 10,15 pts | 10,78 pts | 11,76 pts |
| Intraday Vol | Avg Error (menor mejor) | 7,54 pts | 9,29 pts | 10,32 pts | 12,39 pts | 11,97 pts |
| Unseen Stocks | Avg Error (menor mejor) | 8,05 pts | 9,38 pts | 10,23 pts | 11,40 pts | 11,72 pts |
| Overall Index | Composite (mayor mejor) | 114,0 | 105,3 | 100,8 | 94,1 | 85,7 |

## Requisitos de hardware

- Inferencia en CPU estandar: latencia de 37,1 ms por accion con 4 hilos en CPU Xeon; no requiere GPU.
- VRAM estimada: no aplica para el despliegue ONNX en CPU; el paquete FP32 ocupa 800,0 MB.
- GPU recomendadas: no disponibles ni necesarias; el modelo esta optimizado para CPU.
- Cabe en cualquier consumer GPU y en CPU convencional; el despliegue principal es onnxruntime.
- Opciones de despliegue: ONNX Runtime (libreria declarada); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan indicadas y probablemente no apliquen a este tipo de modelo.
- Throughput: no disponible mas alla de la latencia por ticker indicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Error global (CRPS) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Crystal Vol Beta | 209,3 M | 1-20 barras | 0,23830 | mistral-modified-mit | Hugging Face (beta) |
| LightGBM Quantile | no disponible | 1-20 barras | 0,26467 | no disponible | linea base interna |
| HAR RV Leverage Ridge | no disponible | 1-20 barras | 0,27588 | no disponible | linea base clasica |
| EWMA (lambda = 0,94) | no aplica | 1-20 barras | 0,28281 | no aplica | metodo estadistico |
| Persistencia (RV20) | no aplica | 1-20 barras | 0,29349 | no aplica | metodo estadistico |

## Limitaciones y advertencias

- Version beta: evaluada en Beta Benchmarks; los modelos completos Crystal Vol 1.0 con datos multi-regimen y benchmarks multi-periodo y multi-mercado estan en progreso.
- El 30,4% de las alertas del decil superior de picos de volatilidad no se materializaron; las noticias no programadas carecen de senal en los precios.
- En regimenes planos, la persistencia (4,02) supero ligeramente a Crystal Vol Beta (4,31) en error.
- El error en barras de 1h es mayor (8,20) debido a los gaps nocturnos.
- Los eventos corporativos sorpresivos siguen causando valores atipicos en las predicciones.
- No es un modelo de lenguaje: no soporta generacion de texto, codigo, vision, tool calling ni capacidades multilingues.
- La licencia mistral-modified-mit puede imponer restricciones para uso comercial; debe revisarse el archivo LICENSE antes de desplegar en produccion.
- No se dispone de informacion sobre sesgos, idiomas ni cuantizaciones alternativas a FP32.
- Solo cubre acciones y ETFs estadounidenses e internacionales principales; la cobertura fuera de ese universo no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/crystal-vol-1.0-beta
- Modelo base: https://huggingface.co/mistralai/Timestral-209M
- Dataset Risk Sizing: https://huggingface.co/datasets/balllvin/crystal-vol-bench-risk-sizing-beta
- Dataset Vol Spike: https://huggingface.co/datasets/balllvin/crystal-vol-bench-storm-alert-beta
- Dataset Monthly Vol: https://huggingface.co/datasets/balllvin/crystal-vol-bench-month-swings-beta
- Dataset Intraday Vol: https://huggingface.co/datasets/balllvin/crystal-vol-bench-intraday-chop-beta
- Dataset Unseen Stocks: https://huggingface.co/datasets/balllvin/crystal-vol-bench-unseen-stocks-beta
