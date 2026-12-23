# balllvin/crystal-vol-1.0-beta

## Resumen

Crystal Vol Beta es un modelo de series temporales orientado a la prediccion de volatilidad realizada en activos financieros (acciones y ETF), desarrollado por el usuario balllvin. Se construye sobre el modelo base mistralai/Timestral-209M (209 millones de parametros) y se distribuye en formato ONNX para ejecucion en CPU, sin necesidad de GPU. Predice la volatilidad anualizada esperada en un horizonte de 1 a 20 barras, junto con bandas de volatilidad realistas y una indicacion de si la volatilidad se expande o se contrae respecto al regimen reciente.

El modelo se entrena sobre datos de precio de 1.071 tickers estadounidenses, listados internacionales y ETF principales con historial desde 1990, lo que permite su uso zero-shot sobre activos no vistos sin reentrenamiento por ticker. Soporta multiples intervalos temporales (5m, 15m, 1h, diario, semanal y mensual) y esta pensado para gestores cuantitativos y desarrolladores que necesitan senales de volatilidad de baja latencia en infraestructura estandar de CPU.

Esta es una version beta (beta preview) evaluada sobre benchmarks propios; el autor indica que los modelos Crystal Vol 1.0 completos, entrenados con datos multi-regimen curados y benchmarks multi-periodo y multi-mercado, estan en progreso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en mistralai/Timestral-209M (transformer de series temporales); detalles internos no disponibles |
| Parametros totales | 209.312.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (horizonte de prediccion de 1 a 20 barras) |
| Tipos de cuantizacion | FP32 (tamano de paquete 800,0 MB); otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | mistral-modified-mit (licencia "other" en el Hub) |
| Formato de pesos | ONNX (libreria onnxruntime), safetensors |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Timestral-209M, un modelo base de 209 millones de parametros orientado a series temporales, y se distribuye como grafo ONNX para inferencia en CPU mediante onnxruntime. La model card no detalla la arquitectura interna concreta (numero de capas, atencion, mecanismo de tokenizacion de series) ni el esquema de entrenamiento (funcion de perdida, RLHF/DPO, decodificacion especulativa u otras innovaciones). No hay informacion disponible sobre estos aspectos.

Los datos de entrenamiento cubren 1.071 tickers (991 usados en entrenamiento y 80 excluidos como conjunto no visto) con historial desde 1990 y ventanas de entrenamiento hasta el 30 de junio de 2024. El conjunto de entrenamiento de Crystal Vol Beta comprende 7,33 millones de ventanas, frente a un submuestreo de 250.000 ventanas usado para los baselines (LightGBM, HAR RV, EWMA, Persistence). La evaluacion out-of-sample se realiza sobre 79.163 ventanas de prediccion entre el 1 de agosto de 2025 y el 7-9 de diciembre de 2026, abarcando 1.067 acciones y ETF en intervalos de 5m, 15m, 1h, 1d y 1W.

## Capacidades

- Prediccion de volatilidad anualizada esperada en horizontes de 1 a 20 barras.
- Generacion de bandas de volatilidad baja-alta calibradas (cobertura del 90% aproximadamente).
- Deteccion de expansion o contraccion de volatilidad respecto al regimen reciente.
- Soporte multi-timeframe: intervalos de 5m, 15m, 1h, diario, semanal y mensual.
- Funcionamiento zero-shot sobre tickers no vistos en entrenamiento (acciones, ETF, listados internacionales).
- Inferencia en CPU en menos de 40 ms por ticker (37,1 ms medido en Xeon con 4 hilos).
- No dispone de capacidades linguisticas, vision, audio, tool calling ni agentes; es un modelo numerico de forecasting.

## Casos de uso

