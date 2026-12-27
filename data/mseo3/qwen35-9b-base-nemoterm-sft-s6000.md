# mseo3/qwen35-9b-base-nemoterm-sft-s6000

## Resumen
`qwen35-9b-base-nemoterm-sft-s6000` es un checkpoint intermedio (step 6000) de un ajuste fino supervisado completo (SFT) sobre el modelo base Qwen/Qwen3.5-9B-Base, publicado por el usuario mseo3 en Hugging Face. El entrenamiento se realizó sobre el corpus Nemotron-Terminal-Corpus de NVIDIA (licencia CC-BY-4.0), un conjunto orientado a tareas de terminal y uso de herramientas en múltiples turnos, con 365.856 filas y 6.45B de tokens en secuencias de hasta 65.536 tokens. El modelo tiene 9.409.813.744 parámetros en bf16 (con 48 tensores mantenidos en F32) y se distribuye bajo licencia Apache 2.0.

La relevancia de este checkpoint radica en que documenta de forma detallada una receta de entrenamiento reproducible con `verl sft_trainer_ray` en 4x H200 (steps 1-5000, FSDP DP4) y 4x B200 (desde el step 5001), incluyendo decisiones concretas como FlashAttention-3/2, Liger RMSNorm/SwiGLU, gradient checkpointing y fusión de shards FSDP fp32 a bf16. Es un modelo de investigación, con 0 descargas y 0 likes en el momento de la consulta, y sin dataset de evaluación publicado.

Al tratarse de un paso intermedio de un SFT (step 6000 de 28.580 pasos planificados en 10 épocas), no representa el modelo final de la receta; su interés principal es como snapshot de entrenamiento para estudiar dinámicas de ajuste sobre datos de terminal, no como modelo de producción.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer con capas Gated DeltaNet de atención lineal; `attn_implementation` no fijada en config) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | 65.536 tokens (longitud máxima usada en SFT) |
| Tipos de cuantizacion | no disponible (pesos en bf16 y F32; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, con 48 tensores en F32); tamaño del repo 18.8 GB |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-9B-Base (@68c46c4b, overlay de tokenizer/template `mseo3/qwen35-9b-base-opd-overlay` @76383896) y conserva su arquitectura, que incluye 24 capas Gated DeltaNet con atención lineal. Los 48 tensores que el modelo base almacena en F32 (`linear_attn.A_log` y `linear_attn.norm.weight` de esas 24 capas) se mantienen en F32 tras la fusión, mientras que el resto de pesos se fusionan desde shards FSDP en fp32 a bf16. La cabeza MTP no se incluye (`text_config.mtp_num_hidden_layers = 0`).

El entrenamiento se realizó con `verl sft_trainer_ray` (receta `mopdRL nemoterm-q35` @cb5ee536) sobre `nvidia/Nemotron-Terminal-Corpus` (CC-BY-4.0), construido como `mseo3/nemotron-terminal-sft-qwen35-le64k` @ac877ee2: 365.856 filas multi-turno, 6.45B tokens, secuencias de hasta 65.536 tokens, con las etiquetas think conservadas en cada turno del asistente y tokenizer SFT `sfttok-preserve`. Hiperparámetros: 10 épocas planificadas (28.580 pasos), batch 128, LR 2e-5 con decaimiento coseno (ratio mínimo 0.1), warmup 100, weight decay 0.01, grad clip 1.0, max length 65.536, dynamic batch de 65.536 tokens/GPU y gradient checkpointing. Los pasos 1-5000 se ejecutaron en 4x H200 (FSDP DP4) con Liger RMSNorm/SwiGLU, FlashAttention-3 y linear-CE fusionada en triton; desde el paso 5001 se continuó en 4x B200 (FSDP DP4) con FlashAttention-2, Liger RMSNorm/SwiGLU y cross-entropy estándar, reanudando optimizador, scheduler y orden de datos del paso 5000.

## Capacidades
- Generación de texto multi-turno con etiquetas think preservadas en turnos del asistente, según la receta de SFT.
- Ejecución de tareas de terminal y shell: el corpus de entrenamiento es Nemotron-Terminal-Corpus, orientado a comandos, uso de herramientas y razonamiento paso a paso.
- Razonamiento multi-paso dentro de ventanas de hasta 65.536 tokens.
- Capacidad de código (scripts, comandos) inferida del dominio de entrenamiento; no se han publicado evaluaciones específicas.
- Uso de herramientas y agentes: el formato multi-turno del corpus sugiere soporte de interacción con herramientas, aunque no se documenta explícitamente un protocolo de function calling.
- Capacidades multilingües: no disponibles (idiomas no declarados en la model card).
- Modo thinking: las etiquetas think se mantienen en cada turno del asistente durante el entrenamiento.
- Visión y audio: no disponibles.

