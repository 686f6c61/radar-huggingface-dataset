# balllvin/crystal-vol-1.0-beta

## Resumen

Crystal Vol 1.0 Beta es un modelo de predicción de volatilidad financiera desarrollado por el usuario balllvin, construido sobre el modelo de series temporales mistralai/Timestral-209M. Su función es estimar la volatilidad anualizada futura de acciones y ETF en horizontes de 1 a 20 barras, a partir de precios de cierre recientes en intervalos que van desde 5 minutos hasta mensual. Devuelve la volatilidad esperada, bandas realistas de baja a alta volatilidad y una indicación de si la volatilidad se está expandiendo o enfriando respecto al régimen reciente.

El modelo se ha entrenado sobre 1.071 acciones estadounidenses, listados internacionales y ETF principales con datos que se remontan a 1990, lo que le permite funcionar sin reentrenamiento sobre tickers no vistos previamente. Está empaquetado en formato ONNX y se ejecuta en CPU estándar en menos de 40 ms por ticker, sin necesidad de GPU. La versión Beta se presenta como una vista previa evaluada sobre benchmarks preliminares, con modelos completos entrenados sobre datos multi-régimen en desarrollo.

La relevancia actual del modelo reside en su enfoque práctico para dimensionamiento de riesgo, alertas de picos de volatilidad y fijación de stops y límites, con un rendimiento que supera a baselines clásicos como HAR RV, EWMA, persistencia y LightGBM en los benchmarks publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en mistralai/Timestral-209M (modelo de series temporales), exportada a ONNX |
| Parametros totales | 209.312.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrada basada en precios de cierre recientes; horizontes de predicción de 1 a 20 barras) |
| Tipos de cuantizacion | no disponible (pesos FP32 en el paquete de 800 MB) |
| Idiomas soportados | no disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | mistral-modified-mit |
| Formato de pesos | safetensors, ONNX (onnxruntime) |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Timestral-209M, un modelo de series temporales de 209 millones de parámetros, y se ha adaptado y exportado a ONNX para inferencia en CPU mediante onnxruntime. La tarea es la predicción de volatilidad realizada anualizada a partir de precios de cierre en múltiples marcos temporales (5m, 15m, 1h, diario, semanal y mensual). El modelo produce una distribución predictiva de la volatilidad futura, lo que permite extraer bandas calibradas y señales de expansión o contracción.

El entrenamiento se realizó sobre un archivo histórico que abarca 991 tickers (excluyendo 80 reservados para evaluación zero-shot) con datos previos al 30 de junio de 2024, totalizando 7,33 millones de ventanas de entrenamiento. Los baselines se evaluaron sobre una submuestra de 250.000 ventanas. La evaluación out-of-sample cubre del 1 de agosto de 2025 al 7 de diciembre de 2026, con 79.163 ventanas de pronóstico sobre 1.067 acciones y ETF. No se especifican detalles sobre composición exacta del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales más allá de la adaptación del modelo base y la exportación a ONNX.

## Capacidades

- Predicción de volatilidad anualizada futura para horizontes de 1 a 20 barras.
- Generación de bandas de volatilidad calibradas (intervalo del 90% con cobertura del 90,4% en evaluación).
- Detección de expansión o enfriamiento de volatilidad respecto al régimen reciente.
- Funcionamiento zero-shot sobre tickers no vistos durante el entrenamiento.
- Soporte multi-timeframe: 5m, 15m, 1h, diario, semanal y mensual.
- Inferencia en CPU sin GPU, con latencia inferior a 40 ms por ticker.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo numérico de series temporales.

## Casos de uso

- Dimensionamiento de riesgo con objetivo de volatilidad: el modelo permite ajustar el tamaño de posición para mantener la volatilidad anualizada de una cartera cerca de un objetivo (por ejemplo, 15%), usando sus bandas de volatilidad esperada para escalar exposiciones.
- Alertas de picos de volatilidad: integrado en un sistema de monitorización, el modelo puede emitir alertas cuando la probabilidad de un aumento del 25% o más en la volatilidad a 20 días supera un umbral, con una tasa de acierto del 69,6% en el decil superior según los benchmarks del autor.
- Fijación de stops y límites de riesgo: las bandas de volatilidad mensual permiten calcular stops dinámicos y límites de pérdida ajustados al régimen de volatilidad previsto, con un error medio de 9,26 puntos en volatilidad anualizada.
- Gestión de carteras multi-activo: al funcionar sobre acciones, ETF y listados internacionales sin reentrenamiento, puede aplicarse a universos amplios para estimar la volatilidad de cada componente y construir carteras con volatilidad controlada.
- Trading intradía: con soporte para barras de 5m y 1h, el modelo puede alimentar estrategias de trading intradía que necesiten estimaciones de volatilidad a corto plazo, con un error medio de 6,33 puntos en 5m.
- Evaluación de riesgos en activos no cubiertos: gracias a su capacidad zero-shot, puede emplearse para estimar la volatilidad de tickers nuevos o de mercados internacionales sin histórico propio, con un error medio de 8,05 puntos en los 80 tickers no vistos.
- Investigación cuantitativa: sirve como componente de pronóstico de volatilidad en backtests y estudios académicos, al ser exportable a ONNX y ejecutable en CPU, lo que facilita su integración en pipelines de investigación.

## Benchmarks y rendimiento

