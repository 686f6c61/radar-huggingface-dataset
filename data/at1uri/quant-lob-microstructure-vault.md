# At1uri/quant-lob-microstructure-vault

## Resumen

`At1uri/quant-lob-microstructure-vault` no es un modelo de lenguaje ni una red neuronal entrenada, sino un repositorio de investigacion en Python publicado en Hugging Face bajo la etiqueta `research-vault`. Contiene codigo de produccion para el analisis de microestructura de mercados financieros de alta frecuencia: calculo del Order Flow Imbalance (OFI) multicapa segun la formulacion de Cont-Kukanov-Stoikov, estimacion de micro-precio ponderado por tamano en el top-of-book, scoring de toxicidad VPIN y simulacion de procesos de Hawkes bivariados autoexcitantes mediante el algoritmo de adelgazamiento (thinning) de Ogata.

El autor, At1uri, lo presenta como un "vault" de investigacion con estructura modular: cuatro modulos fuente (`hawkes_process.py`, `order_book_ofi.py`, `backtest_execution.py` y una suite de evaluacion), un manifiesto criptografico SHA-256 para verificar la integridad de los artefactos y enlaces a un Space interactivo, a unos pesos de motor alpha y a un dataset de ticks de benchmark. La licencia es MIT, lo que permite reutilizacion comercial y modificacion.

Es relevante para investigadores cuantitativos y equipos de trading algoritmico que necesiten una base reproducible para estudiar flujo de ordenes, toxicidad y dinámica de eventos en libros de ordenes de nivel 2, sin depender de implementaciones opacas. No obstante, el repositorio no incluye pesos de modelo, tokenizador ni pipeline de inferencia: es una libreria de investigacion, no un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Libreria de investigacion en Python (no es un modelo neuronal); modulos de proceso de Hawkes bivariado, OFI multicapa, micro-precio y VPIN |
| Parametros totales | no disponible (no aplica: no hay pesos de modelo) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (codigo y documentacion en ingles) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene codigo fuente Python y un `MANIFEST.json` con hashes SHA-256; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

El repositorio implementa un conjunto de metodos cuantitativos, no un modelo entrenado con descenso de gradiente. El modulo `hawkes_process.py` define un proceso de Hawkes exponencial bivariado con matriz de ramificacion `H`, calcula el radio espectral para verificar la estabilidad (`rho(H) < 1`), resuelve en forma cerrada la tasa estacionaria como `(I - H)^(-1) * mu` y proporciona un simulador exacto por thinning de Ogata. El modulo `order_book_ofi.py` implementa el OFI multicapa de Cont-Kukanov-Stoikov, el micro-precio ponderado por tamano en el top-of-book, el desequilibrio de profundidad acumulado y un estimador de VPIN por cubos.

El modulo `backtest_execution.py` evalua el PnL de markout condicionado a umbrales de senal, descomponiendo el resultado en alpha direccional, captura pasiva de spread, arrastre por seleccion adversa y comisiones. La suite `benchmarks/eval_lob_microstructure.py` valida la convergencia teorica frente a la empirica del proceso de Hawkes, las cotas de convexidad del micro-precio, la aritmetica exacta del paso L1 del OFI y la positividad del PnL neto de markout. No se documentan datos de entrenamiento, numero de tokens, RLHF ni DPO porque el artefacto no entrena ningun modelo.

## Capacidades

- Calculo de Order Flow Imbalance multicapa segun la formulacion de Cont-Kukanov-Stoikov sobre libros de ordenes de nivel 2.
- Estimacion de micro-precio ponderado por tamano en el top-of-book y desequilibrio de profundidad acumulado.
- Scoring de toxicidad de flujo mediante VPIN por cubos.
- Simulacion exacta de procesos de Hawkes bivariados autoexcitantes con el algoritmo de thinning de Ogata.
- Verificacion de estabilidad espectral del proceso de Hawkes mediante el radio espectral de la matriz de ramificacion.
- Backtesting de ejecucion con descomposicion de PnL en alpha direccional, captura de spread, seleccion adversa y fees.
- Verificacion de integridad criptografica de los artefactos mediante `MANIFEST.json` con hashes SHA-256.
- No soporta tool calling, function calling, agentes, razonamiento multietapa, vision, audio ni capacidades multilingues: no es un modelo generativo.

## Casos de uso

