# d3xvn/isobar

## Resumen

Isobar es un transformer de 3,4 millones de parámetros desarrollado por d3xvn que predice el estado global de la atmósfera hasta 10 días vista, en pasos de 6 horas. Está entrenado desde cero sobre ERA5 (a través de WeatherBench 2) y se distribuye en formato MLX para Apple Silicon. Su relevancia radica en que demuestra que un modelo tres órdenes de magnitud más pequeño que los sistemas operativos de predicción (GraphCast, FuXi) puede superar a baselines académicos como ClimaX y la ResNet de Rasp & Thuerey en la rejilla gruesa de 5,625° de WeatherBench.

El modelo opera sobre una rejilla de 64×32 celdas (unos 600 km por celda) con 39 canales de entrada: geopotencial, temperatura, viento zonal y meridional y humedad específica en siete niveles de presión, más temperatura a 2 m, viento a 10 m y presión a nivel del mar. La arquitectura es un transformer pre-norm con QK-norm, SwiGLU y un sesgo de atención geométrico (Geometric Attention Bias) adaptado de Chessformer, que codifica offsets de latitud y longitud mediante plantillas aprendidas.

Se publica bajo licencia MIT junto con una variante de 1,02 M de parámetros y las estadísticas de normalización. El entrenamiento completo se realizó en un MacBook con M4 Pro en aproximadamente 4 horas, lo que lo convierte en un caso de estudio útil sobre eficiencia y reproducibilidad en modelos climáticos de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pre-norm con QK-norm, SwiGLU y Geometric Attention Bias (parches 2×2, 512 tokens) |
| Parametros totales | 3,37 M (variante principal); 1,02 M (variante pequeña) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de 512 tokens por paso de 6 h; rollout autoregresivo hasta 10 dias) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de series temporales, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors + JSON de configuracion (isobar-3m.safetensors, isobar-1m.safetensors, stats.json) |

## Arquitectura y entrenamiento

El modelo trocea la rejilla 64×32 en parches de 2×2, generando 512 tokens por paso temporal. Cada bloque es un transformer pre-norm con QK-norm y SwiGLU; la anchura es 192 con 8 capas en la variante de 3,4 M y 96 con 8 capas en la de 1,0 M. La innovación principal es el Geometric Attention Bias heredado de Chessformer: en lugar de un sesgo posicional fijo, se aprenden plantillas indexadas por el offset de latitud y longitud entre tokens, y cada token mezcla esas plantillas a partir de sus propias características. La entrada combina el estado actual, su cambio en las últimas 6 horas, la máscara tierra-mar, la orografía y el ángulo cenital solar; la salida es el incremento de 6 horas de cada canal, de modo que los pronósticos largos se obtienen por rollout autoregresivo.

El entrenamiento usó 1,5 millones de muestras de ERA5 con optimizadores Muon y AdamW, seguido de un ajuste fino por rollout a través de 1, 2 y 3 días de pasos de pronóstico. Las estadísticas de normalización por canal se calcularon sobre el periodo 1979-2017 y se distribuyen en `stats.json`. La ablación del sesgo GAB mostró una mejora de solo el 1-2 % frente a un sesgo aprendido fijo en la variante de 1 M, y no se ha ablacionado en la de 3,4 M.

## Capacidades

- Predicción meteorológica global determinista a 1, 3, 5, 7 y 10 días en pasos de 6 horas.
- Pronóstico de geopotencial en 500 hPa (Z500), temperatura en 850 hPa (T850), temperatura a 2 m (T2m) y viento a 10 m (U10), entre otros canales de entrada.
- Rollout autoregresivo: el modelo se realimenta con sus propias salidas para extender el horizonte.
- Entrada multimodal de variables físicas: niveles de presión, variables de superficie y forzamientos estáticos (orografía, máscara tierra-mar, ángulo solar).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües, de visión ni de audio.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Evaluación comparativa de arquitecturas climáticas: sirve como baseline ligero para medir el efecto de técnicas como el sesgo de atención geométrico frente a transformers con sesgo posicional fijo, dado su bajo coste de entrenamiento (4 horas en un M4 Pro).
- Investigación académica reproducible: al publicarse pesos, configuración y estadísticas bajo MIT, permite reproducir el pipeline completo de entrenamiento y evaluación sobre WeatherBench 2 sin infraestructura de GPU.
- Prototipado en portátiles Apple Silicon: su integración con MLX permite iterar sobre variantes de arquitectura y datos en hardware de consumo, algo inviable con GraphCast o FuXi.
- Docencia y divulgación: un modelo de 3,4 M de parámetros que pronostica la tormenta Ciara a cinco días es un ejemplo didáctico manejable para explicar rollout autoregresivo y evaluación con RMSE ponderado por latitud.
- Benchmark de eficiencia en modelos científicos: útil para estudiar la relación entre tamaño, horizonte de predicción y correlación de anomalías en rejillas gruesas.
- Generación de campos sintéticos de gran escala: puede emplearse para producir trayectorias atmosféricas plausibles en experimentos de asimilación de datos o aumento de datos, siempre con la cautela de su resolución de 5,625°.
- Comparación con sistemas operativos: permite cuantificar la brecha entre un modelo de investigación de 3,4 M y sistemas de producción como GraphCast (113 en Z500 a día 3 frente a 211 de Isobar).

## Benchmarks y rendimiento

Resultados sobre 2020 (732 pronósticos desde 00/12 UTC), verificados contra ERA5 en la rejilla 64×32. RMSE ponderado por latitud (menor es mejor), con correlación de anomalías entre paréntesis.