Los benchmarks publicados por el autor comparan Crystal Vol 1.0 Beta con LightGBM, HAR RV, EWMA y persistencia en cinco pruebas, todas out-of-sample (2025-08-01 a 2026-12-07):

| Benchmark | Metrica | Mejor | Crystal Vol 1.0 Beta | LightGBM | HAR RV | EWMA | Persistence |
|---|---|---:|---:|---:|---:|---:|---:|
| Risk Sizing | On Target | Alto | 72,9% | 70,2% | 68,9% | 66,9% | 63,7% |
| Vol Spike | Top Alerts Hit | Alto | 69,6% | 59,1% | 54,7% | 55,4% | 27,7% |
| Monthly Vol | Avg Error | Bajo | 9,26 pts | 9,89 pts | 10,15 pts | 10,78 pts | 11,76 pts |
| Intraday Vol | Avg Error | Bajo | 7,54 pts | 9,29 pts | 10,32 pts | 12,39 pts | 11,97 pts |
| Unseen Stocks | Avg Error | Bajo | 8,05 pts | 9,38 pts | 10,23 pts | 11,40 pts | 11,72 pts |
| Overall Index | Composite | Alto | 114,0 | 105,3 | 100,8 | 94,1 | 85,7 |

Además, en la comparativa global de error CRPS sobre 79.163 ventanas:

| Modelo | Error global (CRPS) | Error en tickers vistos | Error en 80 tickers no vistos | Cobertura banda 90% | Tiempo de inferencia (CPU Xeon) | Tamano del paquete |
|---|---:|---:|---:|---:|---:|---:|
| Trailing Persistence (RV20) | 0,29349 | 0,28630 | 0,33497 | 87,9% | baseline | baseline |
| EWMA (lambda = 0,94) | 0,28281 | 0,27502 | 0,32772 | 87,2% | baseline | baseline |
| HAR RV Leverage Ridge | 0,27588 | 0,26860 | 0,31786 | 86,7% | baseline | baseline |
| LightGBM Quantile (250k filas) | 0,26467 | 0,25932 | 0,29553 | 87,9% | CPU | baseline |
| Crystal Vol 1.0 Beta | 0,23830 | 0,23641 | 0,24920 | 90,4% | 37,1 ms (1 acción, 4 hilos) | 800,0 MB (FP32) |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el modelo está diseñado para ejecutarse en CPU; el paquete FP32 ocupa 800 MB.
- GPU recomendadas: no requeridas; el modelo se ejecuta en CPU estándar. No se especifican GPU recomendadas.
- Cabe en cualquier CPU moderna; no se requiere GPU de consumo ni profesional.
- Opciones de despliegue: onnxruntime (librería principal), con exportación ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: 37,1 ms por acción con 4 hilos en CPU Xeon; menos de 40 ms por ticker según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Error CRPS global | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Crystal Vol 1.0 Beta | Modelo de series temporales sobre Timestral-209M | 209,3 M | no disponible | 0,23830 | mistral-modified-mit | Hugging Face (balllvin/crystal-vol-1.0-beta) |
| LightGBM Quantile | Modelo de gradient boosting | no disponible | no disponible | 0,26467 | no disponible | Baseline del benchmark |
| HAR RV Leverage Ridge | Modelo econométrico | no disponible | no disponible | 0,27588 | no disponible | Baseline del benchmark |
| EWMA (lambda = 0,94) | Media móvil exponencial | no disponible | no disponible | 0,28281 | no disponible | Baseline del benchmark |
| Trailing Persistence (RV20) | Persistencia de volatilidad realizada | no disponible | no disponible | 0,29349 | no disponible | Baseline del benchmark |

## Limitaciones y advertencias

- Es una versión Beta: los benchmarks son preliminares y los modelos completos entrenados con datos multi-régimen y benchmarks multi-periodo y multi-mercado están en desarrollo.
- El modelo se basa únicamente en precios de cierre; noticias no programadas o eventos corporativos sorpresa no tienen señal en los precios y pueden generar valores atípicos.
- En regímenes planos, la persistencia (4,02) supera ligeramente al modelo (4,31) en error, según la model card.
- El error en barras de 1h es mayor que en 5m debido a los huecos nocturnos.
- El 30,4% de las alertas del decil superior de expansión de volatilidad no se materializaron en un pico real.
- La volatilidad realizada media en el benchmark de dimensionamiento fue del 16,8% frente al objetivo del 15,0%.
- No se especifican sesgos conocidos, limitaciones de idioma (es un modelo numérico) ni restricciones de licencia para uso comercial más allá de la licencia mistral-modified-mit, cuyos términos concretos no se detallan en la información disponible.
- No se han publicado resultados de benchmarks adicionales fuera de los proporcionados por el autor; no se dispone de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/crystal-vol-1.0-beta
- Dataset Risk Sizing: https://huggingface.co/datasets/balllvin/crystal-vol-bench-risk-sizing-beta
- Dataset Vol Spike: https://huggingface.co/datasets/balllvin/crystal-vol-bench-storm-alert-beta
- Dataset Monthly Vol: https://huggingface.co/datasets/balllvin/crystal-vol-bench-month-swings-beta
- Dataset Intraday Vol: https://huggingface.co/datasets/balllvin/crystal-vol-bench-intraday-chop-beta
- Dataset Unseen Stocks: https://huggingface.co/datasets/balllvin/crystal-vol-bench-unseen-stocks-beta
- Modelo base: https://huggingface.co/mistralai/Timestral-209M
