# At1uri/quant-nss-yield-curve-vault

## Resumen

`At1uri/quant-nss-yield-curve-vault` no es un modelo de lenguaje ni una red neuronal: es un vault de codigo Python de investigacion publicado en Hugging Face por el autor At1uri, orientado a finanzas cuantitativas de renta fija. Implementa la modelizacion de la estructura temporal de tipos de interes mediante Nelson-Siegel-Svensson (NSS), la extraccion de residuos de curva con OLS estabilizado por ridge, la cobertura exacta de mariposas (butterfly) neutrales a duracion y pendiente, y un backtest walk-forward de convergencia de spreads con carry y roll-down.

El repositorio se organiza en tres modulos (`nss_curve.py`, `butterfly_hedging.py` y `rates_rv_backtest.py`) mas una suite de verificacion (`benchmarks/eval_rates_rv.py`) y un manifiesto de integridad SHA-256. Su relevancia actual es acotada: se trata de un recurso de investigacion reproducible para estrategias de valor relativo en renta fija, no de un modelo generativo, y cuenta con cero descargas y cero likes en el momento de la consulta.

Al no ser un modelo de IA, varias de las filas obligatorias de la ficha (parametros, contexto, cuantizacion, idiomas) no aplican y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Biblioteca Python de calculo numerico (no es un modelo de IA) |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible (codigo y documentacion en ingles) |
| Licencia | MIT |
| Formato de pesos | No disponible (codigo fuente Python y `MANIFEST.json`) |

## Arquitectura y entrenamiento

El vault contiene una implementacion en Python de modelos analiticos de curva de tipos, no un modelo entrenado con gradient descent. El modulo `nss_curve.py` evalua la curva spot y la curva forward instantanea con la parametrizacion NSS de seis parametros y extrae residuos de spline mediante OLS en forma cerrada. `butterfly_hedging.py` calcula duracion modificada, DV01 y convexidad de bonos par y resuelve un sistema lineal 2x2 exacto para neutralizar simultaneamente el riesgo paralelo (DV01) y el riesgo de empinamiento (slope). `rates_rv_backtest.py` ejecuta un backtest walk-forward de convergencia de mariposa `2s-5s-10s` con carry, roll-down y costes de financiacion y slippage bid-ask.

La verificacion se realiza con `benchmarks/eval_rates_rv.py`, que comprueba la recuperacion NSS sin ruido, la neutralidad exacta de DV01 y pendiente con tolerancia inferior a `1e-10` y un Sharpe positivo en el backtest walk-forward de valor relativo. El repositorio incluye un `MANIFEST.json` con hashes SHA-256 de todos los ficheros. No se documenta ningun proceso de entrenamiento con datos ni ajuste estadistico sobre series historicas mas alla del propio backtest.

## Capacidades

- Evaluacion de curva spot y forward instantanea con Nelson-Siegel-Svensson de seis parametros.
- Extraccion de residuos de curva mediante OLS estabilizado por ridge, en forma cerrada.
- Calculo de duracion modificada, DV01 y convexidad para bonos par.
- Cobertura exacta de mariposa con neutralidad simultanea de DV01 y pendiente (resolucion lineal 2x2).
- Backtest walk-forward de convergencia de mariposa `2s-5s-10s` con carry y roll-down.
- Contabilidad de costes de financiacion y slippage bid-ask en el backtest.
- Suite de verificacion autonoma con tolerancias numericas explicitas.
- Manifest criptografico SHA-256 para integridad de ficheros.
- No incluye generacion de texto, razonamiento, codigo generativo, vision, tool calling ni capacidades de agentes.

## Casos de uso

- Valor relativo en renta fija soberana: usar la extraccion de residuos NSS para identificar desviaciones de la curva observada respecto al ajuste suavizado y construir senales de compra/venta en tramos concretos.
- Cobertura de carteras de bonos: aplicar el solver 2x2 de `butterfly_hedging.py` para neutralizar DV01 y pendiente de una posicion en mariposa antes de ejecutar una operacion de valor relativo.
- Investigacion academica reproducible: validar la implementacion NSS y los calculos de duracion/DV01 contra resultados analiticos conocidos usando `benchmarks/eval_rates_rv.py` con tolerancia `1e-10`.
- Backtesting de estrategias de convergencia: ejecutar el walk-forward `2s-5s-10s` para estimar el Sharpe neto de costes de una estrategia de mariposa antes de llevarla a produccion.
- Motor de senales para un sistema mayor: integrar los modulos como libreria en un pipeline de alpha engine (el autor enlaza un modelo `nss-butterfly-rv-alpha-engine` en el mismo ecosistema).
- Docencia y formacion: usar los modulos como referencia didactica de la parametrizacion NSS, la construccion de DV01 y la neutralidad de pendiente en mariposas.
- Auditoria de implementaciones propias: comparar los resultados de una implementacion interna de NSS y cobertura de mariposa contra este vault y su suite de verificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la suite `benchmarks/eval_rates_rv.py` verifica recuperacion NSS sin ruido, neutralidad de DV01 y pendiente con tolerancia inferior a `1e-10` y un Sharpe positivo en el backtest walk-forward, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (es codigo Python, no un modelo de IA).
- GPU recomendadas: no aplica; el calculo es numerico ligero y cabe en CPU.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: ejecucion directa con Python (`python benchmarks/eval_rates_rv.py`); no se documentan contenedores, servidores de inferencia ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; dependen del tamano de las series y del numero de pasos del walk-forward.

## Comparativa con modelos similares

No se dispone de informacion sobre alternativas comparables en la documentacion proporcionada. El autor enlaza tres recursos del mismo ecosistema, que se listan a continuacion como referencia:

| Recurso | Tipo | Relacion |
|---|---|---|
| `At1uri/nss-yield-curve-butterfly-rv-studio` | Space interactivo | Interfaz del mismo ecosistema NSS |
| `At1uri/nss-butterfly-rv-alpha-engine` | Modelo de alpha engine | Motor que consume el vault |
| `At1uri/nss-yield-curve-rv-benchmarks` | Dataset | Datos de benchmark de curva |

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona y no admite prompts; cualquier expectativa de uso como LLM es incorrecta.
- La model card no documenta el dataset, el periodo historico ni la fuente de los datos usados en el backtest, lo que impide evaluar su validez externa.
- No se publican cifras de rendimiento (Sharpe, drawdown, turnover) mas alla de la afirmacion cualitativa de Sharpe positivo.
- El backtest walk-forward puede estar sujeto a sesgo de seleccion si la ventana y los parametros se eligieron tras observar los resultados; no se documenta validacion fuera de muestra independiente.
- La neutralidad exacta de DV01 y pendiente se verifica en el modelo lineal; en produccion los bonos reales tienen convexidad y liquidez no lineales que el solver no captura.
- El modelo NSS impone una forma funcional concreta de seis parametros; curvas con estructura atipica (por ejemplo, perturbaciones localizadas) pueden quedar mal representadas.
- La licencia MIT permite uso comercial, pero no se ofrece ninguna garantia de idoneidad para operar en mercados reales.
- El proyecto tiene cero descargas y cero likes, lo que sugiere ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/At1uri/quant-nss-yield-curve-vault
- Studio interactivo: https://huggingface.co/spaces/At1uri/nss-yield-curve-butterfly-rv-studio
- Alpha engine: https://huggingface.co/At1uri/nss-butterfly-rv-alpha-engine
- Dataset de benchmarks: https://huggingface.co/datasets/At1uri/nss-yield-curve-rv-benchmarks
- Paper, blog, repositorio de codigo adicional o demo: no disponibles en la informacion proporcionada.
