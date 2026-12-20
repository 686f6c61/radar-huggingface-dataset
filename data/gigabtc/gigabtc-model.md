# gigabtc/gigabtc-model

## Resumen

GigaBTC v1.02 es un modelo cuantitativo de predicción de precios de Bitcoin (BTC/USD) a largo plazo, desarrollado por GigaBTC Quantitative Research y publicado bajo licencia MIT. No se trata de un modelo de lenguaje ni de una red neuronal profunda: es un estimador estadístico estructural y no paramétrico que proyecta el precio de BTC en horizontes mensuales de entre 1 y 228 meses (19 años), con un enfoque estrictamente causal (*walk-forward*) en el que todos los parámetros se estiman únicamente con datos observados en o antes del origen del pronóstico.

El estimador central (Ensemble E) combina a partes iguales en espacio logarítmico dos componentes de baja dimensionalidad: un componente de ciclos de halving amortiguados (Componente A) y una regresión de potencia en mediana L1 con oscilador de fase amortiguado (Componente B). El modelo se acompaña de un corredor de incertidumbre no paramétrico del 80 % construido a partir de errores de pronóstico fuera de muestra.

Su relevancia radica en que ofrece una alternativa abierta, reproducible y auditable a los modelos de predicción de criptoactivos de caja negra, con un benchmark congelado de 1.326 pares origen-horizonte evaluados fuera de muestra entre marzo de 2018 y septiembre de 2025.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo estadistico estructural no neuronal (blend log-espacial de ciclos de halving amortiguados + regresion de potencia L1 con oscilador de fase) |
| Parametros totales | No disponible (no es una red neuronal; parametros estimados por regresion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; horizonte de pronostico de 1 a 228 meses |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Ingles (documentacion y model card) |
| Licencia | MIT (codigo y benchmark); CC BY 4.0 (paper de metodologia y documentacion) |
| Formato de pesos | Codigo Python (`model/component_a.py`, `model/component_b.py`, `model/corridor.py`) |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura transformer ni redes neuronales. El Componente A aprende, estrictamente walk-forward, los máximos y mínimos confirmados de los ciclos de halving (drawdown <= 0,7x para máximos, rebote >= 1,5x para mínimos), ratios de amortiguación geométrica para expansiones y caídas, desplazamientos temporales medianos, formas normalizadas de las piernas en log-precio, un suelo de caída del -35 % y un suelo de crecimiento nominal a largo plazo `g4` derivado del crecimiento monetario M2 de EE. UU. con dos meses de retardo. El Componente B ajusta una regresión de mediana L1 exacta de `ln(P_t)` sobre la edad logarítmica de la red `ln(tau_t)` desde el bloque génesis (3 de enero de 2009) y la aumenta con un oscilador de residuos de fase de halving de 48 meses con amortiguación geométrica (decaimiento de offset inicial `tau = 24` meses).

El corredor de incertidumbre del 80 % (`[q10, q90]`) se construye directamente a partir de errores logarítmicos de pronóstico walk-forward agrupados fuera de muestra (ventana de agrupación `[h-2, h+2]`, monótono entre horizontes, respaldado empíricamente hasta 72 meses, con ensanchamiento difusivo `sqrt(h/72)` limitado a 1,5x más allá de 72 meses), evitando supuestos gaussianos paramétricos. El conjunto de datos asociado es `gigabtc/gigabtc-btc-monthly-dataset`. No se dispone de información sobre número de tokens de entrenamiento, composición detallada del dataset ni uso de RLHF/DPO (no aplica al ser un modelo estadístico).

## Capacidades

- Pronóstico de precio de Bitcoin (BTC/USD) en horizontes mensuales de 1 a 228 meses.
- Estimación puntual mediante Ensemble E (mezcla a partes iguales de Componente A y Componente B en espacio logarítmico).
- Intervalos de incertidumbre no paramétricos del 80 % (`[q10, q90]`) por horizonte.
- Evaluación estrictamente causal (walk-forward), sin fuga de información futura (*look-ahead leakage*).
- Benchmark reproducible con `python3 benchmark.py` y `python3 verify_candidate.py`.
- Puntos de entrada para agentes de IA: `AGENTS.md`, `llms.txt`, `EXPERIMENTS.md`, `eval_results.json`.
- No soporta generación de texto, código, visión, audio, tool calling ni razonamiento multi-paso; no es un modelo de lenguaje.

## Casos de uso

- Investigación cuantitativa de criptoactivos: el modelo sirve como línea base auditable para comparar estrategias de pronóstico de BTC a largo plazo, con intervalos de incertidumbre explícitos y metodología reproducible.
- Planificación de tesorería corporativa en BTC: los horizontes de hasta 228 meses y el corredor del 80 % permiten construir escenarios de liquidez y cobertura con bandas de confianza empíricas en lugar de supuestos gaussianos.
- Estrategias de DCA (dollar-cost averaging) probabilísticas: el model card menciona explícitamente overlays de DCA probabilísticos como línea de investigación, usando los cuantiles `q10`/`q90` para modular la exposición.
- Validación de modelos competidores: investigadores pueden ejecutar `benchmark.py` y comparar su propio modelo frente al Ensemble E con las mismas 1.326 observaciones origen-horizonte (marzo 2018 a septiembre 2025).
- Integración en pipelines de agentes de IA: los archivos `AGENTS.md` y `llms.txt` permiten que agentes autónomos consulten el modelo y reproduzcan el benchmark de forma programática.
- Análisis de regímenes macroeconómicos: la inclusión del crecimiento M2 con retardo de dos meses permite estudiar la sensibilidad del pronóstico a condiciones de liquidez (línea de investigación abierta en v1.03/v1.10).
- Educación y divulgación financiera: el gráfico interactivo en gigabtc.app/hug y el paper de metodología facilitan explicar la incertidumbre de los pronósticos de BTC a largo plazo.

## Benchmarks y rendimiento

Evaluación fuera de muestra sobre 32 orígenes trimestrales (marzo 2018 a septiembre 2025) más orígenes de mínimos relevantes (diciembre 2018 y noviembre 2022), con `n = 1.326` pares origen-horizonte realizados en horizontes `h = 1..48` meses (último mes completo: 2026-11).

| Variante | Horizonte | Pares (n) | Log-RMSE | MdAE (%) | Sesgo mediano (%) | Cobertura 80 % en tiempo real | Pinball Loss (L_0.80) |
|---|---|---:|---:|---:|---:|---:|---:|
| Ensemble E (0,5·A + 0,5·B) | 1–48M | 1.326 | 0,364 | 27 % | 0 % | 0,73 | 0,185 |
| Componente A (ciclos amortiguados) | 1–48M | 1.326 | 0,386 | 26 % | +19 % | 0,75 | 0,174 |
| Componente B (L1 power-law + oscilador) | 1–48M | 1.326 | 0,523 | 40 % | -15 % | 0,65 | 0,274 |

La información disponible menciona también una variante "Ensemble E + Mid-Cycle Sw..." cuyo resultado queda truncado en la model card, por lo que no se reporta.

## Requisitos de hardware

- No aplica VRAM de GPU: el modelo es un estimador estadístico en Python, no una red neuronal.
- Ejecución en CPU convencional; no requiere GPU dedicada (A100, H100, RTX 4090 u otras no son necesarias).
- Despliegue mediante el repositorio de GitHub (`gigabtc-research/gigabtc-model`) y scripts Python (`benchmark.py`, `verify_candidate.py`).
- No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput no disponibles; al tratarse de regresiones de baja dimensionalidad, el coste computacional es reducido.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de la misma categoría (pronóstico estructural de BTC a largo plazo con benchmark walk-forward abierto). Las alternativas habituales del sector (modelos de series temporales como ARIMA, GARCH o redes LSTM/Transformer para criptoactivos) no aparecen referenciadas en la model card.

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaBTC v1.02 | No aplica (estadistico) | 1–228 meses | Log-RMSE 0,364 (1–48M, n=1.326) | MIT / CC BY 4.0 | Hugging Face + GitHub |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni mantiene conversaciones; cualquier uso fuera del pronóstico cuantitativo de BTC no está soportado.
- Riesgo de sobreajuste a ciclos históricos de halving: el Componente A depende de la recurrencia de los ciclos de halving, que pueden no repetirse con la misma estructura.
- El corredor del 80 % está respaldado empíricamente solo hasta 72 meses; más allá se aplica un ensanchamiento difusivo heurístico (`sqrt(h/72)` limitado a 1,5x), por lo que la calibración a horizontes largos (48–60M) es una línea de investigación abierta reconocida por el autor.
- Sesgo del Componente A de +19 % y del Componente B de -15 % en mediana; el Ensemble E corrige el sesgo a 0 %, pero la cobertura real del 80 % es de 0,73, inferior al nominal.
- Dependencia de datos macroeconómicos (M2 de EE. UU. con retardo de dos meses) cuya disponibilidad y revisiones pueden afectar la reproducibilidad.
- Licencia MIT para código y benchmark, pero la documentación y el paper de metodología están bajo CC BY 4.0, lo que exige atribución en usos derivados de la documentación.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta: no existe validación independiente por parte de la comunidad.
- No es asesoramiento financiero; los pronósticos de precio de criptoactivos conllevan riesgo de pérdida y el modelo no debe usarse como única base para decisiones de inversión.

## Enlaces

- Hugging Face: https://huggingface.co/gigabtc/gigabtc-model
- Dataset mensual de BTC: https://huggingface.co/datasets/gigabtc/gigabtc-btc-monthly-dataset
- Grafico interactivo de pronostico: https://gigabtc.app/hug
- Paper de metodologia: https://gigabtc.app/methodology/
- Codigo fuente en GitHub: https://github.com/gigabtc-research/gigabtc-model
- Rama de experimentos v1.03: https://github.com/gigabtc-research/gigabtc-model/tree/experiments/v1.03-candidates
- Issues en GitHub: https://github.com/gigabtc-research/gigabtc-model/issues
- Pull requests en GitHub: https://github.com/gigabtc-research/gigabtc-model/pulls
- Discusiones en Hugging Face: https://huggingface.co/gigabtc/gigabtc-model/discussions
- Ficheros auxiliares: `AGENTS.md`, `llms.txt`, `EXPERIMENTS.md`, `eval_results.json` en el repositorio de GitHub
