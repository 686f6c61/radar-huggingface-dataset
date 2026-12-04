# jamesedit/qwen3.5-4b-remotion-tooluse-GGUF

## Resumen

Qwen3.5-4B Remotion es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-4B, publicado por el usuario jamesedit. El modelo está especializado en dos tareas concretas: la generación de ficheros de composición completos en Remotion, React y TypeScript (extensión `.tsx`), y la invocación correcta de herramientas de agente de programación (tool calling), eligiendo la herramienta adecuada, ajustando los argumentos al esquema y reintentando con una corrección cuando una llamada falla.

El modelo conserva la capacidad de visión del base, aunque la torre visual se distribuye en un fichero `mmproj` separado que no se ha reentrenado. Con 4.326.350.848 parámetros totales y un tamaño de repositorio de 3,5 GB, se distribuye exclusivamente en formato GGUF cuantizado, pensado para su uso en llama.cpp y LM Studio. La licencia es Apache 2.0 y los idiomas declarados son inglés y tailandés.

La relevancia de este modelo reside en su enfoque acotado: en lugar de competir en capacidades generales, demuestra que un ajuste fino pequeño sobre un modelo de 4B puede mejorar de forma medible el comportamiento en tool calling dentro de un dominio específico (el repositorio CollageKit de Remotion), manteniendo además la calidad de generación de código sin regresión. Es un caso práctico de especialización de agentes de código sobre hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con torre de visión separada (mmproj); detalles internos no disponibles |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens declarados en el GGUF; el autor recomienda cargar 8.192–16.384 en máquinas normales |
| Tipos de cuantizacion | Q4_K_M (modelo de texto); F16 (proyector de visión, mmproj) |
| Idiomas soportados | inglés (en), tailandés (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA de Qwen/Qwen3.5-4B. Según la model card, el adaptador de la versión anterior (`qwen35-4b-remotion`) tenía todos los tensores `lora_B` exactamente a cero, de modo que al fusionarlo se recuperaban los pesos base y el modelo nunca había aprendido a invocar herramientas. Esta versión parte de un checkpoint realmente entrenado (con `max |lora_B| = 0.005993`) y continúa el entrenamiento durante dos épocas adicionales sobre 9 trayectorias de tool calling capturadas.

El entrenamiento combina la herencia del ajuste previo para generación de código Remotion/React/TypeScript con la nueva capacidad de tool calling. La torre de visión se mantiene en un fichero `mmproj` independiente y no se ha reentrenado. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La model card menciona que el modelo conserva el modo de pensamiento del base, pero recomienda desactivarlo (`enable_thinking = false`) para las tareas evaluadas.

## Capacidades

- Generación de ficheros de composición completos en Remotion, React y TypeScript (`.tsx`) a partir de un prompt breve.
- Tool calling para agentes de código: selecciona la herramienta correcta, genera argumentos que encajan con el esquema y reintenta con un argumento corregido en lugar de repetir la llamada fallida.
- Capacidad de visión heredada: describe el contenido real de una imagen o fotograma renderizado cuando se carga el fichero `mmproj`.
- Comprensión de esquemas de herramientas no vistos durante el entrenamiento (evaluado con un esquema de 4 herramientas).
- Soporte multilingüe en inglés y tailandés, incluyendo instrucciones en tailandés en las pruebas de humo.
- Compatibilidad con la API OpenAI de chat completions a través de `llama-server --jinja`, que convierte la salida de etiquetas tool_call del modelo en `tool_calls` de OpenAI.
- Modo de pensamiento disponible en el base, aunque el autor recomienda desactivarlo para estas tareas.

## Casos de uso

- Agente de código para repositorios Remotion: el modelo puede recibir una petición como "renderiza la composición X a mp4" y emitir la llamada `shell_command` con el comando exacto del proyecto (`npm run render -- <composition> <output>`), siempre que se le proporcionen las reglas de política en el system prompt.
- Edición de texto en composiciones: ante una petición de cambiar una cadena en una tarjeta, el modelo emite `search_file_line` con la ruta y el término de búsqueda, localizando el fichero antes de editarlo en lugar de inventar la ruta.
- Generación de código en producción: produce ficheros `.tsx` completos con cierres y exportaciones correctos, adecuado para integrarse en pipelines que generan componentes de vídeo a partir de descripciones.
- Asistente de depuración visual: con el `mmproj` cargado, puede analizar una captura de pantalla de una composición renderizada y describir qué contenido aparece en pantalla o qué puede estar mal.
- Automatización de tareas de renderizado en CI/CD: al integrarse con `llama-server` en modo compatible con OpenAI, puede formar parte de un harness que recibe peticiones de render y ejecuta comandos del proyecto.
- Evaluación de políticas de agente: útil como banco de pruebas para medir cómo un modelo pequeño responde a reglas de sistema explícitas frente a esquemas de herramientas nuevos, dado que el autor documenta comparativas medibles entre versiones.
- Prototipado en hardware de consumo: con 2,62 GiB en Q4_K_M más 641 MiB de `mmproj`, permite probar flujos de agente multimodal en una GPU de portátil de 6 GB como la RTX 4050.

## Benchmarks y rendimiento

Los datos provienen de la model card y se midieron en una RTX 4050 Laptop (6 GB), en 4 bits, decodificación greedy, sobre 10 prompts de tool calling: 5 con un esquema estilo Bionic y 5 con un esquema de 4 herramientas no visto en entrenamiento.

| Metrica | Version anterior | Esta version |
|---|---|---|
| La llamada coincide con el esquema | 10/10 | 10/10 |
| Herramienta correcta para la peticion | 8/10 | 10/10 |
| Argumentos sensatos (esquema y politica) | 8/10 | 9/10 |
| Esquema de 4 herramientas no visto, argumentos sensatos | 4/5 | 5/5 |
| Calidad de codigo Remotion (cierres, exports, comportamiento) | 0,867 | 0,867 (sin regresion) |

Cambios de comportamiento concretos documentados: `patch_none` pasa a `apply_patch` (antes `read_file`), `render_mp4` pasa a `shell_command` (antes `find_files`) y `edit_title` pasa a `edit_file_tool`. Además, la model card documenta que sin las reglas de política en el prompt el modelo base emite `ffprobe … | grep` y esta versión también, mientras que con la regla esta versión emite el comando de render correcto. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo de texto Q4_K_M ocupa 2,62 GiB y el `mmproj` F16 ocupa 641 MiB; con overhead de contexto, cabe holgadamente en 6 GB de VRAM.
- GPU recomendadas: RTX 4050 Laptop (6 GB) es la máquina de referencia del autor; cualquier GPU consumer con 6 GB o más es suficiente para Q4_K_M. Para contextos largos conviene 8 GB o más.
- Cabe en GPU consumer: sí, en tarjetas de 6 GB en adelante con cuantización Q4_K_M.
- Opciones de despliegue: llama.cpp (versión b12823 o superior; probado en b12973), LM Studio con runtime llama.cpp 2.80.1 o superior, y `llama-server` en modo compatible con OpenAI. Versiones anteriores fallan con el error `tensor 'blk.0.ssm_beta.weight' not found`.
- Latencia y throughput: no disponibles. El autor recomienda `max_new_tokens >= 3072` al generar ficheros completos, ya que límites menores truncan la salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B Remotion tool use (este) | 4.326.350.848 | 262.144 declarados (recomendado 8.192–16.384) | Remotion/React/TS y tool calling | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4.326.350.848 | no disponible | Modelo generalista multimodal | Apache 2.0 | Pesos originales en Hugging Face |
| qwen35-4b-remotion (version anterior) | 4.326.350.848 | no disponible | Remotion/React/TS sin tool calling efectivo | Apache 2.0 | GGUF en Hugging Face |

La comparación con otras alternativas fuera de la familia Qwen3.5 no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Las dos reglas de política (ejecutar primero el comando de render del proyecto y no inventar rutas ni nombres de script) deben incluirse explícitamente en el system prompt o en la descripción de la herramienta; el modelo no las aplica de forma fiable solo con los pesos.
- La regla sobre rutas afecta a los argumentos de las herramientas, pero no impide que el modelo escriba una ruta inventada dentro de un comando de shell; el autor lo señala como limitación conocida y no como garantía.
- El contexto declarado de 262.144 tokens agota la memoria en máquinas normales; se recomienda cargar entre 8.192 y 16.384 tokens.
- Requiere llama.cpp b12823 o superior (runtime 2.80.1 o superior en LM Studio); versiones anteriores fallan al cargar los tensores.
- El fichero `mmproj` es obligatorio para la entrada de imágenes; sin él el modelo funciona solo con texto.
- El ajuste está orientado al repositorio CollageKit de Remotion y a esquemas de herramientas concretos; su generalización a otros dominios no está documentada.
- Idiomas declarados limitados a inglés y tailandés; el comportamiento en castellano no está evaluado.
- Riesgo de alucinación en rutas de fichero y nombres de script, mitigado parcialmente por las reglas de política pero no eliminado.
- No se han publicado datos sobre sesgos del modelo.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen/Qwen3.5-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamesedit/qwen3.5-4b-remotion-tooluse-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
