# At1uri/adaptive-kelly-risk-control-engine

## Resumen

Adaptive Kelly Risk Control Engine es un modelo de regresion tabular publicado por el usuario At1uri que estima el apalancamiento fraccional de Kelly optimo (`optimal_leverage_x`) en funcion del regimen de mercado. Lo desarrolla un autor individual (At1uri) y se distribuye como pesos `safetensors` junto a codigo Python en NumPy, con licencia MIT. No es un modelo de lenguaje: es una red neuronal pequena orientada a gestion de riesgo cuantitativo.

El modelo resuelve un problema concreto de dimensionamiento de posiciones: el criterio de Kelly completo maximiza el crecimiento logaritmico esperado pero produce drawdowns severos cuando cambia el regimen. Esta pieza toma como entrada una decena de features (drift y volatilidad EWMA, ratio de Sharpe rodante, score de alarma CUSUM, probabilidad de estres de regimen, drawdown actual frente a presupuesto, fraccion de Kelly configurada, ratio de varianza de cola y tope de apalancamiento) y devuelve el multiplicador de apalancamiento recomendado, recortado a `[0.0, leverage_cap]`.

Es relevante porque propone un controlador ligero (5.666 parametros) que puede ejecutarse por CPU en cualquier bucle de decision, sin dependencias de frameworks pesados, e integra deteccion de changepoints (CUSUM) dentro de la senal de entrada para reducir exposicion en regimenes de estres. Su publicacion es muy reciente (27 de diciembre de 2026) y no registra descargas ni likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gated_residual_mlp` (MLP con skip connection lineal y puerta residual sigmoide) |
| Parametros totales | 5.666 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular, no secuencial; entrada fija de 10 features) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`model.safetensors`), con `config.json` y codigo `kelly_risk_model.py` / `inference.py` |
| Dimension de entrada | 10 |
| Dimension oculta | 64 |
| Dimension de salida | 1 |
| Libreria | `safetensors` (inferencia en NumPy puro) |

## Arquitectura y entrenamiento

La arquitectura declarada es `gated_residual_mlp` con `input_dim=10`, `hidden_dim=64` y `output_dim=1`. El bloque combina una conexion residual lineal (skip connection) con una puerta sigmoide aplicada a la rama no lineal, de modo que la red puede aprender correcciones acotadas sobre una prediccion base casi lineal. El objetivo es `optimal_leverage_x`, truncado de forma segura al intervalo `[0.0, leverage_cap]`.

Las entradas son estimadores estadisticos calculados aguas arriba: `ewma_drift_ann`, `ewma_vol_ann`, `rolling_sharpe`, `cusum_alarm_score`, `regime_stress_prob`, `current_drawdown_pct`, `max_dd_budget_pct`, `kelly_fraction_cfg`, `tail_var_ratio` y `leverage_cap`. La deteccion de changepoints se hace con CUSUM en el pipeline de features, no dentro de la red.

No se dispone de informacion sobre numero de tokens, composicion del dataset, tecnicas de RLHF o DPO, ni sobre otros detalles del procedimiento de entrenamiento. La model card solo indica que el "best validation MSE" normalizado se alcanza en la epoca 260 con valor 0,000610, lo que sugiere un entrenamiento por gradient descent de varias centenas de epocas, sin mas precision.

## Capacidades

- Regresion tabular: predice `optimal_leverage_x` a partir de 10 variables numericas de regimen, riesgo y configuracion.
- Integracion de senales de changepoint mediante el feature `cusum_alarm_score` calculado externamente.
- Control de estres: reduce el apalancamiento cuando `regime_stress_prob` o la proximidad al presupuesto de drawdown lo indican.
- Inferencia sin dependencias de deep learning: el autor describe un modelo de NumPy puro con `safetensors`.
- API de conveniencia `predict_record(dict)` y constructor `from_pretrained(".")` desde `kelly_risk_model.py`.
- No es un modelo de lenguaje: no hay generacion de texto, codigo, razonamiento general, vision, audio ni tool calling.
- Capacidades multilingues: no aplica.
- Modo de pensamiento o capacidades especiales: no disponibles.

## Casos de uso

- Dimensionamiento de cartera sistematica: el modelo se ejecuta en cada rebalanceo para traducir el apalancamiento Kelly objetivo en una exposicion efectiva acotada por `leverage_cap`, integrando drift, volatilidad y presupuesto de drawdown en una sola prediccion.
- Proteccion frente a cambios de regimen: al incluir `cusum_alarm_score` y `regime_stress_prob`, permite recortar el apalancamiento antes de que el drawdown exceda el presupuesto configurado, algo que la fraccion de Kelly estatica no hace.
- Gestion de riesgo en fondos sistematicos pequeños: por su tamano (5.666 parametros) y su inferencia en NumPy, puede embeberse en el propio motor de senales sin anadir una GPU ni una pila de deep learning.
- Backtesting y estudio de sensibilidad: el modelo puede evaluarse sobre series historicas con distintas configuraciones de `kelly_fraction_cfg`, `max_dd_budget_pct` y `leverage_cap` para estimar el impacto en Sharpe y drawdown maximo.
- Controlador de posicion en cuentas de futuros o Cripto: el feature `tail_var_ratio` y el apalancamiento acotado permiten ajustar el tamaño de posicion ante colas gordas, reduciendo el riesgo de liquidacion.
- Investigacion academica sobre Kelly adaptativo: el dataset companion `At1uri/adaptive-kelly-risk-benchmarks` y el espacio interactivo permiten reproducir las metricas OOS declaradas y comparar variantes.
- Monitorizacion en produccion: la salida es un unico escalar, lo que facilita registrar el apalancamiento recomendado en dashboards y lanzar alertas cuando cruza umbrales (por ejemplo, `lev <= 0.75x`).

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor en el `model-index` de la model card y no han sido verificados (`verified: false`). Tarea: regresion tabular, "Regime-Adaptive Fractional Kelly Leverage Prediction", dataset `At1uri/adaptive-kelly-risk-benchmarks`, `n = 2.000` observaciones out-of-sample.

| Metrica | Valor |
|---|---:|
| OOS Pearson IC | 0,9998 |
| OOS MSE | 0,000540 |
| OOS MAE | 0,013087 |
| Stress Throttle Accuracy (`lev <= 0.75x`) | 99,90 % |
| Best Validation MSE (normalizado, epoca 260) | 0,000610 |

Metricas adicionales de simulacion en bucle cerrado declaradas en la model card:

| Metrica | Valor |
|---|---:|
| Closed-Loop Full Kelly Max Drawdown | 91,10 % |
| Closed-Loop Adaptive Kelly Max Drawdown | 29,49 % |
| Closed-Loop Drawdown Reduction | 61,61 puntos porcentuales |
| Closed-Loop Sharpe (Adaptive vs. Full Kelly) | -0,44 vs. -0,85 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: despreciable. Con 5.666 parametros en `safetensors` (repo de 0,0 GB), el modelo cabe en cualquier CPU; no requiere GPU.
- GPU recomendadas: no aplica; funciona en cualquier CPU x86 o ARM. En GPU, cualquier tarjeta (incluso integradas) es suficiente.
- Cabe en consumer GPU: si, y tambien en microcontroladores o entornos sin GPU, ya que la inferencia descrita es NumPy puro.
- Opciones de despliegue: `safetensors` + NumPy (via `kelly_risk_model.py` e `inference.py`), o reexportacion a cualquier runtime compatible con `safetensors`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por la arquitectura (MLP de 10->64->1) se espera microsegundos por llamada en CPU, pero el autor no publica mediciones.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la informacion proporcionada. No existen alternativas directas del mismo tipo (MLP tabular especifico para Kelly adaptativo) documentadas en la model card ni en los metadatos del Hub.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Adaptive Kelly Risk Control Engine | 5.666 | no aplica (tabular) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de regresion tabular de un autor individual, publicado el 27 de diciembre de 2026 con 0 descargas y 0 likes; no hay evidencia externa de validacion.
- Metricas OOS marcadas como `verified: false` en el `model-index`; un Pearson IC de 0,9998 en finanzas es sospechosamente alto y sugiere que las etiquetas de entrenamiento pueden derivar de un objetivo sintetico o de una funcion determinista, no de datos reales de mercado.
- Sharpe en bucle cerrado negativo (-0,44 y -0,85) en la propia evaluacion del autor: las metricas de ajuste al objetivo no implican rentabilidad.
- Las tasas de drawdown (29,49 % adaptativo, 91,10 % Kelly completo) provienen de simulaciones del propio autor, no de ejecucion en produccion.
- Riesgo de data leakage en las features EWMA/CUSUM si no se calculan estrictamente con informacion disponible en el momento de la decision.
- Sesgos conocidos: no se documentan sesgos en la model card; al ser un MLP entrenado sobre un dataset del propio autor, puede sobreajustar a la distribucion de regimenes presente en ese dataset.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion sin atribucion obligatoria declarada mas alla del aviso de copyright, pero el codigo y los pesos se distribuyen sin garantia.
- Independencia: no se documentan componentes de training reproducibles (dataset, codigo de entrenamiento, semillas) mas alla del dataset companion en el Hub.
- No es un modelo de lenguaje: no debe esperarse soporte de prompts, chat, tool calling ni agentes.
- Caveat de produccion: cualquier uso en trading real requiere validacion independiente con datos propios, gestion de costes de transaccion y controles de riesgo externos al modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/At1uri/adaptive-kelly-risk-control-engine
- Space interactivo: https://huggingface.co/spaces/At1uri/adaptive-kelly-changepoint-risk-studio
- Dataset de benchmarks: https://huggingface.co/datasets/At1uri/adaptive-kelly-risk-benchmarks
- Repositorio de investigacion: https://huggingface.co/At1uri/quant-adaptive-kelly-vault
