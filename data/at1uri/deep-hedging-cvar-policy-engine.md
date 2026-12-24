# At1uri/deep-hedging-cvar-policy-engine

## Resumen

DeepHedgingCVaRPolicyEngine es una politica neuronal de control estocastico para cobertura de opciones bajo costes de transaccion proporcionales. Lo desarrolla el usuario At1uri y se publica en Hugging Face como un artefacto pequeno (3.281 parametros declarados en los metadatos del Hub) serializado en `safetensors` y ejecutable con NumPy puro, sin dependencias de frameworks de deep learning. No es un modelo de lenguaje: es un regresor tabular que mapea un estado de 8 variables de mercado a un delta de cobertura optimo en `[0, 1]`, incorporando una banda de no-trading calibrada por CVaR al estilo Whalley-Wilmott y riesgo de cola de tipo Merton jump-diffusion.

Su relevancia es de nicho: propone una alternativa ligera y auditable a los enfoques de deep hedging clasicos, que suelen requerir redes recurrentes mas grandes y entrenamiento end-to-end sobre simulaciones. El modelo se distribuye junto con un dataset de benchmarks, un script de validacion en bucle cerrado (`inference.py`) y un runtime autonomo (`deep_hedging_model.py`), lo que facilita reproducir la evaluacion. La licencia MIT permite uso comercial, pero los resultados publicados son declarados por el autor y aparecen como no verificados en el model-index.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP residual con compuertas (gated residual MLP), estado oculto `hidden_dim = 48`; tipo declarado `deep_hedging_cvar_policy` |
| Parametros totales | 3.281 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular; no tiene ventana de contexto) |
| Tipos de cuantizacion | No disponible (pesos en float nativo junto a runtime NumPy; no se documentan variantes GGUF/INT8/INT4) |
| Idiomas soportados | No disponible (no es un modelo de texto; la entrada son 8 variables numericas) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`model.safetensors`) + `config.json` + runtime NumPy autonomo (`deep_hedging_model.py`, `inference.py`) |

Variables de entrada (8): `moneyness_log`, `time_remaining`, `bs_delta`, `bs_gamma_scaled`, `prev_delta`, `implied_vol`, `tc_rate_bps`, `jump_risk_proxy`. Objetivo: `optimal_hedge_delta` en `[0, 1]`.

## Arquitectura y entrenamiento

La red es un MLP residual con compuertas y dimension oculta de 48, disenado para aproximar la politica de cobertura optima dentro de una banda asintotica Whalley-Wilmott calibrada por CVaR. La formulacion del problema integra dos elementos: costes de transaccion proporcionales, que inducen un intervalo de no-trading alrededor del delta de Black-Scholes, y riesgo de cola modelado con un proceso de Merton jump-diffusion. El modelo recibe el estado de mercado normalizado (dinero, tiempo restante, delta y gamma de Black-Scholes escalados, delta previo, volatilidad implicita, tasa de costes en puntos basicos y un proxy de riesgo de salto) y devuelve un delta ajustado por friccion.

No se especifican en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento, el numero de episodios, la funcion de perdida exacta ni si se empleo algun esquema de ajuste tipo RLHF/DPO (no aplica en este dominio). Tampoco se documenta si la banda de no-trading se aprendio o se impuso como restriccion analitica. La innovacion tecnica destacable es de ingenieria: un modelo de 3.281 parametros con runtime NumPy independiente, orientado a ser inspeccionable y ejecutable en cualquier entorno sin GPU ni frameworks pesados, algo poco habitual en deep hedging.

## Capacidades

- Prediccion de delta de cobertura optimo con friccion, restringido al intervalo `[0, 1]`, a partir de 8 variables de estado de mercado.
- Ajuste implicito por costes de transaccion proporcionales (`tc_rate_bps`), con reduccion de rotacion frente al delta de Black-Scholes.
- Modelado de riesgo de salto mediante el proxy `jump_risk_proxy`.
- Inferencia en bucle cerrado sobre trayectorias simuladas (hasta 30 pasos en la evaluacion publicada), usando el delta previo como estado de memoria.
- Ejecucion en NumPy puro mediante `deep_hedging_model.py`, sin requerir PyTorch ni GPU.
- Integracion con un script de validacion (`inference.py`) que genera las metricas de benchmark.
- No dispone de tool calling, razonamiento multi-paso general, capacidades multilingues, vision, audio ni modo de pensamiento: no es un modelo de proposito general.

## Casos de uso

- Motor de cobertura para mesas de derivados: el modelo produce deltas ajustados por costes para carteras de opciones, reduciendo la rotacion un 26,05 % frente al delta de Black-Scholes en la evaluacion publicada. Es adecuado por su coste computacional minimo y su transparencia numerica.
- Backtesting de estrategias de cobertura: al ser ejecutable en NumPy, puede integrarse en simulaciones Monte Carlo de decenas de miles de trayectorias sin infraestructura GPU.
- Control de costes de transaccion en market making de opciones: la variable `tc_rate_bps` permite reaccionar a cambios de tarifa sin reentrenar, algo util para mesas con esquemas de comisiones cambiantes.
- Investigacion academica en stochastic control aplicado: el modelo sirve como linea base reproducible frente a enfoques de deep hedging con redes recurrentes de mayor tamano, gracias al dataset de benchmark asociado.
- Gestion de riesgo de cola: el proxy de salto y la calibracion CVaR permiten estudiar el equilibrio entre coste medio de cobertura y perdida en el percentil 95.
- Prototipado en entornos con restricciones de despliegue: al no requerir PyTorch ni CUDA, puede ejecutarse en contenedores ligeros o en sistemas embebidos dentro de un pipeline de pre-trade analytics.
- Educacion y formacion en finanzas cuantitativas: el modelo ensena de forma explicita la interaccion entre friccion, no-trading y riesgo de salto con solo 3.281 parametros y codigo legible.

