# alexpospekhov/Kumo-Anomaly-Apple-Silicon-ANE

## Resumen

Kumo-Anomaly-Apple-Silicon-ANE es una conversión nativa para Apple Core AI de nvidia/Kumo-Anomaly, un modelo de difusión para detección de anomalías en series temporales multivariantes. El modelo original, desarrollado por NVIDIA Research, tiene 2,44 millones de parámetros y procesa ventanas de forma 1x40x100 (un canal, 40 pasos temporales, 100 variables). Esta versión, publicada por alexpospekhov, recompila el modelo para ejecutarse íntegramente en el Neural Engine (ANE) de 16 núcleos de los chips Apple Silicon, con un 0 % de uso de GPU.

La relevancia de esta conversión radica en su rendimiento medido: 50,13 ms de mediana por paso del denoisificador en el ANE, lo que supone 2,26 veces más rápido que la GPU de 40 núcleos del M3 Max en FP16 y 2,07 veces más rápido que la misma GPU en FP32. Además, mantiene una fidelidad numérica alta respecto a una referencia FP64 (coseno de 0,999906 y SNR de 37,16 dB en FP16 sobre el ANE), lo que la hace viable para inferencia en dispositivo sin depender de la GPU.

El modelo está pensado para detección de anomalías zero-shot en telemetría de sensores, con un caso validado sobre datos reales de la boya NOAA 42036 durante el huracán Milton, donde la señal de anomalía pasó de una línea base de 0,42 a un pico de 0,8105 en el momento de mínima presión (998,8 hPa). La licencia Apache 2.0 se mantiene respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para series temporales (diff_TSDiffuser), transformer de difusión con proyecciones y normalización; ventana estática 1x40x100 |
| Parametros totales | 2,44 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana fija de 40 pasos temporales x 100 variables (1x40x100); series más largas requieren ventaneo en el host |
| Tipos de cuantizacion | FP16 (ANE y GPU) y FP32 (GPU); no se documentan otras cuantizaciones |
| Idiomas soportados | en (la model card declara inglés; el modelo opera sobre datos numéricos de series temporales) |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquetes compilados Core AI `.h15c.aimodelc`; sin ficheros pickle; variantes FP16 ANE, FP16 GPU y FP32 GPU |

## Arquitectura y entrenamiento

El modelo base es un diff_TSDiffuser: un modelo de difusión que aprende a reconstruir ventanas de series temporales multivariantes y detecta anomalías por el error de reconstrucción o por la divergencia respecto al patrón aprendido. La ventana de entrada es estática, 1x40x100, con un canal y 100 variables a lo largo de 40 pasos temporales. La inferencia utiliza un sampler DPM-Solver++ con 192 pasos secuenciales en el caso de validación documentado.

La conversión a Core AI introduce tres cambios técnicos relevantes. Primero, se precalculan en el host los embeddings de paso de difusión y de estrategia de enmascaramiento (operaciones de tipo float), de modo que el grafo del ANE no contiene operaciones de búsqueda entera (`nn.Embedding`), lo que evitaba el error de carga `AIModelError 1`. Segundo, se preserva el orden exacto de activaciones colocando ReLU después de `norm_after_proj1`, lo que iguala a PyTorch original con 115,19 dB de SNR (1,60e-6 de MAE) en el bundle FP32 de GPU. Tercero, se compila ahead-of-time con coreai-build 3610.5.4 para los objetivos ANE FP16 y Metal GPU FP16/FP32. No se documentan en la información disponible detalles sobre el dataset de entrenamiento original (número de tokens, composición, RLHF/DPO).

## Capacidades

