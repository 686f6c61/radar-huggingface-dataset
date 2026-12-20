# balllvin/crystal-vol-1.0

## Resumen

Crystal Vol 1.0 es un modelo especializado en prevision de volatilidad realizada para activos financieros, desarrollado por el usuario balllvin y publicado en Hugging Face. Se construye sobre el modelo base mistralai/Timestral-209M (209 millones de parametros) y se distribuye en formato ONNX para ejecucion en CPU, sin necesidad de GPU. Su tarea es estimar la volatilidad anualizada esperada en un horizonte de 1 a 20 barras a partir de una serie de precios de cierre recientes, devolviendo tambien bandas de confianza por cuantiles e indicacion de si el riesgo futuro se expande o se enfría.

El modelo se entrena de forma universal sobre 1.155 activos globales (acciones y ETF de EE. UU., Europa, APAC y Canada) en 6 temporalidades (5m, 15m, 1h, 1d, 1W, 1M) y 5 regimenes de mercado plurianuales (2020, 2022, 2024, 2025 y 2026), con 150 tickers completamente no vistos reservados para evaluacion. Su relevancia radica en que ofrece previsiones de volatilidad con cuantiles calibrados, ejecutables en CPU con 30 precios de cierre, orientadas a dimensionamiento de cartera, mesas de opciones y monitorizacion de drawdown.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en mistralai/Timestral-209M (modelo de series temporales), exportada a ONNX |
| Parametros totales | 209.312.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (acepta desde 30 precios de cierre recientes) |
| Tipos de cuantizacion | No disponible (pesos en safetensors y ONNX) |
| Idiomas soportados | No aplica (modelo numerico de series temporales) |
| Licencia | mistral-modified-mit |
| Formato de pesos | ONNX (onnxruntime), safetensors |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Timestral-209M, un modelo de series temporales de 209 millones de parametros, y se exporta a ONNX para inferencia en CPU mediante onnxruntime. La model card no detalla la arquitectura interna del backbone ni si se aplicaron tecnicas de ajuste fino especificas, pero si especifica que la version 1.0 incorpora covariables de volatilidad y shock en 3 canales.

El entrenamiento se realizo sobre 5.637.070 ventanas procedentes de un archivo multi-regimen purgado (v1_vol_strict_v1), con un embargo minimo de 46 barras entre ventanas de entrenamiento y evaluacion. La evaluacion final se hizo sobre 97.927 ventanas de test repartidas en 5 regimenes de mercado, con 150 tickers no vistos en todas las regiones y categorias de ETF. Los modelos de referencia (LightGBM, HAR RV, EWMA y Persistence) se entrenaron o ajustaron una sola vez sobre el mismo archivo purgado (1.000.000 de ventanas estratificadas) sin ajuste por benchmark.

## Capacidades

- Prevision de volatilidad realizada anualizada para horizontes de 1 a 20 barras.
- Salida por cuantiles (bandas de confianza de baja a alta volatilidad), con mediana y percentiles 10 y 90.
- Indicacion de expansion o enfriamiento del riesgo futuro respecto al trading reciente.
- Soporte multi-temporalidad: 5m, 15m, 1h, 1d, 1W y 1M.
- Funcionamiento universal con un unico modelo para acciones y ETF de EE. UU., Europa, APAC y Canada.
- Inferencia en CPU sin GPU, con un minimo de 30 precios de cierre como entrada.
- No dispone de generacion de texto, codigo, vision, tool calling ni capacidades de agente.

## Casos de uso

- Dimensionamiento de cartera por volatilidad inversa: el modelo predice la volatilidad a 20 dias bursatiles y permite calcular pesos tipo `clip(15.0 / pred_vol, 0.1, 3.0)` para mantener un objetivo de volatilidad anualizada del 15%, con un error medio de 7,39 puntos en el benchmark de position sizing.
- Monitorizacion de drawdown en carteras: la indicacion de expansion o enfriamiento del riesgo permite activar alertas cuando la volatilidad prevista supera umbrales definidos por el gestor.
- Mesas de opciones y cobertura: las bandas de cuantiles (percentiles 10 a 90) sirven para fijar rangos de volatilidad esperada y calibrar primas o coberturas.
- Deteccion temprana de regimenes de estres: el modelo alcanza un AUROC de 70,1% en la deteccion de spikes de volatilidad del 25% o mas, util para reducir exposicion antes de episodios de turbulencia.
- Analisis multi-activo y multi-mercado: al ser universal sobre 1.155 activos y 6 temporalidades, permite comparar regimenes de volatilidad entre sectores y regiones con un unico pipeline.
- Integracion en pipelines de risk management en CPU: al ejecutarse en ONNX sin GPU, puede desplegarse en servidores de bajo coste o entornos embebidos para calculo intradia o diario.

## Benchmarks y rendimiento

