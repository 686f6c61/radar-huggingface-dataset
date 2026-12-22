# At1uri/merton-cds-credit-basis-engine

## Resumen

Merton CDS Credit Basis Engine (`At1uri/merton-cds-credit-basis-engine`) es un modelo de regresion tabular publicado por el autor At1uri que predice el rendimiento a 20 dias de paquetes de "negative basis" entre CDS y bonos corporativos, expresado en puntos basicos. No es un modelo de lenguaje: es un motor cuantitativo de credito que combina la distancia al default del modelo estructural de Merton (1974) y la volatilidad implicita de activos con la intensidad de hazard de los CDS en forma reducida, el RPV01, el Z-spread del bono y el coste de financiacion en repositorio.

El modelo se serializa en `safetensors` con un runtime independiente en NumPy, tiene 2.581 parametros de pesos completos segun los metadatos del Hub y recibe 10 caracteristicas de entrada para producir una unica prediccion en puntos basicos. Su relevancia practica esta en que ofrece una implementacion ligera y reproducible de una estrategia de credito institucional, con metricas declaradas por el autor sobre 1.500 estados fuera de muestra.

Por su naturaleza (regresion tabular de 10 entradas y 2.581 parametros) no compite con modelos generativos: su utilidad esta en pipelines de investigacion cuantitativa y en la evaluacion de senales de arbitraje CDS-bono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP residual con compuertas (`merton_cds_credit_basis`), estado oculto de 40 dimensiones |
| Parametros totales | 2.581 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; ventana de prediccion de 20 dias) |
| Tipos de cuantizacion | no disponible (pesos en float32 en NumPy/safetensors) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`model.safetensors`) + `config.json` + runtime NumPy (`credit_basis_model.py`, `inference.py`) |

## Arquitectura y entrenamiento

La arquitectura es un perceptron multicapa residual con compuertas y un estado oculto de 40 dimensiones, disenado especificamente para regresion tabular sobre variables de credito. Las 10 caracteristicas de entrada son: `cds_bond_basis_bps`, `distance_to_default`, `merton_asset_vol_pct`, `leverage_ratio_d_over_v`, `hazard_rate_5y_bps`, `recovery_rate`, `rpv01_5y`, `repo_funding_bps`, `bond_zspread_bps` y `credit_spread_vol_bps`. La salida es el rendimiento esperado del paquete de negative basis a 20 dias en puntos basicos.

El modelo fusiona dos marcos teoricos de credito: el estructural de Merton (distancia al default, volatilidad implicita de activos y ratio de apalancamiento) y el de forma reducida (intensidad de hazard a 5 anos, RPV01, Z-spread del bono y hurdle de financiacion en repositorio). La model card no detalla el numero de tokens ni la composicion del dataset de entrenamiento, ni si se emplearon tecnicas de ajuste como RLHF o DPO (no aplicables a un modelo de regresion tabular). La evaluacion se realiza sobre 1.500 estados de credito fuera de muestra con un umbral de activacion de 2,5 bps.

## Capacidades

- Prediccion del rendimiento a 20 dias de paquetes de negative basis CDS-bono en puntos basicos.
- Regresion tabular sobre 10 caracteristicas de credito estructural y de forma reducida.
- Estimacion de senales de arbitraje con umbral de activacion configurable (2,5 bps en la evaluacion declarada).
- Integracion directa en pipelines Python/NumPy mediante `MertonCDSCreditBasisEngine.from_pretrained`.
- Inferencia determinista y ligera (2.581 parametros), apta para ejecucion en CPU.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Investigacion de estrategias de credit basis: el modelo predice el rendimiento a 20 dias de paquetes de negative basis y permite priorizar candidatos en un universo de bonos y CDS antes de ejecutar la operacion.
- Backtesting de senales cuantitativas: al ser un modelo de 2.581 parametros ejecutable en NumPy, se puede integrar en backtests walk-forward sin dependencias de GPU ni frameworks pesados.
- Filtrado de operaciones en mesas de credito: con un umbral de activacion de 2,5 bps, el motor descarta estados de credito con baja prima esperada y concentra el analisis en los 867 de 1.500 estados activos reportados.
- Monitorizacion de riesgo estructural: las entradas de distancia al default, volatilidad implicita y apalancamiento permiten usar el modelo como capa de diagnostico en informes de riesgo de contraparte.
- Valoracion de primas de financiacion en repositorio: la inclusion de `repo_funding_bps` y `bond_zspread_bps` permite evaluar como cambia la senal cuando se mueven los costes de financiacion.
- Educacion y prototipado en finanzas cuantitativas: el codigo de inferencia (`inference.py`) y el runtime independiente facilitan reproducir la evaluacion declarada sobre el dataset `At1uri/merton-cds-credit-benchmarks`.
- Integracion en un studio interactivo: el repositorio enlaza un Space (`At1uri/merton-credit-cds-basis-studio`) para explorar el comportamiento del motor sin escribir codigo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`), evaluados sobre 1.500 estados de credito fuera de muestra con umbral de activacion de 2,5 bps:

| Metrica | Valor |
|---|---|
| Out-of-Sample Information Coefficient (Pearson IC) | 0,9955 |
| Negative-Basis Package Hit Rate | 99,31 % |
| Prediction MSE (bps^2) | 1,6953 |
| Active Credit Basis Trades | 867 / 1500 |
| Net Mean PnL (post 1,5 bps cost) | +13,144 bps/trade |
| Walk-Forward Annualized Sharpe | 5,18 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en float32 (2.581 parametros); el modelo cabe en cualquier CPU y en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU con NumPy. Cualquier GPU (incluida una RTX 4090 o integrada) es sobrada.
- Cabe en consumer GPU: si, en todas, y tambien en entornos sin GPU.
- Opciones de despliegue: runtime NumPy incluido (`credit_basis_model.py`, `inference.py`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en microsegundos por muestra en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion disponible. Se trata de un motor de regresion tabular especifico para credit basis CDS-bono, sin alternativas publicadas en el Hub con la misma tarea y arquitectura.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| At1uri/merton-cds-credit-basis-engine | 2.581 | no aplica (tabular) | Regresion de rendimiento de negative basis a 20 dias | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las metricas declaradas (IC de 0,9955, hit rate de 99,31 %, Sharpe anualizado de 5,18) no estan verificadas (`verified: false`) y proceden unicamente del autor; deben tratarse como resultados no auditados.
- El modelo se evalua sobre un unico dataset (`At1uri/merton-cds-credit-benchmarks`) de 1.500 estados; no hay evidencia de generalizacion a otros mercados, emisores o regimenes de credito.
- Riesgo de sobreajuste: un IC de 0,9955 en prediccion de rendimientos financieros es inusualmente alto y puede reflejar fuga de informacion o un dataset sintetico; conviene validar con datos reales antes de cualquier uso en produccion.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- Depende de 10 caracteristicas de entrada especificas; errores en la construccion de esas variables (distance to default, hazard rate, RPV01, Z-spread) degradan directamente la prediccion.
- El umbral de activacion de 2,5 bps y el coste de 1,5 bps son parametros de la evaluacion declarada; su idoneidad en otros contextos no esta documentada.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No se documentan sesgos, limitaciones de idioma ni restricciones adicionales de uso en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/At1uri/merton-cds-credit-basis-engine
- Dataset de benchmarks: https://huggingface.co/datasets/At1uri/merton-cds-credit-benchmarks
- Studio interactivo: https://huggingface.co/spaces/At1uri/merton-credit-cds-basis-studio
- Research vault: https://huggingface.co/At1uri/quant-merton-credit-cds-vault