## Casos de uso
- Agentes de terminal en entornos de desarrollo: el modelo puede gestionar secuencias de comandos y correcciones en múltiples turnos gracias a la ventana de 65.536 tokens y al entrenamiento sobre Nemotron-Terminal-Corpus.
- Asistentes de depuración de scripts de shell: el modelo puede interpretar errores de ejecución y proponer comandos correctivos, un escenario alineado con el corpus de entrenamiento.
- Automatización de tareas de administración de sistemas: generación de pipelines de shell y comandos de inspección de estado, con razonamiento intermedio para verificar pasos.
- Investigación sobre SFT en datos de terminal: el checkpoint (step 6000) permite estudiar la evolución del ajuste y comparar recetas (H200 frente a B200, FlashAttention-3 frente a 2) sin necesidad de reentrenar.
- Generación de scripts de infraestructura en CI/CD: el modelo puede producir y revisar comandos en pipelines, aunque sin garantías de evaluación publicada.
- Base para ajuste adicional (continual SFT/DPO): al ser un checkpoint intermedio de un modelo Apache 2.0, puede servir como punto de partida para fine-tunes posteriores con datos propios.
- Prototipado de asistentes de razonamiento con modo thinking: la preservación de etiquetas think permite usar el modelo en flujos que separan razonamiento y respuesta final.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: ~18.8 GB solo para pesos (9.409.813.744 parámetros a 2 bytes), más overhead de KV cache; con contexto completo de 65.536 tokens la memoria puede superar ampliamente los 24 GB.
- VRAM estimada en F32: ~37.6 GB para pesos, no práctica en GPUs de consumo.
- GPU recomendadas: H200, B200, A100 80 GB; para contexto completo se recomienda al menos una GPU de 40-80 GB.
- GPU de consumo: puede cargar en bf16 en RTX 4090 (24 GB) solo con contexto reducido; para cuantización a 4-8 bits sería necesario generar los pesos cuantizados, no disponibles en el repo.
- Opciones de despliegue: el repo solo contiene safetensors; para vLLM, TGI o llama.cpp habría que verificar compatibilidad con Qwen3.5 y convertir a GGUF si se quiere usar llama.cpp/Ollama. No se indica ningún runtime validado.
- Latencia y throughput estimados: no disponibles. A modo de referencia, el entrenamiento usó 4x H200 y 4x B200 con FSDP, no datos de inferencia.
- Nota: el tamaño del repo (18.8 GB) corresponde a los pesos bf16 más el config; el entrenamiento consumió 65.536 tokens/GPU de batch dinámico.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen35-9b-base-nemoterm-sft-s6000 (este) | 9.41B | 65.536 | Apache 2.0 | HF, 0 descargas | Checkpoint intermedio de SFT sobre Nemotron-Terminal |
| Qwen/Qwen3.5-9B-Base | ~9.4B (según modelo base) | no disponible | no disponible en esta ficha | HF | Modelo base sin ajuste de terminal |
| Qwen3.5-9B u otras variantes SFT de Nemotron-Terminal | no disponible | no disponible | no disponible | HF | No se han encontrado en la información proporcionada |

No se dispone de datos de benchmarks para comparar rendimiento; la única comparación directa documentada es con el modelo base Qwen/Qwen3.5-9B-Base del que deriva.

## Limitaciones y advertencias
- Es un checkpoint intermedio (step 6000 de 28.580 planificados en 10 épocas): no es el modelo convergido ni el final de la receta.
- 0 descargas y 0 likes: no hay validación comunitaria ni evaluación independiente.
- Sesgos conocidos: no disponibles (no se documentan análisis de sesgo).
- Riesgo de alucinación: el modelo puede generar comandos de shell plausibles pero incorrectos o destructivos; debe usarse con supervisión en entornos reales.
- Contexto: la longitud de SFT es 65.536 tokens; no se garantiza rendimiento fiable más allá de esa ventana.
- Idioma: no se declaran idiomas soportados; el dominio del corpus es principalmente terminal/inglés técnico.
- Licencia Apache 2.0 permite uso comercial, pero el corpus de entrenamiento es CC-BY-4.0 (Nemotron-Terminal-Corpus): conviene revisar obligaciones de atribución del dataset.
- No incluye la cabeza MTP (`mtp_num_hidden_layers = 0`): no es posible usar decodificación especulativa MTP sin añadirla.
- El config no fija `attn_implementation`: el comportamiento de atención puede variar según el runtime y la versión de la librería.
- No hay cuantizaciones publicadas; el despliegue en GPU de consumo requiere conversión manual.

## Enlaces
- Hugging Face: https://huggingface.co/mseo3/qwen35-9b-base-nemoterm-sft-s6000
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Overlay de tokenizer/template: https://huggingface.co/mseo3/qwen35-9b-base-opd-overlay
- Dataset de SFT: https://huggingface.co/datasets/mseo3/nemotron-terminal-sft-qwen35-le64k
- Corpus original: https://huggingface.co/datasets/nvidia/Nemotron-Terminal-Corpus
- Repositorio de la receta: no disponible (referencias de commit @cb5ee536 sin URL proporcionada)
