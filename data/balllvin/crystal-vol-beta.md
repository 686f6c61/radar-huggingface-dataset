# balllvin/crystal-vol-beta

## Resumen
Crystal Vol Beta es un modelo de series temporales orientado a la prevision de volatilidad realizada en activos financieros (acciones y ETF), desarrollado por el usuario balllvin y publicado en Hugging Face. Se construye sobre el modelo base mistralai/Timestral-209M, un transformer de 209 millones de parametros especializado en series temporales, y se distribuye empaquetado para ONNX Runtime con el objetivo de ejecutarse en CPU sin GPU. Dado un historial reciente de precios de cierre en cualquier intervalo (5m, 15m, 1h, diario, semanal o mensual), el modelo estima la volatilidad anualizada esperada en los proximos 1 a 20 periodos, bandas realistas de baja a alta volatilidad y la direccion del regimen (expansion o enfriamiento de la volatilidad).

El modelo se entrena sobre datos de 1.071 tickers (acciones estadounidenses, cotizaciones internacionales y ETF principales) con historico desde 1990, lo que le permite generalizar a activos no vistos sin reentrenamiento por ticker. La relevancia actual reside en que ofrece una alternativa neuronal compacta (209M de parametros, 800 MB en FP32) a los baselines clasicos de volatilidad (HAR-RV, EWMA, persistencia) y a modelos tabulares como LightGBM, con mejoras medibles en CRPS, cobertura de bandas y deteccion de picos de volatilidad, y con inferencia en CPU en torno a 37 ms por ticker.

La version publicada es una beta ("Beta Preview") evaluada sobre lo que el autor denomina Beta Benchmarks; segun la model card, los modelos Crystal Vol 1.0 con datos curados multi-regimen y benchmarks multi-periodo y multi-mercado estan en desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de series temporales (derivado de mistralai/Timestral-209M) |
| Parametros totales | 209.312.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo incluye ONNX en FP32 y safetensors del modelo base) |
| Idiomas soportados | No disponibles (modelo numerico de series temporales, no de texto) |
| Licencia | mistral-modified-mit (licencia "other" segun metadatos del Hub) |
| Formato de pesos | ONNX (onnxruntime) y safetensors (pesos base del modelo Timestral) |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Tamano del repositorio | 1,7 GB |
| Tamano del paquete ONNX | 800,0 MB (FP32) |
| Modelo base | mistralai/Timestral-209M |
| Libreria declarada | onnxruntime |
| Descargas | 60 |
| Likes | 0 |
| Fecha de creacion | 2026-12-09 |
| Ultima actualizacion | 2026-12-19 |

## Arquitectura y entrenamiento
Crystal Vol Beta parte de Timestral-209M, un transformer de 209M de parametros entrenado para modelar series temporales. El autor lo adapta como predictor de volatilidad realizada, con salida de distribucion cuantilica: prevision puntual de volatilidad anualizada y bandas de rango (banda nominal del 90% con cobertura observada del 90,4%), ademas de una señal de expansion o contraccion de volatilidad frente a la volatilidad reciente. No se detallan en la model card hiperparametros del transformer, funcion de perdida exacta ni estrategia de ajuste fino mas alla de que la evaluacion usa CRPS (Continuous Ranked Probability Score), metrica propia de prevision probabilistica.

El entrenamiento se realizo una unica vez sobre un archivo historico previo al 30 de junio de 2024 con 991 tickers (80 tickers reservados para evaluacion zero-shot) y 7,33 millones de ventanas, frente a las 250.000 ventanas usadas para entrenar los baselines (LightGBM, HAR-RV, EWMA, persistencia). Los datos cubren acciones y ETF de EE. UU., cotizaciones internacionales y ETF principales con precios desde 1990. No se menciona uso de RLHF ni DPO, algo esperable en un modelo numerico de series temporales. La evaluacion se hizo sobre filas out-of-sample identicas para todos los modelos, con 79.163 ventanas entre el 1 de agosto de 2025 y el 7 de diciembre de 2026 en intervalos de 5m, 15m, 1h, 1d y 1W.

