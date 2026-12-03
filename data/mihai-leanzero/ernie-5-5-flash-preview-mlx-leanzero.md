# Mihai-LeanZero/ERNIE-5.5-Flash-Preview-MLX-LeanZero

## Resumen

ERNIE-5.5-Flash-Preview-MLX-LeanZero es una conversión a MLX del modelo ERNIE-5.5-Flash-Preview de Baidu, publicada por el usuario Mihai-LeanZero (LeanZero) para su ejecución sobre Apple Silicon. No se trata de un modelo nuevo ni de una re-cuantización: Baidu ya distribuye los expertos enrutados en MXFP4 y la mayor parte de los pesos restantes en FP8 con escalas de bloque en potencias de dos, y MLX dispone de formatos (`mxfp4` y `mxfp8`) que almacenan exactamente esos valores, por lo que los números de los ficheros son los originales de Baidu en un layout que MLX puede leer.

El modelo base es un mixture-of-experts de 280.000 millones de parámetros totales, con 14.000 millones activos por token, 43 capas, 512 expertos enrutados (top 10) más un experto compartido y una ventana de contexto de 1.048.576 tokens. El repositorio ocupa 155,5 GB (144,83 GiB) distribuidos en 33 ficheros de pesos, e incluye el código del modelo (`ernie5_5_mlx/`, Apache 2.0) para que `mlx` y `mlx-lm` estándar puedan cargarlo sin software adicional.

