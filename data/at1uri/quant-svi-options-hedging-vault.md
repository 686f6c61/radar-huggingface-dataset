# At1uri/quant-svi-options-hedging-vault

## Resumen

`At1uri/quant-svi-options-hedging-vault` no es un modelo de lenguaje ni una red neuronal entrenada: es un repositorio de codigo Python de investigacion cuantitativa publicado en Hugging Face bajo la etiqueta `research-vault`. Implementa la parametrizacion de superficies de volatilidad implícita mediante el modelo SVI (Stochastic Volatility Inspired) de Gatheral, junto con verificaciones de ausencia de arbitraje (condiciones de ala de Roger Lee, monotonicidad de calendario y condicion de mariposa de Durrleman) y la recuperacion de la densidad neutral al riesgo mediante la formula de Breeden-Litzenberger.

El repositorio se completa con un simulador de replicacion dinamica de opciones con cobertura delta en tiempo discreto bajo Black-Scholes, que atribuye el PnL a la componente de gamma carry frente al coste de slippage por rebalanceo. Incluye ademas una suite de verificacion independiente que valida las comprobaciones de no arbitraje, la conservacion de masa de la densidad y la deteccion de arbitraje en escenarios estresados.

Su relevancia es practica para mesas de derivados, equipos de gestion de riesgos y desarrolladores que construyen motores de pricing o de backtesting de estrategias de volatilidad: ofrece una base de codigo auditable con manifiesto de integridad SHA-256, licencia MIT y estructura modular. No dispone de pesos, tokenizador ni pipeline de inferencia; las descargas y los likes registrados son cero en la fecha de publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de codigo Python de investigacion cuantitativa; no es un modelo neuronal) |
| Parametros totales | No disponible (no es un modelo entrenado) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (el codigo y la documentacion estan en ingles) |
| Licencia | MIT |
| Formato de pesos | No disponible (no contiene pesos; incluye modulos Python y `MANIFEST.json` con hashes SHA-256) |

## Arquitectura y entrenamiento

El repositorio se organiza en modulos independientes. `src/svi_surface.py` define una clase `SVIParams` validada que incluye la comprobacion del limite de ala de Roger Lee, las derivadas analiticas de la varianza total implicita w(k), w'(k) y w''(k), y la verificacion de monotonicidad de calendario entre vencimientos. `src/breeden_litzenberger.py` calcula el margen de arbitraje de mariposa de Durrleman g(k) y realiza la comprobacion de integracion exacta de la densidad de probabilidad neutral al riesgo, verificando que su integral sobre todo el dominio sea aproximadamente uno.

`src/gamma_hedging_backtest.py` implementa un simulador de replicacion de opciones con cobertura delta discreta bajo Black-Scholes, trayectoria a trayectoria, que separa el gamma carry bruto del coste de slippage por rebalanceo. `benchmarks/eval_svi_options.py` constituye una suite de verificacion autonoma que valida las comprobaciones de no arbitraje, la conservacion de masa de la densidad, la deteccion de arbitraje en escenarios estresados y el Sharpe de la cartera cubierta cuando la volatilidad realizada supera a la implicita. No existe fase de entrenamiento, ajuste por RLHF ni dataset de preentrenamiento: el unico artefacto de datos asociado es el dataset de benchmarks enlazado en el ecosistema del autor.

## Capacidades

- Ajuste y validacion de superficies de volatilidad implicita con parametrizacion SVI por vencimiento.
- Comprobacion del limite asintotico de ala de Roger Lee para descartar varianza negativa o crecimiento no admisible.
- Verificacion de no arbitraje de calendario mediante monotonicidad de la varianza total entre vencimientos.
- Calculo del margen de mariposa de Durrleman g(k) para detectar arbitraje estatico en la superficie.
- Recuperacion de la densidad neutral al riesgo mediante Breeden-Litzenberger y comprobacion de conservacion de masa.
- Simulacion Monte Carlo de cobertura delta-gamma en tiempo discreto con atribucion de PnL.
- Suite de benchmarks con escenarios de arbitraje estresado y evaluacion de Sharpe de la estrategia cubierta.
- Manifiesto criptografico SHA-256 para verificar la integridad de los ficheros del vault.
- No incluye tool calling, agentes, capacidades multilingues ni modos de razonamiento, al no ser un modelo generativo.

## Casos de uso

