# At1uri/svi-options-volatility-edge-engine

## Resumen

`At1uri/svi-options-volatility-edge-engine` es un modelo de regresión tabular desarrollado por el usuario At1uri que estima el edge esperado de una estrategia de dispersión de volatilidad con cobertura delta (delta-hedged variance dispersion) a un horizonte de 5 días, expresado en puntos básicos (bps) del nocional. El modelo se alimenta de parámetros de la superficie de volatilidad implícita en la parametrización SVI de Gatheral, junto con geometría de Gamma/Vanna según Black-Scholes, el diferencial entre volatilidad realizada y la pronosticada, y el margen de no-arbitraje de mariposa de Durrleman.

Técnicamente no es un modelo de lenguaje sino un MLP residual con compuertas (gated residual MLP) de estado oculto de 40 dimensiones y 2.581 parámetros totales, serializado en `safetensors` y con runtime autónomo en NumPy. Su relevancia radica en que propone un pipeline reproducible para cuantificar el carry de varianza en mesas de market-making de opciones, aunque todos los resultados declarados por el autor figuran como no verificados en el model-index.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP residual con compuertas (gated residual MLP), `hidden_dim = 40` |
| Parametros totales | 2.581 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular sin contexto secuencial) |
| Tipos de cuantizacion | no disponible (pesos en `safetensors` de precisión nativa, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo numérico, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`model.safetensors`) + `config.json` + runtime NumPy (`svi_edge_model.py`, `inference.py`) |

## Arquitectura y entrenamiento

El modelo es un MLP residual con compuertas diseñado para regresión tabular. Recibe 10 características de entrada: `log_moneyness_k`, `time_to_expiry`, los cuatro parámetros SVI (`svi_a`, `svi_b`, `svi_rho`, `svi_sigma`), `implied_vol`, `realized_vol_forecast`, `normalized_gamma` y `durrleman_g_margin`. El objetivo es el edge de carry de varianza con cobertura delta a `holding_days = 5`, en puntos básicos. La salida es un escalar.

No se detalla en la información disponible el número de tokens o muestras de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste fino como RLHF o DPO (no aplicables a un modelo tabular de este tipo). La evaluación declarada se realiza sobre 1.500 estados de superficie de opciones fuera de muestra mediante `inference.py`. La serialización incluye `model.safetensors`, `config.json` y un runtime NumPy independiente, lo que permite ejecutar la inferencia sin frameworks de deep learning pesados.

## Capacidades

- Predicción de regresión tabular: estima el edge esperado en bps de una estrategia de dispersión de volatilidad con cobertura delta a 5 días.
- Procesamiento de parámetros de superficie SVI: consume los cuatro parámetros de Gatheral (`a`, `b`, `rho`, `sigma`) junto con moneyness logarítmica y tiempo a vencimiento.
- Incorporación de geometría de griegas: usa Gamma normalizada y el margen de no-arbitraje de mariposa de Durrleman como entradas.
- Comparación de volatilidad realizada frente a implícita: integra `realized_vol_forecast` junto con `implied_vol`.
- Inferencia ligera en NumPy: runtime autónomo sin dependencias de PyTorch o TensorFlow.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Señal de market-making en opciones: el modelo genera un edge esperado en bps por operación que una mesa puede usar como filtro para decidir si abrir posiciones de dispersión de volatilidad con cobertura delta, descartando aquellas cuyo edge predicho no supera el coste de cobertura (el autor reporta 0,45 bps de coste).
- Backtesting de estrategias de gamma scalping: al predecir el carry de varianza a 5 días a partir de la superficie SVI, permite construir curvas de PnL simuladas y evaluar el Sharpe anualizado de la estrategia (el autor declara 6,17 en walk-forward).
- Monitorización de superficies de volatilidad en tiempo real: integrado en un pipeline que calibre SVI sobre cotizaciones de opciones, el modelo puntúa cada estado de superficie y activa alertas cuando el edge predicho supera un umbral configurable.
- Gestión de riesgo de carteras de opciones: el uso de `durrleman_g_margin` y `normalized_gamma` permite detectar estados de superficie con riesgo de arbitraje de mariposa o exposición gamma elevada, sirviendo como capa de control previa a la ejecución.
- Investigación cuantitativa reproducible: al incluir el dataset `At1uri/svi-options-surface-benchmarks` y scripts de validación (`inference.py`), sirve como base para replicar y comparar metodologías de predicción de carry de varianza.
- Integración en estudios de dispersión entre índices o sectores: el modelo puede aplicarse por subyacente para comparar edges relativos y priorizar pares de operaciones de dispersión.
- Docencia y formación en finanzas cuantitativas: el reducido tamaño (2.581 parámetros) y el runtime NumPy facilitan su uso en entornos educativos para ilustrar la relación entre superficie SVI, griegas y carry de varianza.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (todos marcados como `verified: false`), evaluados sobre 1.500 estados de superficie fuera de muestra del dataset `At1uri/svi-options-surface-benchmarks`:

