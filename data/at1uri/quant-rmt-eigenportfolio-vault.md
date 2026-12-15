# At1uri/quant-rmt-eigenportfolio-vault

## Resumen

`At1uri/quant-rmt-eigenportfolio-vault` no es un modelo de lenguaje ni una red neuronal entrenada: es un repositorio de codigo Python de investigacion publicado en Hugging Face bajo el tag `research-vault`, orientado a finanzas cuantitativas. Implementa tecnicas de teoria de matrices aleatorias (Random Matrix Theory, RMT) para la limpieza de matrices de covarianza de alta dimension mediante el clipping de autovalores segun la distribucion de Marchenko-Pastur, junto con optimizacion de carteras de Markowitz con neutralidad de factores y neutralidad en dolares mediante proyeccion KKT exacta.

El repositorio incluye tres modulos principales (`marchenko_pastur.py`, `factor_neutral_opt.py` y `cross_sectional_backtest.py`), una suite de verificacion independiente (`benchmarks/eval_rmt_stat_arb.py`) y un manifiesto de integridad criptografica SHA-256 (`MANIFEST.json`). Su relevancia radica en que aborda un problema clasico del arbitraje estadistico: la estimacion ruidosa de matrices de covarianza cuando el numero de activos es comparable o superior al numero de observaciones, donde la covarianza muestral esta mal condicionada y produce carteras inestables.

El proyecto se presenta como parte de un ecosistema mas amplio que incluye un Space interactivo, un "alpha engine" y un dataset de benchmarks, todos bajo la misma autoria. No se proporciona informacion sobre arquitectura de modelo, parametros, contexto ni idiomas, ya que no aplica a un repositorio de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de codigo Python; no es un modelo neuronal) |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponibles (documentacion en ingles) |
| Licencia | MIT |
| Formato de pesos | No disponible (codigo fuente Python y manifiesto JSON) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de una libreria de investigacion en Python. La "arquitectura" del proyecto se organiza en tres modulos con responsabilidades separadas. `marchenko_pastur.py` realiza la estimacion iterativa del borde del bulk de Marchenko-Pastur (`lambda_-`, `lambda_+`), la deteccion de factores espurios sistematicos (spikes) y el clipping de autovalores residuales constantes, ademas de diagnosticos de numero de condicion. `factor_neutral_opt.py` implementa un optimizador cuadratico restringido que impone exactamente las condiciones `1^T w = 0` (neutralidad en dolares) y `B^T w = 0` (neutralidad de factores) mediante proyeccion KKT. `cross_sectional_backtest.py` ejecuta un backtest walk-forward fuera de muestra que compara la covarianza denoised por RMT frente a la covarianza muestral bruta, midiendo mejora de Sharpe, reduccion de riesgo realizado y neutralidad de factores.

La innovacion tecnica destacable es la combinacion de RMT con optimizacion restringida exacta: en lugar de regularizar la covarianza de forma ad hoc, se separan los autovalores que corresponden a factores sistematicos reales de los que forman parte del ruido de muestreo segun la ley de Marchenko-Pastur, y se proyecta la solucion sobre el subespacio de neutralidad de factores. La suite `eval_rmt_stat_arb.py` valida deteccion de factores, ortogonalidad numerica por debajo de `1e-8`, reduccion del numero de condicion y mejora de Sharpe fuera de muestra. No se dispone de informacion sobre volumen de datos de entrenamiento, composicion del dataset ni procesos de RLHF/DPO, ya que no aplican.

## Capacidades

- Limpieza de matrices de covarianza de alta dimension mediante teoria de matrices aleatorias (Marchenko-Pastur).
- Estimacion iterativa de los bordes del bulk (`lambda_-`, `lambda_+`) y deteccion de factores espurios sistematicos.
- Clipping de autovalores residuales constantes (Constant Residual Eigenvalue Clipping).
- Diagnosticos de numero de condicion de la matriz de covarianza.
- Optimizacion de carteras de Markowitz con restricciones exactas de neutralidad en dolares y neutralidad de factores via proyeccion KKT.
- Backtesting walk-forward fuera de muestra de estrategias de arbitraje estadistico cross-sectional.
- Comparacion cuantitativa entre covarianza denoised por RMT y covarianza muestral bruta (Sharpe lift, reduccion de riesgo realizado, neutralidad de factores).
- Verificacion de integridad criptografica de artefactos mediante manifiesto SHA-256.
- No dispone de capacidades de generacion de texto, razonamiento, codigo generativo, vision, tool calling ni agentes.

## Casos de uso

