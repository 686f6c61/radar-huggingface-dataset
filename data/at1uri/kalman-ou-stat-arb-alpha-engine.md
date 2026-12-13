# At1uri/kalman-ou-stat-arb-alpha-engine

## Resumen

KalmanOUStatArbAlphaEngine es un modelo de regresion tabular orientado a la generacion de senales de arbitraje estadistico en mercados financieros. Lo desarrolla el autor independiente At1uri y se publica bajo licencia MIT en Hugging Face. Su funcion no es la generacion de lenguaje, sino predecir el retorno de reversion al promedio del spread de un par cointegrado a un horizonte de 5 barras, expresado en puntos basicos (bps).

El modelo combina dos componentes clasicos de la econometria financiera: un filtro de Kalman que estima dinamicamente la beta de cobertura (hedge ratio) y su incertidumbre, y un proceso de Ornstein-Uhlenbeck que modela la reversion del spread mediante parametros de velocidad de reversion (theta), vida media (half-life) y desviacion estacionaria. Sobre esas 10 caracteristicas de entrada se aplica una red MLP residual con compuertas (gated residual MLP) de 40 dimensiones ocultas, con un total de 2.581 parametros.

Es relevante en el nicho de la investigacion cuantitativa porque empaqueta un pipeline completo de stat-arb (estimacion de estado, filtros de coste y prediccion de alpha) en un artefacto safetensors minimo, ejecutable con NumPy puro y sin dependencias de frameworks de deep learning. No obstante, los resultados declarados por el autor (IC de 0,9972 y Sharpe anualizado de 116,57) deben tratarse con extrema cautela, ya que no estan verificados de forma independiente y son atipicos para estrategias de arbitraje estadistico reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP residual con compuertas (gated residual MLP) sobre caracteristicas Kalman + Ornstein-Uhlenbeck |
| Parametros totales | 2.581 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; ventana de horizonte de 5 barras) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision nativa) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) + config.json + runtime NumPy |

## Arquitectura y entrenamiento

La arquitectura es un modelo de regresion tabular, no un transformer. Recibe un vector de 10 caracteristicas por observacion: z-score del spread, beta de Kalman, incertidumbre de la beta, theta de Ornstein-Uhlenbeck, vida media, desviacion estacionaria, z del innovacion, momentum del spread, umbral de coste en bps y fuerza de cointegracion. Estas entradas alimentan un MLP residual con compuertas de 40 dimensiones ocultas que produce una prediccion escalar del retorno de reversion a 5 barras en bps.

El modelo se serializa en safetensors y se ejecuta mediante un runtime NumPy independiente (stat_arb_model.py e inference.py), lo que elimina la dependencia de PyTorch o TensorFlow en produccion. La model card no detalla el numero de tokens ni la composicion exacta del dataset de entrenamiento; unicamente referencia el dataset de benchmarks At1uri/kalman-ou-stat-arb-benchmarks. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, algo coherente con un modelo de regresion cuantitativa. Tampoco se especifican innovaciones como decodificacion especulativa o atencion lineal, por no ser aplicables a este tipo de modelo.

## Capacidades

- Prediccion de retorno de reversion al promedio del spread a horizonte de 5 barras, en puntos basicos.
- Estimacion dinamica de la beta de cobertura mediante filtro de Kalman (estado kalman_beta y su incertidumbre).
- Modelado de la reversion del spread mediante parametros de Ornstein-Uhlenbeck (theta, half-life, desviacion estacionaria).
- Filtrado por umbral de coste (cost_hurdle_bps) para descartar senales no rentables tras comisiones.
- Calculo de fuerza de cointegracion como caracteristica de calidad de la senal.
- Inferencia en NumPy puro, sin GPU ni frameworks de deep learning.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues; no es un modelo de lenguaje.

## Casos de uso

