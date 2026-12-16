# At1uri/cross-venue-basis-latency-alpha-engine

## Resumen

CrossVenueBasisLatencyAlphaEngine es un modelo de regresion tabular publicado por el usuario At1uri en Hugging Face, orientado a arbitraje de base entre venues en mercados de futuros y perpetuos. No es un modelo de lenguaje: se trata de un MLP residual con compuertas (gated residual MLP) de dimension oculta 40 y 2.581 parametros totales, serializado en safetensors y con runtime propio en NumPy. Su tarea es predecir, en puntos basicos (bps), el beneficio neto esperado de una oportunidad de arbitraje de base una vez descontados la latencia de carrera frente a competidores, el slippage de desmontaje de la pata no cubierta, las comisiones maker/taker, el carry de financiacion y el desequilibrio de profundidad del libro.

El modelo recibe 10 caracteristicas numericas (deslocalizacion de base, z-score de base, delta de latencia en microsegundos, tasa de carrera de competidores, suma de spreads, hurdle de comisiones, carry de financiacion, kappa de revertimiento, imbalance de profundidad y volatilidad de riesgo de pata) y devuelve un unico escalar de edge neto. Su relevancia radica en que formaliza explicitamente el decaimiento por latencia (`exp(-lambda_race * delta_t)`) dentro del calculo de valor esperado, algo poco habitual en modelos tabulares publicos de este nicho.

La ficha se basa exclusivamente en la informacion disponible en el Hub. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y los resultados declarados por el autor no estan verificados por un tercero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP residual con compuertas (gated residual MLP), `hidden_dim = 40` |
| Parametros totales | 2.581 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo numerico, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) + `config.json` + runtime NumPy (`basis_alpha_model.py`, `inference.py`) |

## Arquitectura y entrenamiento

El modelo es un `cross_venue_basis_latency_alpha` implementado como MLP residual con compuertas y dimension oculta de 40. La entrada son 10 caracteristicas tabulares de microestructura de mercado y la salida es la variable `expected_net_arb_bps`, expresada en puntos basicos. La libreria declarada es NumPy, lo que implica que la inferencia se ejecuta con operaciones de arrays sin dependencias de frameworks de deep learning.

La model card no detalla el numero de tokens ni de muestras de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste como RLHF o DPO (no aplicables en un modelo de regresion tabular). Tampoco se describe el esquema de validacion temporal ni el procedimiento de calibracion mas alla de la evaluacion out-of-sample sobre 1.500 oportunidades con umbral de gating de 1,2 bps. La innovacion tecnica destacable es la inclusion explicita del decaimiento por latencia en la formulacion del objetivo, junto con el modelado conjunto de comisiones, carry de financiacion y riesgo de pata.

## Capacidades

- Regresion tabular sobre 10 caracteristicas numericas de microestructura de mercado.
- Prediccion de edge neto de arbitraje de base en bps, con gating por umbral configurable (el autor reporta 1,2 bps).
- Modelado de decaimiento por latencia de carrera frente a competidores.
- Incorporacion de costes: comisiones maker/taker, carry de financiacion y slippage de desmontaje de la pata no cubierta.
- No soporta generacion de texto, codigo, matematicas simbolicas, vision, audio ni capacidades linguisticas.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento ni de etiquetas think.
- No es un modelo de agentes ni de razonamiento multi-paso.

## Casos de uso