| Isobar 3,4 M | Día 1 | Día 3 | Día 5 | Día 7 | Día 10 |
|---|---|---|---|---|---|
| Z500 (m²/s²) | 70 (0,996) | 211 (0,964) | 396 (0,870) | 578 (0,716) | 780 (0,464) |
| T850 (K) | 0,71 (0,975) | 1,22 (0,925) | 1,90 (0,812) | 2,60 (0,643) | 3,38 (0,388) |
| T2m (K) | 0,76 (0,947) | 1,17 (0,874) | 1,61 (0,759) | 2,07 (0,601) | 2,63 (0,381) |
| U10 (m/s) | 0,81 (0,971) | 1,56 (0,890) | 2,37 (0,736) | 3,06 (0,544) | 3,73 (0,310) |

| Isobar 1,0 M | Día 1 | Día 3 | Día 5 | Día 7 | Día 10 |
|---|---|---|---|---|---|
| Z500 (m²/s²) | 90 (0,994) | 250 (0,950) | 446 (0,835) | 627 (0,663) | 806 (0,421) |
| T850 (K) | 0,96 (0,954) | 1,51 (0,884) | 2,18 (0,753) | 2,83 (0,576) | 3,51 (0,343) |
| T2m (K) | 0,96 (0,916) | 1,47 (0,804) | 1,94 (0,666) | 2,40 (0,510) | 2,95 (0,318) |
| U10 (m/s) | 1,06 (0,950) | 1,85 (0,843) | 2,64 (0,667) | 3,28 (0,471) | 3,84 (0,264) |

Comparación con baselines publicados (Z500 a día 3, RMSE): Isobar 3,4 M = 211 (evaluado en 2020); ClimaX (~100 M) = 244 y Rasp & Thuerey ResNet (~6 M) = 314 (evaluados en 2017-18). Modelos a resolución completa evaluados en 2020: GraphCast = 113 y FuXi = 114.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para la variante de 3,4 M (unos 13,5 MB de pesos más activaciones y buffers de la rejilla); la variante de 1,0 M ocupa aún menos.
- GPU recomendadas: no requiere GPU dedicada; está diseñado para MLX sobre Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra).
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090) si se porta a PyTorch, aunque no se distribuyen pesos en ese formato.
- Opciones de despliegue: MLX (librería oficial del modelo) y el repositorio GitHub con scripts `prep.py` y `evaluate.py`. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma explícita; el entrenamiento completo (1,5 M de muestras) se completó en unas 4 horas en un M4 Pro, lo que sugiere inferencia por paso en el orden de milisegundos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Z500 día 3 (RMSE) | Año de evaluación | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Isobar 3,4 M | 3,4 M | 5,625° | 211 | 2020 | MIT | Pesos abiertos en HF |
| Isobar 1,0 M | 1,0 M | 5,625° | 250 | 2020 | MIT | Pesos abiertos en HF |
| ClimaX | ~100 M | variable (5,625° en este benchmark) | 244 | 2017-18 | MIT (código) | Pesos y código en GitHub |
| Rasp & Thuerey ResNet | ~6 M | 5,625° | 314 | 2017-18 | no disponible | Código en GitHub |
| GraphCast | ~36 M (operacional) | 0,25° | 113 | 2020 | no disponible | Pesos abiertos con restricciones |
| FuXi | no disponible | 0,25° | 114 | 2020 | no disponible | Pesos abiertos |

La comparación directa con ClimaX y la ResNet está condicionada por el distinto año de evaluación (2020 frente a 2017-18), tal como advierte el propio autor. Frente a GraphCast y FuXi, la brecha es de casi un factor dos en Z500 a día 3, atribuible principalmente a la resolución de la rejilla y al tamaño del modelo.

## Limitaciones y advertencias

- La rejilla es muy gruesa: una celda de 5,625° equivale a unos 600 km, por lo que las tormentas ocupan solo unas pocas celdas. Es un benchmark de investigación, no un sistema de pronóstico local.
- El rango largo es débil: a día 10, los errores de T850, T2m y U10 superan la climatología, por lo que las predicciones más allá de 7 días no son fiables.
- Las condiciones iniciales provienen de ERA5, un reanálisis generado a posteriori, de modo que no es un sistema de predicción en tiempo real.
- El sesgo de atención GAB solo aportó un 1-2 % de mejora frente a un sesgo aprendido fijo en ablaciones con 1 M de parámetros, y no se ha ablacionado en la variante de 3,4 M.
- Los resultados no son directamente comparables con ClimaX ni con Rasp & Thuerey por diferencias en el año de evaluación (2020 frente a 2017-18).
- Requiere macOS sobre Apple Silicon y la librería MLX; no hay pesos en safetensors estándar para PyTorch ni variantes GGUF.
- No se han publicado análisis de sesgos, calibración por regiones ni evaluación en dominios distintos de ERA5.
- La licencia MIT permite uso comercial, pero la ausencia de garantías y la naturaleza de investigación del modelo desaconsejan su uso operativo sin validación adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia de uso comunitario ni de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d3xvn/isobar
- Repositorio GitHub (código, entrenamiento y evaluación): https://github.com/d3xvn/isobar
- WeatherBench 2: https://sites.research.google/weatherbench/
- Paper WeatherBench 2 (arxiv:2308.15560): https://arxiv.org/abs/2308.15560
- Paper ClimaX (arxiv:2301.10343): https://arxiv.org/abs/2301.10343
- Paper Rasp & Thuerey ResNet (arxiv:2008.08626): https://arxiv.org/abs/2008.08626
- Paper Chessformer (arxiv:2605.19091): https://arxiv.org/abs/2605.19091
- ERA5 (Copernicus Climate Change Service / ECMWF): https://doi.org/10.1002/qj.3803
- Librería MLX: https://github.com/ml-explore/mlx
