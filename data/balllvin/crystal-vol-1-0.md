# balllvin/crystal-vol-1.0

## Resumen

Crystal Vol 1.0 es un modelo de series temporales especializado en la predicción de volatilidad realizada (realized volatility) para acciones y ETF. Lo desarrolla el usuario balllvin y se construye mediante ajuste fino sobre el modelo base mistralai/Timestral-209M, un transformer de 209 millones de parámetros orientado originalmente a series temporales. El modelo resuelve un problema concreto de las finanzas cuantitativas: estimar, a partir de una secuencia de precios de cierre, cuánto se moverá un activo en las próximas 1 a 20 barras, ofreciendo no un único valor sino una distribución completa con bandas de confianza.

La relevancia del modelo radica en su enfoque práctico: un único modelo universal entrenado sobre 1.155 activos globales (EE. UU., Europa, APAC y Canadá), en seis marcos temporales (5m, 15m, 1h, 1d, 1W, 1M) y cinco regímenes de mercado plurianuales (2020, 2022, 2024, 2025, 2026). Funciona con tan solo 30 precios de cierre recientes, se ejecuta íntegramente en CPU y se distribuye en formato ONNX, lo que elimina la necesidad de GPU para inferencia en producción.

El modelo predice volatilidad anualizada futura, bandas de confianza bajo-alto y una señal de expansión o enfriamiento del riesgo, orientado a dimensionamiento de carteras, mesas de opciones y monitorización de drawdowns. La versión 1.0 sustituye a la beta previa con una evaluación multi-régimen sobre 97.927 ventanas de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de mistralai/Timestral-209M) |
| Parametros totales | 209.312.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (acepta desde 30 precios de cierre recientes) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numérico, no lingüístico) |
| Licencia | mistral-modified-mit (license_name: mistral-modified-mit) |
| Formato de pesos | safetensors, ONNX (onnxruntime) |

## Arquitectura y entrenamiento

Crystal Vol 1.0 parte del modelo mistralai/Timestral-209M, un transformer de 209 millones de parámetros diseñado para series temporales, y lo ajusta para la tarea específica de predicción de volatilidad realizada. La entrada son precios de cierre recientes en cualquier intervalo (5m, 15m, 1h, 1d, 1W, 1M) y la salida es una distribución de volatilidad anualizada futura con cuantiles, además de una señal de expansión o enfriamiento del riesgo. El modelo incorpora tres canales de covariables de volatilidad y shocks, según la nota de versión.

El entrenamiento se realizó sobre 1.155 activos globales de EE. UU., Europa, APAC y Canadá, cubriendo seis marcos temporales y cinco regímenes de mercado plurianuales (2020, 2022, 2024, 2025, 2026). Se reservaron 150 tickers completamente no vistos en todas las regiones y categorías de ETF para evaluación. El archivo de entrenamiento purgado contiene 5.637.070 ventanas, con un embargo mínimo de 46 barras entre ventanas de entrenamiento y evaluación para evitar filtración de información. Los datos de entrenamiento fueron filtrados mediante el pipeline v1_vol_strict_v1. No se especifica si hubo RLHF, DPO ni el número exacto de tokens de entrenamiento en el sentido lingüístico habitual.

## Capacidades

- Predicción de volatilidad realizada futura para horizontes de 1 a 20 barras.
- Salida distribucional: mediana, bandas de confianza (percentiles 10 a 90) y cuantiles completos de volatilidad anualizada.
- Señal de régimen de riesgo: indica si el riesgo futuro se está expandiendo o enfriando respecto al trading reciente.
- Soporte multi-timeframe: 5m, 15m, 1h, 1d, 1W, 1M.
- Funcionamiento con tan solo 30 precios de cierre recientes de cualquier símbolo.
- Inferencia en CPU sin necesidad de GPU (formato ONNX).
- Cobertura multi-mercado: acciones y ETF de EE. UU., Europa, APAC y Canadá.
- No soporta tool calling, agentes, visión, audio ni capacidades lingüísticas: es un modelo numérico de series temporales.

## Casos de uso

- Dimensionamiento de carteras por volatilidad inversa: el modelo predice la volatilidad anualizada a 20 días bursátiles y permite calcular pesos del tipo `clip(15.0 / pred_vol, 0.1, 3.0)` para mantener una volatilidad objetivo del 15% anualizada. Es adecuado porque su error medio de objetivo (7,39 pts) es el más bajo del benchmark de position sizing.
- Monitorización de drawdowns y riesgo de cartera: la señal de expansión o enfriamiento del riesgo permite detectar cuándo la volatilidad futura se está acelerando, útil para gestores que necesitan ajustar exposición antes de que el riesgo se materialice.
- Mesas de opciones y trading de volatilidad: las bandas de confianza (percentiles 10 a 90) ofrecen una distribución completa de volatilidad futura, útil para valorar opciones, calibrar superficies de volatilidad implícita o dimensionar posiciones vega.
- Detección temprana de regímenes de estrés: el modelo alcanza un AUROC de spike del 70,1% en la detección de picos de volatilidad del 25% o más, lo que permite activar protocolos de reducción de riesgo en mesas de trading y fondos.
- Análisis multi-mercado y multi-timeframe: con un único modelo se pueden generar previsiones para acciones y ETF de cuatro regiones y seis intervalos temporales, lo que simplifica la infraestructura analítica de un equipo cuantitativo global.
- Backtesting e investigación cuantitativa: la predicción distribucional y la señal de régimen se pueden integrar en pipelines de investigación para evaluar estrategias de volatility targeting, risk parity o timing de mercado.
- Inferencia en producción sin GPU: al ejecutarse en CPU con ONNX, se puede desplegar en servidores convencionales o entornos cloud de bajo coste, reduciendo la infraestructura necesaria frente a modelos que requieren GPU.

