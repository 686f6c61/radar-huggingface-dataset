# balllvin/crystal-perf-1.0-beta

## Resumen

Crystal Perf 1.0 Beta es un modelo de series temporales orientado a finanzas, desarrollado por el usuario de Hugging Face balllvin y publicado como preview en fase beta. Deriva del modelo base mistralai/Timestral-209M (209,3 millones de parametros) y se distribuye en formato ONNX optimizado para inferencia en CPU con cuantizacion INT8. Su tarea no es generar texto, sino pronosticar la distribucion de retornos de precio de acciones y ETF en horizontes de 1 a 20 barras, ofreciendo escenarios de downside, mediana esperada, upside, probabilidad de cierre al alza y una puntuacion de entrada ajustada por riesgo.

El modelo se entrena de forma universal sobre un archivo historico de 1.071 tickers estadounidenses, listados internacionales y ETF principales, con historiales que se remontan a 1990. Acepta tan solo 30 precios de cierre recientes de cualquier ticker, incluso no visto en entrenamiento, y funciona en intervalos de 5 minutos, 15 minutos, 1 hora, diario, semanal y mensual. Su relevancia actual reside en que ofrece un pipeline de forecasting cuantitativo listo para CPU (unos 18 ms por accion, sin GPU), con benchmarks publicados frente a Random Walk y LightGBM.

La ficha describe la version beta, por lo que los datos de rendimiento corresponden a benchmarks beta y el autor indica que los modelos Crystal Perf 1.0 completos estan en desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en mistralai/Timestral-209M (modelo de series temporales); detalles internos no disponibles |
| Parametros totales | 209.312.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; acepta desde 30 precios de cierre recientes como entrada minima |
| Tipos de cuantizacion | INT8 (paquete de 273,5 MB); pesos originales en safetensors |
| Idiomas soportados | No aplica (modelo numerico de series temporales); no disponibles |
| Licencia | mistral-modified-mit (etiquetada como "other" con license_name mistral-modified-mit) |
| Formato de pesos | ONNX (onnxruntime) y safetensors |
| Tamano del repositorio | 2,0 GB |
| Libreria | onnxruntime |
| Modelo base | mistralai/Timestral-209M |
| Intervalos soportados | 5m, 15m, 1h, diario, semanal, mensual |
| Horizonte de prediccion | 1 a 20 barras |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Timestral-209M, un modelo de 209 millones de parametros especializado en series temporales. La model card no detalla la arquitectura interna (atencion, capas, mecanismo de estado), por lo que no se dispone de informacion sobre si es transformer puro, hibrido o basado en SSM. Lo que si se indica es que Crystal Perf Beta se entrena como un pronosticador universal sobre 1.071 tickers (acciones estadounidenses, listados internacionales y ETF principales) con historiales desde 1990, y que se evalua sobre 80 tickers no vistos durante el entrenamiento.

El entrenamiento se realizo sobre un archivo previo al 30 de junio de 2024 con 991 tickers (excluyendo los 80 no vistos) y 7,33 millones de ventanas, frente a un submuestreo de 250.000 ventanas para las lineas base. La evaluacion out-of-sample cubre del 1 de agosto de 2025 al 9 de diciembre de 2026, con 79.163 ventanas de pronostico sobre 1.067 acciones y ETF. No se mencionan datos sobre RLHF, DPO ni tecnicas de alineacion, algo coherente con un modelo de forecasting numerico.

La innovacion tecnica destacable es el enfoque de pronostico distribucional: en lugar de un unico precio objetivo, el modelo estima intervalos de retorno calibrados (90% de cobertura), probabilidad de cierre al alza y una puntuacion de entrada ajustada por riesgo, todo en un unico pase de inferencia en CPU.

## Capacidades

- Pronostico distribucional de retornos de precio para acciones y ETF en horizontes de 1 a 20 barras.
- Estimacion de escenarios de downside conservador, mediana esperada y upside.
- Calculo de probabilidad de cierre al alza.
- Puntuacion de entrada ajustada por riesgo (entry score).
- Deteccion de riesgo de cola (drop warning) para caidas del 10% o superiores en las siguientes 20 barras.
- Soporte multi-timeframe: 5m, 15m, 1h, diario, semanal y mensual.
- Funcionamiento zero-shot sobre tickers no vistos en entrenamiento con tan solo 30 precios de cierre.
- Inferencia en CPU sin GPU, con onnxruntime y numpy como unicas dependencias de runtime.
- No dispone de generacion de texto, tool calling, agentes ni capacidades multilingues, al ser un modelo numerico especializado.

