# At1uri/lob-ofi-hawkes-alpha-engine

## Resumen

El modelo `At1uri/lob-ofi-hawkes-alpha-engine` es un motor de alpha de microestructura de mercado desarrollado por el autor independiente At1uri. No es un modelo de lenguaje ni una red neuronal profunda de gran escala: se trata de un MLP residual con compuertas (gated residual MLP) de 416 parametros totales que predice el retorno futuro del precio medio (mid-price) a un horizonte de 5 ticks, expresado en puntos basicos. Su funcion es generar senales cuantitativas de corto plazo a partir de caracteristicas del libro de ordenes de nivel 2 (Limit Order Book, LOB).

La entrada combina diez caracteristicas de microestructura: cinco niveles de Order Flow Imbalance (OFI) segun la formulacion de Cont-Kukanov-Stoikov, dos medidas de desequilibrio de cola, el sesgo del micro-precio respecto al mid-price, el spread bid-ask y la asimetria de intensidad de un proceso de Hawkes bivariado autoexcitante (intensidad de compra menos intensidad de venta). El modelo se serializa en formato safetensors y se ejecuta con NumPy puro, sin dependencias de frameworks de deep learning.

Su relevancia es acotada pero especifica: ocupa el nicho de senales de alta frecuencia interpretables y ligeras, con un coste computacional minimo y un runtime transparente. La licencia MIT facilita su inspeccion y reutilizacion. Cabe senalar que el repositorio no tiene descargas ni likes en el momento de redactar esta ficha, y los resultados declarados no estan verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP residual con compuertas (gated residual MLP), tipo `lob_ofi_hawkes_alpha` |
| Parametros totales | 416 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular, sin contexto secuencial) |
| Tipos de cuantizacion | no disponible (pesos float en safetensors; ejecutable en NumPy) |
| Idiomas soportados | no aplica (modelo numerico de regresion tabular) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) + `config.json` + runtime NumPy (`lob_alpha_model.py`, `inference.py`) |

## Arquitectura y entrenamiento

La arquitectura es un perceptron multicapa residual con compuertas y estado oculto de dimension 32 (`hidden_dim = 32`). Recibe un vector de 10 caracteristicas y produce una prediccion escalar del retorno del mid-price a 5 ticks en puntos basicos. Las caracteristicas de entrada son: `ofi_l1` a `ofi_l5` (OFI por nivel de profundidad), `imbalance_l1` y `imbalance_l5` (desequilibrio de cola en nivel 1 y acumulado en 5 niveles), `microprice_skew_bps` (micro-precio ponderado por tamano menos mid-price), `spread_bps` (spread de la parte superior del libro) y `hawkes_intensity_diff` (diferencia de intensidad de llegada entre compras y ventas en un proceso de Hawkes bivariado autoexcitante).

Segun la model card, el modelo se calibro sobre flujo de ordenes sintetico de tipo institucional a nivel de tick. No se detalla el numero de tokens ni de muestras de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de ajuste fino como RLHF o DPO (no aplicables en este dominio). Tampoco se especifica el procedimiento de optimizacion, la funcion de perdida ni el esquema de validacion mas alla de la validacion walk-forward mencionada en los resultados.

## Capacidades

- Prediccion de retorno del mid-price a 5 ticks en puntos basicos a partir de caracteristicas de microestructura del libro de ordenes.
- Calculo implicito de senales derivadas del OFI multi-nivel (formulacion Cont-Kukanov-Stoikov).
- Integracion de asimetria de intensidad de un proceso de Hawkes bivariado como caracteristica de entrada.
- Regresion tabular de baja latencia ejecutable en NumPy puro, sin GPU ni frameworks de deep learning.
- Serializacion en safetensors con runtime autonomo (`lob_alpha_model.py`, `inference.py`) para validacion end-to-end.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: es un modelo numerico de regresion, no un modelo generativo.

## Casos de uso

