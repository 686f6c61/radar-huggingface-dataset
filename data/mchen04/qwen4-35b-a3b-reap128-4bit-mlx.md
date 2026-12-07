# mchen04/Qwen4-35B-A3B-REAP128-4bit-MLX

## Resumen

Qwen4-35B-A3B-REAP128-4bit-MLX es una edición experimental del modelo Qwen4-35B-A3B de Alibaba Qwen, adaptada para inferencia en Apple Silicon mediante MLX y la librería mlx-vlm. El autor, mchen04, parte del checkpoint oficial y aplica una doble transformación: cuantización a 4 bits con group size 64 y poda de expertos mediante REAP (saliency pruning) que retiene 128 expertos de los originales. El resultado es un checkpoint de 19.367.565.203 parámetros reales en safetensors, con 22,70 GiB en disco y 10,74 GiB de pesos residentes, orientado a equipos con memoria unificada limitada como un Mac mini M4.

El modelo conserva las capacidades de texto e imagen del original, manteniendo la tabla de embeddings n-gram PLE en un almacén externo mmap (`ple-store.json`) que no consume memoria GPU cableada. La arquitectura subyacente es un MoE con atención transformer y capacidades vision-language, aunque la poda agresiva a 128 expertos degrada notablemente el rendimiento, especialmente en tareas de razonamiento y percepción visual.

