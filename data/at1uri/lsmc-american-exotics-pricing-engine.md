# At1uri/lsmc-american-exotics-pricing-engine

## Resumen

`At1uri/lsmc-american-exotics-pricing-engine` es un modelo de regresión tabular desarrollado por el usuario At1uri que actúa como sustituto (surrogate) de un motor de valoración de opciones americanas exóticas. Su objetivo es predecir la prima de ejercicio anticipado (early-exercise premium) de puts americanos, expresada en puntos básicos del strike, calibrada frente a árboles binomiales de Cox-Ross-Rubinstein (CRR) de 60 pasos. No es un modelo de lenguaje: es una red MLP residual con compuertas (gated residual MLP) de dimensión oculta 48 y 3.477 parámetros totales, serializada en `safetensors` y con runtime en NumPy puro.

El modelo recibe 10 características de entrada que combinan moneyness, tiempo hasta vencimiento, tipos libres de riesgo, rendimiento por dividendo, volatilidad implícita, distancia a barrera y los griegos de Black-Scholes (precio del put europeo, delta absoluto y gamma escalada), además del diferencial de carry. Devuelve un único valor continuo: la prima de ejercicio anticipado en bps del strike. Su relevancia radica en que ofrece una alternativa de inferencia prácticamente instantánea frente a la inducción hacia atrás en lattice, útil en motores de riesgo, calibración y simulaciones Monte Carlo de gran volumen.

La licencia es MIT y el repositorio ocupa 0,0 GB, lo que facilita su integración en pipelines cuantitativos ligeros sin dependencias de frameworks de deep learning pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP residual con compuertas (gated residual MLP), `hidden_dim = 48` |
| Parametros totales | 3.477 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) + `config.json` + runtime NumPy (`lsmc_pricing_model.py`, `inference.py`) |
| Caracteristicas de entrada | 10 (moneyness, time_to_expiry, risk_free_rate, dividend_yield, implied_vol, barrier_distance_ratio, bs_european_put_pct, bs_delta_abs, bs_gamma_scaled, carry_rate_spread) |
| Salida | `early_exercise_premium_bps` (puntos básicos del strike) |
| Libreria | numpy |
| Pipeline | tabular-regression |

## Arquitectura y entrenamiento

El modelo es un perceptrón multicapa residual con compuertas y dimensión oculta de 48 neuronas, con 3.477 parámetros en total. Toma 10 variables numéricas derivadas de la parametrización del contrato y de los griegos de Black-Scholes, y produce una regresión escalar sobre la prima de ejercicio anticipado en bps del strike. La serialización se realiza en `safetensors` con un `config.json` asociado y un runtime autocontenido en NumPy (`lsmc_pricing_model.py`), lo que permite ejecutar la inferencia sin frameworks de deep learning.

El autor indica que el modelo está calibrado frente a inducción hacia atrás exacta mediante árboles CRR de 60 pasos, cubriendo moneyness al contado, vencimiento, diferencial de carry de tipos, volatilidad implícita y griegos de Black-Scholes. No se especifica en la información disponible el número de tokens ni la composición exacta del dataset de entrenamiento, ni si se emplearon técnicas de ajuste fino como RLHF o DPO (no aplicables a un modelo tabular de este tipo). Tampoco se detalla si existe un proceso de validación cruzada o de regularización específico más allá de la arquitectura residual con compuertas.

## Capacidades

- Regresión tabular sobre contratos de opciones americanas exóticas, prediciendo la prima de ejercicio anticipado en bps del strike.
- Cálculo implícito de la prima de ejercicio anticipado a partir de moneyness, vencimiento, tipos, dividendo, volatilidad implícita, distancia a barrera y griegos de Black-Scholes.
- Soporte para opciones con barrera (barrier options) mediante la característica `barrier_distance_ratio`.
- Inferencia en NumPy puro, sin dependencias de PyTorch, TensorFlow ni ONNX.
- Ejecución determinista y ligera, adecuada para integración en pipelines de riesgo y pricing.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo de pensamiento (thinking), visión, audio ni generación de texto.

## Casos de uso

