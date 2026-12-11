# At1uri/quant-optimal-execution-vault

## Resumen

`At1uri/quant-optimal-execution-vault` no es un modelo de lenguaje, sino una libreria de investigacion en Python publicada en Hugging Face bajo licencia MIT. Implementa de forma analitica y reproducible tres piezas clasicas de la microestructura de mercados: la programacion optima de ejecucion media-varianza de Almgren-Chriss, la propagacion de impacto transitorio con resiliencia exponencial del libro de ordenes de Obizhaeva-Wang y un simulador Monte Carlo de Implementation Shortfall para backtesting. El autor es At1uri y el repositorio se creo en diciembre de 2026 con cero descargas y cero likes en el momento de la consulta.

El interes practico del vault esta en que empaqueta formulas cerradas (trayectoria hiperbolica de inventario, tasa de urgencia, frontera eficiente de Pareto) junto con una suite de verificacion que comprueba restricciones de contorno, monotonía de la frontera y optimalidad de coste. Esto lo convierte en material docente y de prototipado para mesas de ejecucion algoritmica, no en un componente de inferencia.

Al no tratarse de un modelo neuronal, no hay parametros, contexto, cuantizaciones ni idiomas que reportar; las secciones siguientes reflejan esa naturaleza y marcan como "no disponible" todo lo que no aplica o no consta en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Libreria Python de investigacion cuantitativa (no es un modelo neuronal) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (codigo fuente Python y manifiesto SHA-256) |

## Arquitectura y entrenamiento

No existe entrenamiento ni red neuronal. El vault organiza el codigo en cuatro modulos: `src/almgren_chriss.py`, que resuelve la trayectoria optima de inventario `x*(t)` de forma hiperbolica, calcula la tasa de urgencia `kappa = sqrt(lambda * sigma^2 / eta)` y evalua momentos de la programacion junto con la frontera eficiente de Pareto; `src/obizhaeva_wang.py`, que modela la ejecucion optima en bloques discretos y continuos bajo resiliencia exponencial `rho` del libro y un propagador de impacto transitorio `I(t)`; `src/shortfall_backtest.py`, un simulador Monte Carlo de Implementation Shortfall con innovaciones compartidas que compara utilidad cuadratica, CVaR al 95 % y reduccion de varianza frente a TWAP ingenuo; y `benchmarks/eval_optimal_execution.py`, una suite autonoma de verificacion.

La innovacion tecnica es la verificacion criptografica de integridad mediante `MANIFEST.json` con hashes SHA-256 de todos los ficheros, lo que permite reproducibilidad auditable de los resultados. No se documentan datos de entrenamiento, RLHF ni decodificacion especulativa porque no aplican.

## Capacidades

- Calculo analitico de la trayectoria optima de inventario segun Almgren-Chriss con aversion al riesgo y volatilidad configurables.
- Evaluacion de la tasa de urgencia `kappa` y de los momentos de la programacion de ejecucion.
- Resolucion de la frontera eficiente de Pareto entre coste esperado y varianza del coste.
- Modelado de impacto transitorio con decaimiento exponencial y resiliencia del libro de ordenes (Obizhaeva-Wang).
- Ejecucion optima en bloques discretos y en tiempo continuo.
- Backtesting Monte Carlo de Implementation Shortfall con innovaciones compartidas y reduccion de varianza.
- Comparacion de metricas de riesgo: utilidad cuadratica, CVaR al 95 % y TWAP como referencia.
- Suite de verificacion de restricciones de contorno, monotonía de la frontera y optimalidad de coste.
- Integridad criptografica SHA-256 de todos los ficheros del vault.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues propias de un LLM.

## Casos de uso

