# At1uri/hrp-tail-cvar-allocation-engine

## Resumen

El HRP Tail-CVaR Allocation Engine (`At1uri/hrp-tail-cvar-allocation-engine`) es un modelo tabular de regresion desarrollado por el usuario At1uri, orientado a finanzas cuantitativas. Su funcion es predecir la ganancia esperada de utilidad en puntos basicos (bps) anualizados que aporta la Hierarchical Risk Parity (HRP) frente a la cartera de minima varianza de Markowitz muestral, a partir de la estructura de clustering jerarquico de correlaciones, el condicionamiento de la muestra (q = N/T), la entropia de autovalores y la curtosis de cola.

No es un modelo de lenguaje ni una red neuronal profunda de gran escala: se trata de un MLP residual con compuertas (`hidden_dim = 40`) y 2.581 parametros totales, serializado en `safetensors` y con un runtime autonomo en NumPy. Su relevancia radica en que formaliza como modelo predictivo una decision de asignacion de cartera (HRP frente a minima varianza) que tradicionalmente se resuelve con heuristicas o comparaciones ex post, permitiendo filtrar regimenes de covarianza antes de ejecutar la asignacion.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; los resultados de benchmark declarados no estan verificados (`verified: false`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP residual con compuertas (`hrp_tail_cvar_allocation`), `hidden_dim = 40` |
| Parametros totales | 2.581 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`model.safetensors`) + `config.json` + runtime NumPy (`hrp_policy_model.py`, `inference.py`) |

## Arquitectura y entrenamiento

La arquitectura es un perceptron multicapa residual con compuertas de dimension oculta 40, implementado en NumPy y serializado en `safetensors`. Recibe 10 caracteristicas tabulares por regimen de covarianza: `asset_vol_ann_pct`, `intra_cluster_corr`, `inter_cluster_corr`, `sample_q_ratio`, `condition_number_log`, `cluster_cvar_95_pct`, `eigen_entropy`, `turnover_cost_bps`, `tail_kurtosis` e `inverse_var_share`. La salida es una regresion escalar sobre el objetivo `hrp_risk_budget_edge_bps`.

El entrenamiento se realizo sobre el dataset `At1uri/hrp-multi-asset-risk-benchmarks` y la evaluacion se declara sobre 1.500 regimenes de covarianza multi-activo fuera de muestra. La model card no detalla el numero de tokens o muestras de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de regularizacion o ajuste fino especificas. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal, que no aplican a un modelo tabular de este tamano.

## Capacidades

- Regresion tabular sobre 10 caracteristicas de estructura de correlacion y riesgo de cola.
- Prediccion de la ventaja de utilidad (bps anualizados) de HRP frente a minima varianza muestral.
- Estimacion de la probabilidad implicita de que HRP supere a minima varianza en un regimen dado (via umbral sobre la prediccion).
- Seleccion de regimenes de alta confianza para asignacion (la model card reporta 1.151 de 1.500 regimenes seleccionados).
- Inferencia determinista en CPU con NumPy, sin dependencias de GPU ni de frameworks de deep learning.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo numerico de proposito unico.
- No dispone de modo de razonamiento (thinking) ni de capacidades de vision o audio.

## Casos de uso

- Filtrado previo de regimenes de covarianza en un pipeline de asignacion: el modelo predice si HRP aportara ventaja sobre minima varianza antes de calcular los pesos, evitando ejecutar HRP en regimenes donde no aporta valor.
- Gestion de carteras multi-activo con coste de rotacion: la caracteristica `turnover_cost_bps` permite incorporar el coste de rebalanceo en la decision de que metodo de asignacion usar en cada rebalanceo.
- Monitorizacion de riesgo de cola en fondos: la inclusion de `cluster_cvar_95_pct` y `tail_kurtosis` permite que el modelo responda a condiciones de cola gruesa al decidir la asignacion.
- Investigacion cuantitativa y backtesting: el modelo sirve como componente de seleccion de politica dentro de un backtest walk-forward, comparando la utilidad realizada con la prediccion.
- Control de calidad de datos de covarianza: el uso de `sample_q_ratio` y `condition_number_log` permite detectar regimenes mal condicionados (poca muestra respecto al numero de activos) y degradar la confianza en la asignacion.
- Integracion en un studio interactivo: la model card enlaza un Space (`At1uri/hrp-quasi-diagonal-risk-parity-studio`) donde el modelo puede usarse como motor de decision en una interfaz de analisis de carteras.
- Validacion reproducible en CI: el script `inference.py` permite ejecutar la validacion sobre el benchmark y comprobar que las metricas declaradas se reproducen en el entorno del usuario.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`), evaluados sobre 1.500 regimenes fuera de muestra del dataset `At1uri/hrp-multi-asset-risk-benchmarks`:

| Metrica | Valor |
|---|---|
| Out-of-Sample Information Coefficient (Pearson IC) | 0.9970 |
| Regime Selection Hit Rate (HRP > Min-Var) | 97.47% |
| Prediction MSE (bps^2) | 7.8269 |
| Selected High-Confidence Allocations | 1.151 / 1.500 |
| Mean Utility Edge (bps) | +52.247 |
| Annualized Allocation Stability Sharpe | 5.50 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo tiene 2.581 parametros y se ejecuta en CPU con NumPy.
- GPU recomendadas: no requiere GPU. Funciona en cualquier CPU; no se documentan requisitos de aceleracion.
- Cabe en cualquier consumer GPU y en CPU de gama baja; el cuello de botella no es el modelo sino el calculo de la matriz de covarianza y el clustering jerarquico que alimentan las 10 caracteristicas.
- Opciones de despliegue: runtime NumPy propio (`hrp_policy_model.py`, `inference.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en microsegundos por regimen en CPU, pero no hay medicion publicada.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados en la informacion proporcionada. Los enfoques alternativos habituales para esta tarea (HRP clasico de Lopez de Prado, minima varianza muestral, risk parity estandar) son algoritmos de optimizacion, no modelos predictivos serializados, y no se han incluido metricas comparativas en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HRP Tail-CVaR Allocation Engine | 2.581 | No aplica | IC 0.9970 (no verificado) | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los resultados de benchmark estan declarados por el autor y marcados como `verified: false`; no han sido reproducidos de forma independiente.
- El modelo predice una ventaja esperada de HRP frente a minima varianza; no calcula los pesos de la cartera por si mismo, sino que actua como filtro o estimador de utilidad.
- Depende de la calidad y representatividad de las 10 caracteristicas de entrada; regimenes de covarianza fuera de la distribucion del dataset de entrenamiento pueden producir predicciones poco fiables.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento financiero; el uso en produccion de inversion requiere validacion propia y supervision de riesgo.
- No se documentan sesgos conocidos ni riesgos de alucinacion en el sentido de modelos generativos, pero si existe riesgo de sobreajuste a los regimenes del dataset de benchmark.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/At1uri/hrp-tail-cvar-allocation-engine
- Dataset de benchmark: https://huggingface.co/datasets/At1uri/hrp-multi-asset-risk-benchmarks
- Space interactivo: https://huggingface.co/spaces/At1uri/hrp-quasi-diagonal-risk-parity-studio
- Research Vault: https://huggingface.co/At1uri/quant-hrp-risk-parity-vault
