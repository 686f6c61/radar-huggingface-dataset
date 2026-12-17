# At1uri/nss-butterfly-rv-alpha-engine

## Resumen

`At1uri/nss-butterfly-rv-alpha-engine` es un modelo de regresion tabular publicado por el autor At1uri, orientado a finanzas cuantitativas de renta fija. Su tarea concreta es predecir el rendimiento a 10 dias de una estrategia de valor relativo (RV) de mariposa 2s-5s-10s neutral a DV01, expresado en puntos basicos, a partir de residuales de ajuste de la curva Nelson-Siegel-Svensson (NSS), perfiles de carry y roll-down, ventajas de convexidad de segundo orden, volatilidad de tipos y costes de financiacion repo.

El modelo no es un transformer de lenguaje: es un MLP residual con compuertas (gated residual MLP) de dimension oculta 40 y 2.581 parametros totales segun los metadatos del Hub. Se serializa en `safetensors` y se ejecuta con un runtime NumPy autonomo (`nss_rv_model.py`, `inference.py`), sin dependencias de frameworks de deep learning. Recibe 10 caracteristicas numericas y devuelve un unico valor en puntos basicos.

Su relevancia es acotada pero especifica: ocupa un nicho muy concreto (prediccion de alpha de mariposa en curvas de tipos) con licencia MIT, huella minima y despliegue trivial en cualquier entorno con NumPy. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no ha publicado verificacion externa de los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP residual con compuertas (`nss_butterfly_rv_alpha`, `NSSButterflyRVAlphaEngine`), `hidden_dim = 40` |
| Parametros totales | 2.581 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, entrada fija de 10 caracteristicas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`model.safetensors`) + `config.json` + runtime NumPy autonomo |
| Entrada | Vector de 10 caracteristicas numericas |
| Salida | Alpha de RV de mariposa a 10 dias en puntos basicos (escalar) |
| Libreria | `numpy` |
| Pipeline | `tabular-regression` |

## Arquitectura y entrenamiento

La arquitectura declarada es un MLP residual con compuertas de dimension oculta 40, con 2.581 parametros en total. Las 10 caracteristicas de entrada son: `curve_residual_bps`, `butterfly_2s5s10s_bps`, `slope_2s10s_bps`, `nss_beta0_level`, `nss_beta2_curvature`, `carry_rolldown_bps`, `net_convexity_edge`, `rate_vol_bps`, `repo_funding_cost_bps` y `pc3_curvature_zscore`. El objetivo es el retorno a 10 dias de una mariposa 2s-5s-10s neutral a DV01, en puntos basicos.

La model card no detalla el numero de tokens o muestras de entrenamiento, la composicion del dataset, la funcion de perdida ni si hubo tecnicas de ajuste fino o regularizacion especificas. Tampoco se describe ningun mecanismo de decodificacion especulativa, atencion lineal ni innovacion arquitectonica mas alla del propio MLP con compuertas. El dataset asociado es `At1uri/nss-yield-curve-rv-benchmarks`, y la evaluacion se realiza sobre 1.500 estados de curva fuera de muestra con una compuerta de activacion `|pred| >= 1.5 + 0.5 * repo_cost`.

## Capacidades

- Prediccion de retorno a 10 dias de mariposa RV 2s-5s-10s neutral a DV01 en puntos basicos.
- Extraccion de senales a partir de residuales de ajuste NSS y de los parametros de la curva (nivel y curvatura).
- Integracion de carry, roll-down, convexidad, volatilidad de tipos y coste de financiacion repo en una unica prediccion.
- Compuerta de activacion basada en el coste repo para filtrar operaciones de bajo edge.
- Regresion tabular pura: no soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.
- Ejecucion en NumPy puro, sin GPU ni frameworks de deep learning.

## Casos de uso