- Prototipado de mesas de ejecucion algoritmica: usar `almgren_chriss.py` para generar una programacion de ejecucion inicial dado un inventario, una volatilidad y una aversion al riesgo, y comparar su coste esperado con TWAP antes de pasar a produccion.
- Validacion de estrategias de ejecucion en investigacion academica: la frontera eficiente de Pareto permite documentar el compromiso coste-varianza de forma reproducible y auditable gracias al manifiesto SHA-256.
- Simulacion de impacto de mercado en activos iliquidos: `obizhaeva_wang.py` modela la resiliencia del libro con `rho` y el propagador `I(t)`, util para estimar el coste de bloques grandes en renta variable de baja capitalizacion.
- Backtesting de Implementation Shortfall: `shortfall_backtest.py` compara politicas bajo utilidad cuadratica y CVaR al 95 %, lo que sirve para evaluar el riesgo de cola de una estrategia antes de desplegarla.
- Docencia en microestructura de mercados: la suite de verificacion `benchmarks/eval_optimal_execution.py` permite a estudiantes comprobar empiricamente las condiciones de optimalidad y las restricciones de contorno.
- Auditoria de modelos de ejecucion de terceros: al ser codigo abierto MIT con hashes verificables, se puede usar como referencia independiente para contrastar implementaciones propietarias.
- Generacion de datasets sinteticos de ejecucion: combinado con el dataset `At1uri/optimal-execution-impact-benchmarks`, permite construir escenarios de stress reproducibles para pruebas de sistemas de trading.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia de evaluacion es la suite interna `benchmarks/eval_optimal_execution.py`, que valida restricciones de contorno, monotonía de la frontera eficiente, optimalidad de coste de Obizhaeva-Wang y reduccion de riesgo Monte Carlo, pero no se aportan cifras numericas en la model card.

## Requisitos de hardware

- No requiere GPU: es una libreria Python de calculo analitico y simulacion Monte Carlo.
- VRAM estimada: 0 GB; el consumo depende del numero de trayectorias Monte Carlo y del tamano de los arrays de NumPy.
- CPU suficiente para ejecutar la suite de verificacion y los backtests; no se especifican requisitos minimos en la documentacion.
- Despliegue mediante Python estandar; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del numero de simulaciones y del hardware.

## Comparativa con modelos similares

| Criterio | At1uri/quant-optimal-execution-vault | Alternativas de la misma categoria |
|---|---|---|
| Tipo | Libreria Python de ejecucion optima | Implementaciones academicas de Almgren-Chriss y Obizhaeva-Wang (no se identifican repositorios concretos en la informacion disponible) |
| Parametros | no aplica | no aplica |
| Contexto | no aplica | no aplica |
| Rendimiento | no disponible | no disponible |
| Licencia | MIT | variable segun implementacion |
| Disponibilidad | Hugging Face, 0 descargas, 0 likes | no disponible |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas; cualquier uso como LLM es un error de categoria.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa.
- Los modelos Almgren-Chriss y Obizhaeva-Wang asumen supuestos fuertes (impacto lineal, resiliencia exponencial, volatilidad estacionaria) que pueden no cumplirse en mercados reales.
- No se documentan datos de validacion con datos de mercado reales; los resultados son analiticos y de simulacion.
- Riesgo de sobreajuste a los supuestos del modelo si se usa sin recalibrar `lambda`, `sigma`, `eta` y `rho` con datos propios.
- La licencia MIT permite uso comercial, pero no se ofrece garantia alguna sobre la idoneidad para produccion ni sobre perdidas financieras derivadas de su uso.
- No se especifican idiomas soportados ni documentacion multilingue.
- El vault depende de la suite de verificacion para garantizar integridad; si se modifica el codigo, el manifiesto SHA-256 dejara de coincidir.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/At1uri/quant-optimal-execution-vault
- Studio interactivo: https://huggingface.co/spaces/At1uri/optimal-execution-market-impact-studio
- Motor de politicas de ejecucion: https://huggingface.co/At1uri/almgren-chriss-execution-policy-engine
- Dataset de benchmarks de ejecucion: https://huggingface.co/datasets/At1uri/optimal-execution-impact-benchmarks