| Benchmark | Metrica | Mejor | Crystal Vol 1.0 | LightGBM | HAR RV | EWMA | Persistence |
|---|---|---|---:|---:|---:|---:|---:|
| Position Sizing | Target Err | Menor | 7,39 pts | 7,55 pts | 7,61 pts | 7,44 pts | 7,46 pts |
| Stress Regime | Spike AUROC | Mayor | 70,1% | 70,5% | 63,3% | 65,5% | 48,5% |
| Quiet Regime | Avg Error | Menor | 7,12 pts | 7,47 pts | 8,34 pts | 8,16 pts | 8,97 pts |
| Dispersion Regime | Avg Error | Menor | 9,38 pts | 9,76 pts | 10,83 pts | 11,18 pts | 12,44 pts |
| Unseen Cross-Market | Unseen CRPS | Menor | 0,2567 | 0,2741 | 0,3008 | 0,3025 | 0,3168 |
| Overall Index | Composite | Mayor | 112,4 | 105,1 | 94,7 | 99,3 | 88,5 |

En el benchmark de Position Sizing, Crystal Vol 1.0 logro el menor error medio (7,39 pts global, 7,18 pts en activos no vistos) y situo el 64,88% de las posiciones dentro de +/-5 pts del objetivo del 15%, frente al 64,17% de LightGBM, 57,03% de EWMA y 53,27% de Persistence. En Stress Regime, el top 10% de llamadas de expansion acerto un 63,88% de spikes reales, frente al 60,89% de LightGBM, 51,25% de EWMA y 21,10% de Persistence.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta disenado para ejecucion en CPU mediante onnxruntime.
- GPU recomendadas: no requerida; puede ejecutarse en cualquier CPU estandar.
- Cabe en consumer GPU: si, aunque no es necesario; el modelo es de 209 millones de parametros y el repositorio ocupa 2,0 GB.
- Opciones de despliegue: onnxruntime (libreria declarada), exportacion a safetensors, integracion en pipelines Python.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card indica inferencia directa en CPU con un minimo de 30 precios de cierre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crystal Vol 1.0 | 209M | No disponible (min. 30 barras) | Prevision de volatilidad realizada multi-temporalidad | mistral-modified-mit | Hugging Face (ONNX) |
| LightGBM (baseline) | No disponible | No disponible | Gradient boosting sobre features de volatilidad | No disponible | Baseline del benchmark |
| HAR RV | No disponible | No disponible | Modelo econometrico de volatilidad realizada | No disponible | Baseline del benchmark |
| EWMA | No disponible | No disponible | Media movil exponencial | No disponible | Baseline del benchmark |

Los baselines comparados (LightGBM, HAR RV, EWMA y Persistence) son modelos genericos de prevision de volatilidad, no modelos de lenguaje ni de series temporales basados en transformers. Crystal Vol 1.0 supera a todos ellos en el indice compuesto (112,4 frente a 105,1 de LightGBM) y en CRPS sobre activos no vistos, aunque LightGBM obtiene un AUROC ligeramente superior en Stress Regime (70,5% frente a 70,1%).

## Limitaciones y advertencias

- El modelo solo predice volatilidad; no genera senales direccionales ni recomendaciones de inversion.
- Los resultados de benchmarks provienen del propio autor y no han sido replicados de forma independiente.
- La licencia mistral-modified-mit impone restricciones que deben revisarse antes de uso comercial; no es una licencia permisiva estandar.
- El modelo se entrena con datos hasta 2026 y regimenes concretos (2020, 2022, 2024, 2025, 2026); su comportamiento en regimenes no representados no esta garantizado.
- La evaluacion se limita a acciones y ETF de EE. UU., Europa, APAC y Canada; no hay evidencia de generalizacion a otros activos (cripto, materias primas, divisas).
- No se detallan sesgos, tasa de alucinacion ni limitaciones de contexto porque el modelo no es generativo.
- El repositorio tiene 95 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- La model card no especifica la arquitectura interna del backbone ni los detalles de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/crystal-vol-1.0
- Dataset de benchmarks intradia: https://huggingface.co/datasets/balllvin/crystal-intra-benchmarks
- Benchmark Position Sizing: https://huggingface.co/datasets/balllvin/crystal-v1-bench-position-sizing
- Benchmark Stress Regime: https://huggingface.co/datasets/balllvin/crystal-v1-bench-stress-regime
- Benchmark Quiet Regime: https://huggingface.co/datasets/balllvin/crystal-v1-bench-quiet-regime
- Benchmark Dispersion Regime: https://huggingface.co/datasets/balllvin/crystal-v1-bench-dispersion-regime
- Benchmark Unseen Cross-Market: https://huggingface.co/datasets/balllvin/crystal-v1-bench-vol-unseen
- Video de demostracion: https://huggingface.co/balllvin/crystal-vol-1.0/resolve/main/assets/session.mp4
- Replay interactivo: https://huggingface.co/balllvin/crystal-vol-1.0/resolve/main/assets/Crystal.html?download=true
- Modelo base: https://huggingface.co/mistralai/Timestral-209M
