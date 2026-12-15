# DeepFind-AI/Kreflux-Reward-9B-MLX-8bit

## Resumen

Kreflux-Reward-9B-MLX-8bit es una cuantización en 8 bits (afín, `group_size=64`) para Apple Silicon MLX del modelo de recompensa Kreflux-Reward-9B de Kreflux AI, publicada por DeepFind-AI. El modelo base tiene 7,94 mil millones de parámetros y una arquitectura híbrida de 24 capas GatedDeltaNet más 8 capas de atención completa, con una ventana de contexto de 262 000 tokens.

El checkpoint no es un modelo generativo: sustituye la cabeza `lm_head` por una cabeza escalar `score.weight` de tipo `Qwen3_5ForSequenceClassification`, de modo que su salida es una puntuación de recompensa para un par (prompt, respuesta). Esto lo hace útil como componente de evaluación y de entrenamiento por refuerzo (RLHF/RLAIF, DPO, filtrado de datos sintéticos) en lugar de para generar texto.

Su relevancia práctica es que permite ejecutar un modelo de recompensa de ~8B en hardware Apple Silicon con un peso cuantizado de aproximadamente 7,85 GB, manteniendo en precisión completa (bfloat16/float32) los parámetros sensibles (`score.weight`, `A_log`, `dt_bias` y `conv1d` de GatedDeltaNet), lo que reduce el impacto de la cuantización en la calidad de la puntuación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer: 24 capas GatedDeltaNet + 8 capas de atención completa (familia Qwen3.5, `qwen3_5_text`) |
| Parametros totales | 7,94 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262 000 tokens |
| Tipos de cuantizacion | MLX 8-bit afín, `group_size=64` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamaño de pesos ≈ 7,85 GB; tamaño del repo 8,5 GB |
| Cabeza de salida | Escalar `score.weight` (`Qwen3_5ForSequenceClassification`), no generativa |
| Libreria | mlx / mlx-lm |
| Modelo base | Kreflux-AI/Kreflux-Reward-9B |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que combina 24 capas GatedDeltaNet (un mecanismo de atención lineal con estado recurrente y compuerta) con 8 capas de atención completa clásica. Esta mezcla permite sostener un contexto de 262 000 tokens con un coste de memoria y cómputo menor que un transformer de atención cuadrática pura, manteniendo la capacidad de recuperación exacta en las capas de atención completa. La cabeza de clasificación es un único escalar (`score.weight`) que produce la puntuación de recompensa para la secuencia de entrada.

En esta versión cuantizada, la conversión a MLX 8-bit afín con `group_size=64` se aplica a las matrices de pesos, pero se preservan en precisión completa (bfloat16/float32) la cabeza de puntuación `score.weight` y los parámetros internos de GatedDeltaNet (`A_log`, `dt_bias`, `conv1d`). El detalle de datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no está disponible en la información proporcionada.

## Capacidades

- Puntuación de recompensa: evalúa pares (prompt, respuesta) y devuelve un score escalar por par.
- Evaluación comparativa de respuestas: ordena respuestas alternativas a una misma instrucción.
- Filtrado de datos: puntúa salidas generadas para descartar muestras de baja calidad.
- Señal de recompensa para RLHF/RLAIF y para entrenamiento con preferencias (DPO y variantes).
- Procesamiento de contexto largo: ventana de 262 000 tokens, útil para puntuar conversaciones o documentos extensos.
- No es un modelo generativo: no produce texto, no soporta tool calling ni function calling, y no tiene modo de razonamiento explícito.
- Capacidades multilingües limitadas al inglés según la model card.
- Ejecución nativa en Apple Silicon mediante MLX, con un script auxiliar `mlx_reward.py` incluido en el repositorio.

## Casos de uso

- Filtrado de datasets sintéticos: puntuar cada par (instrucción, respuesta) generado por un modelo grande y descartar por debajo de un umbral, reduciendo coste frente a una evaluación humana.
- Entrenamiento con preferencias (DPO/RLHF): usar el score como recompensa en pipelines de alineamiento o para construir pares preferidos/descartados a partir de candidatos.
- Evaluación automática de asistentes: comparar dos respuestas candidatas a la misma consulta y seleccionar la mejor en un pipeline de A/B testing de prompts.
- Control de calidad en generación de código: puntuar respuestas a preguntas de programación (como el ejemplo de ordenar una lista en Python de la model card) para detectar salidas incoherentes antes de servirlas.
- Reranking en RAG: puntuar respuestas candidatas generadas a partir de documentos recuperados y elegir la más fiable antes de mostrarla al usuario.
- Investigación en Apple Silicon: ejecutar un reward model de ~8B en un Mac con chip de la serie M para experimentos de alineamiento sin depender de GPU dedicada.
- Detección de respuestas degeneradas: asignar scores bajos a salidas sin relación con la pregunta (por ejemplo, "bananas") para activar reintentos o escalado a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 7,85 GB de pesos en 8-bit MLX, más overhead de activaciones y contexto; con contexto largo el consumo de memoria crece de forma apreciable.
- GPU recomendadas: no aplica GPU CUDA; el checkpoint está en formato MLX y se ejecuta en Apple Silicon (serie M).
- Cabe en hardware de consumo Apple: sí, en equipos con al menos 16 GB de memoria unificada para contextos moderados; para aprovechar los 262 000 tokens de contexto se recomienda 32 GB o más.
- Opciones de despliegue: MLX / mlx-lm con el helper `mlx_reward.py` incluido; no está pensado para vLLM, TGI, llama.cpp ni Ollama en este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DeepFind-AI/Kreflux-Reward-9B-MLX-8bit | 7,94B (base) | 262 000 | MLX 8-bit (safetensors) | Apache 2.0 | Cuantización para Apple Silicon; cabeza de score escalar |
| Kreflux-AI/Kreflux-Reward-9B | 7,94B | 262 000 | safetensors (precisión original) | Apache 2.0 | Modelo base sin cuantizar; requiere más memoria |
| Otros reward models de ~7-9B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Solo inglés: la model card declara `language: en`; el rendimiento en otros idiomas no está garantizado.
- No es generativo: no puede usarse para chat, generación de texto ni tool calling; solo devuelve una puntuación.
- Riesgo de sesgo y de alucinación del modelo base: no hay información sobre composición del dataset de entrenamiento ni sobre mitigaciones aplicadas.
- La cuantización 8-bit introduce una pérdida de precisión respecto al modelo base; aunque se preservan en precisión completa los parámetros sensibles, no se han publicado métricas que cuantifiquen la degradación.
- Restricción de plataforma: el formato MLX solo se ejecuta de forma nativa en Apple Silicon; para CUDA sería necesario usar el modelo base o reconvertir.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribución del modelo base (el repositorio incluye un fichero `NOTICE`).
- El recuento de parámetros y el tamaño de pesos son los indicados por el autor; no se han verificado de forma independiente.
- El modelo tiene muy poca tracción (28 descargas, 2 likes en el momento de la consulta), por lo que no hay validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/DeepFind-AI/Kreflux-Reward-9B-MLX-8bit
- Modelo base: https://huggingface.co/Kreflux-AI/Kreflux-Reward-9B
- Script auxiliar de puntuación: `mlx_reward.py` (incluido en el repositorio de Hugging Face)
- Atribución y licencia: `NOTICE` (incluido en el repositorio de Hugging Face)