- Detección de anomalías zero-shot en series temporales multivariantes mediante difusión.
- Procesamiento de ventanas de 40 pasos temporales y 100 variables por inferencia.
- Ejecución 100 % en el Neural Engine de Apple Silicon, sin uso de GPU.
- Inferencia en dispositivo (on-device), sin dependencia de servicios en la nube.
- Salida de puntuaciones de anomalía por ventana, comparables contra una línea base.
- Compatibilidad con el runtime Core AI (`coreai.runtime`, `AIModel`, `SpecializationOptions`, `ComputeUnitKind.neural_engine()`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo de lenguaje generativo.
- Capacidades multilingües: no aplica; opera sobre datos numéricos.

## Casos de uso

- Monitorización de telemetría de boyas y sensores oceanográficos: el modelo procesa ventanas de 40 pasos x 100 variables y detecta eventos extremos; el caso documentado sobre la boya NOAA 42036 durante el huracán Milton alcanzó un pico de anomalía de 0,8105 con presión mínima de 998,8 hPa.
- Detección de fallos en sensores industriales: al ejecutarse en el ANE de un Mac, permite inferencia local continua sobre flujos de 100 variables sin enviar datos a la nube, reduciendo latencia y exposición de datos.
- Análisis de series financieras multivariantes: la ventana de 100 variables admite carteras o indicadores múltiples; la detección zero-shot evita entrenar un modelo específico por activo.
- Monitorización de infraestructura IT: métricas de servidores (CPU, memoria, red, latencia) en ventanas de 40 pasos para detectar picos anómalos en el propio portátil del operador.
- Procesamiento en campo con portátiles Apple Silicon: al usar solo el ANE (64 KB de IOAccelerator, 16 KB de swap gráfico), deja la GPU libre para otras tareas y funciona sin conexión.
- Investigación y prototipado de detección de anomalías: los runners y benchmarks del repositorio kumo-apple-silicon permiten comparar variantes ANE/GPU FP16/FP32 contra una referencia FP64 antes de desplegar.
- Validación de calidad de datos en pipelines ETL: ventaneo en el host y paso por el modelo para marcar segmentos anómalos antes de la ingesta.

## Benchmarks y rendimiento

Mediciones en Apple M3 Max (48 GB de memoria unificada, macOS 27.3 RC), 4.000 elementos de salida, verificadas contra un oráculo FP64 IEEE-754 independiente:

| Variante | Tamano (MB) | Mediana por paso (ms) | Coseno FP64 | SNR (dB) |
|---|---:|---:|---:|---:|
| Core AI ANE FP16 | 6,02 | 50,13 | 0,999906 | 37,16 |
| Core AI GPU FP16 | 4,83 | 113,27 | 0,999992 | 48,03 |
| Core AI GPU FP32 | 9,44 | 103,98 | 1,000000 | 115,19 |

La variante ANE compila en una única región fusionada con latencia p10 de 49,86 ms por paso del denoisificador. En telemetría continua de 7 canales de la boya NOAA 42036 durante el huracán Milton, a lo largo de 192 pasos secuenciales de DPM-Solver++, el ANE iguala a PyTorch FP32 con coseno de 0,999999 y SNR de 56,21 dB. La puntuación de anomalía pasó de 0,42 de línea base a 0,8105 el 2024-10-09 a las 22:00 UTC (998,8 hPa, rachas de 25,7 m/s, olas de 4,90 m; pico de olas de 5,48 m una hora después) y volvió a 0,38.

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de series temporales, no de lenguaje.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con Neural Engine de 16 núcleos; validado en M3 Max (chip h15c) con macOS 27.3 o superior.
- Memoria: el paquete ANE FP16 ocupa 6,02 MB; el consumo de memoria unificada es mínimo (64 KB de IOAccelerator, 16 KB de swap gráfico).
- GPU: no se requiere; el modelo usa el 0 % de la GPU. Las variantes GPU FP16 (4,83 MB) y FP32 (9,44 MB) son alternativas.
- ¿Cabe en GPU de consumo? Sí, por tamaño; pero el objetivo principal es el ANE, no una GPU dedicada.
- Despliegue: runtime Core AI (`coreai.runtime`), con `USE_OS_COREAI=1` y coreai-core 1.0.0; descarga vía `hf download` y verificación con `shasum -a 256 -c SHA256SUMS`.
- Latencia: 50,13 ms de mediana por paso del denoisificador en ANE; 113,27 ms en GPU FP16; 103,98 ms en GPU FP32. Con 192 pasos DPM-Solver++ el tiempo total por ventana es del orden de decenas de segundos.
- Throughput: no disponible de forma explícita más allá de la latencia por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Ventana/contexto | Ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kumo-Anomaly-Apple-Silicon-ANE | 2,44 M | 1x40x100 fija | ANE Apple Silicon (FP16) | Apache 2.0 | Hugging Face |
| nvidia/Kumo-Anomaly (base) | 2,44 M | 1x40x100 fija | PyTorch (GPU/CPU) | Apache 2.0 | Hugging Face |
| Otros detectores de anomalías en series temporales | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación principal es contra el modelo base de NVIDIA: misma arquitectura y pesos, pero la conversión Core AI ofrece ejecución en ANE con 2,26x de aceleración frente a GPU FP16 del M3 Max y una fidelidad FP32 de 115,19 dB de SNR en GPU. No se dispone de datos de benchmarks frente a otros detectores de anomalías en la información proporcionada.

## Limitaciones y advertencias

- La forma de entrada es estática (1x40x100); series más largas deben ventanearse en el host, lo que puede perder dependencias de largo plazo.
- Solo se distribuyen paquetes compilados Core AI `.h15c.aimodelc`; no hay pesos en safetensors ni GGUF, lo que limita la portabilidad fuera de Apple Silicon y Core AI.
- Requiere macOS 27.3 o superior, coreai-core 1.0.0 y chip h15c (M3 Max validado); no se documenta compatibilidad con otros chips Apple.
- Las operaciones enteras de embedding en el grafo del ANE provocan `AIModelError 1`; la solución aplicada (precalcular en el host) está integrada en el paquete, pero condiciona futuras modificaciones.
- La variante ANE FP16 tiene menor fidelidad numérica que FP32 (37,16 dB frente a 115,19 dB de SNR); para casos sensibles a precisión conviene usar la variante GPU FP32.
- Riesgo de falsos positivos o negativos en regímenes no vistos: el modelo es zero-shot y su validación documentada se limita a un evento (huracán Milton) sobre una boya concreta.
- Sesgos conocidos: no documentados en la información disponible; al operar sobre datos numéricos, el sesgo relevante sería el de la distribución de entrenamiento original, no detallada.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribución a NVIDIA Corporation y a la conversión.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural, tool calling ni razonamiento; su uso está acotado a series temporales numéricas.

## Enlaces

- Hugging Face: https://huggingface.co/alexpospekhov/Kumo-Anomaly-Apple-Silicon-ANE
- Modelo base: https://huggingface.co/nvidia/Kumo-Anomaly
- Paper (arXiv:2610.12754): https://huggingface.co/papers/2610.12754
- Repositorio de código y scripts: https://github.com/alexpospekhov/kumo-apple-silicon
- Colección HF de ports para Apple Neural Engine: https://huggingface.co/collections/alexpospekhov/nvidia-kumo-on-apple-neural-engine-6b1e41427e2c851c14d978ee
