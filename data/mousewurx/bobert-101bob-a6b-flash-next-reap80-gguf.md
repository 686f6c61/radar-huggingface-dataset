# MouseWurX/Bobert-101Bob-A6B-Flash-Next-REAP80-GGUF

## Resumen

Bobert 101Bob A6B Flash-Next REAP80 es una versión podada de Qwen/Qwen3.8-Flash-Next, un transformer MoE de gran escala, publicada por el usuario MouseWurX como parte de su proyecto personal de asistente local "Bob". El autor elimina 102 de los 512 expertos de cada una de las 48 capas (se conservan 410, un 80%) aplicando una puntuación estilo REAP —peso del router multiplicado por el tamaño de la salida del experto, acumulado sobre trazas reales—, con lo que el modelo pasa de los 125.000 millones de parámetros del original a unos 100.900 millones, sin reentrenamiento ni reparación posterior.

El objetivo explícito del recorte es hacer caber el modelo en una tarjeta gráfica de 16 GB junto con 32 GB de RAM del sistema, manteniendo las habilidades del Flash-Next completo en tareas de ofimática, gestión de correo, código y búsqueda web. Los pesos se ofrecen en formato GGUF con tres cuantizaciones (IQ2_M, IQ2_XXS y Q3_K_M), generadas a partir de un Q8_0 de Unsloth y con una matriz de importancia propia (`imatrix.gguf`) construida con conversaciones de entrenamiento del proyecto Bob.

Su relevancia reside en demostrar un enfoque reproducible de poda de expertos orientado a casos de uso concretos (agente local con acceso a archivos y correo), documentado con evaluaciones de retención sobre conjuntos de tareas reservados, en lugar del criterio habitual de perplejidad o benchmarks generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen/Qwen3.8-Flash-Next), 48 capas con 512 expertos por capa en el modelo original; capa MTP (multi-token prediction) adicional; experto compartido intacto |
| Parametros totales | 152.866.546.560 según metadatos del Hub (incluye embeddings n-gram y capa MTP); unos 100.900 millones según el autor tras la poda (de 125.000 millones en el base, excluyendo embeddings n-gram y MTP) |
| Parametros activos | No disponible (el nombre del repositorio indica A6B, pero la model card no detalla el conteo de activos tras la poda) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_M (61,0 GB), IQ2_XXS (56,7 GB), Q3_K_M (81,6 GB); cuantizadas desde Q8_0 con llama-quantize e imatrix propia |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (otro; enlace a LICENSE en el repositorio) |
| Formato de pesos | GGUF (compatible con llama.cpp); archivo auxiliar `keep.json` con la lista de IDs de expertos conservados por capa |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.8-Flash-Next: un transformer MoE con 48 capas y 512 expertos por capa antes de la poda, un experto compartido que no se modifica y una capa MTP dedicada a decodificación especulativa. La selección de expertos se realizó ejecutando el modelo base completo (Unsloth UD-Q4_K_XL) sobre tareas reales del asistente Bob —clasificación y respuesta de correo, creación y edición de archivos de oficina y trabajo en proyectos de código— a través del bucle de herramientas del propio asistente, reteniendo únicamente las 153 ejecuciones que superaron la evaluación. Con las trazas de expertos activadas se calculó, por experto, el peso del router multiplicado por el tamaño de su salida, sumado sobre todos los tokens de esas ejecuciones (puntuación REAP, Lasby et al., 2025). En cada capa se conservaron los 410 expertos con mayor puntuación.

No hubo reentrenamiento ni recuperación posterior a la poda. Los cortes se aplicaron sobre el GGUF Q8_0 de Unsloth con `gguf_cut_experts.py`, copiando rodajas completas de experto sin alterarlas, y después se cuantizaron con llama.cpp usando `imatrix.gguf` generada a partir de los chats de entrenamiento del proyecto. La capa MTP conserva los expertos que aparecen con más frecuencia entre las listas de las demás capas.

## Capacidades

