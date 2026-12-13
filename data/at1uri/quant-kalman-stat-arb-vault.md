# At1uri/quant-kalman-stat-arb-vault

## Resumen

`At1uri/quant-kalman-stat-arb-vault` no es un modelo de lenguaje ni una red neuronal entrenada, sino un repositorio de investigacion en Python publicado en Hugging Face bajo el tag `research-vault`. Contiene una implementacion de codigo para arbitraje estadistico de pares basada en filtro de Kalman lineal-gaussiano adaptativo, estimacion por maxima verosimilitud (MLE) exacta de procesos de Ornstein-Uhlenbeck y backtesting walk-forward con costes de transaccion y slippage. Lo desarrolla el usuario At1uri.

El problema que aborda es clasico en finanzas cuantitativas: los ratios de cobertura (hedge ratios) entre pares de activos cointegrados no son estables en el tiempo, y un OLS estatico produce senales de trading con deriva. El vault propone un filtro de Kalman en streaming con actualizaciones de covarianza estabilizadas por la forma de Joseph para seguir betas variables en el tiempo, complementado con umbrales Z ajustados por costes derivados de los parametros OU estimados.

Es relevante como material de referencia reproducible (incluye un `MANIFEST.json` con hashes SHA-256 de integridad) para investigadores que quieran validar o extender pipelines de stat-arb. No dispone de pesos, tokenizador, contexto ni capacidades generativas: es codigo de investigacion, no un modelo fundacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de codigo Python; filtro de Kalman + proceso de Ornstein-Uhlenbeck) |
| Parametros totales | No disponible (no es un modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (codigo y documentacion en ingles) |
| Licencia | MIT |
| Formato de pesos | No disponible (codigo fuente Python; sin safetensors ni GGUF) |

## Arquitectura y entrenamiento

El vault implementa tres componentes principales. `src/kalman_hedge.py` contiene `OnlineKalmanPairFilter`, un filtro de Kalman en streaming con actualizaciones de covarianza estabilizadas mediante la forma de Joseph, disenado para seguir el ratio de cobertura dinamico entre dos series de precios y generar diagnosticos historicos del par. `src/ornstein_uhlenbeck.py` implementa la estimacion MLE exacta mapeando el proceso OU a un AR(1) gaussiano, recuperando los parametros `theta`, `mu`, `sigma`, `half_life` y `stationary_std`, junto con un simulador exacto de transiciones y umbrales Z conscientes de costes de transaccion.

`src/stat_arb_backtest.py` ejecuta un backtest walk-forward neto de costes que compara la estrategia adaptativa de Kalman frente al trading de pares con beta fija por OLS, midiendo Sharpe, retorno neto y maximo drawdown. `benchmarks/eval_stat_arb.py` es una suite de verificacion independiente que valida el seguimiento de beta variable en el tiempo, la recuperacion de parametros OU y la superioridad del Sharpe en el backtest. No hay entrenamiento de red neuronal, dataset de tokens ni fases de RLHF/DPO: el "ajuste" es estadistico (MLE y filtrado recursivo).

## Capacidades

- Seguimiento adaptativo en streaming del hedge ratio entre pares mediante filtro de Kalman con covarianza estabilizada (forma de Joseph).
- Estimacion MLE exacta de parametros de Ornstein-Uhlenbeck (`theta`, `mu`, `sigma`, `half_life`, `stationary_std`).
- Simulacion exacta de trayectorias OU mediante mapeo AR(1) gaussiano.
- Calculo de umbrales Z de entrada/salida ajustados por costes de transaccion.
- Backtesting walk-forward neto de slippage comparando Kalman adaptativo frente a OLS estatico.
- Metricas de evaluacion: Sharpe ratio, retorno neto y maximo drawdown.
- Verificacion de integridad criptografica de los ficheros mediante `MANIFEST.json` (SHA-256).
- Suite de validacion reproducible ejecutable con `python benchmarks/eval_stat_arb.py`.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: no es un modelo de lenguaje.

## Casos de uso

- Investigacion academica en arbitraje estadistico: sirve como base reproducible para comparar filtros de Kalman frente a OLS en pares cointegrados, con suite de validacion incluida y hashes de integridad para citar resultados.
- Prototipado de estrategias de pairs trading: el modulo `stat_arb_backtest.py` permite evaluar el impacto de costes y slippage antes de pasar a produccion, midiendo Sharpe y drawdown netos.
- Estimacion de vida media de reversión a la media: el modulo OU calcula `half_life` y `stationary_std`, utiles para dimensionar ventanas de senal y umbrales Z en estrategias de mean reversion.
- Calibracion de umbrales de entrada/salida con costes: los umbrales Z conscientes de costes permiten ajustar la frecuencia de operaciones segun comisiones y slippage reales del broker.
- Docencia en finanzas cuantitativas: el codigo modular (Kalman, OU, backtest) y la suite de verificacion permiten ilustrar filtrado recursivo, MLE y evaluacion walk-forward con resultados comprobables.
- Auditoria de integridad de pipelines de investigacion: el `MANIFEST.json` con SHA-256 permite verificar que el codigo y los benchmarks no han sido alterados antes de reproducir resultados.
- Base para extensiones multi-par o multi-activo: el diseno en streaming de `OnlineKalmanPairFilter` facilita adaptarlo a carteras con multiples pares y betas dinamicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona que la suite `benchmarks/eval_stat_arb.py` valida el seguimiento de beta variable, la recuperacion de parametros OU y la superioridad del Sharpe del backtest, pero no incluye cifras concretas de Sharpe, retorno ni drawdown.

## Requisitos de hardware

- No requiere GPU: es codigo Python de estadistica y backtesting, ejecutable en CPU.
- VRAM estimada: 0 GB (sin pesos de modelo).
- Entorno recomendado: Python 3 con NumPy/SciPy (dependencias exactas no detalladas en la informacion disponible).
- Despliegue: ejecucion directa con `python benchmarks/eval_stat_arb.py`; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del tamano de las series historicas y del numero de pares.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion. Como referencia cualitativa, existen librerias de stat-arb en Python (por ejemplo, `statsmodels` para cointegracion y OU, o `pykalman` para filtrado), pero no se dispone de datos de rendimiento del vault frente a ellas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes; cualquier uso como "modelo" en un pipeline de IA es inadecuado.
- Los resultados de backtest no constituyen evidencia de rentabilidad futura; el riesgo de sobreajuste a la muestra historica es inherente a este tipo de investigacion.
- El filtro de Kalman asume linealidad y ruido gaussiano; regimenes de mercado no estacionarios o con saltos pueden degradar el seguimiento de beta.
- La estimacion OU asume reversión a la media estacionaria; pares que pierden cointegracion invalidan los umbrales Z derivados.
- No se detallan dependencias, versiones de Python ni cobertura de tests mas alla de la suite de evaluacion.
- Sin datos sobre sesgos, alucinacion o limitaciones de idioma por no ser un modelo generativo.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no obstante, el uso en trading real conlleva riesgo financiero y requiere validacion independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/At1uri/quant-kalman-stat-arb-vault
- Studio interactivo: https://huggingface.co/spaces/At1uri/kalman-stat-arb-ou-studio
- Alpha engine: https://huggingface.co/At1uri/kalman-ou-stat-arb-alpha-engine
- Dataset de benchmarks: https://huggingface.co/datasets/At1uri/kalman-ou-stat-arb-benchmarks
