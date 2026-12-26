# At1uri/amm-lvr-cex-dex-alpha-engine

## Resumen

AMM LVR & CEX-DEX Alpha Engine (`At1uri/amm-lvr-cex-dex-alpha-engine`) es un modelo de regresion tabular desarrollado por el usuario At1uri bajo licencia MIT, orientado a la prediccion del carry neto diario de posiciones de liquidez concentrada en AMM (Uniswap v3). El modelo estima, en puntos basicos por dia (bps/day), el objetivo `net_lp_carry_bps_day`, definido como el rendimiento por comisiones menos la perdida por seleccion adversa (LVR) y los costes de cobertura y gas.

Tecnicamente es una MLP residual con compuertas (`hidden_dim = 48`) serializada en `safetensors` y con un runtime autocontenido en NumPy, lo que la hace desplegable sin dependencias de frameworks de deep learning. Con solo 3.477 parametros declarados, el modelo es extremadamente ligero y esta disenado para calcular carry de LP en tiempo real o en pipelines de backtesting cuantitativo.

Su relevancia es acotada pero especifica: cubre un nicho de finanzas cuantitativas DeFi (gestion de rangos de liquidez, arbitraje CEX-DEX, evaluacion de LVR) donde la mayoria de los modelos publicados son propietarios o no documentan arquitectura ni reproducibilidad. No obstante, las metricas declaradas (IC de 0.9977, Sharpe anualizado de 17.96) no estan verificadas y deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP residual con compuertas (`hidden_dim = 48`), tipo `amm_lvr_cex_dex_alpha` |
| Parametros totales | 3.477 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular de 10 caracteristicas de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`model.safetensors`) + `config.json` + runtime NumPy (`lvr_alpha_model.py`, `inference.py`) |

## Arquitectura y entrenamiento

El modelo implementa una red de tipo MLP residual con mecanismo de compuerta (`gated residual MLP`) de dimension oculta 48. Recibe 10 caracteristicas tabulares por estado de pool: `range_width_pct`, `pool_fee_bps`, `realized_vol_ann_pct`, `volume_to_tvl`, `capital_efficiency`, `gas_cost_bps`, `cex_hedge_fee_bps`, `price_pos_in_range`, `block_time_sec` y `lvr_rate_bps_day`. Produce una unica salida escalar: `net_lp_carry_bps_day` en bps/dia.

No se dispone de informacion sobre el numero de tokens o muestras de entrenamiento, la composicion del dataset, ni sobre el uso de tecnicas como RLHF o DPO (no aplicables en un modelo de regresion tabular). Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La evaluacion declarada se realiza con `inference.py` sobre 1.500 estados de pool out-of-sample, con un gating que filtra predicciones de carry neto `>= 2.0 bps/day`.

## Capacidades

- Prediccion de regresion tabular del carry neto diario de posiciones LP en Uniswap v3 (en bps/dia).
- Estimacion de rendimiento por comisiones frente a LVR y costes de cobertura/gas.
- Evaluacion de rangos de liquidez concentrada segun `range_width_pct`, tier de comision y volatilidad realizada.
- Calculo de eficiencia de capital (`capital_efficiency`) y rotacion (`volume_to_tvl`).
- Modelado de friccion de bloque (`block_time_sec`) y costes de ejecucion (`gas_cost_bps`, `cex_hedge_fee_bps`) para estrategias CEX-DEX.
- Inferencia pura en NumPy, sin dependencias de PyTorch ni ONNX Runtime.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo de pensamiento (`thinking`), vision ni audio.

## Casos de uso

