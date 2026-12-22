# At1uri/quant-merton-credit-cds-vault

## Resumen

`At1uri/quant-merton-credit-cds-vault` no es un modelo de lenguaje ni una red neuronal: es un repositorio de codigo Python de investigacion cuantitativa sobre riesgo de credito, publicado por el usuario At1uri en Hugging Face. Implementa tres bloques funcionales: la inversion estructural de Merton (1974) para obtener el valor de activos y la volatilidad implicita a partir del precio de la accion y su volatilidad, el bootstrapping de curvas de hazard y supervivencia a partir de spreads de CDS con tramos multiples, y un backtest walk-forward de arbitraje de basis negativa entre CDS y bonos (long bond + compra de CDS + repo) con cobertura JTD.

El interes practico del vault es que agrupa en un unico paquete reproducible las piezas que suelen estar dispersas en librerias de pricing: solver de punto fijo Newton para el sistema `(E, sigma_E) -> (V, sigma_V)`, calculo de distancia al default (`d2`), probabilidad de default risk-neutral, spread estructural implicito, bootstrapper exacto de patas de proteccion y prima, `RPV01`, y una suite de verificacion que exige inversion de Merton con error menor que `1e-5`, monotonicidad estricta de la curva de supervivencia y ventaja positiva de Sharpe en la estrategia cubierta con JTD.

No dispone de arquitectura de red, parametros, contexto ni pesos: las filas de la ficha correspondientes a modelo se marcan como "no disponible" o "no aplica". La licencia es MIT y el repositorio incluye un `MANIFEST.json` con hashes SHA-256 de integridad de todos los ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (libreria Python de pricing y backtesting; no es un modelo neuronal) |
| Parametros totales | No disponible |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (documentacion y codigo en ingles) |
| Licencia | MIT |
| Formato de pesos | No aplica (codigo fuente Python y manifiesto JSON con SHA-256) |

## Arquitectura y entrenamiento

El vault se organiza en modulos con responsabilidades separadas. `src/merton_structural.py` implementa un solver de Newton en punto fijo que invierte conjuntamente el par `(E, sigma_E)` en `(V, sigma_V)`, donde `E` es el valor de mercado del equity y `sigma_E` su volatilidad, para obtener el valor de los activos `V` y la volatilidad de activos `sigma_V`; a partir de ahi calcula la distancia al default (`d2`), la probabilidad de default bajo medida risk-neutral y el spread de credito estructural implicito. `src/cds_hazard.py` realiza el bootstrapping exacto de patas de proteccion frente a patas de prima para spreads de CDS con varios tramos, recuperando intensidades de hazard constantes a trozos, probabilidades de supervivencia `S(t)` y el `RPV01` (Risky PV01). `src/basis_credit_backtest.py` ejecuta un backtest walk-forward del paquete de basis negativa (`Long Bond + Buy CDS + Repo`), aislando el Sharpe del carry cubierto con JTD frente al riesgo de cola del bono corporativo sin cubrir.

La verificacion se centraliza en `benchmarks/eval_credit_basis.py`, que valida tres propiedades: exactitud de la inversion de Merton por debajo de `1e-5`, monotonicidad estricta de la curva de supervivencia y ventaja positiva de Sharpe de la version cubierta con JTD. El repositorio incluye `MANIFEST.json` con hashes SHA-256 para comprobar integridad de los ficheros. No hay datos de entrenamiento ni proceso de ajuste estadistico: los parametros se derivan analiticamente de las entradas de mercado en cada ejecucion.

## Capacidades

