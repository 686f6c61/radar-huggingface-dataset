# At1uri/quant-cross-venue-basis-vault

## Resumen

`At1uri/quant-cross-venue-basis-vault` no es un modelo de lenguaje, sino un vault de investigacion en Python publicado en Hugging Face por el autor At1uri. Contiene una libreria de codigo orientada a finanzas cuantitativas que modela el basis de coste de acarreo entre mercados de contado y futuros, asi como perpetuos, junto con probabilidades de exito en carreras de latencia modeladas como procesos de Poisson a escala de microsegundos.

El repositorio agrupa tres modulos principales: valoracion de basis justo con capitalizacion continua, calculo de probabilidad de ganar una carrera de latencia y un backtester event-driven basado en un proceso de Ornstein-Uhlenbeck para dislocaciones de basis. Incluye ademas una suite de verificacion (`benchmarks/eval_basis_arb.py`) y un manifiesto criptografico SHA-256 de integridad.

Es relevante para investigadores y desarrolladores de trading de alta frecuencia y arbitraje estadistico que necesiten una base reproducible para estudiar arbitraje de basis entre venues con restricciones de latencia. No es un modelo entrenado con pesos: no hay parametros, contexto, tokenizador ni capacidades generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Libreria Python de investigacion (no es un modelo neuronal) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (documentacion en ingles) |
| Licencia | MIT |
| Formato de pesos | Codigo fuente Python y manifiesto JSON con hashes SHA-256 |

## Arquitectura y entrenamiento

El proyecto no emplea una arquitectura de red neuronal ni un proceso de entrenamiento con datos. Se trata de un conjunto de modulos analiticos y de simulacion escritos en Python. `src/basis_carry.py` implementa la formula de basis justo con capitalizacion continua `S * (exp((r - q + f) * tau) - 1)`, la extraccion de dislocaciones de basis en puntos basicos y la recuperacion de carry anualizado implicito.

`src/latency_race.py` modela la probabilidad de ganar una carrera de latencia como `exp(-lambda_race * delta_t)`, construye la curva de valor esperado en funcion de la latencia de ejecucion y resuelve de forma cerrada el umbral de latencia de breakeven. `src/arb_backtest.py` implementa un backtester event-driven de dislocaciones de basis con proceso de Ornstein-Uhlenbeck, simulando ejecucion probabilistica de la pata de cobertura y slippage adverso al deshacer la pata. La suite `benchmarks/eval_basis_arb.py` valida la identidad de carry implicito, el valor esperado exactamente nulo en el breakeven de latencia y la separacion entre escenarios colocados (15 us) y no colocados (240 us).

## Capacidades

- Valoracion de basis justo entre contado y futuros o perpetuos mediante coste de acarreo con capitalizacion continua.
- Extraccion de dislocaciones de basis en puntos basicos e inferencia de carry anualizado implicito.
- Modelado de probabilidad de exito en carreras de latencia con distribucion de Poisson a escala de microsegundos.
- Calculo cerrado del umbral de latencia de breakeven para arbitraje.
- Backtesting event-driven de estrategias de arbitraje de basis con proceso de Ornstein-Uhlenbeck.
- Simulacion de ejecucion probabilistica de la pata de cobertura y slippage adverso.
- Verificacion de integridad criptografica mediante manifiesto SHA-256.
- No dispone de generacion de texto, razonamiento, codigo generativo, vision, tool calling ni capacidades de agente.

## Casos de uso

- Investigacion de arbitraje de basis entre futuros y contado: usar `basis_carry.py` para calcular el basis justo y detectar dislocaciones en puntos basicos antes de disenar una estrategia.
- Estudio de arbitraje de perpetuos con funding: emplear la formula de carry con la tasa de funding `f` para estimar el rendimiento anualizado implicito de una posicion de basis.
- Evaluacion de infraestructura de baja latencia: utilizar `latency_race.py` para estimar la probabilidad de ganar la carrera frente a competidores segun la latencia relativa `delta_t`.
- Dimensionamiento de inversiones en colocacion: calcular el umbral de breakeven de latencia para decidir si merece la pena una infraestructura colocada (15 us) frente a una no colocada (240 us).
- Backtesting de estrategias de arbitraje estadistico: ejecutar `arb_backtest.py` con datos historicos de basis para estimar PnL neto incluyendo slippage de deshacer la pata.
- Validacion reproducible de modelos cuantitativos: usar `eval_basis_arb.py` como suite de regresion para verificar que las identidades analiticas se cumplen tras cambios en el codigo.
- Formacion y docencia en finanzas cuantitativas: emplear los modulos como referencia didactica de valoracion de basis y modelado de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia a evaluacion es la suite `benchmarks/eval_basis_arb.py`, que valida identidades analiticas y la separacion entre escenarios de latencia colocada y no colocada, pero no se aportan cifras de rendimiento ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; es una libreria Python sin pesos.
- GPU recomendadas: no aplica; la ejecucion es en CPU.
- Cabe en cualquier maquina con Python instalado; no requiere GPU.
- Opciones de despliegue: ejecucion local con Python y la suite `python benchmarks/eval_basis_arb.py`. No se documentan contenedores, servicios ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible. Los escenarios de latencia (15 us y 240 us) son parametros de simulacion, no mediciones del propio codigo.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos o librerias comparables de la misma categoria (vaults de investigacion cuantitativa sobre arbitraje de basis y latencia).

## Limitaciones y advertencias

- No es un modelo de lenguaje ni una red neuronal: no tiene pesos, tokenizador, contexto ni capacidades generativas. Cualquier expectativa de uso como LLM es incorrecta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni validacion externa.
- No se documentan datasets de entrenamiento ni datos de mercado reales incluidos; el backtester requiere que el usuario aporte sus propios datos.
- Los modelos de latencia de Poisson y de dislocacion de Ornstein-Uhlenbeck son simplificaciones que pueden no reflejar regimenes de mercado reales, saltos, colas gruesas ni microestructura especifica de cada venue.
- La licencia MIT permite uso comercial, pero no se ofrece ninguna garantia sobre la correccion de los modelos financieros ni sobre resultados de trading.
- No se especifican idiomas soportados en la documentacion; la model card esta en ingles.
- No hay informacion sobre dependencias, version de Python ni requisitos de entorno, lo que puede complicar la reproducibilidad.
- Riesgo de alucinacion no aplica por no ser un modelo generativo, pero si existe riesgo de interpretar mal las formulas si se usan sin validar contra datos reales.

## Enlaces

- Hugging Face: https://huggingface.co/At1uri/quant-cross-venue-basis-vault
- Studio interactivo: https://huggingface.co/spaces/At1uri/cross-venue-basis-latency-arb-studio
- Alpha engine: https://huggingface.co/At1uri/cross-venue-basis-latency-alpha-engine
- Dataset de benchmarks: https://huggingface.co/datasets/At1uri/cross-venue-basis-latency-benchmarks