## Casos de uso

- Gestion de riesgo de cartera: el modelo estima intervalos de retorno del 90% y probabilidad de cierre al alza para cada posicion, permitiendo fijar stops y tamanos de posicion con una distribucion calibrada en lugar de un unico objetivo puntual.
- Dimensionamiento de posiciones (position sizing): en el benchmark 20-Day Sizing, el modelo logra limitar la caida mensual 1-en-10 al 10% con un error de 2 dolares sobre un presupuesto de 1.000 dolares, lo que lo hace adecuado para calcular exposicion maxima por activo.
- Alertas de riesgo de cola: la capacidad de drop warning detecta el 76,9% de las caidas del 10% o superiores en 20 barras, util para sistemas de vigilancia que avisan antes de eventos de drawdown.
- Ejecucion de ordenes limitadas intradia: con intervalos de 5m y 15m, el modelo puede apoyar la colocacion de ordenes limit de compra con mayor tasa de ejecucion (49,9% frente a 22,5% de LightGBM en el benchmark Same-Day Buy).
- Analisis de tickers nuevos sin reentrenamiento: al aceptar 30 precios de cierre de cualquier activo, sirve para cubrir listados internacionales o activos incorporados recientemente al universo de analisis sin necesidad de reentrenar.
- Servicio de forecasting en produccion sobre CPU: con 17,9 ms por accion y 115,2 acciones por segundo en lotes de 32 sobre un Xeon W-1250 de 6 nucleos, es viable desplegar un servicio de pronostico para cientos de tickers en infraestructura sin GPU.
- Backtesting cuantitativo: los benchmarks publicados y los datasets asociados permiten integrar el modelo como componente en pipelines de investigacion de estrategias de compra en dip o sizing mensual.

## Benchmarks y rendimiento

Resultados out-of-sample entre el 1 de agosto de 2025 y el 9 de diciembre de 2026 sobre 79.163 ventanas de pronostico en 1.067 acciones y ETF, incluyendo 80 tickers no vistos. Menor CRPS es mejor; una cobertura del 90% bien calibrada captura aproximadamente el 90% de los movimientos reales.

| Modelo | Error global (CRPS) | Error en tickers vistos | Error en 80 tickers no vistos | Cobertura del rango 90% | Tiempo de inferencia (CPU Xeon) | Tamano del paquete |
|---|---:|---:|---:|---:|---:|---:|
| Random Walk (historial empirico) | 1,91462 | 1,90164 | 1,98943 | 89,0% | linea base | linea base |
| LightGBM Quantile (250k filas) | 1,90699 | 1,89136 | 1,99712 | 88,6% | CPU | linea base |
| Crystal Perf Beta | 1,87954 | 1,87020 | 1,93343 | 88,6% | 17,9 ms (1 accion, 6t) | 273,5 MB (INT8) |

Resultados por benchmark beta:

| Benchmark | Metrica | Mejor | Crystal Perf Beta | LightGBM | Random Walk |
|---|---|---|---:|---:|---:|
| Same-Day Buy | Ahorro / 10k | Alto | +3,19 $ | +4,24 $ | +3,53 $ |
| 5-Day Dip Buy | Ahorro / 10k | Alto | -21,55 $ | -23,02 $ | -22,75 $ |
| 20-Day Sizing | Desvio vs 1k | Bajo | 2 $ | 35 $ | 14 $ |
| Drop Warning | Caidas detectadas | Alto | 76,9% | 74,6% | 76,5% |
| Unseen Stocks | Anchura del rango | Bajo | 21,1% | 22,2% | 25,0% |
| Indice global | Compuesto | Alto | 106,7 | 96,1 | 97,2 |

Datos adicionales relevantes: la tasa de ejecucion en Same-Day Buy es del 49,9% frente al 22,5% de LightGBM; en 5-Day Dip Buy la tasa de ejecucion es del 63,4%; en Unseen Stocks el rango captura el 87,8% de los movimientos reales, con un 12,2% fuera de rango (frente al 10,2% de LightGBM) y un error mediano de 6,28%; en Drop Warning, el decil de mayor riesgo diario cae un 10% o mas el 33,4% de las veces frente al 0,2% del decil de menor riesgo.

## Requisitos de hardware

