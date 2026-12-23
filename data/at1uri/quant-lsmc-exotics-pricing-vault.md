# At1uri/quant-lsmc-exotics-pricing-vault

## Resumen

`At1uri/quant-lsmc-exotics-pricing-vault` no es un modelo de lenguaje ni una red neuronal entrenada, sino un repositorio de codigo Python de investigacion en finanzas cuantitativas publicado en Hugging Face bajo el autor At1uri. Implementa el metodo de Longstaff-Schwartz (2001) de Monte Carlo por minimos cuadrados (LSMC) para valorar opciones americanas y exoticas, junto con validacion frente a un arbol binomial Cox-Ross-Rubinstein de 200 pasos y tarificacion analitica de opciones de barrera Down-and-Out con correccion de Brownian Bridge para monitorizacion continua.

El repositorio se distribuye como "research vault" con manifiesto criptografico SHA-256 (`MANIFEST.json`) para verificar la integridad de los ficheros, lo que sugiere un enfoque de reproducibilidad y auditoria de codigo. Su relevancia radica en que agrupa en un unico paquete piezas habitualmente dispersas en la literatura: simulacion de trayectorias GBM con variables antiteticas, induccion hacia atras con regresion OLS sobre base polinomica, extraccion de la frontera critica de ejercicio $S^*(t)$, correccion de sesgo por monitorizacion discreta en barreras y diagnostico de pin-risk (Delta y Gamma cerca del knockout).