## Capacidades
- Prevision de volatilidad realizada anualizada a 1-20 periodos en barras de 5m, 15m, 1h, diario, semanal y mensual.
- Salida probabilistica con bandas de volatilidad calibradas (cobertura del 90,4% frente a la nominal del 90%).
- Estimacion de regimen: detecta si la volatilidad se expande o se contrae respecto al trading reciente.
- Deteccion de picos de volatilidad: llama a expansion del 25% o mas en los proximos 20 dias (precisions del 69,6% en el decil superior de alertas).
- Generalizacion zero-shot a tickers no vistos en entrenamiento, sin reentrenamiento por activo.
- Soporte multi-intervalo temporal (multi-timeframe) con una sola inferencia sobre datos del propio activo.
- Inferencia en CPU: en torno a 37,1 ms por ticker (4 hilos) en un Xeon.
- Exportacion ONNX lista para onnxruntime, pensada para despliegue en entornos sin GPU.
- No dispone de capacidades de generation de texto, razonamiento simbolico, codigo, vision, audio, tool calling ni agentes; es exclusivamente un modelo numerico de series temporales.

## Casos de uso
- Dimensionamiento de posiciones ajustado a volatilidad: el modelo predice la volatilidad anualizada a 20 dias y permite fijar el tamano de posicion para mantener la volatilidad de cartera cerca de un objetivo (por ejemplo, 15%). En el benchmark de Risk Sizing mantuvo el 72,9% de las posiciones en la banda del 10% al 20% de volatilidad frente al 70,2% de LightGBM.
- Alertas de regimen de volatilidad: la señal de expansion masiva (subida del 25% en 20 dias) dispara avisos de riesgo; el decil superior de alertas del modelo acerto en el 69,6% de los casos frente al 59,1% de LightGBM y el 27,7% de la persistencia.
- Fijacion de stops, strikes y limites de riesgo: la prevision de volatilidad a 20 dias en barras diarias aporta un error medio de 9,26 puntos frente a 9,89 de LightGBM y 11,76 de la persistencia, por lo que sirve como insumo directo en motores de gestion de riesgo.
- Volatility targeting intradia: en barras de 5m y 1h el error medio es de 7,54 puntos (6,33 en 5m y 8,20 en 1h), util para ajustar exposicion intradia en mesas de trading que operan con graficos de 5 minutos a 1 hora.
- Analisis de activos nuevos o seguimiento de cobertura amplia: al generalizar a tickers no vistos (error medio de 8,05 puntos en 80 tickers excluidos del entrenamiento), permite valorar volatilidad de acciones de beta alta, ETF de bonos o cotizaciones internacionales sin histórico de ajuste propio.
- Deteccion de sorpresas de volatilidad en carteras de opciones: la banda del 90% del modelo cubre el 90,4% de los resultados realizados en out-of-sample, lo que ayuda a calibrar probabilidades implicitas y spreads de volatilidad.
- Despliegue en entornos sin GPU: el paquete ONNX de 800 MB corre en cualquier CPU estandar en unos 37 ms por ticker, lo que permite integrar el modelo en pipelines de datos o servicios de riesgo en produccion sin costes de acelerador.

## Benchmarks y rendimiento
Los datos disponibles comparan Crystal Vol Beta con baselines clasicos y LightGBM sobre 79.163 ventanas out-of-sample (1 de agosto de 2025 a 7 de diciembre de 2026) en 1.067 acciones y ETF, incluyendo 80 tickers no vistos.

Tabla de error y calibracion:

| Modelo | Error global (CRPS) | Error en tickers vistos | Error en 80 tickers no vistos | Cobertura banda 90% | Tiempo de inferencia (CPU Xeon) | Tamano de paquete |
|---|---:|---:|---:|---:|---:|---:|
| Persistencia (RV20) | 0,29349 | 0,28630 | 0,33497 | 87,9% | baseline | baseline |
| EWMA (lambda = 0,94) | 0,28281 | 0,27502 | 0,32772 | 87,2% | baseline | baseline |
| HAR RV Leverage Ridge | 0,27588 | 0,26860 | 0,31786 | 86,7% | baseline | baseline |
| LightGBM Quantile (250k filas de entrenamiento) | 0,26467 | 0,25932 | 0,29553 | 87,9% | CPU | baseline |
| Crystal Vol Beta | 0,23830 | 0,23641 | 0,24920 | 90,4% | 37,1 ms (1 accion, 4 hilos) | 800,0 MB (FP32) |

