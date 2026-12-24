# At1uri/quant-deep-hedging-cvar-vault

## Resumen

`At1uri/quant-deep-hedging-cvar-vault` no es un modelo de lenguaje, sino un repositorio de investigacion en Python publicado en Hugging Face bajo la etiqueta `research-vault`. Contiene una libreria de control estocastico para evaluar politicas de cobertura dinamica (*deep hedging*) con bandas de no negociacion, costes de transaccion proporcionales y riesgo de cola modelado mediante un proceso de Merton de difusion con saltos. El objetivo declarado es minimizar el CVaR empirico al 95 % (Expected Shortfall) frente a referencias clasicas como la delta de Black-Scholes y la volatilidad ajustada de Leland (1985).

El repositorio se organiza en cuatro modulos: un generador vectorizado de trayectorias de Merton con estimador empirico de CVaR al 95 %, una implementacion de referencias (griegas de Black-Scholes, ajuste de Leland y evaluador de costes de transaccion en lazo cerrado), un calibrador que optimiza directamente el multiplicador de la banda muerta de no negociacion y una suite de verificacion autonoma. Incluye ademas un `MANIFEST.json` con hashes SHA-256 de integridad de todos los ficheros.

Su relevancia es acotada: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, orientado a reproducibilidad de experimentos de cobertura, no a despliegue en produccion. No contiene pesos de red neuronal, tokenizador ni model card de un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: libreria Python de control estocastico (no es un modelo neuronal con pesos publicados) |
| Parametros totales | No disponible (no se publican pesos ni checkpoint) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No aplica: codigo fuente Python y manifiesto JSON con SHA-256 |

## Arquitectura y entrenamiento

El componente de simulacion (`src/deep_hedge_env.py`) implementa un generador vectorizado de trayectorias bajo un modelo de Merton de difusion con saltos, es decir, un movimiento browniano geometrico al que se superpone un proceso de Poisson compuesto para capturar el riesgo de cola. Sobre esas trayectorias se calcula un estimador empirico de CVaR al 95 % (Expected Shortfall), que actua como funcion objetivo del calibrador.

El calibrador (`src/cvar_trainer.py`) optimiza directamente el objetivo CVaR ajustando el multiplicador de la banda muerta de no negociacion, de modo que la politica solo reequilibra cuando la desviacion respecto a la cobertura teorica supera un umbral. Las referencias (`src/baselines.py`) incluyen las griegas de una opcion de compra europea segun Black-Scholes, el ajuste de volatilidad de Leland (1985) para costes de transaccion y un evaluador de cobertura en lazo cerrado con costes proporcionales. La suite `benchmarks/eval_deep_hedging.py` verifica la reduccion de CVaR, la mejora del PnL neto medio y el ahorro en rotacion y costes de transaccion frente a ambas referencias.

No se documenta en la informacion disponible el numero de trayectorias simuladas, el horizonte temporal, los parametros del proceso de Merton (intensidad de saltos, distribucion de tamanos) ni el algoritmo exacto de optimizacion empleado por el calibrador.

## Capacidades

- Simulacion vectorizada de trayectorias de precios bajo un modelo de Merton de difusion con saltos.
- Estimacion empirica de CVaR al 95 % (Expected Shortfall) sobre conjuntos de trayectorias.
- Calculo de griegas de Black-Scholes para opciones de compra europeas.
- Ajuste de volatilidad de Leland (1985) para incorporar costes de transaccion proporcionales.
- Evaluacion en lazo cerrado de estrategias de cobertura con costes de transaccion.
- Calibracion directa de una politica de banda de no negociacion con objetivo CVaR.
- Suite de verificacion autonoma ejecutable mediante `python benchmarks/eval_deep_hedging.py`.
- Verificacion de integridad criptografica de los ficheros del repositorio mediante `MANIFEST.json` (SHA-256).
- No dispone de capacidades de generacion de texto, codigo, vision, tool calling ni razonamiento multilingue: no es un modelo de lenguaje.

## Casos de uso

