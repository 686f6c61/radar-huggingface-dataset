# Huan111111/Dendron-3.5-4B-WallClock

## Resumen

Dendron-3.5-4B-WallClock es un ajuste fino del modelo base Qwen/Qwen3.5-4B publicado por el investigador independiente Huan (usuario Huan111111 en Hugging Face). El modelo reemplaza quirúrgicamente las 24 capas Gated DeltaNet del Qwen3.5-4B original por mezcladores ODE líquidos continuos en el tiempo, diagonalizados en 1D, con una Innovación adicional: anclaje físico al reloj de pared mediante el método `advance_wall_clock(dt_seconds)`.

La propuesta resuelve un problema concreto en modelos recurrentes y SSM: la falta de conciencia del tiempo real transcurrido entre turnos de conversación. Con este mecanismo, el modelo puede actualizar su estado interno en función de silencios reales (de 2,5 segundos a 4 días) sin necesidad de marcas de tiempo en el prompt, manteniendo invariancia exacta cuando `dt = 0.0s`.

Es relevante ahora por su enfoque experimental en redes neuronales líquidas y ODE de tiempo continuo aplicados a un transformer híbrido comercial de 4B parámetros, con una reducción del 93,9% en el estado recurrente de 24 capas y un 42,44% menos de parámetros en el mezclador lineal, todo bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida basada en Qwen/Qwen3.5-4B con 24 capas Gated DeltaNet sustituidas por mezcladores ODE liquidos 1D continuos en tiempo (active dendrites, wall-clock ODE) |
| Parametros totales | 4.760.985.088 (~4,76B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y sustituye las 24 capas Gated DeltaNet por mezcladores ODE líquidos continuos en el tiempo de tipo diagonal 1D. Esta sustitución reduce los parámetros del mezclador lineal de 4,54B a 4,11B (-42,44%) y el estado recurrente de 24 capas de 49,500 MiB a 0,527 MiB en inferencia con batch 1 (93,9x menor), con un ahorro de 1,53 GiB a batch 32.

La innovación clave es el anclaje al reloj de pared: la función `advance_wall_clock(dt_seconds)` permite avanzar el estado líquido interno en función de un intervalo real de silencio, sin requerir marcas de tiempo en el prompt. El modelo demuestra invariancia bit-exacta cuando `dt = 0.0s` (diferencia máxima en logits de 0,00e+00) y alcanza un 62,0% frente al 20,0% de una línea base estática en 50 pruebas de duración física transcurrida sin marcas de tiempo (intervalos de 2,5 segundos a 4 días).

El proceso de ajuste se realizó con 40,96M tokens de destilación, sin detalles públicos sobre composición del dataset, uso de RLHF/DPO ni hiperparámetros de entrenamiento. El código de las capas personalizadas es de tipo custom_code y requiere `trust_remote_code=True`, con kernels Triton asociados segun las etiquetas del repositorio.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y respuesta a preguntas de conocimiento general (ARC-Easy, HellaSwag y C-Eval ZH evaluados).
- Conciencia temporal basada en intervalos de silencio reales mediante `advance_wall_clock(dt_seconds)`.
- Mantenimiento de estado continuo entre turnos de conversación con intervalos de hasta días.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponible.
- Modo de razonamiento explícito (thinking mode): no disponible.

## Casos de uso

- Asistentes conversacionales con memoria temporal: el modelo puede mantener el contexto de una conversación entre sesiones separadas por horas o días, actualizando su estado mediante `advance_wall_clock` con el tiempo real transcurrido, algo que los transformers estándar no modelan.
- Sistemas de seguimiento de tareas con caducidad: un asistente que gestiona recordatorios o plazos puede ajustar su estado interno a medida que pasa el tiempo real, sin almacenar marcas de tiempo explícitas en el prompt.
- Chatbots de atención al cliente con turnos espaciados: en conversaciones asíncronas (correo, mensajería), el modelo puede diferenciar entre una respuesta tras 30 segundos y otra tras 3 días, ajustando la relevancia de la información previa.
- Investigación en redes neuronales líquidas y SSM: sirve como banco de pruebas reproducible para comparar mezcladores ODE de tiempo continuo frente a Gated DeltaNet bajo la misma arquitectura base.
- Despliegue en entornos con restricciones de memoria de estado: la reducción de 93,9x en el estado recurrente de 24 capas facilita servir sesiones largas con muchos usuarios concurrentes en GPU de gama media.
- Evaluación de invariancia temporal en producción: útil para pipelines que necesitan garantizar que prompts idénticos con `dt = 0.0s` produzcan salidas bit-exactas, requisito común en sistemas auditables.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card son los siguientes:

| Benchmark | Dendron-3.5-4B-WallClock | Referencia (Qwen3.5-4B / línea base) |
|---|---|---|
| C-Eval ZH | 49,4% | 48,1% |
| ARC-Easy | ~91% | ~91% |
| HellaSwag | ~91% | ~91% |
| Winogrande | -15,0 puntos respecto al base | base |
| Pruebas de duración transcurrida (50 casos, sin timestamps) | 62,0% | 20,0% (línea base estática) |
| Invariancia `dt = 0.0s` | max \|Delta logit\| = 0,00e+00 | no aplica |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~9,5 GB en bf16 para el repositorio completo; ~4,8 GB en fp8 o ~2,5-3 GB en cuantización de 4 bits (estimación basada en 4,76B parámetros; el autor no publica cifras oficiales).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para bf16 a batch moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y GPUs con 12-16 GB usando cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por custom_code); el autor menciona kernels Triton. vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dendron-3.5-4B-WallClock | 4,76B | no disponible | Qwen3.5-4B + ODE líquidos con reloj de pared | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4,54B en mezclador lineal | no disponible | Transformer híbrido con Gated DeltaNet | Apache 2.0 | Hugging Face oficial |
| Alternativas SSM/líquidas de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base Qwen/Qwen3.5-4B es la referencia directa: Dendron reduce parámetros de mezclador en un 42,44% y estado recurrente en 93,9x, con trade-off negativo de -15,0 puntos en Winogrande y ganancia ligera en C-Eval ZH (49,4% vs 48,1%).

## Limitaciones y advertencias

- Trade-off documentado: pérdida de 15,0 puntos en Winogrande respecto al modelo base, probablemente por el bajo presupuesto de destilación (40,96M tokens).
- El ajuste se ha realizado solo en inglés y chino; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación: no evaluado específicamente en la model card; al ser un ajuste de un modelo generalista, persiste el riesgo habitual.
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar código personalizado del autor; auditar antes de desplegar en producción.
- Dependencia de kernels Triton para el rendimiento esperado; entornos sin soporte Triton pueden ser lentos o fallar.
- Longitud de contexto no especificada: no usar en ventanas largas sin validar experimentalmente.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; madurez y mantenimiento del repositorio no verificables.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el código custom y las dependencias Triton por si añaden restricciones.
- Los benchmarks de ARC-Easy y HellaSwag se reportan como aproximados (~91%) y sin comparación directa verificable contra el modelo base en los mismos protocolos.

## Enlaces

- Hugging Face: https://huggingface.co/Huan111111/Dendron-3.5-4B-WallClock
- Paper (Zenodo DOI): https://doi.org/10.5281/zenodo.25827620
- GitHub: https://github.com/hkhvk70-dot/dendron
- Suite completa y pesos delta 35B-A3B: https://huggingface.co/Huan111111/Dendron
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
