# mbarbosa1/zeno-divergent-v105

## Resumen

Zeno v1.05 unified es un modelo de meta-forecasting desarrollado por mbarbosa1 (publicado bajo el paraguas ZenoDivergent) que no predice series temporales directamente, sino que recibe un panel de predicciones ya existentes sobre una misma pregunta y aprende a corregir el consenso, decidir si conviene confiar, ajustar o abstenerse, y emitir avisos de fallo conjunto. El modelo cubre 13 dominios (meteorologia, energia, salud publica, criptomonedas, mercados de prediccion, encuestas profesionales, entre otros) mediante tres modulos entrenados por separado que comparten un diseno comun de lectura de paneles y se enrutan por campo.

Tecnicamente es un conjunto de 89.854.584 parametros distribuidos en tres modulos y sus copias de semillas promediadas, empaquetados en safetensors y tambien exportados a ONNX por campo. No es un transformer generativo de lenguaje: su pipeline declarado es `time-series-forecasting` y su funcion es agregar y recalibrar pronosticos cuantilicos (q05, q50, q95) procedentes de multiples predictores independientes.

Su relevancia actual radica en el enfoque de "model of models": en lugar de competir con los sistemas de pronostico existentes, opera sobre ellos y aporta ganancias medidas frente al mejor rival (panel de referencia, multitud calibrada o gradient-boosted trees) en semanas no vistas, con mejoras de hasta +34,9% en weather history y +13,4% en cripto. La evidencia es de backtest, no de pronosticos sellados en vivo, y el propio autor lo advierte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de tres modulos de meta-forecasting (newest, flu, base) con lector de paneles compartido; no es un transformer de lenguaje |
| Parametros totales | 89.854.584 (suma de los tres modulos y sus copias de semillas promediadas) |
| Parametros activos | no disponible (no es MoE; el enrutado es por campo, no por token) |
| Longitud de contexto | no disponible (opera sobre paneles de pronosticos, no sobre secuencias de tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card no declara idiomas; la salida es numerica y decisiones) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), ONNX (`model.onnx` y ficheros por campo), PyTorch |

## Arquitectura y entrenamiento

El modelo se compone de tres modulos entrenados de forma independiente (newest, flu y base) que comparten un mismo diseno de "panel reader": reciben un conjunto de pronosticos de distintos forecasters para una misma pregunta, con sus cuantiles, y producen un rango corregido, una decision de confiar/ajustar/abstenerse y una advertencia de fallo conjunto. El enrutado por campo se define en `routing.json`: cada uno de los 13 dominios se asigna al modulo que mejor resultado obtuvo en ese campo, de modo que ningun campo es servido por una version que midiera peor. No se trata de una red entrenada conjuntamente, sino de un ensemble enrutado.

El entrenamiento emplea un protocolo "time-honest": cada campo se evalua en sus propias semanas mas recientes, con un periodo de seleccion reservado entre entrenamiento y test, y se purgan los resultados de otros campos para evitar filtraciones. La model card menciona mecanicas de agregacion que evitan que copias o forecasters de la misma familia sobornen el consenso (cada copia cuenta una sola vez) y un componente de "joint-failure warning" que detecta cuando todas las familias independientes probablemente fallen a la vez. No se especifican en la informacion disponible el numero de tokens ni la composicion exacta del dataset; tampoco se menciona RLHF ni DPO, que no aplican a este tipo de modelo.

## Capacidades

- Correccion de consenso: recibe un panel de pronosticos cuantilicos y devuelve un rango corregido con mejor perdida (log loss para binarias, pinball loss sobre nueve cuantiles para numericas).
- Decision de triaje: emite "trust, adjust or sit out" segun la fiabilidad estimada del panel.
- Aviso de fallo conjunto: senala cuando todas las familias independientes de forecasters probablemente fallen simultaneamente.
- Deduplicacion de forecasters: las copias o miembros de una misma familia no pueden dominar la votacion.
- Cobertura multi-campo: 13 dominios (weather history, weather ensembles, sea state, energy demand, flu, RSV, COVID-19, ECB, Philadelphia Fed, crypto, cross-venue markets, prediction markets, ForecastBench).
- Enrutado por campo: selecciona automaticamente el modulo (newest, flu o base) con mejor historial en el campo consultado.
- Servicio via HTTP y MCP: API publica (`/api/public/v1/check`) y servidor MCP con herramientas `zeno_start` y `zeno_check`, con soporte de lotes de 25.
- Inferencia en CPU: la API Python de ejemplo permite ejecutar en CPU (`"cpu"` como argumento de dispositivo).
- Exportacion ONNX por campo: ficheros ONNX independientes para crypto, weather history y otros campos.

