# balllvin/crystal-perf-1.0

## Resumen

Crystal Perf 1.0 es un modelo de predicción de series temporales financieras desarrollado por el usuario balllvin, construido sobre el modelo base mistralai/Timestral-209M (209 millones de parámetros). A diferencia de un modelo de lenguaje generativo, su tarea es predecir la distribución completa de retornos de precio de acciones y ETF para horizontes de 1 a 20 barras, devolviendo 21 cuantiles por horizonte en lugar de un único objetivo puntual.

El modelo se entrenó de forma universal sobre 1.155 activos globales (EE. UU., Europa, Asia-Pacífico y Canadá) en seis marcos temporales (5m, 15m, 1h, 1d, 1W, 1M) y cinco regímenes de mercado plurianuales (2020, 2022, 2024, 2025, 2026), reservando 150 símbolos completamente no vistos para evaluación. Con solo 30 precios de cierre recientes genera un pronóstico completo en 17,8 ms en CPU estándar, sin necesidad de GPU.

Su relevancia radica en que ofrece cuantiles calibrados (escenarios bajistas, mediana, alcistas, probabilidad de cierre al alza y puntuación de entrada ajustada al riesgo) en un paquete cuantizado en INT8 y exportado a ONNX Runtime, lo que facilita su despliegue en infraestructura de CPU para equipos de gestión de carteras, traders sistemáticos y análisis de riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en mistralai/Timestral-209M (transformer de series temporales); detalles internos no disponibles |
| Parametros totales | 209.312.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (requiere un minimo de 30 precios de cierre recientes como entrada) |
| Tipos de cuantizacion | INT8 (cuantizacion ONNX) |
| Idiomas soportados | No aplica / no disponible (modelo de series temporales, no de lenguaje) |
| Licencia | mistral-modified-mit (etiquetada como "other" en el Hub) |
| Formato de pesos | ONNX, safetensors |
| Libreria | onnxruntime |
| Tamano del repositorio | 2.0 GB |
| Modelo base | mistralai/Timestral-209M |
| Horizontes de prediccion | 1 a 20 barras |
| Salida | 21 cuantiles por horizonte |
| Marcos temporales | 5m, 15m, 1h, 1d, 1W, 1M |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Timestral-209M, un transformer de 209 millones de parámetros especializado en series temporales. Crystal Perf 1.0 lo adapta a la predicción de retornos financieros multi-horizonte, produciendo 21 cuantiles por cada horizonte de 1 a 20 barras. La información disponible no detalla la composición exacta de capas ni las modificaciones aplicadas sobre el modelo base.

El entrenamiento se realizó sobre un archivo purgado de 6.932.471 ventanas que abarca 1.155 acciones y ETF globales en seis marcos temporales y cinco regímenes de mercado (2020, 2022, 2024, 2025, 2026), con un embargo mínimo de 46 barras entre ventanas de entrenamiento y evaluación para evitar fuga de información. Se reservaron 150 símbolos no vistos en todas las regiones y categorías de ETF. La versión 1.0 sustituye a balllvin/crystal-perf-beta con una evaluación multi-régimen y multi-mercado de 97.927 ventanas de test y una paridad de cuantización INT8 más ajustada (+0,0498 % de deriva en CRPS). No se especifica si hubo RLHF, DPO u otras técnicas de ajuste.

## Capacidades