- Senalizacion de operaciones de valor relativo en renta fija: el modelo genera un alpha en puntos basicos para mariposas 2s-5s-10s que un motor de ejecucion puede usar como filtro de entrada, aplicando la compuerta `|pred| >= 1.5 + 0.5 * repo_cost` para descartar senales de bajo edge.
- Backtesting de estrategias de curva: al ser un modelo de 2.581 parametros ejecutable en NumPy, permite barrer miles de estados de curva historicos en segundos para evaluar el comportamiento de la senal.
- Monitorizacion de carteras de bonos: calcular el alpha esperado de mariposas existentes en cartera para decidir ajustes de duracion o de curvatura.
- Investigacion academica en modelos NSS: servir como referencia reproducible de un pipeline completo (ajuste NSS, residuales, carry/roll-down, prediccion) con licencia MIT.
- Integracion en pipelines de risk management: usar la prediccion como feature adicional en modelos de riesgo de tipos o en el calculo de escenarios de estres.
- Prototipado rapido en entornos sin GPU: el runtime NumPy permite desplegar el modelo en contenedores ligeros o incluso en notebooks sin infraestructura de aceleracion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados externamente, `verified: false`), evaluados sobre 1.500 estados de curva fuera de muestra:

| Metrica | Valor |
|---|---|
| Information Coefficient fuera de muestra (Pearson IC) | 0,9928 |
| Tasa de acierto direccional de la mariposa RV | 100,00 % |
| MSE de prediccion (bps^2) | 0,3730 |
| Operaciones activas de mariposa | 919 / 1500 |
| PnL medio neto (tras coste repo) | +4,874 bps/operacion |
| Sharpe anualizado walk-forward | 9,14 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo tiene 2.581 parametros y se ejecuta en CPU con NumPy.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna, incluidos entornos sin aceleracion.
- Opciones de despliegue: runtime NumPy autonomo incluido en el repositorio (`nss_rv_model.py`, `inference.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo tabular de este tipo.
- Latencia y throughput: no disponibles de forma explicita; por el tamano del modelo y el runtime NumPy, la inferencia por muestra es del orden de microsegundos a milisegundos en CPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se trata de un modelo tabular de nicho (prediccion de alpha de mariposa en curvas de tipos) sin alternativas publicadas en el mismo repositorio ni referencias en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `At1uri/nss-butterfly-rv-alpha-engine` | 2.581 | no aplica (tabular) | IC 0,9928; hit rate 100 %; MSE 0,373 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y marcados como `verified: false`; no hay verificacion independiente. Un IC de 0,9928 y una tasa de acierto del 100 % son valores atipicamente altos para prediccion financiera fuera de muestra y deben tratarse con cautela.
- El modelo predice un horizonte fijo de 10 dias y una estructura concreta (mariposa 2s-5s-10s neutral a DV01); no es generalizable a otros horizontes, instrumentos o estructuras de curva sin reentrenamiento.
- Depende de la calidad y del ajuste del modelo NSS subyacente; errores en el ajuste de la curva o en el calculo de carry, roll-down y coste repo se propagan directamente a la prediccion.
- No se documentan sesgos, regimenes de mercado cubiertos ni comportamiento en periodos de estres; el Sharpe anualizado de 9,14 declarado no incluye informacion sobre drawdowns ni sobre estabilidad fuera del periodo evaluado.
- Licencia MIT: permite uso comercial y modificacion sin restricciones, pero no ofrece garantia alguna sobre idoneidad para produccion financiera.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingues; cualquier uso fuera de regresion tabular sobre las 10 caracteristicas definidas requiere reentrenamiento.
- El repositorio tiene 0 descargas y 0 likes, y el runtime depende de scripts incluidos en el propio repo (`nss_rv_model.py`, `inference.py`) cuya calidad y mantenimiento no estan auditados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/At1uri/nss-butterfly-rv-alpha-engine
- Dataset de benchmarks: https://huggingface.co/datasets/At1uri/nss-yield-curve-rv-benchmarks
- Studio interactivo: https://huggingface.co/spaces/At1uri/nss-yield-curve-butterfly-rv-studio
- Research vault: https://huggingface.co/At1uri/quant-nss-yield-curve-vault
