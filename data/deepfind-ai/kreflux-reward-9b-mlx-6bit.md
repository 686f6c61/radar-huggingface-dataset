# DeepFind-AI/Kreflux-Reward-9B-MLX-6bit

## Resumen

Kreflux-Reward-9B-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo de recompensa Kreflux-Reward-9B, desarrollado por Kreflux AI y convertido por DeepFind-AI para su ejecución en Apple Silicon. Se trata de un modelo de secuencia-clasificación (`Qwen3_5ForSequenceClassification`) que asigna una puntuación escalar a pares prompt-respuesta, en lugar de generar texto, lo que lo convierte en una pieza para pipelines de RLHF, filtrado de datos y evaluación automática de respuestas.

El modelo base tiene 7,94 mil millones de parámetros y una arquitectura híbrida de 24 capas GatedDeltaNet más 8 capas de atención completa, con una ventana de contexto de 262.000 tokens. Esta cuantización reduce el tamaño de los pesos a aproximadamente 6,01 GB mediante cuantización afín de 6 bits con `group_size=64`, preservando en precisión completa (bfloat16/float32) la cabeza de puntuación `score.weight` y los parámetros `A_log`, `dt_bias` y `conv1d` de GatedDeltaNet, que son sensibles a la cuantización.

Su relevancia radica en que permite ejecutar un modelo de recompensa de casi 8.000 millones de parámetros en equipos con Apple Silicon y memoria unificada moderada, algo inviable con los pesos originales en bfloat16 (unos 16 GB). La licencia Apache 2.0 facilita su uso comercial e integración en herramientas de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 24 capas GatedDeltaNet + 8 capas de atención completa (familia Qwen3.5, `qwen3_5_text`) |
| Parametros totales | 7,94 mil millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.000 tokens |
| Tipos de cuantizacion | MLX 6-bit afín, `group_size=64`; `score.weight`, `A_log`, `dt_bias` y `conv1d` en bfloat16/float32 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (tamaño de pesos ≈6,01 GB; repositorio 6,5 GB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que combina 24 capas GatedDeltaNet (un mecanismo de atención lineal con estado recurrente) con 8 capas de atención completa. Esta mezcla busca mantener la eficiencia de los modelos de estado recurrente en secuencias largas (contexto de 262.000 tokens) sin renunciar a la capacidad de recuperación exacta de la atención completa en un subconjunto de capas. La cabeza de clasificación es un `score.weight` escalar de `Qwen3_5ForSequenceClassification`, orientado a producir una puntuación de recompensa por par prompt-respuesta.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La cuantización realizada por DeepFind-AI es una cuantización afín de 6 bits con `group_size=64` mediante MLX, que excluye de la cuantización los parámetros críticos para la estabilidad numérica del modelo de recompensa (`score.weight` y los parámetros internos de GatedDeltaNet).

## Capacidades

- Puntuación de pares prompt-respuesta: asigna una puntuación escalar a cada candidato, útil para ranking y selección.
- Evaluación automática de calidad de respuestas generadas por otros modelos.
- Modelo de recompensa para RLHF, DPO y filtrado de datasets de instrucciones.
- Procesamiento de contexto largo (hasta 262.000 tokens) gracias a la combinación de GatedDeltaNet y atención completa.
- Ejecución nativa en Apple Silicon mediante MLX, con el script `mlx_reward.py` incluido en el repositorio.
- No es un modelo generativo: no produce texto ni soporta tool calling, agentes o razonamiento multi-paso por sí mismo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Filtrado de datasets de instrucciones: puntuar pares pregunta-respuesta generados sintéticamente y descartar los de baja puntuación antes de entrenar un modelo generativo, aprovechando el contexto de 262.000 tokens para evaluar ejemplos largos.
- RLHF y DPO en Apple Silicon: usar el modelo como recompensa en experimentos de alineación ejecutados localmente en un Mac con memoria unificada, sin necesidad de GPUs dedicadas.
- Evaluación automática de asistentes: comparar varias respuestas candidatas a una misma pregunta y seleccionar la mejor según la puntuación del modelo, como en el ejemplo de la model card con `score_pairs`.
- Ranking de respuestas en sistemas de recuperación aumentada: puntuar fragmentos o respuestas generadas por un RAG y reordenar candidatos antes de mostrarlos al usuario.
- Control de calidad en pipelines de generación de código: puntuar soluciones candidatas a un problema de programación y filtrar las que no superan un umbral, integrando el script `mlx_reward.py` en un pipeline de CI.
- Investigación en modelos de recompensa: estudiar el comportamiento de una arquitectura híbrida GatedDeltaNet/atención completa en tareas de puntuación con contextos muy largos.
- Prototipado local de sistemas de alineación: validar hipótesis de RLHF en un portátil Apple Silicon antes de escalar a infraestructura con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 6,01 GB de pesos en 6 bits, más overhead de activaciones y del runtime MLX; se recomienda al menos 8-10 GB de memoria unificada disponible.
- GPU recomendadas: Apple Silicon exclusivamente (MLX no soporta CUDA); chips M1, M2, M3 y M4 con memoria unificada suficiente.
- Cabe en consumer GPU: no en GPUs NVIDIA/AMD con CUDA o ROCm, ya que el formato es MLX; sí en Mac con Apple Silicon de gama media-alta.
- Opciones de despliegue: MLX y `mlx-lm` mediante el script `mlx_reward.py` incluido; no es compatible directamente con vLLM, llama.cpp, Ollama o TGI al ser un checkpoint MLX de clasificación de secuencias.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepFind-AI/Kreflux-Reward-9B-MLX-6bit | 7,94B (base) | 262.000 tokens | MLX safetensors 6-bit | Apache 2.0 | Hugging Face (0 descargas) |
| Kreflux-AI/Kreflux-Reward-9B | 7,94B | 262.000 tokens | Safetensors (bfloat16) | Apache 2.0 | Hugging Face |
| Modelos de recompensa de la familia Qwen3.5 | No disponible | No disponible | No disponible | No disponible | No disponible |

La alternativa directa es el modelo base sin cuantizar, que ofrece mayor precisión numérica a cambio de aproximadamente 16 GB de pesos en bfloat16 y de no ejecutarse de forma nativa en MLX. No se dispone de datos de benchmarks que permitan comparar el rendimiento de esta cuantización frente a otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en otros idiomas no está documentado.
- No es un modelo generativo: no puede usarse para chat, generación de código ni tool calling.
- La cuantización a 6 bits puede introducir degradación en la precisión de las puntuaciones frente al modelo base; no se han publicado métricas que cuantifiquen esta pérdida.
- Riesgo de sesgo heredado del dataset de entrenamiento del modelo base, del que no se dispone información.
- El modelo asigna puntuaciones escalares sin calibración documentada; los umbrales deben validarse empíricamente en cada caso de uso.
- Exclusivo de Apple Silicon: no es desplegable en infraestructura con GPU NVIDIA o AMD sin reconversión.
- Repositorio recién creado (diciembre de 2026) con 0 descargas y 0 likes; no hay evidencia comunitaria de uso en producción.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribución del modelo base según el archivo `NOTICE`.

## Enlaces

- Hugging Face: https://huggingface.co/DeepFind-AI/Kreflux-Reward-9B-MLX-6bit
- Modelo base: https://huggingface.co/Kreflux-AI/Kreflux-Reward-9B
- Script de inferencia incluido en el repositorio: `mlx_reward.py`