- Predicción de la distribución completa de retornos de precio para horizontes de 1 a 20 barras.
- Salida de 21 cuantiles por horizonte: escenarios bajistas, mediana y cola superior.
- Cálculo de la probabilidad de que el precio cierre al alza.
- Puntuación de entrada ajustada al riesgo para gestores de cartera.
- Funcionamiento multi-marco temporal: 5m, 15m, 1h, 1d, 1W y 1M.
- Cobertura multi-mercado: EE. UU., Europa, Asia-Pacífico y Canadá, incluyendo acciones y ETF sectoriales.
- Inferencia en CPU con latencia de 17,8 ms por pronóstico completo.
- Entrada mínima de 30 precios de cierre recientes por ticker.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Gestión de cartera sistemática: el modelo proporciona cuantiles p10 a p90 por horizonte, lo que permite dimensionar posiciones con un presupuesto de pérdida definido (por ejemplo, un objetivo de drawdown del 10 % usando el cuantil p10) en lugar de depender de un objetivo de precio puntual.
- Trading intradía con órdenes limitadas: en el benchmark Same-Day Entry, el modelo alcanzó una tasa de ejecución del 45,26 % en órdenes limit-buy a 20 barras en marcos de 5m, 15m y 1h, lo que lo hace adecuado para estrategias de entrada escalonada con ejecución causal.
- Evaluación de riesgo de cola: los cuantiles bajistas (p10) y la probabilidad de cierre al alza permiten a equipos de riesgo estimar escenarios adversos en regímenes de caída (Crash Regime) y rebote (Rebound Regime) sin reentrenar por activo.
- Análisis multi-mercado y multi-marco temporal: al ser un modelo universal entrenado en seis marcos y cuatro regiones, permite aplicar el mismo pipeline de pronóstico a activos de EE. UU., Europa, Asia-Pacífico y Canadá sin modelos específicos por ticker.
- Despliegue en infraestructura de CPU: con 17,8 ms por pronóstico en CPU estándar y pesos ONNX INT8, encaja en servicios de baja latencia sin GPU, útil para paneles de pronóstico en tiempo real o procesos batch nocturnos.
- Investigación y backtesting: el repositorio incluye benchmarks reproducibles con datasets públicos (Same-Day Entry, Horizon Trajectory, Crash Regime, Rebound Regime, Unseen Cross-Market) que permiten validar el modelo frente a LightGBM y Random Walk en condiciones controladas.
- Pronóstico de ETF sectoriales: la model card muestra pronósticos separados para ETF de energía, financieros, tecnología y salud, lo que permite comparar distribuciones de retorno entre sectores en el mismo instante.

## Benchmarks y rendimiento

| Benchmark | Metrica | Mejor si | Crystal Perf 1.0 | LightGBM | Random Walk |
|---|---|---|---:|---:|---:|
| Same-Day Entry | Save (bps) | Mayor | -14,05 | -12,31 | -13,57 |
| Horizon Trajectory | All-TF CRPS | Menor | 2,0117 | 2,0224 | 2,0288 |
| Crash Regime | p10 Pinball | Menor | 1,4981 | 1,5138 | 1,5115 |
| Rebound Regime | Regime CRPS | Menor | 1,8199 | 1,8240 | 1,8422 |
| Unseen Cross-Market | Unseen CRPS | Menor | 1,9873 | 2,0028 | 2,0226 |
| Overall Index | Compuesto | Mayor | 107,6 | 101,8 | 90,7 |

Los modelos de comparación (LightGBM y Random Walk) se entrenaron o ajustaron una sola vez sobre el mismo archivo de entrenamiento multi-régimen purgado v1 (6.932.471 ventanas para Crystal Perf 1.0; 1.000.000 ventanas estratificadas para LightGBM y hasta 500.000 por marco temporal para Random Walk), sin ajuste específico por benchmark y con un embargo mínimo de 46 barras.

En Same-Day Entry, Crystal Perf 1.0 obtuvo la tasa de ejecución más alta (45,26 % frente a 36,34 % de LightGBM y 38,50 % de Random Walk), con un ahorro de +116,65 bps en órdenes ejecutadas (media de -5,77 bps en 5m), pero los fallbacks a cierre sin ejecución (-122,10 bps de media) dejaron el ahorro medio global por detrás de LightGBM (-14,05 bps frente a -12,31 bps). En Horizon Trajectory, con un presupuesto de pérdida p10 del 10 %, el modelo dimensionó posiciones hasta un retorno realizado en el percentil 10 de -10,31 % (0,31 puntos del objetivo, frente a 0,92 puntos de LightGBM).

## Requisitos de hardware

