# gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-science-1.00ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-science-1.00ep es un modelo de recompensa (reward model) de tipo Bradley-Terry discriminativo, obtenido mediante fine-tuning del modelo base Skywork/Skywork-Reward-V2-Llama-3.1-8B sobre el subconjunto `science` del dataset ChuGyouk/RubricHub-RM-Distill-v2-dedup. Lo publica el usuario gyouk en Hugging Face y su proposito es puntuar respuestas de modelos de lenguaje para tareas de alineacion, filtrado de datos y evaluacion automatica, especialmente en dominios cientificos.

El modelo parte de la arquitectura Llama 3.1 de 8B (7.504.928.768 parametros reales en safetensors) y anade una cabeza de puntuacion (`score`) que produce un escalar por par prompt-respuesta, siguiendo el esquema Bradley-Terry. Se entrena con una unica epoca (checkpoint `1.00ep`, step 738) sobre secuencias de hasta 16.384 tokens, lo que lo hace util para evaluar respuestas largas y razonamientos extensos.

Es relevante ahora porque los reward models se han convertido en pieza clave de los pipelines de RLHF, RLAIF y filtrado de datos sinteticos, y esta variante se especializa en contenido cientifico, un dominio donde los jueces genericos suelen fallar. No obstante, se trata de un checkpoint de investigacion con cero descargas y sin licencia declarada, por lo que su uso en produccion requiere cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con cabeza de clasificacion de 1 etiqueta (reward model Bradley-Terry) |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (max_length de entrenamiento, truncacion por la derecha) |
| Tipos de cuantizacion | pesos guardados en FP32; entrenamiento en BF16 con pesos maestros FP32; cuantizacion posterior no documentada |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only basado en Llama 3.1 de 8B, reutilizado como reward model discriminativo: en lugar de generar texto, aplica una cabeza lineal `score` sobre la representacion y devuelve un unico valor escalar que representa la preferencia. El entrenamiento sigue el esquema Bradley-Terry, con la perdida calculada en FP32 estricto sobre la cabeza y el backbone en BF16, con pesos maestros en FP32.

El fine-tuning se realizo sobre el subconjunto `science` del dataset ChuGyouk/RubricHub-RM-Distill-v2-dedup, con FSDP2, `max_length=16384` (truncacion por la derecha), `global_batch_size=64`, `lr=5e-7`, `weight_decay=1e-3`, scheduler coseno con `warmup=0.05` y una sola epoca (step 738). Los pesos se guardan en FP32 completo, incluida la cabeza `score.weight`, lo que explica el tamano del repositorio (30 GB) para un modelo de 7,5B parametros.

## Capacidades

- Puntuacion de pares prompt-respuesta mediante un escalar de recompensa (salida de clasificacion con `num_labels=1`).
- Evaluacion de calidad y preferencia de respuestas en dominios cientificos, gracias al subconjunto `science` usado en el fine-tuning.
- Manejo de contextos largos de hasta 16.384 tokens, adecuado para respuestas con razonamientos extensos.
- Compatible con `AutoModelForSequenceClassification` y `AutoTokenizer` de transformers.
- Soporte de Flash Attention 2 (`attn_implementation="flash_attention_2"`).
- Inferencia mixta BF16 backbone + FP32 score head para preservar la precision de la recompensa.
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-step por si mismo.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Filtrado de datos sinteticos en dominios cientificos: puntuar pares pregunta-respuesta generados por un LLM y descartar los de menor recompensa antes de incorporarlos a un corpus de entrenamiento.
- RLHF y RLAIF: usar el escalar de recompensa como senal en pipelines de optimizacion de politicas, especialmente cuando el dominio objetivo es ciencia o ingenieria.
- Evaluacion automatica de asistentes cientificos: comparar dos respuestas candidatas a una misma consulta y seleccionar la preferida segun la puntuacion Bradley-Terry.
- Best-of-N sampling: generar varias respuestas con un modelo generativo y reordenarlas con este reward model para quedarse con la mejor, aprovechando su ventana de 16.384 tokens.
- Construccion de datasets de preferencias: anotar pares de respuestas con etiquetas de preferencia derivadas de las puntuaciones para entrenar modelos de recompensa o de politica.
- Investigacion en alineacion: analizar como varian las preferencias del modelo en funcion de la longitud, el estilo o el contenido cientifico de las respuestas.
- Control de calidad en pipelines de RAG cientifico: puntuar respuestas generadas a partir de documentos tecnicos y descartar las que reciben baja recompensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP32: en torno a 30 GB solo para pesos, mas activaciones y cache KV; requiere GPU de 40 GB o superior (A100 40/80 GB, H100).
- VRAM estimada en BF16: aproximadamente 15 GB para pesos, viable en GPUs de 24 GB (RTX 3090, RTX 4090, A10G, L4 con cuantizacion adicional).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8 GB; en 4 bits, en torno a 5 GB, aunque la cuantizacion puede degradar la precision del score.
- GPUs recomendadas: A100 80 GB o H100 para FP32 completo con contexto largo; RTX 4090 o A100 40 GB para BF16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con backbone en BF16 y score head en FP32; en GPUs de 16 GB requeriria cuantizacion.
- Opciones de despliegue: transformers (referencia oficial), vLLM con soporte de reward models, Text Generation Inference (tag `text-embeddings-inference` y `endpoints_compatible` en el repo), y llama.cpp/Ollama solo si se convierte a GGUF (no documentado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-science-1.00ep | 7,5B | 16.384 | Reward model Bradley-Terry | no disponible | Hugging Face (0 descargas) |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (base) | 7,5B | no disponible | Reward model Bradley-Terry | no disponible | Hugging Face |
| Reward models Llama-3.1-8B de la familia Skywork-Reward-V2 | 7,5B | no disponible | Reward model | no disponible | Hugging Face |

La comparativa se limita a la familia de origen porque no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion con cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion externa.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que contactar con el autor o consultar la licencia del modelo base Skywork.
- Idiomas soportados no documentados: el comportamiento multilingue es incierto.
- Especializado en el subconjunto `science`: puede tener sesgo hacia respuestas con estilo o terminologia cientifica y penalizar respuestas correctas en otros dominios.
- Entrenado solo 1 epoca sobre un dataset destilado: riesgo de sobreajuste al estilo del profesor usado en la destilacion.
- Riesgo de recompensa inflada (reward hacking) si se usa como senal de RL sin regularizacion.
- Pesos en FP32 (30 GB): el despliegue en GPUs de consumo exige conversion a BF16 o cuantizacion, lo que puede alterar la precision del score.
- No es un modelo generativo: no debe usarse para producir texto, codigo ni respuestas.
- Sin benchmarks publicados: no se puede comparar su rendimiento con otros reward models de forma objetiva.
- Fecha de creacion en el repositorio (2026-12-10) y ausencia de documentacion adicional limitan la trazabilidad del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-science-1.00ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/RubricHub-RM-Distill-v2-dedup
- Repositorio de Skywork-Reward-V2 (familia): https://huggingface.co/Skywork
