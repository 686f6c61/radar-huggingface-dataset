# ahmedihamdy/Ternary-Bonsai-2-9B-ANE-vision-DFLASH2

## Resumen

Ternary-Bonsai-2-9B-ANE-vision-DFLASH2 es un modelo multimodal de lenguaje y vision de 9.000 millones de parametros derivado de Qwen3.5-9B, cuantizado en ternario (2 bits con escalas afin) y recompilado como ML Programs multifuncion de Core ML para ejecutarse integramente en la Apple Neural Engine (ANE). Lo publica el usuario ahmedihamdy en Hugging Face y lo sirve Astronomical, una aplicacion macOS abierta (Apache 2.0) escrita en Rust y Swift para inferencia local privada.

Su propuesta tecnica es doble. Por un lado, elimina por completo el uso de GPU y memoria MLX: los 32 bloques decodificadores, el cabezal de vocabulario de 248.320 tokens, el torre de vision de 27 bloques y un borrador especulativo DFlash2 de 6 capas se compilan como funciones de Core ML con estado persistente (MLState) y encadenado de IOSurfaces sin copia. Por otro, mantiene una ventana de contexto nativa de 128K tokens con cinco tramos (8K, 16K, 32K, 64K y 128K) y decodificacion especulativa con block_size = 8.

Es relevante ahora porque demuestra que una cuantizacion ternaria agresiva combinada con rotacion Walsh-Hadamard y decodificacion especulativa cabe en el SRAM de la ANE, lo que abre inferencia multimodal de contexto largo en Mac con Apple Silicon sin carga en GPU. Su licencia Apache 2.0 permite uso comercial y modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida transformer: 24 capas Gated DeltaNet agrupadas + 8 capas Grouped-Query Attention, mas ViT de 27 bloques y borrador DFlash2 de 6 capas |
| Parametros totales | 9B (modelo base Qwen/Qwen3.5-9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K), con tramos 8K, 16K, 32K, 64K y 128K |
| Tipos de cuantizacion | Ternario 2 bits con escalas y sesgos afin fp16, mas signos Hadamard; codebooks Q8 agrupados de 64 para selector |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML ML Program multifuncion (.mlmodelc), mas ficheros binarios empaquetados (embed_tokens.bin, lm_head.bin, vision_pos_embed.bin, selector_codebooks.bin) |

## Arquitectura y entrenamiento

La pila decodificadora tiene 32 capas con dimension oculta de 4096 e intermedia de 12288. Las capas combinan DeltaNet agrupado (24) con atencion de consulta agrupada (8). Destaca una rotacion Walsh-Hadamard factorizada Kronecker H_64 tensor H_64 con block_size de 4096, que mantiene las proyecciones de 4096 anchos dentro del SRAM de la ANE. El cabezal de salida es no atado (untied) y multifuncion, con 248.320 tokens de vocabulario y tres funciones: main, verify_8 y draft_7, todas compartiendo pesos.

El borrador especulativo DFlash2 consta de 6 capas de ventana deslizante (sliding_window = 2048, block_size = 8, selector_rank = 256) con escalado exacto de poder de dos (1/16) del flujo residual, disenado para evitar desbordamientos de los valores atipicos del MLP de la capa 0 entrenados en BF16 y conservar una paridad coseno de 0,999997 frente a FP32. La torre de vision tiene 27 bloques, hidden = 1152, salida 4096, con fusion de parches 2x2 y tres buckets de 256, 576 y 1024 parches.

La model card no detalla el corpus de entrenamiento ni si hubo RLHF o DPO; el modelo es un reempaquetado de prism-ml/Ternary-Bonsai-2-9B-mlx-2bit, Qwen/Qwen3.5-9B y SpaceB-Lab/Qwen3.5-9B-DFlash2 sin reentrenamiento declarado. La verificacion de colocacion con MLComputePlan reporta cero operaciones fuera de la ANE en 80 funciones de decodificador, 3 de cabeza, 3 de vision y 2 del borrador.

## Capacidades

- Generacion de texto en modo conversacional de un solo turno o multi-turno con ventana de hasta 128K tokens.
- Procesamiento de imagenes (pipeline image-text-to-text) mediante torre ViT con tres resoluciones de entrada (256, 576 y 1024 parches).
- Decodificacion especulativa nativa con DFlash2 (block_size = 8) y funciones de verificacion verify_8 y draft_7.
- Ejecucion completamente en Apple Neural Engine, con 0 % de uso de GPU y 0,0 GB de memoria GPU/MLX.
- Formateo conversacional via chat_template.jinja y tokenizer empaquetado.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas figura como no disponible).

## Casos de uso

- Asistente local privado en macOS: el modelo corre integramente en la ANE con contexto de 128K, lo que permite mantener conversaciones largas sobre documentos extensos sin salir del equipo ni consumir GPU.
- Analisis de imagenes con contexto textual largo: la torre ViT procesa imagenes en tres buckets (256/576/1024 parches) y el decodificador puede responder preguntas sobre ellas con hasta 128K tokens de historial.
- Autocompletado de codigo asistido: con DFlash2 activado (block_size = 8), la carga code_cell_t07 alcanza 13,6 tok/s frente a 12,7 tok/s del baseline ANE, util para entornos de edicion donde importa la latencia por token.
- Generacion de codigo estructurado: en la carga chat_fib_t07 el modelo pasa de 12,7 a 60,9 tok/s (4,79x) con 82 de 91 borradores aceptados; adecuado para tareas de codigo repetitivo o plantillas bien definidas.
- Aplicaciones de escritorio con inferencia empaquetada: el bundle Core ML con MLState y IOSurfaces permite integrar el modelo en apps Swift de macOS sin frameworks externos.
- Servicio de API local: Astronomical expone un Local API para atender llamadas desde otros procesos del mismo Mac, reutilizando el modelo residente.
- Procesamiento por lotes de imagenes y texto de larga duracion en portatiles Apple Silicon: al no usar GPU, la bateria y el rendimiento grafico del sistema no se ven afectados.