- Dimensionamiento de posiciones por objetivo de volatilidad: el modelo estima la volatilidad futura a 20 dias para ajustar el tamano de posicion y mantener la volatilidad de cartera cerca de un objetivo (por ejemplo, 15% anualizado). En el benchmark Risk Sizing alcanza un 72,9% de acierto en la banda objetivo.
- Alertas de picos de volatilidad: detecta incrementos del 25% o mas en la volatilidad futura a 20 dias respecto a la volatilidad reciente, util para sistemas de gestion de riesgo y coberturas. En el benchmark Vol Spike el decil superior de alertas acierta un 69,6%.
- Fijacion de stops y strikes de opciones: las bandas de volatilidad calibradas permiten fijar niveles de stop-loss y precios de ejercicio mas realistas en estrategias de opciones y gestion de riesgo diaria.
- Trading intradia: con intervalos de 5m y 1h, el modelo ofrece estimaciones de volatilidad a 20 barras para estrategias de trading de alta frecuencia y control de exposicion intradia (error medio de 7,54 puntos en el benchmark Intraday Vol).
- Analisis de activos nuevos o internacionales: al funcionar zero-shot sobre tickers no vistos, permite evaluar volatilidad de acciones poco cubiertas, ETF sectoriales o listados internacionales sin reentrenar (error medio de 8,05 puntos en el benchmark Unseen Stocks).
- Monitorizacion de regimen de mercado: la indicacion de expansion o contraccion de volatilidad sirve para construir indicadores de regimen que ajusten la exposicion global de una cartera.
- Integracion en pipelines cuantitativos en CPU: al ejecutarse en onnxruntime con menos de 40 ms por ticker y un paquete de 800 MB en FP32, puede desplegarse en servidores sin GPU para scoring batch o en tiempo casi real.

## Benchmarks y rendimiento

Resultados out-of-sample del 1 de agosto de 2025 al 9 de diciembre de 2026 sobre 79.163 ventanas de prediccion (1.067 acciones y ETF, incluidos 80 tickers no vistos). Menor error (CRPS) es mejor; una banda del 90% bien calibrada deberia cubrir aproximadamente el 90% de los resultados realizados.

| Modelo | Error global (CRPS) | Error en tickers vistos | Error en 80 tickers no vistos | Cobertura banda 90% | Tiempo de inferencia (CPU Xeon) | Tamano del paquete |
|---|---:|---:|---:|---:|---:|---:|
| Persistence (RV20) | 0,29349 | 0,28630 | 0,33497 | 87,9% | baseline | baseline |
| EWMA (lambda = 0,94) | 0,28281 | 0,27502 | 0,32772 | 87,2% | baseline | baseline |
| HAR RV Leverage Ridge | 0,27588 | 0,26860 | 0,31786 | 86,7% | baseline | baseline |
| LightGBM Quantile (250k filas) | 0,26467 | 0,25932 | 0,29553 | 87,9% | CPU | baseline |
| Crystal Vol Beta | 0,23830 | 0,23641 | 0,24920 | 90,4% | 37,1 ms (1 accion, 4 hilos) | 800,0 MB (FP32) |

Resultados por benchmark especifico (beta):

| Benchmark | Metrica | Mejor si | Crystal Vol Beta | LightGBM | HAR RV | EWMA | Persistence |
|---|---|---|---:|---:|---:|---:|---:|
| Risk Sizing | On Target | Alto | 72,9% | 70,2% | 68,9% | 66,9% | 63,7% |
| Vol Spike | Top Alerts Hit | Alto | 69,6% | 59,1% | 54,7% | 55,4% | 27,7% |
| Monthly Vol | Error medio | Bajo | 9,26 pts | 9,89 pts | 10,15 pts | 10,78 pts | 11,76 pts |
| Intraday Vol | Error medio | Bajo | 7,54 pts | 9,29 pts | 10,32 pts | 12,39 pts | 11,97 pts |
| Unseen Stocks | Error medio | Bajo | 8,05 pts | 9,38 pts | 10,23 pts | 11,40 pts | 11,72 pts |
| Indice global | Compuesto | Alto | 114,0 | 105,3 | 100,8 | 94,1 | 85,7 |