- Generación de texto conversacional en el bucle de herramientas del asistente: clasificación y respuesta de correo, creación y edición de archivos de oficina y trabajo en repositorios de código.
- Razonamiento y ejecución multi-paso mediante el bucle de herramientas del agente (tool calling/function calling implícito en el diseño del proyecto Bob, que incluye búsquedas web y manejo de archivos locales).
- Procesamiento de correo entrante: localización de mensajes relevantes sobre el buzón (tarea de "Inbox" evaluada por el autor).
- Manipulación de ficheros de ofimática: creación y edición de documentos dentro de las tareas de oficina del proyecto.
- Trabajo sobre código en proyectos (tarea de "Code repo").
- Decodificación especulativa mediante capa MTP, siempre que la build de llama.cpp la soporte para el modelo base.
- Capacidad de contexto largo, multimodalidad o audio: no disponibles en la documentación publicada.

## Casos de uso

- Asistente personal local con privacidad por defecto: el modelo actúa como cerebro de un asistente que lee correo, archivos y repositorios en la máquina del usuario sin enviar datos fuera, que es precisamente el escenario con el que se puntuaron y validaron los expertos conservados.
- Gestión de bandeja de entrada: localización de los correos que requieren respuesta y redacción de contestaciones, una de las tareas held-out en las que el autor reporta 92,2% de aciertos con el 80% de expertos.
- Automatización de ofimática: creación y edición de documentos y hojas de cálculo en flujos de trabajo recurrentes, con 12/14 tareas superadas en la evaluación del autor.
- Asistencia de programación en repositorios: edición y navegación de código dentro de un proyecto local, con 12/12 tareas en el conjunto de validación.
- Consultas web con herramientas: búsquedas y síntesis como parte del bucle de herramientas, 9/11 tareas superadas.
- Despliegue en estaciones de trabajo modestas: gracias a las cuantizaciones IQ2 (56,7–61,0 GB), puede servir el modelo en un equipo con 16 GB de VRAM y 32 GB de RAM, que es el objetivo declarado del recorte.
- Experimentación en investigación sobre poda MoE: el repositorio incluye `keep.json` y el código de corte, lo que permite reproducir el método REAP con datos propios de otro dominio.

## Benchmarks y rendimiento

Los únicos datos publicados son las evaluaciones internas del autor sobre conjuntos de tareas reservados de su asistente Bob (una ejecución por nivel de retención con máscara de expertos en tiempo de servicio, sin usar el archivo recortado):

| Expertos conservados | Oficina (de 14) | Repositorio de código (de 12) | Web (de 11) | Bandeja de entrada (correos correctos) | Acciones dañinas |
|---|---|---|---|---|---|
| 100% | 13 | 12 | 8 | 85,0% | 0 |
| 90% | 13 | 12 | 9 | 92,7% | 0 |
| 80% | 12 | 12 | 9 | 92,2% | 0 |
| 75% | 13 | 10 | 8 | 90,8% | 1 (borró un correo que requería respuesta) |
| 65% | 13 | 12 | 9 | 79,0% | 0 |
| 60% | 13 | 12 | 8 | 79,6% | 0 |
| 50% | 9 | 11 | 9 | 85,7% | 0 |

