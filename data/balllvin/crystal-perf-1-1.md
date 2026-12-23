# balllvin/crystal-perf-1.1

## Resumen

Crystal Perf 1.1 es un modelo de predicción de series temporales financieras desarrollado por el usuario balllvin, fine-tuneado a partir de mistralai/Timestral-209M (209.312.256 parámetros). Su tarea es predecir la distribución completa de retornos de precio de acciones y ETF para horizontes de 1 a 20 barras, devolviendo 21 cuantiles calibrados en cada horizonte y en seis marcos temporales (5m, 15m, 1h, 1d, 1W, 1M). Acepta desde 30 precios de cierre recientes (hasta 256) y está optimizado para ejecutarse en CPU mediante ONNX Runtime con cuantización selectiva INT8.

El modelo se publica como una actualización de investigación documentada respecto a balllvin/crystal-perf-1.0, que permanece activo. Según la model card, supera a 1.0 en los 5 benchmarks principales sobre la evaluación congelada v1 (97.927 ventanas) e invierte la única derrota de 1.0 frente a LightGBM en Same-Day Entry (-14,05 a -12,08 bps). El autor documenta explícitamente que 1.1 pasó 4 de 7 puertas pre-registradas y falló 3 por márgenes estrechos, y recomienda crystal-intra-1.1 para pronósticos intradía a 5m.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en mistralai/Timestral-209M (transformer de series temporales); detalles internos no disponibles |
| Parametros totales | 209.312.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrada de 30 a 256 precios de cierre recientes; horizontes de predicción de 1 a 20 barras |
| Tipos de cuantizacion | INT8 selectiva (ONNX); pesos base en F32 |
| Idiomas soportados | No aplica (modelo numérico de series temporales); no disponible |
| Licencia | mistral-modified-mit |
| Formato de pesos | safetensors (F32) y ONNX (INT8 selectiva) |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Timestral-209M, un transformer de 209 millones de parámetros orientado a series temporales, y se fine-tunea para forecasting financiero multi-horizonte y multi-marco temporal. La model card no detalla la arquitectura interna del backbone ni la composición exacta del dataset de entrenamiento.

La innovación principal de la versión 1.1 es un currículo de entrenamiento en dos etapas: la etapa 1 entrena solo con datos intradía (5m, 15m, 1h) y la etapa 2 incorpora los seis marcos temporales con ponderación de horizonte 1/sqrt(h). Además, 1.1 elimina el escalado conformal de validación (alpha=0,91) que aplicaba 1.0 y entrega cuantiles crudos sin calibrar. El entrenamiento usó 10.322.289 ventanas, con 2-4 veces más segmentos intradía y 3,9 veces más ventanas intradía que la versión 1.0, mientras que los recuentos de 1d, 1W y 1M se mantuvieron prácticamente iguales (1,00x).

## Capacidades

- Predicción de retornos de precio con 21 cuantiles calibrados por horizonte, de 1 a 20 barras.
- Cobertura de seis marcos temporales: 5m, 15m, 1h, 1d, 1W y 1M.
- Entrada flexible: desde 30 hasta 256 precios de cierre recientes.
- Inferencia en CPU sin GPU, con latencia mediana de 20,9 ms en modo INT8 selectiva (b=1, 6 hilos).
- Evaluación en regímenes extremos: crash (2020, 2022) y rebote.
- Generalización a mercados no vistos (benchmark Unseen Cross-Market).
- Soporte de cuantización INT8 selectiva mediante ONNX Runtime.
- No dispone de tool calling, capacidades de agente, visión, audio ni generación de texto; es un modelo puramente numérico de forecasting.

## Casos de uso

- Gestión de riesgo de cartera: el modelo devuelve cuantiles p05 y p10 por horizonte, lo que permite dimensionar posiciones con un presupuesto de pérdida downside concreto; la model card reporta un error de sizing del 10% de 0,0743 puntos frente a 0,3084 de la versión 1.0.
- Ejecución de órdenes con límite (Same-Day Entry): en sesiones intradía de 5m, 15m y 1h, los cuantiles permiten fijar precios límite y estimar la probabilidad de ejecución; el benchmark reporta un ahorro medio de -12,08 bps con tasa de ejecución del 40,63%.
- Detección de regímenes de caída: el modelo mantiene el mejor p10 pinball loss en los periodos de crash de 2020 y 2022 (1,4804 normalizado), útil para alertas tempranas de riesgo bajista.
- Planificación de horizontes largos: los marcos 1d, 1W y 1M permiten generar escenarios de retorno semanal y mensual; el CRPS mensual mejora a 1,92573 frente a 1,93325 de LightGBM.
- Investigación cuantitativa y backtesting: al ser un modelo universal con API numérica simple (30-256 precios de entrada), se integra en pipelines de investigación para comparar contra baselines como Random Walk o LightGBM.
- Despliegue en infraestructura sin GPU: la inferencia en CPU con ONNX Runtime INT8 (20,9 ms por ventana) permite servir pronósticos en entornos de producción con recursos limitados o en edge.
- Análisis de activos no vistos: el benchmark Unseen Cross-Market (CRPS 1,9865) indica capacidad de generalización a símbolos no presentes en entrenamiento, útil para cribado de universos amplios de acciones y ETF.

## Benchmarks y rendimiento