## Casos de uso

- Agregacion de ensembles meteorologicos: dado un panel de modelos numericos de prediccion (ECMWF y similares) para maximas aeroportuarias, el modelo corrige el consenso y detecta semanas en las que el ensemble completo tiende a desviarse, con una mejora medida del +34,9% frente al mejor rival en semanas no vistas.
- Vigilancia epidemiologica: sobre paneles tipo FluSight o hubs de COVID-19 y RSV, permite ajustar los pronosticos agregados y emitir alertas cuando todas las familias de modelos apuntan a fallar a la vez, util para decisiones de salud publica con antelacion.
- Trading y mercados de criptomonedas: con paneles horarios de BTC/ETH (19.202 casos de test, +13,4% de mejora), el modelo recalibra los rangos q05/q50/q95 y decide si conviene operar o abstenerse.
- Mercados de prediccion y encuestas profesionales: para preguntas binarias de prediction markets o encuestas del ECB y Philadelphia Fed, devuelve probabilidad corregida y decision de confianza, con la cautela de que en algunos campos la mejora no es medible.
- Integracion en agentes LLM via MCP: cualquier agente (Claude, ChatGPT, Cursor) puede anadir el servidor MCP y llamar a `zeno_check` para obtener una segunda opinion calibrada sobre un panel de pronosticos generados por el propio agente.
- Investigacion en meta-aprendizaje: el diseno de panel reader con enrutado por campo y validacion time-honest sirve como referencia para experimentos de agregacion de expertos y deteccion de fallo de consenso.
- Sistemas de alerta temprana en energia: aunque el campo de demanda energetica (NESO) no esta puntuado por falta de semanas de test, el modelo puede usarse como capa de correccion sobre paneles de demanda con la advertencia de que su ventaja no esta demostrada en ese dominio.

## Benchmarks y rendimiento

Resultados de backtest sobre semanas no vistas, con el error medido como log loss (preguntas binarias) o pinball loss sobre nueve cuantiles (numericas). La columna "versus rival" indica la mejora frente al mejor de tres rivales (panel de referencia, multitud calibrada, gradient-boosted trees).

| Campo | Modulo | Versus mejor rival | Casos de test | Veredicto |
|---|---|---|---|---|
| Weather history (ECMWF) | newest | +34,9% (IC95%: +31,3% a +38,1%) | 2.464 | Victoria |
| ECB professional forecasters | newest | +24,6% (IC95%: +10,0% a +41,7%) | 82 | Prometedor (7 resultados distintos) |
| Flu (CDC FluSight) | flu | +18,9% (IC95%: +5,4% a +34,8%) | 1.855 | Prometedor (rango amplio) |
| Crypto (BTC/ETH horario) | newest | +13,4% (IC95%: +11,4% a +15,3%) | 19.202 | Victoria |
| Cross-venue markets | base | +12,1% | 16 | Prometedor (solo 16 casos) |
| Prediction markets | base | +0,4% | 10.220 | Sin diferencia medible |
| RSV hub | base | -1,0% | 521 | Sin diferencia medible |
| ForecastBench | base | -1,9% | 4.819 | Sin diferencia medible |
| COVID-19 hub | base | -2,4% | 1.331 | Sin diferencia medible |
| Philadelphia Fed survey | base | -2,2% (IC95%: -3,4% a -1,0%) | 380 | Perdida medida |
| Energy demand (NESO) | base | n/a | 2.731 | No puntuado (menos de 5 semanas de test) |
| Sea state | base | n/a | 4.532 | No puntuado |
| Weather ensembles | base | n/a | 6.543 | No puntuado (una semana de test) |