- Inversion estructural de Merton: obtencion de `V` y `sigma_V` a partir de `E` y `sigma_E` mediante solver de Newton en punto fijo.
- Calculo de distancia al default (`d2`), probabilidad de default risk-neutral y spread de credito estructural implicito.
- Bootstrapping de curvas de hazard a trozos y de probabilidades de supervivencia `S(t)` desde spreads de CDS multi-tramo.
- Calculo de `RPV01` para valoracion de patas de prima y proteccion en CDS.
- Backtest walk-forward de estrategias de basis negativa CDS-bono con financiacion repo.
- Aislamiento del carry cubierto con JTD frente al riesgo de cola del bono corporativo sin cubrir.
- Suite de verificacion automatica con umbrales numericos explicitos (error de inversion menor que `1e-5`, monotonicidad estricta, Sharpe cubierto positivo).
- Integridad criptografica via `MANIFEST.json` con SHA-256.
- No incluye generacion de texto, vision, tool calling, agentes ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Valoracion de credito estructural de emisores cotizados: a partir del precio y la volatilidad de la accion se obtiene el valor de activos, la volatilidad implicita y la probabilidad de default risk-neutral, util para monitorizar deterioro crediticio de una cartera de emisores con datos de mercado publicos.
- Construccion de curvas de hazard para pricing de CDS: el bootstrapper multi-tramo permite calibrar intensidades a trozos y `RPV01` para valorar proteccion y prima en tramos estandar, sustituyendo hojas de calculo manuales.
- Deteccion de oportunidades de basis negativa CDS-bono: el backtest walk-forward del paquete `Long Bond + Buy CDS + Repo` permite evaluar si el carry cubierto con JTD supera al carry sin cubrir en una muestra historica concreta.
- Investigacion academica reproducible: la suite `benchmarks/eval_credit_basis.py` fija umbrales numericos verificables, lo que facilita replicar resultados de Merton (1974) y de modelos reducidos de hazard en un entorno controlado.
- Analisis de riesgo de credito en mesas de renta fija: el calculo de `d2` y spread estructural sirve como senal complementaria a los spreads de mercado para priorizar revisiones de emisores.
- Formacion y prototipado en quant finance: el codigo modular (solver estructural, bootstrapper, backtester) sirve como base para cursos o pruebas de concepto antes de integrar en un motor de pricing propietario.
- Auditoria de integridad de resultados: el `MANIFEST.json` con SHA-256 permite verificar que los ficheros ejecutados coinciden con los publicados, requisito habitual en entornos de investigacion regulada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia cuantitativa de la model card es la suite de verificacion interna, que exige error de inversion de Merton inferior a `1e-5`, monotonicidad estricta de la curva de supervivencia y Sharpe positivo de la estrategia cubierta con JTD, sin valores numericos concretos publicados.

## Requisitos de hardware

- VRAM: no aplica; es codigo Python puro sin pesos ni inferencia neuronal.
- GPU: no requiere GPU. El solver de Newton y el bootstrapper son operaciones numericas ligeras que se ejecutan en CPU.
- Cabe en cualquier equipo consumer: el cuello de botella es el tamano del dataset de backtest, no el computo.
- Despliegue: ejecucion directa con `python benchmarks/eval_credit_basis.py`; no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; dependen del numero de emisores, tramos de CDS y periodo del backtest.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (vaults de investigacion cuantitativa sobre credito estructural y basis CDS-bono). Como referencia del ecosistema del propio autor, la model card enlaza el engine `At1uri/merton-cds-credit-basis-engine`, el dataset `At1uri/merton-cds-credit-benchmarks` y el Space interactivo `At1uri/merton-credit-cds-basis-studio`, pero no se dispone de sus especificaciones para comparar.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni una red neuronal: no debe evaluarse con criterios de LLM (contexto, parametros, cuantizacion, benchmarks tipo MMLU o HumanEval).
- La inversion de Merton asume supuestos clasicos (difusion geometrica browniana del valor de activos, estructura de capital simplificada con deuda cupon cero, mercados completos); los resultados se degradan cuando esos supuestos no se cumplen.
- El bootstrapping de hazard asume intensidades constantes a trozos y requiere spreads de CDS limpios y consistentes en todos los tramos; datos ruidosos o iliquidos pueden romper la monotonicidad de la curva de supervivencia.
- El backtest de basis negativa depende de supuestos sobre coste de repo, liquidez del bono y ejecucion del CDS; el Sharpe reportado no incorpora necesariamente costes de transaccion reales ni impacto de mercado.
- La licencia MIT permite uso comercial y modificacion sin restricciones, pero no ofrece garantia alguna sobre la idoneidad del codigo para decisiones de inversion reales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en 2026-12-22: no hay validacion externa de la comunidad ni historial de mantenimiento.
- No se especifican idiomas soportados ni documentacion en castellano; la model card esta en ingles.
- No hay datos publicados de rendimiento fuera de la suite de verificacion interna, por lo que no es posible comparar su exactitud con implementaciones de referencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/At1uri/quant-merton-credit-cds-vault
- Space interactivo: https://huggingface.co/spaces/At1uri/merton-credit-cds-basis-studio
- Engine de credit basis: https://huggingface.co/At1uri/merton-cds-credit-basis-engine
- Dataset de benchmarks de credito: https://huggingface.co/datasets/At1uri/merton-cds-credit-benchmarks
