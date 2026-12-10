# balllvin/crystal-perf-beta

## Resumen

Crystal Perf Beta es un modelo de previsión de series temporales financieras desarrollado por el usuario balllvin, construido a partir de un ajuste fino del modelo base mistralai/Timestral-209M (209,3 millones de parámetros). Su propósito es estimar la distribución completa de retornos de precio de acciones y ETF para horizontes de 1 a 20 barras, en lugar de predecir un único precio objetivo. Para cada activo y marco temporal (5m, 15m, 1h, diario, semanal o mensual) devuelve escenarios de caída conservadores, mediana esperada, escenarios alcistas, probabilidad de cierre al alza y una puntuación de entrada ajustada al riesgo.

El modelo se entrenó de forma universal sobre 1.071 acciones estadounidenses, cotizaciones internacionales y ETF principales con historiales que se remontan a 1990, de modo que puede recibir tan solo 30 precios de cierre recientes de un ticker no visto durante el entrenamiento y producir escenarios calibrados de inmediato. Está empaquetado en formato ONNX INT8 y se ejecuta íntegramente en CPU, con unos 17,9 ms por acción en un Xeon W-1250 de 6 núcleos y un tamaño de paquete de 273,5 MB, sin necesidad de GPU ni de PyTorch.

Se trata de una versión beta de previsualización, evaluada sobre los denominados Beta Benchmarks; los modelos Crystal Perf 1.0 completos, entrenados con datos multi-régimen curados y benchmarks multi-periodo y multi-mercado, están en desarrollo. La relevancia actual reside en que ofrece previsión probabilística calibrada de series temporales financieras con un coste de inferencia mínimo y despliegue en CPU, un nicho poco cubierto por los modelos de lenguaje de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de mistralai/Timestral-209M), exportada a ONNX |
| Parametros totales | 209.312.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada mínima de 30 precios de cierre recientes; ventana máxima no especificada) |
| Tipos de cuantizacion | INT8 (paquete de 273,5 MB); safetensors también presente en el repo |
| Idiomas soportados | no disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | mistral-modified-mit (license: other) |
| Formato de pesos | ONNX (onnxruntime), safetensors |
| Modelo base | mistralai/Timestral-209M |
| Tarea | Previsión de series temporales financieras (forecasting) |
| Horizontes | 1 a 20 barras |
| Marcos temporales | 5m, 15m, 1h, diario, semanal, mensual |
| Tamaño del repo | 2,0 GB |
| Librería | onnxruntime |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Timestral-209M, un transformer de 209 millones de parámetros especializado en series temporales, y se ajusta para la tarea de previsión de retornos financieros. La inferencia se sirve mediante ONNX Runtime con pesos cuantizados a INT8, lo que permite ejecución en CPU sin dependencias de GPU, PyTorch ni controladores específicos; el runtime solo requiere numpy y onnxruntime.

El entrenamiento se realizó una sola vez sobre un archivo histórico previo al 30 de junio de 2024 que abarca 991 tickers (excluyendo 80 reservados para evaluación zero-shot), con 7,33 millones de ventanas de entrenamiento para Crystal Perf Beta frente a las 250.000 ventanas del submuestreo usado en las líneas base. El modelo se entrenó como un previsor universal, sin ajuste por benchmark, y se evaluó en filas fuera de muestra idénticas entre el 1 de agosto de 2025 y el 9 de diciembre de 2026. No se detalla en la información disponible la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (poco probables en un modelo de regresión de series temporales).

## Capacidades

- Previsión probabilística de retornos de precio para horizontes de 1 a 20 barras.
- Estimación de escenarios de caída conservadores, mediana esperada y escenarios alcistas.
- Cálculo de la probabilidad de cierre al alza.
- Puntuación de entrada ajustada al riesgo (risk-adjusted entry score).
- Funcionamiento multi-marco temporal: 5m, 15m, 1h, diario, semanal y mensual.
- Generalización zero-shot a tickers no vistos durante el entrenamiento con tan solo 30 precios de cierre recientes.
- Detección de riesgo de cola a la baja (Drop Warning) para caídas del 10% o más en 20 barras.
- Dimensionamiento de posiciones (position sizing) para acotar drawdowns mensuales.
- Inferencia en CPU con latencia de ~17,9 ms por acción y throughput de 115,2 acciones por segundo en lotes de 32.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües; es un modelo numérico especializado.

## Casos de uso

- Ejecución de órdenes límite intradía: el modelo estima la probabilidad de que una orden límite se ejecute frente a una compra a mercado, con una tasa de ejecución del 49,9% en el benchmark Same-Day Buy, lo que permite ajustar los niveles límite de forma dinámica.
- Compra en retrocesos a varios días: en el escenario 5-Day Dip Buy, el modelo ayuda a fijar niveles de entrada con espera de hasta 5 días y una tasa de ejecución del 63,4%, aunque conviene cancelar las órdenes no ejecutadas en lugar de perseguir el precio.
- Dimensionamiento de posiciones por presupuesto de riesgo: con el benchmark 20-Day Sizing, el modelo permite acotar un drawdown mensual de 1 entre 10 al 10%, logrando un error de solo 2 dólares sobre un presupuesto de 1.000 dólares por cada 10.000.
- Alertas de riesgo de caída: el modelo detecta el 76,9% de las caídas del 10% o más en 20 barras (79,5% en diario), útil para sistemas de aviso temprano en carteras.
- Previsión zero-shot sobre nuevos valores: al requerir solo 30 cierres recientes, se puede aplicar a tickers recién listados o fuera del universo de entrenamiento sin reentrenar, con un ancho de rango medio del 21,1% que captura el 87,8% de los movimientos realizados.
- Selección de marco temporal para trading: la misma arquitectura procesa barras de 5m a mensual, lo que permite a un operador comparar escenarios entre horizontes con un único modelo y una latencia de milisegundos.
- Backtesting y simulación de estrategias: el throughput de 115,2 acciones por segundo en CPU facilita evaluar grandes universos de activos en pipelines de investigación sin infraestructura GPU.