Es relevante ahora porque demuestra una vía práctica para ejecutar modelos MoE multimodales de gran tamaño en hardware de consumo Apple, a costa de sacrificar fiabilidad. El propio autor lo marca como experimental y no verificado, con fallos documentados en pruebas de razonamiento y visión, por lo que su uso en producción no está recomendado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con vision-language (qwen4_moe) |
| Parametros totales | 19.367.565.203 (checkpoint podado y cuantizado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 64 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con almacén externo mmap `ple-store.json` |
| Tamano en disco | 22,70 GiB |
| Pesos residentes | 10,74 GiB |
| Memoria MLX pico | 13,13 GiB |
| Poda de expertos | REAP128 (128 expertos retenidos) |
| Estado | experimental, no verificado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidades multimodales de texto e imagen, desarrollado por Alibaba Qwen. La edición aquí descrita no entrena el modelo, sino que aplica dos transformaciones sobre el checkpoint oficial (revisión `849378c8db0d4537b7c6731738147378729d8920`): cuantización de pesos a 4 bits con group size 64 y poda de expertos REAP.

La poda REAP utiliza una puntuación basada en la norma de activación de expertos ponderada por el router (`renormalize_router_weights=True`). El conjunto de calibración combina `gsm8k_train`, `wikitext2_train` y `mbpp_train`, con 96 muestras y semilla 42, y retiene 128 expertos de los originales. El manifiesto reproducible se incluye en `reap_manifest.json`. La tabla de embeddings n-gram PLE se mantiene en un almacén externo mmap referenciado desde `text_config.ple_storage`, lo que evita que consuma memoria GPU cableada. No se documentan datos de entrenamiento adicionales, RLHF ni DPO para esta edición.

## Capacidades

- Generación de texto y razonamiento multi-turno, con calidad degradada respecto al modelo base sin podar.
- Comprensión de imágenes (image-text-to-text) mediante mlx-vlm, aunque con errores documentados en la identificación de formas geométricas.
- Capacidad de código y matemáticas heredada del modelo base, mermada por la poda a 128 expertos.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Experimentación en Apple Silicon: probar un MoE multimodal podado en un Mac mini M4 o equipos con memoria unificada de 16-24 GB, aprovechando los 10,74 GiB de pesos residentes y el almacén PLE externo para no agotar la memoria cableada.
- Investigación sobre poda de expertos: comparar el comportamiento de REAP128 frente a REAP192 y las ediciones sin podar usando el manifiesto reproducible y las métricas de la matriz de release.
- Docencia y demostraciones de cuantización MLX: ilustrar cómo la cuantización a 4 bits con group size 64 reduce el tamaño en disco de 105,84 GiB (BF16) a 22,70 GiB manteniendo la estructura MoE.
- Prototipado de pipelines image-text-to-text en local: validar flujos de descripción de imágenes y OCR ligero en entornos sin GPU dedicada, asumiendo las limitaciones de precisión documentadas.
- Benchmarking de memoria MLX: medir el pico de memoria (13,13 GiB) y el comportamiento del mmap PLE en distintos equipos Apple para dimensionar despliegues.
- Evaluación de robustez de modelos podados: reproducir los fallos conocidos (prompt del planeta más grande, fixture de formas) como pruebas de regresión antes de considerar ediciones verificadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta pruebas cualitativas: el modelo falló el prompt de texto sobre el planeta más grande sin cerrar en 256 tokens, y en el fixture visual determinista identificó "blue oval" en lugar de "blue circle", un error compartido por las cinco ediciones podadas con REAP.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 10,74 GiB de pesos residentes y 13,13 GiB de pico MLX, más el almacén PLE en disco vía mmap.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; el autor menciona específicamente Mac mini M4.
- Cabe en GPU de consumo Apple: sí, en equipos con al menos 16 GB de memoria unificada, aunque 24 GB ofrece más margen para el contexto y el almacén PLE.
- GPU NVIDIA: no aplica, el checkpoint es específico de MLX.
- Opciones de despliegue: mlx-vlm sobre MLX; no compatible con vLLM, llama.cpp, Ollama ni TGI al ser un formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Poda | Bits | Memoria pico | Estado | Licencia |
|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-REAP128-4bit-MLX (este) | 19,37 B | no disponible | REAP128 | 4 | 13,13 GiB | experimental | apache-2.0 |
| Qwen4-35B-A3B-REAP192-4bit-MLX | no disponible | no disponible | REAP192 | 4 | 17,32 GiB | verificado | apache-2.0 |
| Qwen4-35B-A3B-4bit-MLX | no disponible | no disponible | sin podar | 4 | 9,70 GiB | verificado | apache-2.0 |
| Qwen4-35B-A3B-BF16-MLX | no disponible | no disponible | sin podar | 16 | 14,03 GiB | verificado | apache-2.0 |

La edición sin podar a 4 bits ofrece un pico de memoria menor (9,70 GiB) y está verificada, por lo que resulta preferible frente a esta variante experimental salvo que se busque específicamente evaluar el efecto de REAP128.

## Limitaciones y advertencias

- Estado experimental y no verificado por el autor: falló el prompt de texto sobre el planeta más grande sin cerrar en 256 tokens.
- Degradación visual documentada: en el fixture determinista identifica "blue oval" en lugar de "blue circle", error compartido por todas las ediciones podadas con REAP.
- Riesgo elevado de alucinación y respuestas incompletas por la poda agresiva a 128 expertos.
- Repetición en decodificación greedy documentada en la edición BF16 (repitió hasta el límite de 256 tokens), lo que sugiere problemas de estabilidad también en variantes derivadas.
- Longitud de contexto e idiomas soportados no documentados en la información disponible.
- Compatibilidad limitada a MLX y Apple Silicon; no desplegable en stacks NVIDIA estándar.
- Licencia apache-2.0 permite uso comercial, pero el estado experimental y los fallos documentados desaconsejan su uso en producción.
- El almacén PLE externo requiere gestionar el fichero `ple-store.json` junto al checkpoint; su ausencia o corrupción rompe la inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-4bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edición BF16 sin podar: https://huggingface.co/mchen04/Qwen4-35B-A3B-BF16-MLX
- Edición 4 bits sin podar: https://huggingface.co/mchen04/Qwen4-35B-A3B-4bit-MLX
- Edición 6 bits sin podar: https://huggingface.co/mchen04/Qwen4-35B-A3B-6bit-MLX
- Edición 8 bits sin podar: https://huggingface.co/mchen04/Qwen4-35B-A3B-8bit-MLX
- Edición REAP192 4 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-4bit-MLX
- Edición REAP192 6 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-6bit-MLX
- Edición REAP192 8 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-8bit-MLX
- Edición REAP128 6 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-6bit-MLX
- Librería mlx-vlm: no disponible en la información proporcionada
- Paper de REAP: no disponible en la información proporcionada