- Generacion de senales de alpha de alta frecuencia: el motor predice el retorno a 5 ticks para alimentar estrategias de market making o toma de posiciones de corto plazo en un entorno de ejecucion de baja latencia, aprovechando su runtime NumPy sin dependencias pesadas.
- Investigacion en microestructura de mercado: sirve como referencia reproducible para estudiar la relacion entre OFI multi-nivel, sesgo de micro-precio y retornos futuros, con un modelo de 416 parametros facil de inspeccionar.
- Backtesting de estrategias de ejecucion: al producir predicciones en puntos basicos, se puede integrar en simuladores de ejecucion para estimar el impacto esperado de ordenes y el coste de transaccion (la model card reporta PnL neto tras 0,15 bps de coste).
- Filtrado de senales en pipelines de trading algoritmico: la salida escalar puede actuar como capa de puntuacion previa a un sistema de gestion de ordenes, descartando ticks con senal debil.
- Prototipado rapido en entornos con recursos limitados: al ejecutarse en CPU con NumPy, es adecuado para pruebas de concepto en portatiles o contenedores ligeros sin GPU.
- Docencia y divulgacion sobre procesos de Hawkes y OFI: el codigo y el modelo permiten ilustrar de forma concreta como se construyen caracteristicas de microestructura y como se evalua su poder predictivo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Out-of-Sample Information Coefficient (Pearson IC) | 0,9114 |
| Non-Zero Move Directional Hit Rate | 100,00 % |
| Prediction MSE (bps^2) | 0,0229 |
| Active Signal Trades | 1500 / 1500 |
| Net Mean PnL (tras coste de 0,15 bps) | +5,250 bps/trade |
| Walk-Forward Annualized Sharpe | 1643,13 |

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo ocupa menos de 1 KB de pesos (416 parametros en float32) y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU de consumo y tambien en entornos sin GPU (contenedores, portatiles, Raspberry Pi).
- Opciones de despliegue: runtime NumPy incluido (`lob_alpha_model.py`, `inference.py`); no requiere vLLM, llama.cpp, Ollama ni TGI, que estan pensados para modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, la inferencia por muestra es del orden de microsegundos a decenas de microsegundos en CPU, aunque no se aportan medidas oficiales.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se trata de un modelo de regresion tabular de microestructura muy especifico, sin alternativas publicas equivalentes identificadas en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| At1uri/lob-ofi-hawkes-alpha-engine | 416 | no aplica | IC 0,9114 (declarado) | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks (IC 0,9114, hit rate del 100 %, Sharpe anualizado de 1643,13) estan declarados por el autor y marcados como no verificados; un IC tan alto y un hit rate del 100 % son atipicos en datos reales de mercado y deben tratarse con escepticismo.
- El modelo se calibro sobre flujo de ordenes sintetico, segun la propia model card; su comportamiento en datos reales de mercado no esta documentado.
- No se especifica el numero de muestras, el periodo temporal ni la composicion del dataset de entrenamiento, lo que impide evaluar el riesgo de sobreajuste.
- Riesgo de sobreajuste y de degradacion fuera de muestra en regimenes de mercado distintos a los del entrenamiento (cambios de volatilidad, eventos macro, aperturas de mercado).
- No es un modelo generativo: no soporta texto, codigo, vision, audio ni tool calling; cualquier expectativa en ese sentido es erronea.
- No se documentan sesgos especificos, pero al operar sobre datos de mercado puede heredar sesgos de liquidez y de regimen presentes en los datos de calibracion.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias sobre la idoneidad para produccion ni sobre la exactitud de las predicciones.
- El repositorio no tiene descargas ni likes, y el modelo no ha sido validado por terceros; no debe usarse como unica base para decisiones de inversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/At1uri/lob-ofi-hawkes-alpha-engine
- Studio interactivo: https://huggingface.co/spaces/At1uri/lob-microstructure-hawkes-studio
- Dataset de benchmarks de tick: https://huggingface.co/datasets/At1uri/lob-microstructure-tick-benchmarks
- Research vault: https://huggingface.co/At1uri/quant-lob-microstructure-vault