La relevancia de esta ficha es doble: por un lado, documenta una de las pocas vías prácticas de ejecutar un MoE de 280B en hardware de consumo de gama alta (Mac Studio con 128 GB unidos por Thunderbolt 5); por otro, sirve de referencia sobre los límites actuales de MLX para modelos de esta escala, incluyendo los problemas conocidos de sincronización con `MLX_METAL_FAST_SYNCH`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) tipo transformer, 43 capas, 512 expertos enrutados (top 10) + 1 experto compartido |
| Parametros totales | 279.591.527.903 (~280B) |
| Parametros activos | 14B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados) y MXFP8 (resto de pesos), con escalas de bloque en potencias de dos; etiquetado como 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 ficheros, 155,5 GB / 144,83 GiB), librería `mlx` |
| Modelo base | baidu/ERNIE-5.5-Flash-Preview (revision `ace1100dcde7bf4eb06add6ae11ce4f43a11ddfe`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos: 43 capas, 512 expertos enrutados con top-10 por token y un experto compartido adicional, lo que da 280B parámetros totales con solo 14B activos por token. El contexto alcanza 1.048.576 tokens. Esta ficha no dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esos datos corresponden a la model card original de Baidu, que no forma parte de la información proporcionada.

La innovación técnica relevante en esta conversión es el mapeo directo de los formatos de Baidu a MLX: los expertos enrutados en MXFP4 y el resto en FP8 con escalas de bloque en potencias de dos encajan sin pérdida en los tipos `mxfp4` y `mxfp8` de MLX, de modo que LeanZero no re-cuantiza nada. El repositorio incluye el código del modelo (`ernie5_5_mlx_model.py` y el paquete `ernie5_5_mlx/`) y el código del tokenizer de Baidu (`tokenization_ernie.py`, `encoding_ernie.py`, `decoding_ernie.py`), que se ejecutan con `trust_remote_code=True`. El modelo soporta modo de razonamiento (thinking) con niveles `low`, `medium` y `high`, siendo `high` el valor por defecto de Baidu.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento activable y niveles de esfuerzo (`low`, `medium`, `high`).
- Codificación agéntica: el benchmark Gauntlet 7.2 evalúa tareas de programación con agentes, y el modelo fue puntuado en él.
- Conversaciones multi-turno con contexto muy largo (hasta 1.048.576 tokens).
- Plantilla de chat propia de Baidu, con control de thinking mediante `enable_thinking`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Ejecución local de un MoE de 280B en Apple Silicon: dos Mac Studio M5 Max de 128 GB unidas por Thunderbolt 5 con el backend `jaccl` de MLX permiten servir el modelo con reparto tensorial por capas, sin depender de GPUs NVIDIA ni de servicios en la nube.
- Investigación sobre cuantización MXFP4/MXFP8 en MLX: el repositorio conserva los valores originales de Baidu, por lo que sirve para validar que los formatos de bloque de MLX reproducen fielmente los pesos del modelo base.
- Desarrollo y pruebas de agentes de código: el modelo fue evaluado en Gauntlet 7.2, un benchmark de codificación agéntica, con 102 llamadas al modelo y un tiempo de construcción de 141 min 52 s, lo que lo hace adecuado para pipelines de agentes que requieren muchas llamadas encadenadas.
- Análisis de documentos largos: con 1.048.576 tokens de contexto, puede procesar libros completos, bases de código extensas o expedientes jurídicos en una sola pasada.
- Prototipado de asistentes con razonamiento explícito: los niveles de esfuerzo permiten ajustar el coste computacional entre respuestas rápidas (`low`) y razonamiento profundo (`high`).
- Evaluación comparativa de infraestructuras de inferencia: el repositorio documenta el rendimiento en MLX distribuido, útil para equipos que comparan MLX frente a vLLM o llama.cpp en modelos de gran escala.
- Formación y divulgación técnica: como ejemplo práctico de carga distribuida con `sharded_load` y `mlx.launch`, el código del repositorio sirve de plantilla para otros modelos MoE.

## Benchmarks y rendimiento

| Benchmark | Resultado | Configuración |
|---|---|---|
| Gauntlet 7.2 (LeanZero, codificación agéntica) | 0,6546 | Dos M5 Max Mac Studios (128 GB cada una, Thunderbolt 5), thinking en `high`, 102 llamadas, 141 min 52 s |
| Gauntlet 7.2 (repetición posterior) | 0,5991 | Misma configuración, anotado en la página del run |

La repetición posterior de la misma configuración obtuvo 0,5991, lo que indica una variabilidad no despreciable entre ejecuciones. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/espacio de pesos: 155,5 GB (144,83 GiB) en 33 ficheros safetensors; la GPU debe poder usar esa cantidad más la caché.
- Configuración mínima probada: dos Mac Studio M5 Max de 128 GB unidas por Thunderbolt 5, con reparto tensorial de cada capa entre ambas máquinas mediante el backend `jaccl` (RDMA sobre Thunderbolt 5) y `mlx.launch`.
- Configuración de una sola máquina: requiere un Mac con 256 GB o 512 GB de memoria unificada; el autor no la ha probado por falta de hardware.
- No cabe en ninguna GPU de consumo convencional (RTX 4090, 24 GB) ni en una sola GPU profesional de 80 GB sin cuantización adicional.
- Software: `mlx` 0.32.5, `mlx-lm` 0.32.2, `transformers` 5.24.1, Python 3.12, con `trust_remote_code=True`.
- Advertencia de sincronización: con `MLX_METAL_FAST_SYNCH=1` la decodificación se congeló en las tres ejecuciones del autor; debe dejarse sin definir con `mlx` 0.32.5 (véase ml-explore/mlx#4703).
- Latencia y throughput: no disponibles; el único dato temporal es el tiempo total de construcción del run de Gauntlet 7.2 (141 min 52 s para 102 llamadas).

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-MLX-LeanZero | 280B / 14B | 1.048.576 | Apache 2.0 | Hugging Face, MLX |
| baidu/ERNIE-5.5-Flash-Preview | 280B / 14B | 1.048.576 | no disponible | Hugging Face (pesos originales de Baidu) |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento fiable.

## Limitaciones y advertencias

- No cabe en un solo Mac de 128 GB: la configuración de dos máquinas es obligatoria en ese caso, con la complejidad operativa que implica (hostfile, `mlx.launch`, backend `jaccl`).
- Con el nombre del Hub como ruta, cada Mac descarga los 155,5 GB completos en su propia caché; para compartir una sola copia hay que usar una ruta local idéntica en ambas máquinas.
- `MLX_METAL_FAST_SYNCH=1` provoca congelaciones en decodificación con `mlx` 0.32.5; debe quedar sin definir.
- El motor usado en el run de Gauntlet 7.2 es un fork privado de Rapid-MLX de LeanZero, no público, y su build es anterior al verificado; la reproducibilidad exacta del resultado no está garantizada.
- Variabilidad entre ejecuciones: 0,6546 frente a 0,5991 en la repetición del mismo benchmark.
- Requiere `trust_remote_code=True`, lo que ejecuta código del repositorio (modelo y tokenizer); conviene revisarlo antes de usarlo en producción.
- Sesgos conocidos, riesgo de alucinación y limitaciones idiomáticas: no disponibles en la información proporcionada.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo base es de Baidu y no se detallan restricciones adicionales del autor original.
- El repositorio tiene 312 descargas y 0 likes, y fue creado el 1 de diciembre de 2026; es una conversión reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Mihai-LeanZero/ERNIE-5.5-Flash-Preview-MLX-LeanZero
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- LeanZero: https://leanzero.net
- Página del run de Gauntlet 7.2: https://leanzero.net/agentic-benchmarks/run/brun-2e3a07f8-2487-4945-9619-558c6e675e85
- Leaderboard de Gauntlet: https://leanzero.net/agentic-benchmarks
- Documentación de MLX distribuido: https://ml-explore.github.io/mlx/build/html/usage/distributed.html
- Issue de MLX sobre `MLX_METAL_FAST_SYNCH`: https://github.com/ml-explore/mlx/pull/4703
