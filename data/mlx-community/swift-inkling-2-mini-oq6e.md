# mlx-community/Swift-Inkling-2-Mini-oQ6e

## Resumen

Swift-Inkling-2-Mini-oQ6e es una cuantizacion mixta del modelo Swift-Inkling-2-Mini, publicada por la organizacion mlx-community para su uso con el framework MLX de Apple. El checkpoint empaqueta aproximadamente 26.388 millones de parametros del modelo de lenguaje mas 318 millones de un modulo de vision, lo que situa el total logico en torno a 26.707 millones de parametros. La cuantizacion se ha realizado con la herramienta oQ (oMLX v0.8.5), que asigna precision de forma no uniforme segun la sensibilidad de cada tensor.

El resultado es un checkpoint de 17.9 GB de almacenamiento con un promedio efectivo de 5.352 bits por peso, combinando bloques en NVFP4 de 4 bits, bloques afines de 6 y 8 bits, y una pequena fraccion en BF16 y FP32 que se mantiene sin cuantizar. El tag de arquitectura `inkling2_loop` sugiere una variante con capas recurrentes o de bucle, aunque la model card no detalla la estructura interna.

La relevancia de esta publicacion es practica: permite ejecutar un modelo multimodal de ~26B parametros en hardware Apple Silicon con un peso en disco y en memoria muy inferior al de los pesos originales en BF16 (que rondarian los 53 GB). No obstante, la informacion publicada es escasa: no hay pipeline declarado, ni licencia, ni idiomas, ni datos de entrenamiento o benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tag `inkling2_loop` (detalle interno no disponible) |
| Parametros totales | 26.707.000.000 (26.388B LM + 0.318B vision) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ mixta: NVFP4 grupo 16, affine 6-bit grupo 64, affine 8-bit grupo 64, BF16, FP32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |
| Bits efectivos por peso | 5.352 (promedio del checkpoint) |
| Tamano del repositorio | 17.9 GB (16.640 GiB) |
| Framework | MLX (Apple Silicon) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre el entrenamiento del modelo base: la model card solo documenta el proceso de cuantizacion. El tag `inkling2_loop` apunta a una arquitectura derivada de una familia "Inkling 2", con algun mecanismo de bucle o recurrencia, pero no hay detalle publico sobre numero de capas, dimension oculta, atencion o esquema de entrenamiento (tokens, composicion del dataset, RLHF/DPO).

Lo que si esta documentado es la distribucion de precision de la cuantizacion oQ, que es el rasgo tecnico mas relevante del checkpoint:

| Formato de almacenamiento | Pesos logicos | Porcentaje | Almacenamiento | Bits efectivos |
|---|---|---|---|---|
| NVFP4, grupo 16 | 20.384B | 76.327% | 10.679 GiB | 4.50 |
| Affine 6-bit, grupo 64 | 4.077B | 15.265% | 3.085 GiB | 6.50 |
| Affine 8-bit, grupo 64 | 1.572B | 5.887% | 1.556 GiB | 8.50 |
| BF16 | 0.637B | 2.387% | 1.187 GiB | 16.00 |
| FP32 | 0.036B | 0.133% | 0.133 GiB | 32.00 |
| Total | 26.707B | 100% | 16.640 GiB | 5.352 |

La estrategia es asignar 4 bits al grueso de los pesos (tres cuartas partes) y reservar 6 y 8 bits, junto con BF16 y FP32, para los tensores mas sensibles a la cuantizacion. El modulo de vision (0.318B) ocupa 0.637 GB y el modelo de lenguaje 17.230 GB.

## Capacidades

- Generacion de texto y razonamiento de proposito general, asumiendo el comportamiento tipico de un LLM de ~26B parametros (no verificado con benchmarks publicados).
- Procesamiento de vision: el checkpoint incluye un modulo visual de 318M de parametros, por lo que se espera soporte de entrada de imagenes, aunque no se documenta el detalle.
- Capacidades multilingues: no disponibles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.
- Inferencia en Apple Silicon mediante MLX.

## Casos de uso

- Prototipado local en Mac: ejecutar un modelo multimodal de ~26B parametros en un Mac con Apple Silicon usando MLX, con un checkpoint de 17.9 GB que cabe en memoria unificada de 32 GB o superior.
- Asistentes de escritorio offline: desplegar un asistente que procese texto e imagenes sin conexion, aprovechando el modulo de vision incluido en el checkpoint.
- Investigacion sobre cuantizacion: analizar el impacto de la cuantizacion mixta oQ comparando este checkpoint con el modelo original en BF16 en tareas de razonamiento y generacion.
- Analisis de documentos con imagenes: extraer y resumir informacion de capturas, diagramas o PDFs renderizados, siempre que el modelo base soporte vision de forma efectiva.
- Evaluacion de calidad bajo cuantizacion agresiva: medir la degradacion de un modelo de ~26B cuando el 76% de los pesos se almacena en NVFP4, como referencia para pipelines de despliegue.
- Desarrollo de aplicaciones MLX: integrar el modelo en apps nativas de macOS o iOS mediante la libreria MLX y sus bindings en Python o Swift.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint pesa 16.640 GiB; para inferencia se necesita margen adicional para cache KV y activaciones, por lo que se recomienda un minimo de 32 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M-series Pro, Max y Ultra). No es compatible de forma nativa con CUDA; requiere MLX.
- Cabe en GPU de consumo: si, en Mac con 32 GB o mas de memoria unificada. En GPUs NVIDIA consumer no es desplegable directamente por el formato MLX.
- Opciones de despliegue: MLX y oMLX. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI con este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Inkling-2-Mini-oQ6e | 26.707B | no disponible | safetensors MLX, 5.352 bits/weight | no disponible | Cuantizacion mixta oQ, incluye vision |
| Swift-Inkling-2-Mini (BF16 original) | no disponible | no disponible | safetensors | no disponible | Referencia sin cuantizar; ~53 GB estimados |
| Otros checkpoints mlx-community de ~27B | variable | variable | safetensors MLX | variable | Alternativas genericas de la comunidad MLX; datos concretos no disponibles |

No se dispone de informacion suficiente para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 5.352 bits por peso puede degradar la calidad respecto al modelo original en BF16, especialmente en tareas de razonamiento matematico y codigo.
- El 76% de los pesos esta en NVFP4 (4 bits), lo que es agresivo; conviene validar el comportamiento en la tarea concreta antes de usarlo en produccion.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar el modelo base original.
- Idiomas soportados no disponibles.
- Longitud de contexto no disponible.
- Solo funciona con MLX; no es portable a CUDA, ROCm ni a runtimes como llama.cpp sin conversion adicional.
- Riesgo de alucinacion y sesgos: no documentados, pero inherentes a cualquier LLM.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.
- La model card indica que fue re-cuantizado el 2026-12-06 con oMLX v0.8.5; versiones anteriores deben descartarse.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Swift-Inkling-2-Mini-oQ6e
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
- Framework MLX: no disponible en la informacion proporcionada
- Modelo base Swift-Inkling-2-Mini: no disponible en la informacion proporcionada