- Gating de oportunidades de arbitraje de base: el modelo se ejecuta sobre cada oportunidad detectada por el motor de senales y solo se envia la orden si el edge neto predicho supera el umbral de 1,2 bps, reduciendo el numero de operaciones a 342 de 1.500 en la evaluacion del autor.
- Estimacion de valor esperado previo a la ejecucion: dado un estado de 10 caracteristicas, el modelo devuelve el beneficio neto esperado en bps, util para dimensionar el tamano de la posicion o descartar la operacion.
- Filtro de riesgo de pata: al incluir `leg_risk_vol_bps` y `book_depth_imbalance`, el modelo penaliza escenarios donde el desmontaje de la pata no cubierta degrada el edge, adecuado para venues con liquidez desigual.
- Analisis de sensibilidad a latencia: variando `latency_delta_us` y `competitor_race_rate` se puede estimar el impacto del decaimiento por carrera en el edge neto, util para priorizar inversiones en infraestructura de baja latencia.
- Backtesting y walk-forward: el runtime NumPy permite ejecutar el modelo sobre series historicas sin dependencias pesadas, facilitando la validacion walk-forward en pipelines de investigacion cuantitativa.
- Monitorizacion en produccion de la calidad de senal: comparar la prediccion de edge neto con la captura realizada permite detectar deriva del modelo o cambios en el regimen de comisiones y financiacion.
- Investigacion academica o de estrategia: el modelo sirve como referencia reproducible de una formulacion de valor esperado que integra latencia, comisiones y carry en un unico estimador tabular.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados por terceros), evaluados con `inference.py` sobre 1.500 oportunidades out-of-sample y con gating a partir de 1,2 bps:

| Metrica | Valor |
|---|---|
| Information Coefficient out-of-sample (Pearson IC) | 0,9748 |
| Tasa de acierto de arbitraje positivo (operaciones con gating) | 99,71 % |
| MSE de prediccion (bps^2) | 0,2937 |
| Operaciones de arbitraje activas | 342 / 1.500 |
| Captura media neta (tras comisiones y riesgo de pata) | +3,008 bps/operacion |
| Sharpe anualizado walk-forward | 105,41 |

Estos valores proceden unicamente de la model card y no han sido reproducidos de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (2.581 parametros en float32, aproximadamente 10 KB), mas el overhead del runtime Python y NumPy.
- GPU recomendadas: no se requiere GPU; el modelo es ejecutable en CPU. Cualquier GPU consumer (por ejemplo, RTX 4090) o acelerador de datacenter (A100, H100) es sobredimensionado para la inferencia del modelo en si.
- Cabe en cualquier GPU consumer y en CPU sin restricciones practicas.
- Opciones de despliegue: runtime NumPy propio (`basis_alpha_model.py`, `inference.py`); no se declara soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo tabular de este tipo.
- Latencia y throughput estimados: no disponibles. Al tratarse de un MLP de 2.581 parametros, la latencia estara dominada por el overhead de Python/NumPy y no por el computo.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo pertenece a una categoria muy especifica (regresion tabular para arbitraje de base con modelado de latencia) y no se han identificado alternativas publicas con las que contrastarlo en los datos disponibles.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CrossVenueBasisLatencyAlphaEngine | 2.581 | no aplica | IC 0,9748; hit rate 99,71 % (declarados) | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados por un tercero; deben tratarse con cautela hasta su reproduccion independiente.
- El modelo tiene 0 descargas y 0 likes en el Hub, sin evidencia de uso o validacion por la comunidad.
- La model card no documenta el dataset de entrenamiento, el periodo cubierto, los venues incluidos ni el procedimiento de validacion temporal, lo que impide evaluar el riesgo de sobreajuste.
- El Sharpe anualizado walk-forward de 105,41 y el IC de 0,9748 son valores inusualmente altos para estrategias de arbitraje real; no se aporta informacion sobre costes de transaccion completos, impacto de mercado ni capacidad de ejecucion.
- El modelo asume que las 10 caracteristicas de entrada estan disponibles con la precision y la latencia necesarias; en produccion, errores en `latency_delta_us` o `competitor_race_rate` degradaran directamente la prediccion.
- No se documentan sesgos ni comportamiento fuera de la distribucion de entrenamiento.
- La licencia MIT permite uso comercial sin restricciones declaradas, pero el autor no ofrece garantias sobre la idoneidad para operar con capital real.
- No es un modelo de lenguaje: no debe esperarse soporte multilingue, generacion de texto ni razonamiento simbolico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/At1uri/cross-venue-basis-latency-alpha-engine
- Dataset de benchmarks: https://huggingface.co/datasets/At1uri/cross-venue-basis-latency-benchmarks
- Interactive Studio (Space): https://huggingface.co/spaces/At1uri/cross-venue-basis-latency-arb-studio
- Research Vault: https://huggingface.co/At1uri/quant-cross-venue-basis-vault