## Benchmarks y rendimiento

Resultados fuera de muestra entre el 1 de agosto de 2025 y el 9 de diciembre de 2026, sobre 79.163 ventanas de previsión en 1.067 acciones y ETF, incluyendo 80 tickers no vistos.

| Modelo | Error global (CRPS) | Error en tickers vistos | Error en 80 tickers no vistos | Cobertura del rango del 90% | Tiempo de inferencia (CPU Xeon) | Tamaño del paquete |
|---|---:|---:|---:|---:|---:|---:|
| Random Walk (histórico empírico) | 1,91462 | 1,90164 | 1,98943 | 89,0% | línea base | línea base |
| LightGBM Quantile (250k filas) | 1,90699 | 1,89136 | 1,99712 | 88,6% | CPU | línea base |
| Crystal Perf Beta | 1,87954 | 1,87020 | 1,93343 | 88,6% | 17,9 ms (1 acción, 6t) | 273,5 MB (INT8) |

Resultados por benchmark específico:

| Benchmark | Métrica | Crystal Perf Beta | LightGBM | Random Walk |
|---|---|---:|---:|---:|
| Same-Day Buy | Ahorro por 10.000 $ | +3,19 $ | +4,24 $ | +3,53 $ |
| 5-Day Dip Buy | Ahorro por 10.000 $ | -21,55 $ | -23,02 $ | -22,75 $ |
| 20-Day Sizing | Desviación vs 1.000 $ | 2 $ | 35 $ | 14 $ |
| Drop Warning | Caídas detectadas | 76,9% | 74,6% | 76,5% |
| Unseen Stocks | Ancho de rango | 21,1% | 22,2% | 25,0% |
| Índice global | Compuesto | 106,7 | 96,1 | 97,2 |

## Requisitos de hardware

- Inferencia exclusivamente en CPU; no requiere GPU ni controladores específicos.
- Paquete INT8 de 273,5 MB, apto para portátiles y servidores modestos.
- Latencia de ~17,9 ms por acción con 6 hilos en un Intel Xeon W-1250; throughput de 115,2 acciones por segundo en lotes de 32.
- Cabe en cualquier CPU de consumo; no se especifican requisitos de memoria RAM, aunque por el tamaño del paquete se estima un consumo reducido (no disponible con exactitud).
- Despliegue mediante ONNX Runtime; solo requiere numpy y onnxruntime. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- No se dispone de datos de latencia o throughput en GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Error CRPS | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Crystal Perf Beta | Transformer (Timestral) | 209,3 M | no disponible | 1,87954 | mistral-modified-mit | Hugging Face |
| LightGBM Quantile | Árboles de decisión (línea base) | no aplica | no aplica | 1,90699 | no disponible | Línea base del autor |
| Random Walk (histórico) | Estadístico empírico | no aplica | no aplica | 1,91462 | no disponible | Línea base del autor |

Las alternativas comparadas en la información disponible son las líneas base empleadas por el autor (LightGBM y Random Walk), no modelos transformer comparables de otros desarrolladores. No se dispone de comparaciones con otros modelos de previsión de series temporales de tamaño similar.

## Limitaciones y advertencias

- Es una versión beta de previsualización; los modelos Crystal Perf 1.0 completos aún están en desarrollo.
- Las entradas son únicamente precios; no puede anticipar huecos por resultados empresariales no programados (tasa de brecha diaria del 11,4%).
- En el escenario 5-Day Dip Buy todos los modelos pierden dinero cuando se ven forzados a comprar al cierre del día 5 tras fallos de ejecución; conviene cancelar las órdenes no ejecutadas.
- El 10,0% de las operaciones en el dimensionamiento a 20 días pierden más del 10%, y el 13,2% en el percentil 1 entre 20.
- El 12,2% de los movimientos en tickers no vistos caen fuera del rango del 90% (frente al 10,2% de LightGBM), con un error mediano similar de 6,28%.
- La cobertura del rango del 90% es del 88,6%, ligeramente por debajo del 90% nominal.
- Licencia mistral-modified-mit (license: other): deben revisarse las restricciones para uso comercial en el archivo LICENSE del repositorio.
- No se dispone de información sobre sesgos, cobertura idiomática ni límites de contexto más allá de la entrada mínima de 30 precios.
- Los benchmarks se limitan a datos estadounidenses e internacionales hasta 2026 y no garantizan comportamiento futuro; no constituye asesoramiento financiero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/crystal-perf-beta
- Modelo base: https://huggingface.co/mistralai/Timestral-209M
- Dataset benchmark Same-Day Buy: https://huggingface.co/datasets/balllvin/crystal-perf-bench-same-day-buy-beta
- Dataset benchmark 5-Day Dip Buy: https://huggingface.co/datasets/balllvin/crystal-perf-bench-dip-limit-beta
- Dataset benchmark 20-Day Sizing: https://huggingface.co/datasets/balllvin/crystal-perf-bench-20d-sizing-beta
- Dataset benchmark Drop Warning: https://huggingface.co/datasets/balllvin/crystal-perf-bench-crash-guard-beta
- Dataset benchmark Unseen Stocks: https://huggingface.co/datasets/balllvin/crystal-perf-bench-unseen-stocks-beta