- Generacion de senales de arbitraje estadistico en pares cointegrados: el modelo predice el retorno esperado del spread a 5 barras y permite abrir posiciones solo cuando la prediccion supera el umbral de coste, integrandose en un motor de ejecucion existente.
- Backtesting de estrategias de reversion: al ejecutarse en NumPy puro, puede correr sobre series historicas completas sin infraestructura GPU, facilitando la validacion walk-forward.
- Filtrado de candidatos en pipelines de seleccion de pares: la fuerza de cointegracion y la vida media estimada permiten descartar pares con reversion demasiado lenta antes de aplicar el modelo.
- Gestion de riesgo de una cartera stat-arb: la incertidumbre de la beta de Kalman sirve como medida de confianza para escalar el tamano de posicion.
- Investigacion academica en econometria financiera: el codigo y los pesos permiten reproducir y auditar el pipeline Kalman + Ornstein-Uhlenbeck sin dependencias propietarias.
- Prototipado rapido en entornos de recursos limitados: con 2.581 parametros y runtime NumPy, puede desplegarse en contenedores ligeros o incluso en dispositivos sin GPU para simulacion de senales.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Information Coefficient out-of-sample (Pearson) | 0,9972 |
| Tasa de acierto direccional en senales activas | 100,00 % |
| MSE de prediccion (bps^2) | 0,5750 |
| Trades con senal activa | 1100 / 1500 |
| PnL medio neto (post coste) | +8,144 bps/trade |
| Sharpe anualizado walk-forward | 116,57 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. Los valores anteriores proceden exclusivamente de la model card del autor y presentan magnitudes (IC cercano a 1 y Sharpe de tres digitos) que no son habituales en estrategias de arbitraje estadistico reales, por lo que deben interpretarse con escepticismo hasta su replicacion independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo ocupa menos de 1 MB y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU moderna.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: runtime NumPy propio (stat_arb_model.py, inference.py); no es compatible con vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; dado el tamano (2.581 parametros) se espera latencia de microsegundos por prediccion en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KalmanOUStatArbAlphaEngine (At1uri) | Regresion tabular | 2.581 | Kalman + Ornstein-Uhlenbeck + MLP | MIT | Hugging Face |
| Modelos clasicos de pairs trading (p. ej. Avellaneda-Lee) | Estadistico | no aplica | Z-score de spread y umbrales | no disponible | Literatura academica |
| Modelos de alpha con gradient boosting (LightGBM/XGBoost) | Arboles | variable | Features de ingenieria manual | MIT/Apache | Amplia |

No se dispone de comparativas publicadas con modelos equivalentes de la misma categoria en la informacion proporcionada. Las alternativas citadas son referencias genericas del dominio, no comparaciones directas con benchmarks medidos.

## Limitaciones y advertencias

- Los resultados declarados (IC de 0,9972, hit rate del 100 %, Sharpe de 116,57) no estan verificados de forma independiente y son atipicos; podrian reflejar sobreajuste, fuga de datos o un dataset de evaluacion poco representativo.
- El modelo se evalua sobre 1.500 estados de cointegracion de un unico dataset del propio autor, sin validacion en mercados, activos o periodos distintos.
- Riesgo elevado de degradacion fuera de muestra en regimenes de mercado no vistos (cambios de volatilidad, rupturas de cointegracion).
- No es un modelo de lenguaje: no soporta generacion de texto, codigo, vision ni capacidades multilingues.
- La licencia MIT permite uso comercial, pero no se ofrece ninguna garantia sobre el rendimiento financiero; el uso en produccion con capital real requiere validacion propia.
- No se documentan sesgos especificos ni composicion del dataset de entrenamiento, lo que dificulta la auditoria.
- El modelo asume la existencia de pares cointegrados; si la cointegracion se rompe, las predicciones de reversion pierden validez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/At1uri/kalman-ou-stat-arb-alpha-engine
- Dataset de benchmarks: https://huggingface.co/datasets/At1uri/kalman-ou-stat-arb-benchmarks
- Space interactivo: https://huggingface.co/spaces/At1uri/kalman-stat-arb-ou-studio
- Repositorio de investigacion: https://huggingface.co/At1uri/quant-kalman-stat-arb-vault