- Construccion de carteras market-neutral en mesas de arbitraje estadistico: el modulo `factor_neutral_opt.py` permite obtener pesos que satisfacen exactamente `1^T w = 0` y `B^T w = 0`, lo que es adecuado para estrategias que deben permanecer neutrales a factores de riesgo sistematicos sin recurrir a penalizaciones aproximadas.
- Investigacion academica en teoria de matrices aleatorias aplicada a finanzas: el modulo `marchenko_pastur.py` expone la estimacion de bordes del bulk y la deteccion de spikes, util para reproducir experimentos sobre separacion senal-ruido en covarianzas empiricas.
- Validacion de pipelines de optimizacion de carteras en produccion: la suite `eval_rmt_stat_arb.py` verifica ortogonalidad numerica por debajo de `1e-8` y reduccion del numero de condicion, lo que permite integrar controles de calidad en un pipeline de investigacion cuantitativa.
- Backtesting de estrategias cross-sectional: `cross_sectional_backtest.py` ejecuta un walk-forward fuera de muestra que compara RMT frente a covarianza muestral, adecuado para evaluar si la limpieza de covarianza aporta Sharpe lift real antes de desplegar una estrategia.
- Docencia y formacion en finanzas cuantitativas: el codigo separado en modulos con responsabilidades claras y la verificacion standalone facilitan su uso como material didactico sobre Marchenko-Pastur y optimizacion restringida.
- Auditoria de integridad de artefactos de investigacion: `MANIFEST.json` con hashes SHA-256 permite verificar que los ficheros fuente y los benchmarks no han sido alterados, util en entornos de investigacion regulada.
- Integracion en un ecosistema de investigacion mas amplio: el repositorio enlaza con un Space interactivo (`rmt-eigenportfolio-stat-arb-studio`), un alpha engine y un dataset de benchmarks, lo que permite usarlo como capa de calculo dentro de un flujo mayor de generacion y evaluacion de senales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona que la suite `benchmarks/eval_rmt_stat_arb.py` valida deteccion de factores, ortogonalidad numerica (`< 1e-8`), reduccion del numero de condicion y Sharpe lift fuera de muestra, pero no se proporcionan cifras concretas de dichos resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (no es un modelo neuronal; es codigo Python que se ejecuta en CPU).
- GPU recomendadas: no disponibles; el proyecto no declara dependencias de GPU.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: ejecucion local mediante Python (`python benchmarks/eval_rmt_stat_arb.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no aplican.
- Latencia y throughput estimados: no disponibles.
- Dependencias implicitas: el codigo utiliza algebra lineal numerica (optimizacion cuadratica, descomposicion espectral), por lo que se espera dependencia de librerias como NumPy/SciPy, aunque no se detallan en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion. Como referencia conceptual, existirian librerias de finanzas cuantitativas como `Riskfolio-Lib`, `PyPortfolioOpt` o implementaciones de RMT en paquetes academicos, pero no se dispone de datos verificados para establecer una comparativa con parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con criterios de LLM (parametros, contexto, benchmarks de NLP). Cualquier ficha que lo trate como tal seria incorrecta.
- No se proporcionan resultados numericos de los benchmarks mencionados (Sharpe lift, reduccion de riesgo, numero de condicion), por lo que el rendimiento real no es verificable a partir de la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- La fecha de creacion y actualizacion indicada es 2026-12-15, posterior a la fecha actual en muchos contextos; conviene verificar la consistencia temporal del artefacto.
- No se detallan dependencias, versiones de Python ni requisitos de entorno, lo que puede complicar la reproducibilidad.
- El backtest walk-forward depende de la calidad y disponibilidad de los datos de mercado subyacentes, que no se especifican en la model card; los resultados pueden no ser reproducibles sin esos datos.
- La licencia MIT permite uso comercial, pero el codigo se presenta como "research vault" sin garantias de aptitud para produccion ni soporte.
- Riesgo de sobreajuste en la seleccion de factores y en la estimacion de los bordes de Marchenko-Pastur si el numero de observaciones es limitado; la propia metodologia RMT mitiga pero no elimina este riesgo.
- No se especifican sesgos ni limitaciones de idioma porque no aplica a un repositorio de codigo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/At1uri/quant-rmt-eigenportfolio-vault
- Interactive Studio (Space): https://huggingface.co/spaces/At1uri/rmt-eigenportfolio-stat-arb-studio
- Alpha Engine Model: https://huggingface.co/At1uri/rmt-eigenportfolio-alpha-engine
- Stat-Arb Benchmark Dataset: https://huggingface.co/datasets/At1uri/rmt-eigenportfolio-stat-arb-benchmarks