Detalles adicionales por benchmark:
- Risk Sizing (23.191 ventanas diarias): mantuvo el 72,9% de posiciones en la banda 10%-20% (4,19 pts de error medio); redujo sobrepasos de volatilidad superiores al 25% al 7,8% (frente a 9,4% de LightGBM y 10,8% de Persistence); la volatilidad realizada media fue 16,8% frente al objetivo del 15,0%.
- Vol Spike (23.191 ventanas, tasa base 29,0%): el decil superior de alertas acerto un 69,6% de picos reales; el decil inferior solo tuvo picos el 2,8% de las veces; el 30,4% de alertas del decil superior no se materializaron.
- Monthly Vol (23.191 ventanas): error medio de 9,26 pts (48,2% dentro de 5 pts); mayor ventaja en cambios de regimen de 10+ pts (17,59 frente a 24,78 de Persistence); Persistence (4,02) supero ligeramente a Crystal Vol Beta (4,31) en regimenes planos.
- Intraday Vol (20.474 ventanas, 203 tickers): error medio de 7,54 pts (6,33 en 5m, 8,20 en 1h); 57,2% dentro de 5 pts y 90,6% dentro de la banda del 90% (80,1% LightGBM); mayor error en 1h por huecos nocturnos.
- Unseen Stocks (11.700 ventanas, 80 tickers excluidos, 5m a 1W): error medio de 8,05 pts (54,3% dentro de 5 pts); 90,5% dentro de la banda del 90% y errores superiores a 20 pts reducidos al 8,8% (16,0% Persistence).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo principal; el modelo se ejecuta en CPU con onnxruntime. El paquete FP32 ocupa 800,0 MB.
- GPU recomendadas: no se especifican; el diseno es CPU-first. No hay datos de despliegue en GPU.
- Compatibilidad con GPU de consumo: no disponible; el modelo no requiere GPU.
- Opciones de despliegue: onnxruntime (libreria declarada en el Hub) en CPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 37,1 ms por accion en CPU Xeon con 4 hilos; la model card indica menos de 40 ms por ticker sin GPU. El throughput para lotes grandes no esta disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables de la misma categoria (forecasting de volatilidad basado en transformers de series temporales) con datos verificables en la informacion proporcionada. La comparativa disponible en la model card es frente a baselines estadisticos y de machine learning clasico (Persistence RV20, EWMA, HAR RV Leverage Ridge y LightGBM Quantile), cuyos resultados se recogen en la seccion de benchmarks.

| Modelo | Parametros | Contexto | Rendimiento (CRPS global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crystal Vol Beta | 209,3 M | No disponible | 0,23830 | mistral-modified-mit | Hugging Face (ONNX, safetensors) |
| LightGBM Quantile | No disponible | No aplica | 0,26467 | No disponible | Baseline del benchmark |
| HAR RV Leverage Ridge | No disponible | No aplica | 0,27588 | No disponible | Baseline del benchmark |
| EWMA (lambda = 0,94) | No disponible | No aplica | 0,28281 | No disponible | Baseline del benchmark |
| Persistence (RV20) | No disponible | No aplica | 0,29349 | No disponible | Baseline del benchmark |

## Limitaciones y advertencias

- Version beta: los resultados corresponden a benchmarks beta del autor; los modelos Crystal Vol 1.0 completos estan en progreso y pueden cambiar el rendimiento.
- Riesgo de alucinacion en sentido estadistico: el 30,4% de las alertas del decil superior de Vol Spike no se materializaron como picos reales; eventos corporativos imprevistos o noticias no programadas no tienen senal en los precios y causan valores atipicos.
- En regimenes de volatilidad plana, Persistence (4,02) supero ligeramente al modelo (4,31) en el benchmark Monthly Vol.
- El error en intervalos de 1h es mayor (8,20 pts) que en 5m (6,33 pts) debido a los huecos nocturnos.
- En Risk Sizing, la volatilidad realizada media fue 16,8% frente al objetivo del 15,0%, es decir, el modelo tiende a sobreestimar ligeramente la volatilidad realizada en ese escenario.
- Licencia mistral-modified-mit: es necesario revisar el archivo LICENSE del repositorio antes de uso comercial; las condiciones concretas no estan detalladas en la informacion disponible.
- No hay informacion sobre sesgos, cobertura de mercados fuera de EE. UU. y listados internacionales mas alla de lo indicado, ni sobre el comportamiento en activos distintos de acciones y ETF.
- El modelo no es linguistico: no soporta generacion de texto, codigo, vision ni tool calling.
- El tamano del paquete FP32 (800 MB) puede ser relevante en despliegues con restricciones de memoria o de ancho de banda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/crystal-vol-1.0-beta
- Modelo base: https://huggingface.co/mistralai/Timestral-209M
- Dataset benchmark Risk Sizing: https://huggingface.co/datasets/balllvin/crystal-vol-bench-risk-sizing-beta
- Dataset benchmark Vol Spike: https://huggingface.co/datasets/balllvin/crystal-vol-bench-storm-alert-beta
- Dataset benchmark Monthly Vol: https://huggingface.co/datasets/balllvin/crystal-vol-bench-month-swings-beta
- Dataset benchmark Intraday Vol: https://huggingface.co/datasets/balllvin/crystal-vol-bench-intraday-chop-beta
- Dataset benchmark Unseen Stocks: https://huggingface.co/datasets/balllvin/crystal-vol-bench-unseen-stocks-beta
- Imagen de benchmarks: https://huggingface.co/balllvin/crystal-vol-1.0-beta/blob/main/assets/benchmarks_vol.png
