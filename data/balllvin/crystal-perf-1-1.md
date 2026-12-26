# balllvin/crystal-perf-1.1

## Resumen

Crystal Perf 1.1 es un modelo de predicción de series temporales financieras desarrollado por el usuario balllvin, orientado a estimar la distribución de retornos de precio para acciones y ETF en horizontes de 1 a 20 barras. Deriva del modelo base mistralai/Timestral-209M (arquitectura transformer de 209 millones de parámetros), sobre el que se ha realizado un ajuste específico para pronóstico financiero cuantílico: el modelo emite 21 cuantiles por barra en seis intervalos temporales (5m, 15m, 1h, 1d, 1W y 1M).

Su relevancia radica en que ofrece inferencia en CPU (20,9 ms por predicción, sin GPU) con un grafo ONNX int8 selectivo de 273,5 MB, lo que lo hace desplegable en entornos de producción de bajo coste. El autor reporta mejoras frente a su versión anterior (1.0), frente a baselines clásicos como LightGBM y frente a un modelo de paseo aleatorio en los cinco benchmarks principales declarados, incluyendo datos de mercados no vistos (150 tickers no incluidos en entrenamiento).

La licencia es mistral-modified-mit, heredada del modelo base, lo que condiciona el uso comercial. El repositorio ocupa 2,0 GB y contiene pesos en safetensors, además de grafos ONNX en FP32 e INT8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de mistralai/Timestral-209M) |
| Parametros totales | 209.312.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la ventana de entrada requiere al menos 30 barras de cierre; no se especifica la longitud máxima) |
| Tipos de cuantizacion | INT8 selectivo (273,5 MB) y FP32 (800,0 MB) |
| Idiomas soportados | No disponible (modelo numérico de series temporales, no de texto) |
| Licencia | mistral-modified-mit (license: other, license_name: mistral-modified-mit) |
| Formato de pesos | safetensors, ONNX (model_int8_selective.onnx, model_fp32.onnx) |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Timestral-209M, un transformer de 209 millones de parámetros adaptado a series temporales, y se ajusta para producir una distribución cuantílica de retornos futuros: 21 cuantiles por barra y por horizonte, en seis marcos temporales (5m, 15m, 1h, 1d, 1W, 1M). La inferencia se realiza mediante onnxruntime, con soporte para CPU y sin necesidad de GPU.

El entrenamiento de la versión 1.1 se realiza en dos etapas: primero sobre datos intradía (5m, 15m, 1h) para que la microestructura de corto plazo converja, y después sobre los seis intervalos con ponderación de horizonte 1/sqrt(h). Respecto a 1.0, se amplía la cobertura intradía a entre 2 y 4 veces más segmentos de tickers (3,9 veces más ventanas intradía, 10,32 millones de ventanas totales frente a 6,93 millones en 1.0), manteniendo el recuento de ventanas diarias, semanales y mensuales en 1,00x. A diferencia de 1.0, que aplicaba un escalado conformal con alpha=0,91 sobre validación en mercados tranquilos, 1.1 entrega cuantiles sin calibrar y sin ese encogimiento del 0,91. La evaluación se realiza out-of-sample sobre 97.927 ventanas de 1.151 símbolos (150 completamente no vistos) con una separación mínima de 46 barras entre entrenamiento y test.

## Capacidades

- Pronóstico de rango de retornos de precio para acciones y ETF en horizontes de 1 a 20 barras.
- Emisión de 21 cuantiles por barra en seis intervalos: 5m, 15m, 1h, 1d, 1W y 1M.
- Resumen agregado por horizonte (summary_5d, summary_20d) con mediana (p50), percentiles p10 y p90, probabilidad de subida (prob_up) y puntuación de entrada (entry_score).
- Inferencia sobre CPU con onnxruntime (20,9 ms por predicción, sin GPU).
- Soporte de entrada mediante fichero CSV de precios de cierre o array de NumPy con al menos 30 barras.
- Modo de cuantización INT8 selectivo para reducir huella en memoria (273,5 MB frente a 800,0 MB en FP32).
- No dispone de generación de texto, visión, audio, tool calling ni capacidades de agente; su naturaleza es puramente numérica y de forecasting.

## Casos de uso

