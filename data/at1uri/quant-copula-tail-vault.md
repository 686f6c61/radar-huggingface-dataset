# At1uri/quant-copula-tail-vault

## Resumen

`At1uri/quant-copula-tail-vault` es un repositorio de codigo y datos de investigacion publicado en Hugging Face por el autor At1uri, orientado a finanzas cuantitativas y gestion de riesgo. No se trata de un modelo de lenguaje ni de una red neuronal entrenada: la model card lo describe como una libreria de investigacion en NumPy puro (sin dependencia de SciPy) para el estudio de rupturas de correlacion entre activos y copulas de dependencia de cola, dentro de lo que el autor denomina "Domain #49: Cross-Asset Correlation Breakdown & Tail-Dependence Copulas".

El contenido se organiza en modulos de codigo (`src/copula_math.py`, `src/tail_simulation.py`), un conjunto de evaluacion (`benchmarks/eval_copula_tail.py`) y un manifiesto con sumas de verificacion SHA-256 y tamanos en bytes de los ficheros del vault. La libreria implementa la funcion de distribucion acumulada de Student-t mediante cuadratura de Simpson, el calculo exacto de dependencia de cola inferior y superior $\lambda_L(\rho,\nu)$, un multiplicador de cola para CVaR, simulacion Monte Carlo de probabilidad conjunta de caida y un benchmark de CVaR al 99 % comparando copula Student-t frente a copula gaussiana.

Su relevancia es acotada pero concreta: ofrece una implementacion reproducible y verificable (checksums SHA-256) de calculos de riesgo de cola que habitualmente se delegan en SciPy, lo que facilita auditoria y despliegue en entornos con dependencias minimas. El repositorio no registra descargas ni likes en el momento de la consulta, y no incluye pesos, tokenizador ni pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; libreria de calculo numerico en NumPy puro (modulos `copula_math.py`, `tail_simulation.py`, `eval_copula_tail.py`) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (documentacion en ingles) |
| Licencia | MIT |
| Formato de pesos | no disponible; el vault contiene codigo fuente Python, `MANIFEST.json` con checksums SHA-256 y tamanos en bytes |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado. Su "arquitectura" es un conjunto de modulos de software numerico: `src/copula_math.py` implementa la CDF de Student-t por cuadratura de Simpson, la dependencia de cola exacta $\lambda_L(\rho,\nu)$ y un multiplicador de cola para CVaR; `src/tail_simulation.py` ejecuta simulacion Monte Carlo de probabilidad conjunta de caida y un benchmark de CVaR al 99 % comparando copula Student-t con copula gaussiana; `benchmarks/eval_copula_tail.py` contiene una suite de verificacion de monotonicidad analitica y de subestimacion de CVaR.

No hay datos de entrenamiento, tokens, dataset, RLHF ni DPO, porque no existe fase de entrenamiento. La innovacion tecnica destacable es la eliminacion de la dependencia de SciPy mediante cuadratura de Simpson propia, junto con la verificacion de integridad de los ficheros del vault a traves de `MANIFEST.json` con SHA-256 y tamanos en bytes.

## Capacidades

- Calculo de la CDF de Student-t mediante cuadratura de Simpson, sin SciPy.
- Calculo exacto de dependencia de cola inferior y superior $\lambda_L(\rho,\nu)$ para copulas Student-t.
- Estimacion de un multiplicador de cola para CVaR.
- Simulacion Monte Carlo de probabilidad conjunta de caida entre activos.
- Benchmark de CVaR al 99 % comparando copula Student-t frente a copula gaussiana.
- Suite de evaluacion con verificacion de monotonicidad analitica y de subestimacion de CVaR.
- Verificacion de integridad de ficheros mediante checksums SHA-256 en `MANIFEST.json`.
- No dispone de generacion de texto, razonamiento, codigo generativo, vision, audio, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Validacion de motores de riesgo en entornos sin SciPy: el modulo `copula_math.py` permite calcular CDF de Student-t y dependencia de cola en despliegues donde solo se admite NumPy, reduciendo superficie de dependencias.
- Auditoria de modelos de riesgo de contraparte: la suite `eval_copula_tail.py` verifica monotonicidad analitica y detecta subestimacion de CVaR, util como control de regresion antes de desplegar cambios en un motor de riesgo.
- Estimacion de riesgo de caida conjunta entre activos: `tail_simulation.py` ejecuta Monte Carlo de probabilidad conjunta de caida, adecuado para stress testing de carteras cross-asset.
- Comparacion de supuestos de dependencia: el benchmark de CVaR al 99 % entre copula Student-t y gaussiana cuantifica cuanto subestima la gaussiana en escenarios de cola, util para justificar eleccion de modelo ante comites de riesgo.
- Reproducibilidad regulatoria: `MANIFEST.json` con SHA-256 y tamanos en bytes permite fijar version exacta de los calculos en informes auditables.
- Formacion e investigacion: como libreria de referencia para estudiar dependencia de cola y CVaR con implementaciones verificables y sin dependencias pesadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una suite de evaluacion (`benchmarks/eval_copula_tail.py`) para verificar monotonicidad analitica y subestimacion de CVaR, pero no incluye cifras de resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no es un modelo neuronal y no requiere GPU.
- GPU recomendadas: no aplica; el calculo es CPU con NumPy.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: ejecucion directa de scripts Python con NumPy; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; dependen del tamano de las simulaciones Monte Carlo y del numero de activos, no cuantificados en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada repositorios comparables de la misma categoria (librerias de copulas y dependencia de cola en NumPy puro) con datos de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal; no hay pesos, tokenizador ni pipeline.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso o validacion externa.
- La documentacion disponible es breve y no detalla rangos de validez de los parametros $\rho$ y $\nu$, ni tolerancias numericas de la cuadratura de Simpson.
- No se especifican conjuntos de datos de activos ni calibraciones empiricas; los resultados Monte Carlo dependen de supuestos que no se documentan en la informacion disponible.
- La licencia MIT permite uso comercial y modificacion, pero no se indica si el autor ofrece garantias sobre la correccion de los calculos en produccion.
- No hay informacion sobre sesgos, alucinacion ni cobertura idiomatica, al no tratarse de un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/At1uri/quant-copula-tail-vault
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