- Inferencia en CPU sin GPU: el runtime requiere unicamente numpy y onnxruntime, sin drivers de GPU ni PyTorch.
- Tiempo de inferencia medido: 17,9 ms por accion con 6 threads; 115,2 acciones por segundo en lotes de 32 sobre un Intel Xeon W-1250 de 6 nucleos.
- Tamano del paquete cuantizado INT8: 273,5 MB, lo que permite ejecutarlo en equipos de escritorio o servidores modestos.
- VRAM estimada: no disponible (el modelo esta disenado para CPU; no se publican requisitos de GPU).
- GPU recomendadas: no aplica segun la documentacion; no se especifican GPUs compatibles.
- Cabe en GPU consumer: no se indica, pero al no requerir GPU no es un criterio relevante.
- Opciones de despliegue: onnxruntime (libreria principal); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato y tarea.
- Latencia y throughput: 17,9 ms por accion en single y 115,2 acciones por segundo en lotes de 32 (Xeon W-1250, 6 nucleos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (CRPS global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crystal Perf Beta | 209,3 M | Desde 30 precios de cierre; horizontes 1-20 barras | 1,87954 | mistral-modified-mit | Hugging Face (beta) |
| LightGBM Quantile (linea base del autor) | No disponible | 250k filas de entrenamiento | 1,90699 | No disponible | Linea base del benchmark |
| Random Walk (historial empirico) | No aplica | Serie historica | 1,91462 | No aplica | Linea base del benchmark |

No se dispone de comparativas con otros modelos de forecasting financiero publicados fuera de los benchmarks del propio autor. Las alternativas mas cercanas en el ecosistema (modelos de series temporales como Chronos, TimesFM o Moirai) no aparecen en la informacion proporcionada, por lo que no se incluyen datos comparativos.

## Limitaciones y advertencias

- Version beta: el autor indica explicitamente que es una preview evaluada en benchmarks beta y que los modelos Crystal Perf 1.0 completos estan en progreso; no debe tratarse como version estable de produccion.
- Entradas solo de precio: el modelo no anticipa gaps por resultados no programados; la model card reporta una tasa de breach diaria del 11,4% en Drop Warning por esta causa.
- Rendimiento inferior a LightGBM en Same-Day Buy: el ahorro medio es de +3,19 $ frente a +4,24 $ de LightGBM, por las ordenes limit no ejecutadas que se cierran a precio de cierre (coste medio de 42,15 $).
- Perdidas en 5-Day Dip Buy: todos los modelos pierden dinero cuando se fuerza la compra al cierre del dia 5 en ordenes no ejecutadas (-21,55 $ para Crystal Perf Beta); el autor recomienda cancelar en lugar de perseguir el precio.
- Cobertura del rango del 90%: en tickers no vistos, el 12,2% de los movimientos cae fuera del intervalo, ligeramente peor que LightGBM (10,2%).
- En 20-Day Sizing, el 10,0% de las operaciones pierde mas del 10%, y en el percentil 1-en-20 la perdida alcanza el -13,2%.
- Licencia mistral-modified-mit: es una licencia modificada de Mistral, no MIT estandar; deben revisarse las condiciones del archivo LICENSE antes de uso comercial.
- Idiomas no disponibles: al ser un modelo numerico de series temporales, no aplica el soporte multilingue.
- Sin datos de sesgo ni de alucinacion en el sentido de modelos de lenguaje; el riesgo principal es la mala calibracion en regimenes de mercado no representados en el entrenamiento (pre-30 de junio de 2024).
- Tamano del repositorio de 2,0 GB frente al paquete INT8 de 273,5 MB: conviene usar la version cuantizada para despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/crystal-perf-1.0-beta
- Modelo base: https://huggingface.co/mistralai/Timestral-209M
- Dataset Same-Day Buy: https://huggingface.co/datasets/balllvin/crystal-perf-bench-same-day-buy-beta
- Dataset 5-Day Dip Buy: https://huggingface.co/datasets/balllvin/crystal-perf-bench-dip-limit-beta
- Dataset 20-Day Sizing: https://huggingface.co/datasets/balllvin/crystal-perf-bench-20d-sizing-beta
- Dataset Drop Warning: https://huggingface.co/datasets/balllvin/crystal-perf-bench-crash-guard-beta
- Dataset Unseen Stocks: https://huggingface.co/datasets/balllvin/crystal-perf-bench-unseen-stocks-beta
- Imagen de benchmarks: https://huggingface.co/balllvin/crystal-perf-1.0-beta/assets/benchmarks_perf.png