- Valoración rápida de primas de ejercicio anticipado en motores de pricing: el modelo sustituye la inducción hacia atrás CRR de 60 pasos por una inferencia de milisegundos, adecuada para cribados masivos de carteras de opciones americanas.
- Simulación Monte Carlo de riesgo: al evaluar millones de trayectorias, el coste de un lattice por trayectoria es prohibitivo; este surrogate permite estimar la prima de ejercicio anticipado en cada nodo con coste O(1).
- Calibración de superficies de volatilidad: la rapidez de inferencia permite ajustar parámetros de volatilidad implícita y carry contra precios observados en mercado en bucles de optimización.
- Motores de riesgo en tiempo real: integración en sistemas de gestión de riesgo que requieren recalcular el valor de una cartera de exóticos ante shocks de spot, volatilidad o tipos.
- Backtesting de estrategias con opciones americanas con barrera: generación rápida de precios teóricos para evaluar el rendimiento histórico de estrategias sin incurrir en el coste computacional de un lattice completo.
- Herramientas educativas y de investigación: el repositorio incluye un studio interactivo (`At1uri/lsmc-american-barrier-exotics-studio`) que permite explorar el comportamiento del modelo frente a CRR exacto en distintos regímenes de moneyness y vencimiento.
- Validación de motores de pricing propietarios: el modelo sirve como referencia rápida para detectar discrepancias en implementaciones internas de árboles binomiales o de métodos Longstaff-Schwartz.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente) sobre 1.500 contratos fuera de muestra, evaluados frente a inducción hacia atrás CRR de 60 pasos:

| Metrica | Valor |
|---|---|
| Out-of-Sample Information Coefficient (Pearson IC) | 0,9986 |
| High Early-Exercise Regime Accuracy (>= 25 bps) | 95,93 % |
| Prediction MAE | 5,446 bps |
| Prediction MSE | 67,337 bps² |
| Accuracy Within +/- 5,0 bps of CRR | 59,87 % |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; el modelo tiene 3.477 parámetros y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. No se han publicado requisitos específicos de GPU.
- Cabe en cualquier GPU consumer y en CPU sin problema; no se necesita aceleración por hardware.
- Opciones de despliegue: runtime NumPy incluido en el repositorio (`lsmc_pricing_model.py`, `inference.py`); no se ha publicado soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo tabular).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo (3.477 parámetros) se espera latencia de microsegundos a milisegundos por lote en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (surrogates de pricing de opciones americanas exóticas) en la información proporcionada. Como alternativas metodológicas en el dominio, cabría citar los propios métodos numéricos exactos (árboles CRR, Longstaff-Schwartz Monte Carlo) y otros surrogates de pricing, pero no se han encontrado fichas comparables con datos verificables en el material disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| At1uri/lsmc-american-exotics-pricing-engine | 3.477 | no disponible (tabular) | IC 0,9986; MAE 5,446 bps | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los benchmarks declarados en el model-index están marcados como `verified: false`; no han sido verificados de forma independiente.
- El modelo está calibrado específicamente frente a árboles CRR de 60 pasos; su precisión puede degradarse fuera del rango de parámetros cubierto en el dataset de calibración (moneyness, vencimiento, volatilidad, tipos).
- La precisión dentro de +/- 5,0 bps del CRR exacto es del 59,87 %, lo que implica que en aproximadamente un 40 % de los contratos la desviación supera los 5 bps.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se ha publicado información sobre sesgos, límites de extrapolación ni dominios de validez fuera de los contratos de calibración.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo debe validarse contra el método numérico exacto antes de usarse en producción con fines de valoración regulatoria o contable.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de adopción o validación por parte de la comunidad.
- No se dispone de información sobre el proceso de entrenamiento (tamaño del dataset, distribución de los contratos, posible sobreajuste), lo que limita la evaluación de su robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/At1uri/lsmc-american-exotics-pricing-engine
- Dataset de benchmarks: https://huggingface.co/datasets/At1uri/lsmc-american-barrier-benchmarks
- Studio interactivo: https://huggingface.co/spaces/At1uri/lsmc-american-barrier-exotics-studio
- Research Vault: https://huggingface.co/At1uri/quant-lsmc-exotics-pricing-vault