No se dispone de informacion sobre arquitectura de red, parametros, contexto, idiomas ni formato de pesos porque el artefacto no es un modelo entrenado. Todos los campos propios de una ficha de modelo se marcan como no disponibles o como no aplicables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplicable (repositorio de codigo Python; no es un modelo neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no aplicable (codigo fuente Python y manifiesto JSON) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado. Su "arquitectura" es la estructura modular del codigo, segun la model card:

- `src/lsmc_american.py`: simulador de trayectorias GBM con variables antiteticas, induccion hacia atras mediante regresion OLS con base polinomica, extraccion de la frontera critica de ejercicio $S^*(t)$, referencia europea Black-Scholes y benchmark CRR de 200 pasos.
- `src/barrier_brownian_bridge.py`: tarificador analitico de barreras continuas y correccion vectorizada de supervivencia por Brownian Bridge para eliminar el sesgo al alza de la monitorizacion discreta.
- `src/exotics_hedging_bench.py`: evaluador de Delta y Gamma por diferencias finitas y diagnostico de pin-risk cerca de barreras knockout.
- `benchmarks/eval_lsmc_exotics.py`: suite de verificacion independiente que valida la convergencia LSMC frente a CRR de 200 pasos y la eliminacion del sesgo de Brownian Bridge frente a la tarificacion exacta de Reiner-Rubinstein.
- `MANIFEST.json`: manifiesto de integridad SHA-256 de todos los ficheros del vault.

No hay datos de entrenamiento, tokens, composicion de dataset, RLHF ni DPO porque no existe fase de entrenamiento. La innovacion tecnica destacable es la combinacion de correccion de Brownian Bridge con diagnostico de pin-risk en un mismo paquete reproducible.

## Capacidades

- Simulacion de trayectorias de movimiento browniano geometrico (GBM) con variables antiteticas para reduccion de varianza.
- Valoracion de opciones americanas mediante Longstaff-Schwartz (LSMC) con induccion hacia atras por regresion OLS sobre base polinomica.
- Extraccion de la frontera critica de ejercicio $S^*(t)$ a lo largo de la vida de la opcion.
- Validacion numerica frente a arbol binomial Cox-Ross-Rubinstein de 200 pasos.
- Tarificacion analitica de opciones de barrera Down-and-Out segun Reiner-Rubinstein.
- Correccion de sesgo por monitorizacion discreta mediante Brownian Bridge (supervivencia continua).
- Calculo de griegas Delta y Gamma por diferencias finitas y diagnostico de pin-risk cerca de la barrera knockout.
- Suite de benchmarks ejecutable mediante `python benchmarks/eval_lsmc_exotics.py`.
- Verificacion de integridad criptografica de ficheros mediante SHA-256.
- No dispone de generacion de texto, razonamiento en lenguaje natural, codigo generativo, vision, tool calling, agentes ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Valoracion de opciones americanas sobre acciones o indices: el modulo `lsmc_american.py` permite estimar el precio de ejercicio temprano simulando trayectorias GBM con antiteticas y regresando el payoff continuado sobre funciones polinomicas del precio subyacente.
- Validacion cruzada de motores de pricing propietarios: la comparacion LSMC frente a CRR de 200 pasos sirve como referencia independiente para auditar resultados de motores internos de mesa.
- Tarificacion de opciones de barrera Down-and-Out en produccion de research: el modulo de Brownian Bridge corrige el sesgo al alza que introduce la monitorizacion discreta cuando la barrera se observa solo en fechas de fixing.
- Gestion de riesgo de pin-risk: `exotics_hedging_bench.py` calcula Delta y Gamma cerca del knockout, util para mesas que cubren posiciones de barrera con riesgo de salto discreto del subyacente.
- Backtesting de estrategias de cobertura: las griegas por diferencias finitas permiten reconstruir coberturas dinamicas y medir el error de replicacion en opciones exoticas.
- Reproducibilidad de investigacion academica: el manifiesto SHA-256 y la suite `eval_lsmc_exotics.py` permiten verificar que los resultados publicados corresponden a un codigo concreto e inalterado.
- Formacion y prototipado en finanzas cuantitativas: el codigo es autocontenido y ejecutable como punto de partida para implementar metodos LSMC sobre otros payoffs o procesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una suite de verificacion (`benchmarks/eval_lsmc_exotics.py`) que valida convergencia LSMC frente a CRR de 200 pasos y eliminacion del sesgo de Brownian Bridge frente a Reiner-Rubinstein, pero no se proporcionan cifras numericas de error, sesgo ni tiempos de ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (no es un modelo neuronal; el consumo es de CPU y memoria RAM para simulacion Monte Carlo).
- GPU recomendadas: no disponible; el codigo descrito es Python numerico y no requiere GPU segun la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ejecucion directa con Python (`python benchmarks/eval_lsmc_exotics.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no aplican.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion recibida. Como referencia conceptual, el repositorio se situa en la misma categoria que implementaciones abiertas de LSMC para opciones americanas (por ejemplo, paquetes de pricing en Python), pero no se dispone de datos para una comparativa cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con criterios de MMLU, HumanEval, GSM8K ni similares.
- No se han publicado cifras de convergencia, sesgo residual ni tiempos de ejecucion en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa de la comunidad.
- La licencia MIT permite uso comercial, modificacion y redistribucion con atribucion, pero no se especifica ninguna garantia sobre la correccion numerica del codigo.
- El metodo LSMC depende de la eleccion de la base polinomica y del numero de trayectorias; los resultados pueden degradarse en regimenes de alta dimensionalidad o payoffs discontinuos, aunque la model card no detalla estas limitaciones.
- La correccion de Brownian Bridge asume un proceso GBM con volatilidad constante; no se indica soporte para volatilidad estocastica, saltos ni tipos de interes estocasticos.
- No se proporcionan idiomas, formatos de pesos ni cuantizaciones porque no aplican al artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/At1uri/quant-lsmc-exotics-pricing-vault
- Espacio interactivo relacionado: https://huggingface.co/spaces/At1uri/lsmc-american-barrier-exotics-studio
- Motor de pricing relacionado: https://huggingface.co/At1uri/lsmc-american-exotics-pricing-engine
- Dataset de benchmarks relacionado: https://huggingface.co/datasets/At1uri/lsmc-american-barrier-benchmarks