- Construccion de un motor de pricing de opciones: el modulo `svi_surface.py` permite calibrar y evaluar la varianza total implicita y sus derivadas analiticas, lo que facilita el calculo de griegas de volatilidad sin diferencias finitas.
- Control de calidad de datos de mercado: antes de alimentar un sistema de riesgo con una superficie de volatilidad, la verificacion de Lee, calendario y Durrleman detecta cotizaciones inconsistentes que introducirian arbitraje en el pricing.
- Extraccion de densidades neutrales al riesgo: la implementacion de Breeden-Litzenberger permite obtener la distribucion implicita de precios del subyacente para analisis de expectativas y deteccion de primas de riesgo.
- Backtesting de estrategias de volatilidad: el simulador de gamma hedging permite estimar el PnL de una posicion delta-cubierta separando el carry de gamma del coste de rebalanceo, util para dimensionar frecuencias de cobertura.
- Formacion y docencia en finanzas cuantitativas: el codigo modular y la suite de verificacion sirven como material reproducible para explicar condiciones de no arbitraje y replicacion dinamica.
- Auditoria de bibliotecas de terceros: el manifiesto SHA-256 y los tests permiten validar la integridad y el comportamiento de una implementacion SVI antes de integrarla en produccion.
- Investigacion en microestructura: el analisis de slippage por rebalanceo ayuda a cuantificar el impacto de costes de transaccion en estrategias de cobertura sistematica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La suite `benchmarks/eval_svi_options.py` es una herramienta de verificacion funcional del propio codigo (no arbitraje, conservacion de masa, deteccion de arbitraje estresado y Sharpe de la cobertura), no una comparativa de rendimiento frente a otros modelos o bibliotecas.

## Requisitos de hardware

- No requiere GPU: es codigo Python de calculo numerico y simulacion Monte Carlo.
- Dependencias tipicas del ecosistema cientifico de Python (NumPy, SciPy) segun la implementacion; no se detallan versiones en la informacion disponible.
- Cabe en cualquier equipo de desarrollo convencional; el coste computacional dependera del numero de trayectorias Monte Carlo y de vencimientos simulados.
- No aplica despliegue con vLLM, llama.cpp, Ollama ni TGI, al no existir pesos de modelo.
- Latencia y throughput no disponibles; dependen del hardware y de la configuracion de la simulacion.

## Comparativa con modelos similares

| Proyecto | Tipo | Funcionalidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| At1uri/quant-svi-options-hedging-vault | Repositorio de codigo | SVI, Lee, Durrleman, Breeden-Litzenberger, gamma hedging | MIT | Hugging Face |
| QuantLib | Biblioteca C++/Python | Pricing de derivados, superficies de volatilidad, griegas | BSD modificada | Open source |
| py_vollib | Biblioteca Python | Black-Scholes, griegas, volatilidad implicita | MIT | Open source |
| Modelos de lenguaje financieros (p. ej. variantes de FinGPT) | Modelos generativos | Analisis de texto financiero, no pricing numerico | Variable | Hugging Face |

La comparativa se limita a proyectos de la misma categoria funcional (herramientas de pricing y superficies de volatilidad); no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona y no debe evaluarse con criterios de benchmarks de LLM.
- El repositorio tiene cero descargas y cero likes en la fecha de publicacion; no hay evidencia de uso o validacion por terceros.
- No se especifican versiones de dependencias ni entorno de ejecucion, lo que puede dificultar la reproducibilidad.
- La cobertura delta-gamma se simula bajo supuestos de Black-Scholes (volatilidad constante, sin saltos, sin costes de mercado realistas mas alla del slippage modelado); los resultados no trasladan directamente a mercados con sonrisa de volatilidad o liquidez limitada.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; el codigo debe auditarse antes de usarse en produccion financiera.
- No se han publicado sesgos, riesgos de alucinacion ni limitaciones de idioma porque no aplican a este tipo de artefacto.
- La fecha de creacion registrada (2026-12-14) es posterior a la fecha actual de referencia, lo que conviene verificar en la pagina del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/At1uri/quant-svi-options-hedging-vault
- Interactive Studio (Space): https://huggingface.co/spaces/At1uri/svi-options-greeks-hedging-studio
- Volatility Edge Engine: https://huggingface.co/At1uri/svi-options-volatility-edge-engine
- Dataset de benchmarks de superficie: https://huggingface.co/datasets/At1uri/svi-options-surface-benchmarks