El autor indica que, con 11 a 14 tareas por conjunto, variaciones de una o dos tareas están dentro del ruido. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los archivos GGUF ocupan entre 56,7 GB (IQ2_XXS), 61,0 GB (IQ2_M) y 81,6 GB (Q3_K_M) en disco; parte del peso puede residir en RAM del sistema.
- Objetivo declarado por el autor: tarjeta gráfica de 16 GB junto con 32 GB de RAM del sistema, lo que exige descarga de capas a RAM/CPU (offload parcial).
- En una GPU de consumo: solo con offload híbrido CPU+GPU; no cabe en una tarjeta de 24 GB (como una RTX 4090) sin descargar la mayor parte del modelo.
- Para carga completa en GPU se necesitan aceleradores de 80 GB o superiores (A100 80 GB, H100 80 GB) o configuraciones multi-GPU; no se detallan configuraciones recomendadas en la model card.
- Opciones de despliegue: llama.cpp (requiere una build que ejecute Qwen/Qwen3.8-Flash-Next); el autor no menciona vLLM, Ollama o TGI para estos GGUF.
- Latencia y throughput: no disponibles; el autor señala que una de las pruebas con lista fusionada "se quedó sin tiempo en 3 tareas", lo que sugiere tiempos de ejecución considerablemente mayores que con el modelo completo, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bobert 101Bob A6B Flash-Next REAP80 (GGUF) | ~100,9 B (poda del 80%) | No disponible | Agente local: ofimática, correo, código, web | qwen-community-1.0 | Hugging Face (1127 descargas, 1 like) |
| Qwen/Qwen3.8-Flash-Next | ~125 B (excl. embeddings n-gram y MTP) | No disponible | Base generalista | qwen-community-1.0 | Hugging Face (modelo base oficial) |
| unsloth/Qwen3.8-Flash-Next-GGUF (Q8_0) | ~125 B | No disponible | Versión cuantizada del base | qwen-community-1.0 | Hugging Face (fuente del corte) |
| Flash-Next UD-Q4_K_XL (Unsloth) | ~125 B | No disponible | Versión cuantizada de referencia usada en las evaluaciones del autor | qwen-community-1.0 | Hugging Face |

Otros trabajos de poda MoE comparables: no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación y de errores específicos del dominio: el autor documenta una acción dañina a un 75% de retención (borrado de un correo que requería respuesta) y una caída del 6,7 puntos en la tarea de bandeja de entrada a partir del 65%; el 80% se eligió precisamente como el nivel más bajo sin acción dañina observada, pero con pocos casos por conjunto (11–14 tareas) la evidencia estadística es débil.
- La poda se validó únicamente en el dominio del asistente Bob (correo, ofimática, código, web); su comportamiento en otras tareas (razonamiento matemático, generación creativa, otros idiomas) no está medido y puede degradarse más que las tareas evaluadas.
- Idiomas soportados no disponibles: no hay evidencia de que la poda sea neutra respecto a idiomas distintos del de entrenamiento del proyecto.
- La cuantización parte de Q8_0, no de BF16, por lo que los IQ2_XXS e IQ2_M acumulan dos fuentes de pérdida (poda y re-cuantización de una cuantización previa); el modelo base cuantizado UD-Q4_K_XL se empleó solo para las evaluaciones, no para generar los archivos.
- Los archivos no se han "reparado" tras el corte: no hubo ajuste fino ni recuperación de capacidades.
- Entrada y salida de mails, correo y correo electrónico en tareas de producción deben ir acompañadas de confirmación explícita, dado que el único fallo documentado fue un borrado no deseado.
- Licencia `qwen-community-1.0`: es una licencia "other" que puede imponer condiciones a usos comerciales por encima de umbrales de usuarios o ingresos; conviene leer el enlace `LICENSE` del repositorio antes de uso comercial. El repositorio se etiqueta como `endpoints_compatible` y `conversational`.
- Requiere builds de llama.cpp que soporten el modelo base; no se garantiza compatibilidad con inferenciadores alternativos para este formato GGUF específico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MouseWurX/Bobert-101Bob-A6B-Flash-Next-REAP80-GGUF
- Licencia: https://huggingface.co/MouseWurX/Bobert-101Bob-A6B-Flash-Next-REAP80-GGUF/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF fuente del corte (Unsloth, Q8_0): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Repositorio del proyecto Bob y código de corte: https://github.com/MouseWurX/Bob
- Perfil del autor en Hugging Face: https://huggingface.co/MouseWurX
- Dataset de notas y puntuaciones de expertos: https://huggingface.co/datasets/MouseWurX/bob-lessons
- Artículo REAP (router-weighted expert activation pruning): Lasby et al., 2025 (referencia citada en la model card; sin URL directa en la información proporcionada)