Tabla de benchmarks funcionales (mismo archivo out-of-sample):

| Benchmark | Metrica | Mejor es | Crystal Vol Beta | LightGBM | HAR RV | EWMA | Persistencia |
|---|---|---|---:|---:|---:|---:|---:|
| Risk Sizing | On Target | Alto | 72,9% | 70,2% | 68,9% | 66,9% | 63,7% |
| Vol Spike | Top Alerts Hit | Alto | 69,6% | 59,1% | 54,7% | 55,4% | 27,7% |
| Monthly Vol | Error medio | Bajo | 9,26 pts | 9,89 pts | 10,15 pts | 10,78 pts | 11,76 pts |
| Intraday Vol | Error medio | Bajo | 7,54 pts | 9,29 pts | 10,32 pts | 12,39 pts | 11,97 pts |
| Unseen Stocks | Error medio | Bajo | 8,05 pts | 9,38 pts | 10,23 pts | 11,40 pts | 11,72 pts |
| Indice global | Compuesto | Alto | 114,0 | 105,3 | 100,8 | 94,1 | 85,7 |

Desglose por benchmark segun la model card:
- Risk Sizing (23.191 ventanas diarias): el modelo mantuvo el 72,9% de las posiciones en banda del 10% al 20% (4,19 puntos de desviacion media), redujo las sobreexposiciones de volatilidad por encima del 25% al 7,8% frente al 9,4% de LightGBM y el 10,8% de la persistencia; la volatilidad realizada media quedo en 16,8% frente a un objetivo del 15,0%.
- Vol Spike (23.191 ventanas, tasa base del 29,0%): el decil superior de alertas acerto en el 69,6% de los casos; el decil inferior solo tuvo picos el 2,8% de las veces; el 30,4% de las alertas del decil superior no se materializaron.
- Monthly Vol (23.191 ventanas): error medio de 9,26 puntos y 48,2% dentro de los 5 puntos; en regimenes planos la persistencia (4,02) supero ligeramente al modelo (4,31), mientras que en cambios de regimen de 10 o mas puntos el modelo logro 17,59 frente a 24,78 de la persistencia.
- Intraday Vol (20.474 ventanas, 203 tickers): 7,54 puntos de error medio (6,33 en 5m, 8,20 en 1h); el 57,2% dentro de 5 puntos y el 90,6% dentro de la banda del 90% (80,1% para LightGBM); el error en 1h es mayor por huecos nocturnos.
- Unseen Stocks (11.700 ventanas en 80 tickers no vistos, de 5m a 1W): 8,05 puntos de error medio, 54,3% dentro de 5 puntos, 90,5% dentro de la banda del 90%, con saltos de 20 o mas puntos reducidos al 8,8% frente al 16,0% de la persistencia.

## Requisitos de hardware
- Inferencia: el modelo esta optimizado para CPU; se reportan 37,1 ms por ticker con 4 hilos en un Intel Xeon.
- Memoria: el paquete ONNX en FP32 ocupa 800,0 MB y el repositorio completo 1,7 GB; la VRAM o RAM necesaria para inferencia no se detalla en la informacion disponible, aunque por tamano del paquete debe reservarse al menos ese espacio en memoria.
- GPU recomendadas: no se requieren; no se publican recomendaciones ni mediciones en GPU (no disponible).
- Compatibilidad con GPU de consumo: irrelevante en el diseno, ya que el objetivo es ejecucion en CPU estandar (no se especifican requisitos de GPU).
- Opciones de despliegue: onnxruntime (libreria declarada y formato ONNX del paquete principal); pesos base en safetensors de mistralai/Timestral-209M si se desea reexportar. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no son aplicables a un modelo numerico de series temporales.
- Latencia y throughput: 37,1 ms por ticker (4 hilos, Xeon); no se publican cifras de throughput para lotes ni en otros procesadores.