- Gestión de riesgo y dimensionamiento de posiciones: el modelo permite obtener los percentiles p10 y p90 del retorno esperado a 1-20 barras, lo que facilita calcular bandas de pérdida potencial (Value at Risk aproximado) antes de abrir una posición en acciones o ETF.
- Temporización de entrada en el mismo día (same-day entry): el campo entry_score y las bandas de retorno a corto plazo permiten decidir si conviene colocar una orden limitada o esperar; el autor reporta una mejora mediana de +10,0 bps por operación frente a 1.0.
- Señalización en estrategias cuantitativas de múltiples marcos temporales: la disponibilidad de predicciones simultáneas en 5m, 15m, 1h, 1d, 1W y 1M permite construir estrategias que combinen señales intradía con confirmación diaria o semanal en un único pipeline.
- Evaluación de régimen de mercado y cobertura de colas: gracias a la emisión de cuantiles extremos (p05, p10), el modelo se puede usar para monitorizar el riesgo de caída en carteras, con mejor rendimiento declarado en los regímenes de crash de 2020 y 2022.
- Ejecución en entornos de producción con CPU: al ejecutarse en onnxruntime sobre CPU en ~21 ms, puede integrarse en servicios backend sin coste de GPU, por ejemplo para generar pronósticos periódicos de una cesta de tickers en un servidor modesto.
- Análisis de mercados no vistos: el rendimiento reportado en 150 tickers no incluidos en entrenamiento (CRPS 1,9865) lo hace apto para usarse en universos de activos fuera del conjunto de entrenamiento, como carteras nuevas o mercados internacionales.
- Backtesting y simulación de estrategias: la salida en forma de distribución cuantílica permite simular escenarios de precios y evaluar estrategias de entrada/salida sobre la distribución completa, no solo sobre una predicción puntual.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (out-of-sample, 97.927 ventanas, 1.151 símbolos, 150 no vistos):

| Benchmark | Qué mide | Crystal Perf 1.1 | Crystal Perf 1.0 | LightGBM | Random Walk |
|---|---|---:|---:|---:|---:|
| Same-Day Entry | Ahorro frente a 1.0 (mayor mejor) | +1,98 bps | 0,00 bps | +1,75 bps | +0,49 bps |
| Horizon Trajectory | Error de pronóstico, CRPS (menor mejor) | 2,0069 | 2,0117 | 2,0224 | 2,0288 |
| Crash Regime | Error p10 a la baja, 2020 y 2022 (menor mejor) | 1,4804 | 1,4981 | 1,5138 | 1,5115 |
| Rebound Regime | Error de distribución, 2024-2026 (menor mejor) | 1,81976 | 1,81985 | 1,82397 | 1,84224 |
| Unseen Cross-Market | Error en 150 tickers no vistos (menor mejor) | 1,9865 | 1,9873 | 2,0028 | 2,0226 |
| Overall Index | Puntuación compuesta (mayor mejor) | 111,0 | 102,4 | 98,7 | 87,9 |

Métricas adicionales reportadas:

| Métrica | Mejor | Crystal Perf 1.1 | Crystal Perf 1.0 | LightGBM | Random Walk |
|---|---|---|---:|---:|---:|
| Overall Index (3 modelos, anclado a 1.0) | Mayor | 111,5 | 107,6 | 99,9 | 88,6 |
| CRPS overall (97.927 obs) | Menor | 2,00689 | 2,01169 | 2,02243 | 2,02883 |
| CRPS vistos (79.603 obs) | Menor | 2,01159 | 2,01730 | 2,02695 | 2,03026 |
| CRPS no vistos (18.324 obs) | Menor | 1,98648 | 1,98733 | 2,00277 | 2,02264 |
| Cobertura del 90% | Cerca del 90% | 87,16% | 85,97% | 85,13% | 88,59% |
| Quantile Calibration Error (QCE) | Menor | 0,01770 | 0,02194 | 0,02325 | 0,02330 |

Otras cifras citadas por el autor: error de calibración reducido un 19,3% (QCE de 0,02194 a 0,01770); error mensual (1M) reducido en -0,02011 (de 1,94583 a 1,92573, frente a 1,93325 de LightGBM); error en mercado bajista de 2022 reducido en -0,02184; mediana de ahorro en Same-Day Entry de +10,0 bps (frente a 0,0 bps en 1.0 y +7,2 bps en LightGBM); órdenes limitadas ejecutadas con ahorro de +145,5 bps y tasa de ejecución del 40,6%. En retorno bruto medio frente a compra inmediata, todos los modelos quedan por debajo de cero (1.1: -12,08 bps; LightGBM: -12,31 bps; Random Walk: -13,57 bps; 1.0: -14,05 bps) porque las órdenes no ejecutadas caen al cierre de la barra 20.