## Benchmarks y rendimiento

Resultados declarados en el model-index del autor (marcados como `verified: false`). Evaluacion en bucle cerrado con `inference.py` sobre 800 trayectorias de Merton jump-diffusion, 30 pasos, 30 bps de coste de transaccion proporcional.

| Metrica | Valor | Verificado |
|---|---|---|
| Information Coefficient (Pearson IC) out-of-sample | 0,9986 | No |
| MSE de la politica | 0,000270 | No |
| Reduccion de rotacion frente al delta BS (%) | 26,05 | No |
| Coste de transaccion ahorrado ($/opcion) | +0,170 | No |
| Perdida CVaR al 95 % en bucle cerrado | 3,101 $ (vs. 3,031 $ del delta BS) | No |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni existe comparacion con modelos de deep hedging de terceros en la model card.

## Requisitos de hardware

- VRAM: practicamente nula. Con 3.281 parametros en float32 el peso ocupa unos 13 KB, y el tensor de estado de inferencia es de 1x8.
- GPU: no se requiere ninguna. Cualquier CPU convencional ejecuta la inferencia en microsegundos por llamada.
- Consumer GPU: compatible con cualquier GPU, incluso integrada, aunque no aporta ventaja apreciable dado el tamano del modelo.
- Despliegue: el runtime recomendado es NumPy puro via `deep_hedging_model.py`; el repositorio incluye `inference.py` para validacion en bucle cerrado. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, lo cual es coherente con que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dado el tamano, se espera latencia dominada por el coste de llamada Python/NumPy y no por el calculo.
- Repositorio: tamano ~0,0 GB segun los metadatos del Hub.

## Comparativa con modelos similares

No se dispone de una comparativa publicada contra modelos de deep hedging de terceros en la informacion proporcionada. Los elementos comparables dentro del propio ecosistema del autor son una linea base analitica (delta de Black-Scholes con banda Whalley-Wilmott) y el resto de artefactos del proyecto.

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepHedgingCVaRPolicyEngine | 3.281 | No aplica | IC 0,9986; MSE 0,000270; rotacion -26,05 % | MIT | Hub (0 descargas, 0 likes) |
| Delta de Black-Scholes (linea base) | 0 (analitico) | No aplica | CVaR 95 % de 3,031 $ frente a 3,101 $ del modelo; mayor rotacion | No aplica | Universal |
| Otros modelos de deep hedging | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion cuantitativa disponible es con la linea base de Black-Scholes: el modelo reduce la rotacion un 26,05 % y ahorra 0,170 $ por opcion, pero su perdida CVaR al 95 % en bucle cerrado (3,101 $) es ligeramente superior a la del delta de Black-Scholes (3,031 $), lo que deberia tenerse en cuenta al evaluar el compromiso entre costes y riesgo de cola.

## Limitaciones y advertencias

- Los resultados de benchmark estan declarados por el autor y figuran como no verificados (`verified: false`) en el model-index; no consta evaluacion independiente.
- La muestra de evaluacion es de 800 trayectorias simuladas de 30 pasos, insuficiente para extraer conclusiones robustas sobre regimenes de mercado reales.
- La perdida CVaR al 95 % del modelo (3,101 $) es peor que la del delta de Black-Scholes (3,031 $); la ventaja en rotacion y costes no implica mejor control del riesgo de cola.
- El modelo asume un proceso Merton jump-diffusion y costes proporcionales constantes; no se documenta su comportamiento bajo costes fijos, impacto de mercado, liquidez limitada ni saltos correlacionados.
- Restriccion del delta al intervalo `[0, 1]`: la politica tal como se describe no cubre posiciones cortas ni coberturas de opciones put con delta negativo sin transformar la salida.
- No se documenta el tratamiento de datos fuera de distribucion, la normalizacion esperada de las 8 variables de entrada ni el rango valido de cada una.
- No hay informacion sobre sesgos, calibracion probabilistica, ni sobre idiomas (no aplica al ser un regresor numerico).
- Licencia MIT: permite uso comercial sin restricciones relevantes, pero no hay garantia de idoneidad para uso en produccion financiera y el autor no ofrece soporte.
- Advertencia de produccion: un error de 0,000270 de MSE y un IC de 0,9986 tan proximos a la perfeccion sugieren que los datos de evaluacion son sinteticos y generados por el propio simulador; no cabria esperar ese rendimiento con datos reales de mercado.
- No se dispone de pruebas de estres, analisis de sensibilidad ni validacion walk-forward.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/At1uri/deep-hedging-cvar-policy-engine
- Dataset de benchmarks: https://huggingface.co/datasets/At1uri/deep-hedging-cvar-benchmarks
- Interactive Studio (Space): https://huggingface.co/spaces/At1uri/deep-hedging-cvar-control-studio
- Research Vault: https://huggingface.co/At1uri/quant-deep-hedging-cvar-vault
- Perfil del autor: https://huggingface.co/At1uri
