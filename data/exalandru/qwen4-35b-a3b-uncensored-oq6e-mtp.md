# exalandru/Qwen4-35B-A3B-Uncensored-oQ6e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ6e-mtp es una cuantización de 6 bits del modelo Qwen4 35B A3B, un transformer de mezcla de expertos (MoE) con 35 mil millones de parámetros totales y 3 mil millones activos por token, desarrollado originalmente por el equipo Qwen. Esta versión concreta, publicada por el usuario exalandru, aplica una ablación direccional para eliminar los rechazos del modelo original (variante "uncensored" o "abliterated") y la empaqueta en formato MLX con cuantización mixta oQ6e, orientada a ejecución eficiente en hardware Apple Silicon.

El modelo conserva la torre de visión, la tabla de embeddings n-gram y la cabeza MTP (multi-token prediction) para decodificación especulativa, lo que permite un pipeline image-text-to-text con capacidades multimodales. El contexto declarado alcanza 1 millón de tokens, lo que lo sitúa en la gama de modelos de contexto largo.

La relevancia de esta ficha radica en que combina tres características poco habituales en un mismo artefacto: cuantización agresiva con calibración imatrix, eliminación de rechazos mediante edición de pesos, y soporte de decodificación especulativa con una cabeza MTP actualizada que acelera la inferencia entre un 8 % y un 15 % respecto a la cabeza original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (atención + DeltaNet), torre de visión y cabeza MTP |
| Parámetros totales | 56.823.261.843 (56,82 B, incluyendo tabla n-gram y torre de visión) |
| Parámetros activos | 3 B (aproximado, según nomenclatura A3B del modelo base) |
| Longitud de contexto | 1.000.000 tokens (declarado en la model card) |
| Tipos de cuantización | oQ6e (mixta: 6 bits en expertos enrutados, 8 bits en atención/DeltaNet/shared expert, BF16 en torre de visión y normas); existen variantes oQ4e, oQ5e, oQ8e, oQ4h, oQ5h, oQ6h y oQ8h |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 48,7 GB en disco (45,37 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4 35B A3B emplea una arquitectura MoE con 256 expertos enrutados por capa, combinando mecanismos de atención estándar con capas DeltaNet (atención lineal) y un experto compartido. La versión cuantizada conserva la totalidad de los componentes: 32,21 B de parámetros en expertos enrutados a 6 bits, 2,83 B en atención, DeltaNet, experto compartido y mixers a 8 bits, 0,86 B en la cabeza MTP, 0,45 B en la torre de visión en BF16 y 20,48 B en la tabla de embeddings n-gram a 6 bits. El promedio resultante es de 6,86 bits por peso.

La cuantización fue realizada con oMLX v0.8.6rc1 en formato oQ6e, con calibración imatrix sobre el dataset `oqe_code_multilingual` (1.024 muestras de 512 tokens) y refinamiento Hessiano. La edición de ablación direccional afecta a los escritores residuales de las capas 8 a 33, manteniendo a 8 bits las proyecciones `out_proj` de DeltaNet, `o_proj` de atención y `down_proj` del experto compartido en todas las capas editadas. La cabeza MTP corresponde a la actualización de Qwen del 7 de diciembre de 2026 (revisión `c93e56b8`), distinta de la cabeza original que aún distribuye el release de OpenUncensored. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" activado por defecto, desactivable mediante `reasoning_effort: off` en el chat template.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión conservada en BF16.
- Razonamiento multi-paso y agentes, con soporte de contexto largo de hasta 1 millón de tokens.
- Decodificación especulativa mediante cabeza MTP, con ganancia medida de 1,58x en velocidad de decodificación frente a inferencia sin especulación.
- Capacidades multilingües: no disponible (no se especifican idiomas en la model card).
- Eliminación de rechazos: 0/100 frases de rechazo en el conjunto JBB-Behaviors con thinking desactivado, según la verificación del autor.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo con rechazos eliminados mediante ablación direccional, comparando sus respuestas con las del modelo base en conjuntos como JBB-Behaviors.
- Generación de código en local sobre Apple Silicon: la cuantización oQ6e y el soporte MLX permiten ejecutar un MoE de 35 B en un Mac Studio o MacBook Pro de gama alta, con velocidades de decodificación de 139 tok/s en M3 Ultra según el autor.
- Análisis de documentos largos con imágenes: el contexto de 1 M tokens y la torre de visión permiten procesar informes, contratos o papers con figuras en una sola pasada.
- Asistentes conversacionales multi-turno: la ventana de contexto larga y la decodificación especulativa reducen la latencia en diálogos extensos con historial acumulado.
- Prototipado de pipelines multimodales: al conservar la torre de visión y el formato safetensors MLX, se puede integrar en aplicaciones de captioning, VQA o extracción de información de capturas y diagramas.
- Evaluación de cuantizaciones: las variantes oQ4e, oQ5e, oQ6e y oQ8e permiten comparar el equilibrio entre precisión, tamaño y velocidad en un mismo modelo, útil para seleccionar el punto de operación en producción.
- Generación de contenido sin restricciones en entornos controlados de investigación: el modelo está diseñado para no rechazar peticiones, lo que lo hace adecuado para estudios de robustez y red-teaming, no para despliegues públicos sin moderación externa.

## Benchmarks y rendimiento

La model card incluye datos de velocidad de decodificación en oMLX 0.8.6rc1 sobre un M3 Ultra (petición única, greedy, 3 prompts, promedio sobre 448 tokens, KV cache en 8 bits afín, PLE SSD offload activado):

| Configuración | oQ8e | oQ6e | oQ5e | oQ4e |
|---|---:|---:|---:|---:|
| Sin especulación | 88 | 88 | 87 | 93 |
| MTP, cabeza original | 124 (1,42x) | 129 (1,46x) | 116 (1,33x) | 137 (1,48x) |
| MTP, cabeza actualizada | 143 (1,63x) | 139 (1,58x) | 126 (1,43x) | 152 (1,63x) |

La model card también cita, para el modelo base en BF16, una comparación de rechazos sobre 100 prompts dañinos retenidos: Qwen4 35B A3B presenta 97/99 rechazos (thinking off/on) frente a 2/1 de la variante Uncensored. Los resultados de MMLU del modelo base aparecen truncados en la información disponible y no se reproducen aquí. No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta cuantización concreta.

## Requisitos de hardware

- VRAM/almacenamiento: el repo ocupa 48,7 GB en disco (45,37 GiB); la inferencia requiere cargar los pesos en memoria unificada, por lo que se recomienda al menos 64 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: hardware Apple Silicon (M3 Ultra, M4 Max, M2 Ultra) por el formato MLX; no está pensado para CUDA.
- Cabe en GPU de consumo: no en GPUs NVIDIA de consumo por el formato MLX; en Apple Silicon, sí en configuraciones de 64 GB o superiores.
- Opciones de despliegue: oMLX (requiere Trust Remote Code); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: 139 tok/s en decodificación con MTP en M3 Ultra para oQ6e; 88 tok/s sin especulación. La cabeza MTP actualizada es entre un 8 % y un 15 % más rápida que la original.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ6e-mtp (este) | 56,82 B totales / 3 B activos | 1 M | MLX safetensors, oQ6e | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | 35 B totales / 3 B activos | 1 M | safetensors BF16 | Apache 2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35 B totales / 3 B activos | 1 M | safetensors BF16 | Apache 2.0 | Hugging Face |
| exalandru/Qwen4-35B-A3B-Uncensored-oQ8e-mtp | 56,82 B totales / 3 B activos | 1 M | MLX safetensors, oQ8e | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada, salvo las velocidades de decodificación y los recuentos de rechazos ya citados.

## Limitaciones y advertencias

- El modelo ha sido sometido a ablación direccional para eliminar rechazos; no incorpora salvaguardas de contenido y puede generar material dañino, ilegal o sensible. Requiere moderación externa en cualquier despliegue.
- Riesgo de alucinación inherente al modelo base; la cuantización a 6 bits puede incrementar ligeramente la degradación en tareas de precisión.
- La model card no especifica los idiomas soportados; el rendimiento en castellano no está documentado.
- La licencia Apache 2.0 se hereda del modelo base, pero la edición de ablación y la cuantización son obra del publicador; conviene verificar las condiciones de uso comercial del modelo base y del derivado.
- Requiere Trust Remote Code en oMLX, lo que implica ejecutar código del repositorio; revisar el contenido antes de cargarlo.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a CUDA sin conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del comportamiento en producción.
- La ventana de 1 M tokens es la declarada por el modelo base; el rendimiento efectivo en contextos muy largos no está verificado en esta cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Variante oQ8e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
- Variante oQ5e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Variante oQ4e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Variante oQ8h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Variante oQ6h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Variante oQ5h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Variante oQ4h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Repositorio del cuantizador oMLX: https://github.com/jundot/omlx
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