## Requisitos de hardware

- Inferencia en CPU: el grafo INT8 selectivo ocupa 273,5 MB en disco y el modelo declara 20,9 ms de latencia por predicción en CPU sin GPU.
- Grafo FP32: 800,0 MB en disco, también ejecutable en CPU vía onnxruntime.
- Pesos safetensors: el repositorio completo ocupa 2,0 GB; los pesos completos son 209.312.256 parámetros.
- VRAM estimada: no disponible (el modelo está diseñado para ejecutarse en CPU; no se publican requisitos de GPU).
- GPU recomendadas: no disponibles; el autor no publica recomendaciones de GPU.
- GPU de consumo: no aplica de forma necesaria, ya que la inferencia está optimizada para CPU.
- Opciones de despliegue: onnxruntime (librería declarada), con dependencias numpy>=1.26 y onnxruntime>=1.18. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 20,9 ms por predicción en CPU (según la model card). Throughput no disponible.
- Hilos: el script de ejemplo usa 6 hilos (--threads 6).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (Overall Index) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Crystal Perf 1.1 | Transformer para forecasting financiero | 209,3 M | No disponible | 111,0 | mistral-modified-mit | Hugging Face (balllvin/crystal-perf-1.1) |
| Crystal Perf 1.0 | Versión anterior del mismo modelo | No disponible | No disponible | 102,4 | No disponible | Hugging Face (balllvin/crystal-perf-1.0) |
| LightGBM (baseline v1) | Gradient boosting | No disponible | No disponible | 98,7 | No disponible | Baseline del autor |
| Random Walk (baseline v1) | Modelo estadístico trivial | No aplica | No aplica | 87,9 | No aplica | Baseline del autor |
| crystal-intra-1.1 | Modelo dedicado a intradía 5m | No disponible | No disponible | No disponible | No disponible | Hugging Face (balllvin/crystal-intra-1.1) |

## Limitaciones y advertencias

- Los benchmarks son reportados por el propio autor y no se ha realizado una validación independiente; deben interpretarse con cautela.
- El modelo predice distribuciones de retornos, no precios ni direcciones garantizadas; la mediana de retorno bruto frente a compra inmediata es negativa en todos los modelos evaluados (-12,08 bps para 1.1).
- Riesgo de sobreajuste a los datos históricos utilizados (1.151 símbolos, con separación mínima de 46 barras entre train y test); el rendimiento en mercados futuros o con regímenes no representados no está garantizado.
- La cobertura del intervalo del 90% es del 87,16%, por debajo del 90% nominal; las bandas pueden subestimar la cola de pérdidas en mercados volátiles (tasa de breach de p05 en covid_1d del 29,32%).
- Licencia mistral-modified-mit con cláusulas adicionales respecto a MIT: es necesario revisar el fichero LICENSE antes de cualquier uso comercial, ya que puede imponer restricciones heredadas del modelo base Mistral.
- No hay información sobre sesgos, idiomas ni comportamiento en activos distintos de acciones y ETF.
- El modelo no genera texto ni razonamiento simbólico; no debe esperarse interpretabilidad de las predicciones más allá de los cuantiles emitidos.
- El campo entry_score y las recomendaciones de entrada son heurísticos del autor y no constituyen asesoramiento financiero.
- No se publican resultados de latencia para cargas concurrentes ni throughput en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/balllvin/crystal-perf-1.1
- Modelo base: https://huggingface.co/mistralai/Timestral-209M
- Modelo relacionado (intradía): https://huggingface.co/balllvin/crystal-intra-1.1
- Versión anterior: https://huggingface.co/balllvin/crystal-perf-1.0
- Dataset benchmark Same-Day Entry: https://huggingface.co/datasets/balllvin/crystal-v1-bench-sameday-entry
- Dataset benchmark Horizon Trajectory: https://huggingface.co/datasets/balllvin/crystal-v1-bench-horizon-trajectory
- Dataset benchmark Crash Regime: https://huggingface.co/datasets/balllvin/crystal-v1-bench-crash-regime
- Dataset benchmark Rebound Regime: https://huggingface.co/datasets/balllvin/crystal-v1-bench-rebound-regime
- Dataset benchmark Unseen Cross-Market: https://huggingface.co/datasets/balllvin/crystal-v1-bench-perf-unseen
- Licencia: fichero LICENSE del repositorio (mistral-modified-mit)