- Investigacion academica en microestructura: el modulo `order_book_ofi.py` permite reproducir el OFI de Cont-Kukanov-Stoikov sobre datos L2 propios y contrastar resultados con la literatura.
- Estimacion de toxicidad de flujo en mesas de trading: el estimador VPIN por cubos sirve para monitorizar la proporcion de flujo informado y ajustar parametros de ejecucion.
- Simulacion de llegadas de ordenes: el simulador de Hawkes con thinning de Ogata permite generar secuencias sinteticas de eventos calibradas con la matriz de ramificacion estimada de datos reales.
- Evaluacion de estrategias de market making: `backtest_execution.py` descompone el markout PnL en alpha, captura de spread, seleccion adversa y fees, lo que facilita comparar configuraciones pasivas.
- Construccion de senales alpha: los enlaces a `At1uri/lob-ofi-hawkes-alpha-engine` y al dataset `At1uri/lob-microstructure-tick-benchmarks` permiten integrar las senales en un pipeline de investigacion con datos de ticks.
- Validacion de infraestructura de backtesting: la suite `benchmarks/eval_lob_microstructure.py` actua como test de regresion para verificar la correccion matematica de las implementaciones antes de desplegarlas.
- Docencia y formacion cuantitativa: el Space interactivo `At1uri/lob-microstructure-hawkes-studio` permite explorar los conceptos sin montar el entorno local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La suite de evaluacion incluida (`benchmarks/eval_lob_microstructure.py`) valida propiedades teoricas y empiricas del codigo (convergencia del proceso de Hawkes, cotas de convexidad del micro-precio, aritmetica del OFI L1 y positividad del PnL neto), pero no reporta metricas numericas de rendimiento en la model card.

## Requisitos de hardware

- No requiere GPU: es codigo Python de investigacion que se ejecuta en CPU.
- Entorno recomendado: Python 3.9 o superior con NumPy y dependencias cientificas habituales; la model card no detalla el archivo de dependencias.
- Memoria: depende del tamano del libro de ordenes y del dataset de ticks cargado; no se especifica en la documentacion.
- Despliegue: ejecucion directa con `python benchmarks/eval_lob_microstructure.py`; no aplica vLLM, llama.cpp, Ollama ni TGI porque no hay pesos de modelo.
- Latencia y throughput: no disponibles; el rendimiento dependera del volumen de datos L2 y de la implementacion vectorizada del usuario.

## Comparativa con modelos similares

| Proyecto | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| `At1uri/quant-lob-microstructure-vault` | Libreria Python de investigacion | OFI, micro-precio, VPIN, Hawkes bivariado | MIT | Hugging Face |
| Librerias genericas de backtesting (p. ej. Backtrader, vectorbt) | Frameworks de backtesting | Estrategias sobre series de precios, no microestructura L2 | Variable | PyPI |
| Implementaciones academicas de Hawkes (p. ej. `tick`, `hawkes` en R/Python) | Librerias estadisticas | Procesos puntuales, sin OFI ni VPIN integrados | Variable | Repositorios academicos |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas concretas; los proyectos citados son referencias genericas de categoria, no equivalentes funcionales exactos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier uso en esos terminos es un error de categoria.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-10): no hay evidencia de uso en produccion ni de validacion por terceros.
- La model card no documenta los datos de calibracion, el periodo historico ni los mercados sobre los que se valido el codigo; los resultados dependen criticamente de la calidad de los datos L2 de entrada.
- El PnL de markout reportado por la suite de evaluacion es una comprobacion de positividad sobre datos de prueba, no una garantia de rentabilidad en produccion.
- El proceso de Hawkes bivariado asume excitacion exponencial y estacionariedad; desviaciones en regimenes de alta volatilidad o cambios de regimen pueden invalidar las hipotesis.
- El VPIN es una medida controvertida en la literatura; sus umbrales requieren calibracion por activo y horario.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantia implicita; el autor no ofrece soporte ni mantenimiento declarado.
- No se especifican dependencias ni version de Python en la model card; la reproducibilidad depende del `MANIFEST.json` y del entorno del usuario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/At1uri/quant-lob-microstructure-vault
- Space interactivo: https://huggingface.co/spaces/At1uri/lob-microstructure-hawkes-studio
- Pesos del motor alpha: https://huggingface.co/At1uri/lob-ofi-hawkes-alpha-engine
- Dataset de ticks de benchmark: https://huggingface.co/datasets/At1uri/lob-microstructure-tick-benchmarks