- VRAM estimada: el modelo está cuantizado en INT8 y orientado a CPU; no requiere GPU. El repositorio ocupa 2,0 GB, por lo que la huella en memoria es del orden de 1-2 GB según el runtime.
- GPU recomendadas: no aplica; el modelo se distribuye para onnxruntime en CPU. Cualquier GPU compatible con ONNX Runtime podría ejecutarlo, pero no es el escenario previsto.
- Cabe en GPU de consumo: sí, pero su diseño es para CPU; no se publican requisitos de VRAM específicos.
- Opciones de despliegue: ONNX Runtime (librería declarada), con pesos ONNX e INT8; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de series temporales.
- Latencia y throughput: 17,8 ms por pronóstico completo en CPU estándar, con entrada mínima de 30 precios de cierre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crystal Perf 1.0 | 209.312.256 | 30 precios de cierre minimo; horizontes 1-20 barras | Overall Index 107,6; CRPS 2,0117 | mistral-modified-mit | Hugging Face (balllvin/crystal-perf-1.0) |
| LightGBM (referencia del autor) | No disponible | Ventanas estratificadas del mismo archivo v1 | Overall Index 101,8; CRPS 2,0224 | No disponible | Referencia interna del benchmark |
| Random Walk (referencia del autor) | No disponible | Hasta 500.000 ventanas por marco temporal | Overall Index 90,7; CRPS 2,0288 | No disponible | Referencia interna del benchmark |

La comparativa se limita a las dos referencias incluidas por el autor en la model card. No se dispone de datos de otros modelos de pronóstico financiero comparables en la información proporcionada.

## Limitaciones y advertencias

- Los cuantiles son escenarios probabilísticos, no techos ni suelos de precio: en el ejemplo del 11 de diciembre de 2026, el movimiento observado de SPY (+79,4 bp) quedó fuera del intervalo central del 80 % pronosticado a las 10:00.
- En Same-Day Entry el ahorro medio global (-14,05 bps) es peor que el de LightGBM (-12,31 bps), debido a los fallbacks a cierre en órdenes no ejecutadas; el modelo no domina en todos los benchmarks.
- La licencia mistral-modified-mit está etiquetada como "other" en el Hub y remite a un archivo LICENSE; deben revisarse las restricciones concretas antes de uso comercial.
- No se dispone de información sobre sesgos, idiomas ni comportamiento fuera de los mercados y marcos temporales entrenados (EE. UU., Europa, Asia-Pacífico y Canadá; 5m a 1M).
- El modelo es de series temporales, no de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso, y no debe evaluarse con benchmarks de LLM.
- Los benchmarks son publicados por el propio autor y no se ha verificado de forma independiente; el número de descargas (89) y likes (0) indica adopción muy limitada.
- La información sobre arquitectura interna, datos de entrenamiento detallados y ajuste (RLHF/DPO) no está disponible en la model card.
- El uso en producción financiera conlleva riesgo de pérdida; el modelo no incorpora garantías de rentabilidad ni gestión de riesgo más allá de los cuantiles emitidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/crystal-perf-1.0
- Modelo base: https://huggingface.co/mistralai/Timestral-209M
- Dataset de benchmarks intraday: https://huggingface.co/datasets/balllvin/crystal-intra-benchmarks
- Benchmark Same-Day Entry: https://huggingface.co/datasets/balllvin/crystal-v1-bench-sameday-entry
- Benchmark Horizon Trajectory: https://huggingface.co/datasets/balllvin/crystal-v1-bench-horizon-trajectory
- Benchmark Crash Regime: https://huggingface.co/datasets/balllvin/crystal-v1-bench-crash-regime
- Benchmark Rebound Regime: https://huggingface.co/datasets/balllvin/crystal-v1-bench-rebound-regime
- Benchmark Unseen Cross-Market: https://huggingface.co/datasets/balllvin/crystal-v1-bench-perf-unseen
- Replay interactivo: https://huggingface.co/balllvin/crystal-perf-1.0/resolve/main/assets/Crystal.html?download=true
- Video de demostracion: https://huggingface.co/balllvin/crystal-perf-1.0/resolve/main/assets/session.mp4