## Benchmarks y rendimiento

| Benchmark | Metrica | Mejor | Crystal Vol 1.0 | LightGBM | HAR RV | EWMA | Persistence |
|---|---|---|---:|---:|---:|---:|---:|
| Position Sizing | Target Err | Menor | **7,39 pts** | 7,55 pts | 7,61 pts | 7,44 pts | 7,46 pts |
| Stress Regime | Spike AUROC | Mayor | 70,1% | **70,5%** | 63,3% | 65,5% | 48,5% |
| Quiet Regime | Avg Error | Menor | **7,12 pts** | 7,47 pts | 8,34 pts | 8,16 pts | 8,97 pts |
| Dispersion Regime | Avg Error | Menor | **9,38 pts** | 9,76 pts | 10,83 pts | 11,18 pts | 12,44 pts |
| Unseen Cross-Market | Unseen CRPS | Menor | **0,2567** | 0,2741 | 0,3008 | 0,3025 | 0,3168 |
| Overall Index | Composite | Mayor | **112,4** | 105,1 | 94,7 | 99,3 | 88,5 |

Los modelos de referencia (LightGBM, HAR RV, EWMA, Persistence) se entrenaron o ajustaron una sola vez sobre el mismo archivo de entrenamiento multi-régimen purgado (1.000.000 de ventanas estratificadas para las referencias, frente a 5.637.070 para Crystal Vol 1.0), sin ajuste por benchmark y con un embargo mínimo de 46 barras. En el benchmark de position sizing, Crystal Vol 1.0 situó el 64,88% de las posiciones dentro de ±5 pts del 15% objetivo (frente a 64,17% de LightGBM, 57,03% de EWMA y 53,27% de Persistence). En el régimen de estrés, el top 10% de llamadas de expansión acertó el 63,88% de picos reales (frente a 60,89% de LightGBM, 51,25% de EWMA y 21,10% de Persistence).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU mediante onnxruntime.
- GPU recomendadas: no necesarias. El modelo está diseñado para inferencia en CPU estándar.
- Cabe en GPU consumer: no aplica; no requiere GPU. El repositorio ocupa 2,0 GB, pero el modelo tiene 209 millones de parámetros.
- Opciones de despliegue: onnxruntime (librería declarada), con pesos también en safetensors. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crystal Vol 1.0 | 209 M | No disponible (mín. 30 precios) | Transformer fine-tuned para volatilidad | mistral-modified-mit | Hugging Face (ONNX + safetensors) |
| LightGBM (referencia) | No disponible | No aplica | Gradient boosting sobre features de volatilidad | No disponible | Baseline del benchmark |
| HAR RV (referencia) | No disponible | No aplica | Modelo econométrico de volatilidad realizada | No disponible | Baseline del benchmark |
| EWMA (referencia) | No disponible | No aplica | Media móvil exponencial de volatilidad | No disponible | Baseline del benchmark |

La comparativa se limita a las referencias incluidas en el propio benchmark del autor; no se dispone de información sobre otros modelos de volatilidad con transformer comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Es un modelo numérico de series temporales, no un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Las predicciones se basan únicamente en precios de cierre recientes; no incorpora noticias, fundamentales ni datos de libro de órdenes.
- El modelo se entrenó sobre datos hasta 2026; el rendimiento en regímenes de mercado futuros no está garantizado.
- En el benchmark de Stress Regime, LightGBM supera ligeramente a Crystal Vol 1.0 (70,5% frente a 70,1% de AUROC), por lo que la detección de picos no es la fortaleza principal del modelo.
- En el ejemplo de replay del 11 de diciembre de 2026, dos de las cuatro previsiones quedaron fuera de la banda central del 80%, lo que ilustra la incertidumbre inherente a la predicción de volatilidad.
- La licencia mistral-modified-mit impone condiciones que deben revisarse antes de uso comercial; no se detallan en la información disponible.
- No se especifican sesgos conocidos ni tasas de alucinación (no aplica en el sentido lingüístico), pero el riesgo de sobreajuste a los regímenes de entrenamiento es una advertencia razonable.
- El modelo no está pensado para decisiones de inversión autónomas sin supervisión humana; los benchmarks son del propio autor y no han sido replicados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/crystal-vol-1.0
- Modelo base: https://huggingface.co/mistralai/Timestral-209M
- Dataset de benchmarks intraday: https://huggingface.co/datasets/balllvin/crystal-intra-benchmarks
- Benchmark position sizing: https://huggingface.co/datasets/balllvin/crystal-v1-bench-position-sizing
- Benchmark stress regime: https://huggingface.co/datasets/balllvin/crystal-v1-bench-stress-regime
- Benchmark quiet regime: https://huggingface.co/datasets/balllvin/crystal-v1-bench-quiet-regime
- Benchmark dispersion regime: https://huggingface.co/datasets/balllvin/crystal-v1-bench-dispersion-regime
- Benchmark unseen cross-market: https://huggingface.co/datasets/balllvin/crystal-v1-bench-vol-unseen
- Replay interactivo: https://huggingface.co/balllvin/crystal-vol-1.0/resolve/main/assets/Crystal.html?download=true
- Vídeo de sesión: https://huggingface.co/balllvin/crystal-vol-1.0/resolve/main/assets/session.mp4