## Benchmarks y rendimiento

Los unicos datos numericos publicados son mediciones de velocidad en Apple M5 Pro (48 GB de memoria unificada) con macOS 15+, temperatura 0,7, top_p 0,90 y top_k 20, sin cache de prompt en SSD:

| Carga (T = 0,7, 0,0 GB GPU) | Baseline ANE (reply_1) | DFlash2 ANE (block_size = 8) | Aceleracion | Aceptacion |
|---|---:|---:|---:|---|
| Codigo estructurado (chat_fib_t07) | 12,7 tok/s | 60,9 tok/s | 4,79x | 7,31 conservados/ronda, 82/91 borradores aceptados |
| Prosa creativa (prose_story_t07) | 12,7 tok/s | 14,4 tok/s | 1,13x | 1,91 conservados/ronda |
| Completado de codigo (code_cell_t07) | 12,7 tok/s | 13,6 tok/s | 1,07x | 1,88 conservados/ronda |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Exclusivo de Apple Silicon: requiere Apple Neural Engine, macOS 15+ y el runtime Core ML; no hay soporte para GPU NVIDIA, AMD ni CPU x86 declarado.
- Memoria unificada: el bundle pesa 19,4 GB en el repositorio; los datos de rendimiento se midieron en un Apple M5 Pro con 48 GB de memoria unificada. Estimacion orientativa de memoria residente: 12-16 GB de memoria unificada para el modelo cargado, sin GPU dedicada.
- GPU recomendadas: no aplica; el diseno exige 0 % de uso de GPU y 0,0 GB de memoria MLX. Cabe en cualquier Mac con Apple Silicon equipado con ANE y memoria suficiente, incluidos portatiles.
- Despliegue: Core ML como runtime de inferencia y Astronomical como servidor y estacion de trabajo (aplicacion macOS en Rust/Swift, con Local API). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato .mlmodelc.
- Latencia y throughput: segun la tabla de rendimiento, entre 13,6 y 60,9 tok/s en Apple M5 Pro con DFlash2, y 12,7 tok/s sin decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Ternary-Bonsai-2-9B-ANE-vision-DFLASH2 | 9B | 128K | Core ML (.mlmodelc) | Apache 2.0 | Solo Apple Silicon, 0 % GPU, vision + DFlash2 |
| prism-ml/Ternary-Bonsai-2-9B-mlx-2bit | 9B | no disponible | MLX 2 bits | Apache 2.0 | Modelo base ternario para MLX; sin funcionalidades ANE |
| Qwen/Qwen3.5-9B | 9B | no disponible | safetensors | Apache 2.0 | Modelo base original de Qwen, precision completa |
| SpaceB-Lab/Qwen3.5-9B-DFlash2 | 9B | no disponible | safetensors | Apache 2.0 | Variante con decodificacion especulativa DFlash2 |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total de Core ML y ANE: el modelo solo funciona en Apple Silicon con macOS 15 o superior; no es portable a Linux, Windows ni GPU de terceros.
- Cuantizacion ternaria de 2 bits: aunque el autor reporta paridad coseno de 0,999997 en el flujo residual del borrador, no se publican evaluaciones de calidad respecto al modelo base Qwen3.5-9B, por lo que la perdida de precision en tareas complejas queda sin cuantificar.
- Sesgos y alucinaciones: al derivar de Qwen3.5-9B, hereda los sesgos y riesgos de alucinacion del modelo original; la model card no documenta mitigaciones especificas.
- Idiomas soportados sin documentar: el campo de idiomas figura como no disponible, por lo que no se garantiza el rendimiento multilingue.
- La aceleracion especulativa depende de la carga: solo 1,07x y 1,13x en prosa y completado de codigo, frente a 4,79x en codigo estructurado; el rendimiento real puede variar mucho segun el tipo de tarea.
- Bundle de gran tamano (19,4 GB en el repositorio, con cuatro chunk_XX.mlmodelc de 1,7 GB): requisitos de disco y de memoria unificada que limitan equipos con menos de 32 GB.
- El autor no publica la procedencia del corpus ni el proceso de ajuste; se trata de un reempaquetado de modelos de terceros.
- Riesgo de obsolescencia de la API: el modelo se apoya en MLComputePlan y MLState de Core ML; cambios en futuras versiones de macOS podrian afectar al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/ahmedihamdy/Ternary-Bonsai-2-9B-ANE-vision-DFLASH2
- Modelo base ternario: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-mlx-2bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo DFlash2: https://huggingface.co/SpaceB-Lab/Qwen3.5-9B-DFlash2
- Astronomical (web): https://getastronomical.com/
- Astronomical (GitHub): https://github.com/aosama/astronomical
- Astronomical (releases): https://github.com/aosama/astronomical/releases/latest
- Documentacion de la Local API: https://getastronomical.com/local-api.html
- Discord de Astronomical: https://discord.gg/E8a5qmhRhr