Los resultados del modulo newest y del modulo flu fueron reproducidos por un trabajo de re-puntuacion independiente. Los del modulo base proceden de su informe congelado de todos los campos. Existe un registro sellado lado a lado con el equipo Zeno30 iniciado el 6 de noviembre de 2026, sin veredicto hasta que se resuelvan 30 resultados.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; con 89,8 M de parametros en precision FP32 el peso ronda los 360 MB, y en FP16 unos 180 MB, pero el autor no publica requisitos oficiales ni cuantizaciones.
- GPU recomendadas: no especificadas. El modelo puede ejecutarse en CPU segun el ejemplo de la model card (`answer(..., "cpu")`), por lo que una GPU consumer no es imprescindible.
- Cabe en GPU consumer: si, por tamano (menos de 1 GB de pesos), aunque no se documentan requisitos oficiales.
- Opciones de despliegue: PyTorch via `safetensors` y `huggingface_hub`, ONNX Runtime con ficheros por campo, API HTTP publica en zenodivergent.dev y servidor MCP para agentes.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 1,5 GB (incluye pesos, exportaciones ONNX y artefactos de evaluacion).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zeno v1.05 unified | Meta-forecasting (ensemble enrutado) | 89,8 M | n/a | Apache 2.0 | Hugging Face, API HTTP, MCP |
| Panel de referencia / multitud calibrada | Baseline estadistico | n/a | n/a | n/a | Referencia interna del autor |
| Gradient-boosted trees | Baseline ML tabular | n/a | n/a | n/a | Referencia interna del autor |

No se dispone en la informacion proporcionada de otros modelos publicos de meta-forecasting comparables con especificaciones verificables; los unicos rivales documentados son los tres baselines internos del autor (panel de referencia, multitud calibrada y gradient-boosted trees). Cualquier comparacion con modelos de forecasting directo (por ejemplo, modelos de series temporales o ensembles meteorologicos) no seria equivalente, ya que Zeno opera sobre paneles de pronosticos y no sobre las series originales.

## Limitaciones y advertencias

- La evidencia es de backtest sobre datos pasados, no de pronosticos sellados en vivo; el propio autor lo declara explicitamente. El registro sellado con el equipo Zeno30 no tendra veredicto hasta que se resuelvan 30 resultados.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling generativo ni razonamiento multi-paso en el sentido de un LLM; su salida es numerica y decisiones de triaje.
- Rendimiento desigual por campo: en Philadelphia Fed survey la perdida medida es peor que la referencia (-2,2%), y en prediction markets, RSV, ForecastBench y COVID-19 hub no hay diferencia medible.
- Varios campos no estan puntuados por falta de semanas de test suficientes (energy demand, sea state, weather ensembles), por lo que su utilidad en esos dominios no esta demostrada.
- Algunos resultados positivos se apoyan en muy pocos casos (cross-venue markets con 16 casos, ECB con 82 casos y solo 7 resultados distintos), con intervalos de confianza amplios.
- El modelo depende de que el panel de entrada sea representativo y de que los forecasters sean independientes; la deduplicacion mitiga pero no elimina el riesgo de correlacion oculta entre fuentes.
- Idiomas soportados no declarados; la model card no documenta sesgos especificos ni evaluaciones de equidad.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de sobreconfianza en la decision de "trust" cuando el panel de entrada es atipico o esta fuera de la distribucion de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre la validez de los backtests en dominios no puntuados.
- El repositorio incluye artefactos de evaluacion (`scores/`, `results.png`) que deben interpretarse junto con la advertencia de que son backtests, no resultados en vivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mbarbosa1/zeno-divergent-v105
- Copia alojada (Space): https://huggingface.co/spaces/mbarbosa1/zeno-v105
- Servicio en vivo y API: https://zenodivergent.dev/check
- Endpoint API publico: https://zenodivergent.dev/api/public/v1/check
- Servidor MCP: https://zenodivergent.dev/api/public/v1/mcp
- Registro sellado Zeno30: https://zenodivergent.dev/api/public/v1/zeno30/paired