- Seleccion de rangos de liquidez en Uniswap v3: el modelo puntua cada combinacion de `range_width_pct`, `pool_fee_bps` y volatilidad realizada para decidir que anchura de rango maximiza el carry neto esperado antes de abrir la posicion.
- Backtesting de estrategias de market making LP: integrado en el pipeline de research, permite estimar diariamente el carry esperado de cada pool candidato sobre 1.500 o mas estados out-of-sample y comparar con portfolios historicos.
- Monitorizacion de posiciones LP activas: dado el estado actual de un pool (volumen, TVL, posicion del precio en el rango), el modelo recalcula el carry esperado y dispara alertas cuando el valor previsto cae por debajo del umbral de rentabilidad.
- Arbitraje CEX-DEX con cobertura: el modelo incorpora explicitamente `cex_hedge_fee_bps` y `lvr_rate_bps_day`, lo que permite dimensionar coberturas y verificar si el fee yield compensa la perdida por seleccion adversa.
- Screening de pools y auditoria de generadores de ingresos en DeFi: permite filtrar pools por carry neto esperado antes de asignar capital, evitando pools con `volume_to_tvl` alto pero LVR dominante.
- Optimizacion de rebalanceo dinamico: el modelo estima el carry diario bajo distintos niveles de eficiencia de capital y costes de gas, util para decidir la frecuencia de rebalanceo de posiciones concentradas.
- Estudios academicos de LVR: al estar licenciado en MIT y con un runtime simple, sirve como referencia reproducible para comparar metodologias de estimacion de LVR frente a modelos propietarios.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados por un tercero), evaluados sobre `At1uri/amm-lvr-cex-dex-benchmarks` con 1.500 estados out-of-sample y gating a `>= 2.0 bps/day`:

| Metrica | Valor |
|---|---|
| Out-of-Sample Information Coefficient (Pearson IC) | 0,9977 |
| Profitable LP Range Hit Rate | 98,85 % |
| Prediction MSE (bps^2/dia) | 77,459 |
| Active LP Pools | 1392 / 1500 |
| Net Mean Carry | +121,126 bps/dia |
| Annualized LP Carry Sharpe | 17,96 |

Nota: los valores anteriores proceden de la propia model card y no se han contrastado con evaluaciones independientes.

## Requisitos de hardware

- VRAM estimada: < 1 MB (3.477 parametros en float32). Cabe en CPU y en cualquier GPU, incluso integrada.
- GPU recomendadas: no requiere GPU. Cualquier CPU moderna ejecuta la inferencia en microsegundos.
- Cabe en GPU consumer: si, sobradamente (no es un caso de uso relevante para GPU).
- Opciones de despliegue: runtime NumPy proporcionado por el autor (`lvr_alpha_model.py`, `inference.py`); el formato `safetensors` permite carga directa con la libreria `safetensors` de Hugging Face. No aplican vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma explicita; dada la arquitectura (10 entradas, 48 ocultas), el coste por prediccion es del orden de microsegundos en CPU.

## Comparativa con modelos similares

No se dispone de modelos publicos comparables en la misma categoria (regresion tabular especifica para carry neto de LP en AMM con LVR y costes CEX-DEX) en la informacion proporcionada. La mayoria de referencias del sector (modelos de market making DeFi, estimadores de LVR) no son open source o no exponen arquitectura ni metricas reproducibles, por lo que no se ofrece tabla comparativa.

## Limitaciones y advertencias

- Metricas no verificadas: los valores de IC (0,9977), hit rate (98,85 %) y Sharpe anualizado (17,96) son autocertificados por el autor; no hay evidencia de evaluacion independiente.
- Riesgo de sobreajuste: un IC out-of-sample tan proximo a 1 con un modelo de 3.477 parametros es sospechoso y sugiere que el set de evaluacion puede compartir generador o distribucion con el de entrenamiento.
- Dependencia de la calidad del dataset: la validez del modelo depende por completo de `At1uri/amm-lvr-cex-dex-benchmarks`; no se documenta su origen, cobertura temporal, ni como se calcularon las etiquetas de LVR.
- Sin cobertura de regimenes de mercado extremos documentada: no se indica como se comporta el modelo en episodios de alta volatilidad o despegues (depegs) de liquidez.
- Cero adopcion publica: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion por terceros.
- Restricciones de licencia: MIT permite uso comercial sin restricciones adicionales mas alla de mantener el aviso de copyright, pero la ausencia de garantia sobre las metricas puede exponer a riesgo financiero si se usa para asignar capital real.
- Modelo especifico de dominio: no es utilizable fuera de finanzas cuantitativas DeFi ni como modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/At1uri/amm-lvr-cex-dex-alpha-engine
- Dataset de benchmarks: https://huggingface.co/datasets/At1uri/amm-lvr-cex-dex-benchmarks
- Interactive Studio (Space): https://huggingface.co/spaces/At1uri/amm-lvr-cex-dex-arbitrage-studio
- Research Vault: https://huggingface.co/At1uri/quant-amm-lvr-vault
