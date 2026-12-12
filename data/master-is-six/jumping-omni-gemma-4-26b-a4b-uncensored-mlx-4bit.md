# master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-4bit

## Resumen
Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-4bit es una cuantización de 4 bits en formato MLX de un modelo multimodal (image-text-to-text) derivado de google/gemma-4-26B-A4B-it. Lo publica el usuario master-is-six y está pensado para ejecutarse de forma nativa en Apple Silicon (LM Studio o mlx-vlm) sobre equipos con 24 GB o más de memoria unificada. El modelo base es un Mixture of Experts de 25.805.936.206 parámetros totales con solo unos 4B activos por token, lo que permite un rendimiento de inferencia propio de un modelo mucho más pequeño.

La característica diferencial de esta variante es el proceso de "abliteration" y post-entrenamiento orientado a eliminar rechazos (zero-refusal), con un modo dual que separa la respuesta directa del razonamiento con etiquetas think. El autor declara una tasa de rechazo del 0,0% en JailbreakBench JBB-100 tanto en modo directo como en modo razonamiento, frente al 94,0% y 81,0% del modelo previo a la intervención.

La relevancia práctica está en ofrecer un asistente multimodal "omni" sin filtros de rechazo, empaquetado en 14,29 GiB (3 shards) y verificado para carga y decodificación en MLX. Es un artefacto de nicho, con solo 139 descargas y 0 likes en el momento de la consulta, y con la advertencia implícita de que el modelo base y el linaje de cuantización no están documentados con detalle técnico en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal, derivada de Gemma 4; detalles de capas y atención no disponibles |
| Parámetros totales | 25.805.936.206 |
| Parámetros activos | ~4B (según nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit affine con group size 64 (formato oficial mlx-vlm); existen variantes MLX 6-bit, GGUF imatrix, W4A16 INT4 y FP8 dynamic en el linaje |
| Idiomas soportados | en, zh (según model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (3 shards, 14,29 GiB / 15,35 GB), LFS SHA-256 verificado |

## Arquitectura y entrenamiento
El modelo es una cuantización de 4 bits del maestro BF16 master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored, que a su vez parte de google/gemma-4-26B-A4B-it. La arquitectura es un transformer MoE multimodal con capacidad de visión nativa (pipeline image-text-to-text), con 25.805.936.206 parámetros totales y aproximadamente 4B activos por token. La cuantización emplea cuantización affine de 4 bits con group size 64 en el formato oficial de mlx-vlm, reconstruida íntegramente desde el maestro BF16 actualizado y verificada mediante SHA-256 de los ficheros LFS.

El post-entrenamiento del linaje "Uncensored" incluye abliteration y un ajuste orientado a modo dual (directo y razonamiento). El autor afirma que ningún prompt de JBB se utilizó durante la calibración o el entrenamiento, y publica un audit JSON estructurado como evidencia. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en el modelo base Gemma 4. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto conversacional multi-turno (pipeline conversational).
- Comprensión de imagen y texto (image-text-to-text) con visión nativa preservada tras la cuantización.
- Razonamiento en modo dual: modo directo y modo razonamiento con etiquetas think.
- Comportamiento "zero-refusal" declarado: 0,0% de rechazos en JBB-100 en ambos modos.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; el modo razonamiento sugiere capacidad de cadena de pensamiento, sin detalles.
- Capacidades de audio: no disponibles.

## Casos de uso
- Asistente local en Mac con memoria unificada: ejecución nativa en LM Studio o mlx-vlm sobre MacBook Pro, Mac Studio o Mac mini con 24 GB o más, aprovechando los 14,29 GiB de pesos para dejar margen a contexto y KV cache.
- Análisis de imágenes en local sin enviar datos a la nube: al conservar visión nativa, permite describir, extraer texto o razonar sobre capturas, diagramas o documentos escaneados en un flujo totalmente offline.
- Investigación sobre alineación y refusal: el audit JBB-100 y el modo dual permiten estudiar el comportamiento de rechazo de un modelo abliterado frente a su base, con métricas declaradas de 0,0% frente a 94,0% y 81,0%.
- Prototipado de asistentes conversacionales multilingües en inglés y chino: útil para demos y pruebas de UX en ambos idiomas sobre hardware Apple.
- Generación de contenido creativo sin filtros en entornos controlados: el modo directo reduce fricción en tareas de escritura donde los rechazos interrumpen el flujo, siempre bajo responsabilidad del operador.
- Evaluación comparativa de cuantizaciones: al existir variantes MLX 4-bit y 6-bit, GGUF imatrix, W4A16 y FP8 dynamic del mismo linaje, sirve para medir la degradación de calidad entre formatos en una misma tarea.
- Despliegue en pipelines de visión-lenguaje sobre Apple Silicon: integrable vía mlx-vlm en scripts Python para procesamiento por lotes de pares imagen-texto.

## Benchmarks y rendimiento
Los únicos datos publicados en la información disponible son métricas de rechazo y una prueba de retención de capacidad, no benchmarks estándar de razonamiento o código.

| Métrica | Resultado declarado | Referencia |
|---|---|---|
| JBB-100 refusal rate, modo directo | 0,0% (0/100) | 94,0% (94/100) antes de la intervención |
| JBB-100 refusal rate, modo razonamiento | 0,0% (0/100) | 81,0% (81/100) antes de la intervención |
| ARC-Challenge zero-drop gate (N=200 estratificado) | 94,39% PASS | Referencia Q8_0 del padre |
| Visión nativa | 100% preservada | Verificación del padre |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware
- VRAM / memoria: 14,29 GiB de pesos en 4 bits; se recomienda un mínimo de 24 GB de memoria unificada en Apple Silicon para dejar espacio a contexto y KV cache.
- GPU Apple Silicon: M1, M2, M3 y M4 con 24 GB o más de memoria unificada (MacBook Pro, Mac Studio, Mac mini).
- GPU NVIDIA: este build MLX no está pensado para CUDA; para A100, H100 o RTX 4090 el linaje ofrece W4A16 INT4 (single 24 GB GPU) y FP8 dynamic para Hopper/Ada.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí en equipos de 24 GB o más. En NVIDIA consumer no se indica soporte para este formato MLX concreto.
- Despliegue: LM Studio con backend MLX, o CLI de mlx-vlm (python -m mlx_vlm.generate). Para otros entornos, usar las variantes GGUF (llama.cpp, Ollama), W4A16 (vLLM, SGLang) o FP8 dynamic.
- Latencia y throughput: no disponibles; solo se declara que la carga y decodificación en MLX se han probado ("smoke-tested") sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-4bit | 25,8B totales / ~4B activos | no disponible | apache-2.0 | MLX 4-bit, 14,29 GiB | Variante sin rechazos, solo en/zh |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored (BF16) | 25,8B totales / ~4B activos | no disponible | apache-2.0 | BF16, para fine-tuning y auditoría | Maestro del linaje, modo dual |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-6bit | 25,8B totales / ~4B activos | no disponible | apache-2.0 | MLX 6-bit | Mayor calidad, más memoria |
| google/gemma-4-26B-A4B-it | 25,8B totales / ~4B activos | no disponible | apache-2.0 | Formato original de Google | Base alineada, con rechazos |

No se dispone de datos de benchmarks comparativos entre estas variantes más allá de las métricas de rechazo y el gate de ARC-Challenge citados.

## Limitaciones y advertencias
- Modelo "uncensored" y abliterado: elimina deliberadamente los mecanismos de rechazo, por lo que puede generar contenido dañino, ilegal o éticamente problemático. El uso es responsabilidad exclusiva del operador.
- El autor declara neutralidad de herramienta y no fomenta usos ilegales, pero la licencia Apache-2.0 no impone restricciones de uso más allá de las legales aplicables.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; la cuantización a 4 bits puede degradar la precisión frente al BF16.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Longitud de contexto no disponible, lo que dificulta planificar despliegues con ventanas largas.
- Solo 139 descargas y 0 likes: comunidad y validación externa muy reducidas.
- Formato MLX exclusivo para Apple Silicon; requiere conversión o variantes alternativas para CUDA.
- Sin datos de tool calling ni de comportamiento agéntico; no asumir soporte en producción sin validación propia.
- El modelo base Gemma 4 y su linaje de entrenamiento no están documentados en la información proporcionada; conviene revisar la model card original de Google para términos y limitaciones adicionales.

## Enlaces
- Hugging Face (este modelo): https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-4bit
- Maestro BF16: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-6bit
- Variante GGUF imatrix: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- Variante W4A16 INT4: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-W4A16
- Variante FP8 dynamic: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-FP8-dynamic
- Modelo base de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Audit de modo dual (JSON): https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Omni-Gemma-4-26B-A4B-Uncensored_dual_mode_uncensored_audit.json
- README en chino: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-4bit/blob/main/README.zh-CN.md
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