- Investigacion academica en cobertura dinamica: el repositorio permite reproducir experimentos que comparan politicas de banda muerta optimizadas por CVaR frente a delta de Black-Scholes y Leland bajo costes proporcionales, con una suite de evaluacion ya incluida.
- Validacion de modelos de riesgo de cola: el generador de trayectorias de Merton con saltos sirve para estresar estrategias de cobertura en escenarios de saltos abruptos, algo que un movimiento browniano geometrico puro no captura.
- Calibracion de umbrales operativos de reequilibrio: el calibrador `cvar_trainer.py` permite obtener el multiplicador de banda muerta que minimiza el CVaR al 95 % para un nivel dado de costes de transaccion, util como referencia cuantitativa antes de fijar politicas de rebalanceo.
- Analisis de coste-beneficio de rotacion: la evaluacion comparativa cuantifica el ahorro en rotacion y costes de transaccion de la politica con banda frente a la cobertura delta continua, insumo directo para decidir la frecuencia de cobertura en una mesa.
- Docencia en finanzas cuantitativas: los modulos separados (entorno, referencias, calibrador, benchmarks) permiten usar cada pieza de forma aislada en cursos de control estocastico y gestion de riesgo.
- Base para extensiones de investigacion: al estar bajo licencia MIT y con manifiesto de integridad, el codigo puede integrarse en pipelines de investigacion propios y auditarse frente a modificaciones.
- Verificacion de reproducibilidad: el script `benchmarks/eval_deep_hedging.py` y el `MANIFEST.json` permiten comprobar que los resultados reportados se reproducen y que los ficheros no han sido alterados.

## Benchmarks y rendimiento

La model card declara que la suite de verificacion confirma reduccion de CVaR, mayor PnL neto medio y ahorro sustancial en rotacion y costes de transaccion frente a Black-Scholes delta y Leland (1985). Sin embargo, no se publican cifras concretas (valores de CVaR, PnL medio, rotacion, numero de trayectorias ni intervalos de confianza) en la informacion disponible.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: es una libreria Python de simulacion y optimizacion numerica, sin pesos de red neuronal que cargar.
- El generador de trayectorias esta descrito como vectorizado, por lo que el coste computacional escala con el numero de trayectorias y pasos temporales; no se especifican cifras de memoria ni de tiempo de ejecucion.
- Dependencias de ejecucion: no disponibles en la informacion proporcionada (no se lista `requirements.txt` ni version de Python).
- Despliegue: ejecucion local mediante `python benchmarks/eval_deep_hedging.py`; no aplican servidores de inferencia como vLLM, llama.cpp, Ollama o TGI porque no hay modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de lenguaje ni una red neuronal con pesos publicados, por lo que no existen alternativas comparables en terminos de parametros, contexto o rendimiento de inferencia. Como referencias metodologicas dentro del propio dominio, la model card cita la delta de Black-Scholes y el ajuste de volatilidad de Leland (1985), que se usan como lineas base en la suite de evaluacion.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas; cualquier uso como tal es un error de categoria.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, y una unica version creada y actualizada con un segundo de diferencia; no hay evidencia de uso ni de mantenimiento continuado.
- La model card no documenta los parametros de simulacion (numero de trayectorias, horizonte, intensidad y distribucion de saltos del proceso de Merton), lo que impide evaluar la significatividad estadistica de los resultados declarados.
- No se publican cifras numericas de CVaR, PnL ni rotacion; las afirmaciones de mejora son cualitativas.
- No se especifican dependencias ni version de Python, lo que puede dificultar la reproduccion del entorno.
- Los resultados se basan en simulacion bajo un modelo de Merton con supuestos concretos; no hay validacion con datos de mercado reales en la informacion disponible.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; el autor no asume responsabilidad por el uso en decisiones de inversion.
- Advertencia de uso financiero: se trata de codigo de investigacion, no de un sistema apto para produccion ni para toma de decisiones de cobertura reales sin validacion independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/At1uri/quant-deep-hedging-cvar-vault
- Studio interactivo: https://huggingface.co/spaces/At1uri/deep-hedging-cvar-control-studio
- Motor de politicas de deep hedging: https://huggingface.co/At1uri/deep-hedging-cvar-policy-engine
- Dataset de benchmarks: https://huggingface.co/datasets/At1uri/deep-hedging-cvar-benchmarks