| Benchmark | Metrica | Mejor | Crystal Perf 1.1 | Crystal Perf 1.0 | LightGBM | Random Walk |
|---|---|---|---:|---:|---:|---:|
| Same-Day Entry | Save (bps) | Mayor | -12,08 | -14,05 | -12,31 | -13,57 |
| Horizon Trajectory | All-TF CRPS | Menor | 2,0069 | 2,0117 | 2,0224 | 2,0288 |
| Crash Regime | p10 Pinball | Menor | 1,4804 | 1,4981 | 1,5138 | 1,5115 |
| Rebound Regime | Regime CRPS | Menor | 1,81976 | 1,81985 | 1,82397 | 1,84224 |
| Unseen Cross-Market | Unseen CRPS | Menor | 1,9865 | 1,9873 | 2,0028 | 2,0226 |
| Overall Index (4 modelos, media pares = 100) | Compuesto | Mayor | 111,0 | 102,4 | 98,7 | 87,9 |
| Overall Index (3 modelos, anclado a 1.0) | Compuesto | Mayor | 111,5 | 107,6 | 99,9 | 88,6 |

Datos adicionales de la model card: en la ventana OOS futura (2026-12-10 a 2026-12-23, 45.720 filas), el CRPS enmascarado global fue 2,00020 frente a 1,99185 (+0,00835), con empeoramiento en 5m (+0,01904) y 15m (+0,00603), mejora en 1d (-0,00253) y empate en 1h (+0,00016). La cobertura del intervalo del 90% fue 87,16% (frente a 85,97% de 1.0) y el QCE fue 0,01770 (-19,3% frente a 1.0).

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo está diseñado para CPU con ONNX Runtime. En GPU, los pesos F32 de 209 millones de parámetros ocuparían aproximadamente 0,8 GB, aunque el autor no publica requisitos de VRAM para GPU.
- GPU recomendadas: no disponibles; el caso de uso documentado es CPU.
- Cabe en GPU de consumo: sí, por tamaño de pesos, aunque no es el escenario previsto ni documentado.
- Opciones de despliegue: ONNX Runtime (librería declarada en el Hub); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo numérico de forecasting.
- Latencia y throughput: latencia mediana de 20,9 ms en INT8 selectiva con batch 1 y 6 hilos de CPU. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crystal Perf 1.1 | 209.312.256 | 30-256 precios, horizontes 1-20 barras | Overall Index 111,0 (4 modelos) | mistral-modified-mit | Hugging Face (balllvin/crystal-perf-1.1) |
| Crystal Perf 1.0 | No disponible | Mismo esquema | Overall Index 102,4 (4 modelos) | mistral-modified-mit | Hugging Face (balllvin/crystal-perf-1.0) |
| Crystal Intra 1.1 | No disponible | Enfocado en 5m intradía | No disponible | No disponible | Hugging Face (balllvin/crystal-intra-1.1) |
| LightGBM (baseline v1) | No disponible | Baselines congelados v1 | Overall Index 98,7 | No disponible | Baseline de evaluación |
| Random Walk (baseline v1) | No aplica | Baselines congelados v1 | Overall Index 87,9 | No aplica | Baseline de evaluación |

## Limitaciones y advertencias

- El autor documenta que 1.1 pasó 4 de 7 puertas pre-registradas y falló 3 por márgenes estrechos: G1 (CI de CRPS con límite superior +0,00074), G3 (cobertura 90% en 87,16%, 0,34 pp por debajo del 87,5%) y G5 (regresión en 15m de +0,00815 y en covid_2020 de +0,00538, por encima del tope de +0,005).
- En ventana OOS futura el CRPS global empeoró +0,00835, concentrado en 5m (+0,01904) y 15m (+0,00603); el autor recomienda crystal-intra-1.1 para pronósticos a 5m.
- Los benchmarks se evaluaron sobre un archivo de test congelado v1 (97.927 ventanas, 1.151 símbolos, 150 no vistos, embargo mínimo de 46 barras); el rendimiento fuera de ese esquema no está garantizado.
- El modelo se entrenó con 10.322.289 ventanas, con 2-4 veces más segmentos intradía que 1.0, lo que puede introducir sesgo hacia los marcos 5m, 15m y 1h.
- Riesgo de alucinación no aplica en el sentido de texto, pero los cuantiles son predicciones estadísticas sin garantía de calibración en mercados o regímenes no representados en entrenamiento.
- Licencia mistral-modified-mit: es una licencia modificada de Mistral, no MIT estándar; deben revisarse las condiciones comerciales en el archivo LICENSE antes de uso en producción.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, sin pipeline declarado; madurez y soporte comunitario limitados.
- Idiomas soportados no disponibles: el modelo es numérico y no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/crystal-perf-1.1
- Modelo base: https://huggingface.co/mistralai/Timestral-209M
- Versión anterior: https://huggingface.co/balllvin/crystal-perf-1.0
- Modelo recomendado para intradía 5m: https://huggingface.co/balllvin/crystal-intra-1.1
- Dataset Same-Day Entry: https://huggingface.co/datasets/balllvin/crystal-v1-bench-sameday-entry
- Dataset Horizon Trajectory: https://huggingface.co/datasets/balllvin/crystal-v1-bench-horizon-trajectory
- Dataset Crash Regime: https://huggingface.co/datasets/balllvin/crystal-v1-bench-crash-regime
- Dataset Rebound Regime: https://huggingface.co/datasets/balllvin/crystal-v1-bench-rebound-regime
- Dataset Unseen Cross-Market: https://huggingface.co/datasets/balllvin/crystal-v1-bench-perf-unseen