| Metrica | Valor |
|---|---|
| Out-of-Sample Information Coefficient (Pearson IC) | 0,9966 |
| Vol-Dispersion Directional Hit Rate | 99,91 % |
| Prediction MSE (bps²) | 1,0531 |
| Active Hedged Trades | 1143 / 1500 |
| Net Mean PnL (post 0,45 bps hedge cost) | +9,230 bps/trade |
| Walk-Forward Annualized Sharpe | 6,17 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (2.581 parámetros en `safetensors`); el consumo real depende del runtime NumPy y del tamaño del lote de estados de superficie.
- GPU recomendadas: no es necesaria GPU; el modelo se ejecuta en CPU sin problemas. Cualquier GPU consumer (RTX 3060 o superior) es sobrada si se desea acelerar el procesamiento por lotes.
- Cabe en cualquier GPU consumer y en CPU de gama baja; también en entornos sin GPU (contenedores, portátiles).
- Opciones de despliegue: runtime NumPy incluido (`svi_edge_model.py`, `inference.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de microsegundos a milisegundos por muestra en CPU, pero el autor no publica cifras.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de la misma categoría (regresión tabular sobre superficies SVI para predicción de carry de varianza). Los modelos de referencia en finanzas cuantitativas (por ejemplo, redes neuronales para calibración de superficies o modelos de pricing de opciones) no aparecen en la información proporcionada con métricas comparables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| At1uri/svi-options-volatility-edge-engine | 2.581 | no disponible | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Todos los resultados de benchmarks están marcados como `verified: false` en el model-index; el IC de 0,9966 y el hit rate del 99,91 % son valores declarados por el autor y no han sido replicados de forma independiente.
- El modelo se entrenó y evaluó sobre un único dataset (`At1uri/svi-options-surface-benchmarks`) de 1.500 estados; no hay evidencia de generalización a otros subyacentes, mercados o regímenes de volatilidad.
- No se documenta el proceso de entrenamiento (número de muestras, partición train/test, prevención de fuga de datos), lo que impide evaluar el riesgo de sobreajuste pese al reducido tamaño del modelo.
- El Sharpe anualizado de 6,17 y el PnL neto de +9,230 bps/trade son cifras inusualmente altas para estrategias de dispersión de volatilidad y deben tratarse con cautela hasta su validación independiente.
- El modelo asume un coste de cobertura fijo de 0,45 bps; cambios en costes de transacción, liquidez o slippage no están modelados.
- No procesa lenguaje natural ni datos secuenciales; su uso está restringido a regresión tabular sobre características numéricas precalculadas.
- La licencia MIT permite uso comercial sin restricciones, pero no exime de la responsabilidad de validar el modelo antes de usarlo en producción con capital real.
- No se dispone de información sobre sesgos, alucinación (no aplica en sentido estricto a un modelo tabular) ni limitaciones idiomáticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/At1uri/svi-options-volatility-edge-engine
- Dataset de benchmarks: https://huggingface.co/datasets/At1uri/svi-options-surface-benchmarks
- Studio interactivo: https://huggingface.co/spaces/At1uri/svi-options-greeks-hedging-studio
- Research Vault: https://huggingface.co/At1uri/quant-svi-options-hedging-vault