## Comparativa con modelos similares

| Caracteristica | Crystal Vol Beta | LightGBM Quantile | HAR RV Leverage Ridge | EWMA (lambda = 0,94) | Persistencia (RV20) |
|---|---|---|---|---|---|
| Tipo | Transformer de series temporales (209M) | GBDT tabular | Regresion estadistica | Media movil ponderada | Baseline trivial |
| Ventana de entrada | Multi-intervalo (5m a 1W) | Features tabulares | Features HAR | Retornos | Retornos |
| Error global (CRPS) | 0,23830 | 0,26467 | 0,27588 | 0,28281 | 0,29349 |
| Error en tickers no vistos | 0,24920 | 0,29553 | 0,31786 | 0,32772 | 0,33497 |
| Cobertura banda 90% | 90,4% | 87,9% | 86,7% | 87,2% | 87,9% |
| Licencia | mistral-modified-mit | No aplica (no publicado en la informacion disponible) | No aplica | No aplica | No aplica |
| Disponibilidad | Paquete ONNX en Hugging Face | Baseline evaluado, no empaquetado | Baseline evaluado, no empaquetado | Baseline evaluado, no empaquetado | Baseline evaluado, no empaquetado |

No se han identificado en la informacion disponible otros modelos neuronales de prevision de volatilidad comparables publicados con datos de benchmark.

## Limitaciones y advertencias
- Es una version beta ("Beta Preview"): el autor indica que los modelos Crystal Vol 1.0 entrenados sobre datos multi-regimen y con benchmarks multi-periodo y multi-mercado estan en progreso.
- Tasa de acierto imperfecta: el 30,4% de las alertas del decil superior de Vol Spike no se materializaron; las noticias no programadas no dejan señal en los precios y pueden provocar saltos fuera de la banda.
- En regimenes de volatilidad plana, la persistencia simple puede superar al modelo (4,02 frente a 4,31 de error en Monthly Vol).
- Los eventos corporativos sorpresivos siguen causando valores atipicos, como se reconoce en el benchmark de tickers no vistos.
- El error en barras de 1h es mayor que en 5m (8,20 frente a 6,33 puntos) por huecos nocturnos.
- El entrenamiento solo considera datos previos al 30 de junio de 2024; la validez en regimenes de mercado posteriores no garantizada mas alla del periodo evaluado.
- Licencia mistral-modified-mit: conviene revisar el archivo LICENSE del repositorio antes de uso comercial, porque hereda condiciones de la licencia del modelo base mistralai/Timestral-209M.
- No hay datos de idiomas ni de rendimiento fuera del dominio de volatilidad de acciones y ETF; no es un modelo de proposito general.
- La documentacion no detalla la longitud de contexto, la cuantizacion admitida ni el rendimiento en GPU; estas carencias complican la planificacion de despliegues fuera del escenario CPU/ONNX reportado.
- Riesgo de sobreajuste a los benchmarks propios: los datos de benchmark los publica el mismo autor y los archivos resultan de muestreo y evaluacion parcial (por ejemplo, baselines con 250k ventanas frente a 7,33M del modelo).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/balllvin/crystal-vol-beta
- Modelo base: https://huggingface.co/mistralai/Timestral-209M
- Dataset de benchmark Risk Sizing: https://huggingface.co/datasets/balllvin/crystal-vol-bench-risk-sizing-beta
- Dataset de benchmark Vol Spike: https://huggingface.co/datasets/balllvin/crystal-vol-bench-storm-alert-beta
- Dataset de benchmark Monthly Vol: https://huggingface.co/datasets/balllvin/crystal-vol-bench-month-swings-beta
- Dataset de benchmark Intraday Vol: https://huggingface.co/datasets/balllvin/crystal-vol-bench-intraday-chop-beta
- Dataset de benchmark Unseen Stocks: https://huggingface.co/datasets/balllvin/crystal-vol-bench-unseen-stocks-beta
- Imagen de benchmarks citada en la model card: assets/benchmarks_vol.png (relativo al repositorio del modelo)
