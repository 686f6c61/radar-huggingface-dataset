# jamesedit/qwen3.5-4b-tooluse-MTP-GGUF

## Resumen

Qwen3.5-4B Remotion tool use es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-4B, publicado por el usuario jamesedit en formato GGUF para llama.cpp. El modelo está especializado en dos tareas concretas: la generación de composiciones completas en TypeScript para Remotion (framework de vídeo programático basado en React) y la invocación correcta de herramientas de agente de código, respetando esquemas de argumentos y evitando rutas inventadas. Mantiene además la torre de visión del modelo base, distribuida en un archivo `mmproj` independiente.

El modelo resuelve un problema práctico en pipelines de agentes de código: los modelos pequeños tienden a elegir herramientas incorrectas, generar argumentos que no cumplen el esquema o inventar rutas de archivo. Este ajuste entrena explícitamente esos comportamientos sobre trayectorias de herramientas capturadas, con mejoras medidas en la selección de herramienta y la coherencia de argumentos. Conserva la licencia Apache 2.0 del modelo base.

Con 4.326.350.848 parámetros totales y un tamaño de repositorio de 3,5 GB, está pensado para ejecutarse en hardware de consumo. El autor lo validó en una RTX 4050 Laptop con 6 GB de VRAM en cuantización de 4 bits. La versión GGUF declara una longitud de contexto de 262144 tokens, aunque el autor recomienda cargar entre 8192 y 16384 en máquinas convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con torre de vision separada (archivo mmproj); el modelo base Qwen3.5 incorpora tensores de tipo SSM (state space model) segun el error de compatibilidad citado |
| Parametros totales | 4.326.350.848 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262144 declarados en el GGUF; recomendado 8192-16384 en la practica |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado); mmproj en F16 |
| Idiomas soportados | Ingles (en), tailandes (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,3 mil millones de parametros con soporte de vision mediante torre multimodal separada. Sobre ese checkpoint se aplica un ajuste fino LoRA que, segun la model card, se continua durante dos epocas adicionales sobre 9 trayectorias de herramientas capturadas. El autor indica que el adaptador tiene tensores `lora_B` con magnitud maxima de 0,005993, lo que confirma que el entrenamiento si modifico los pesos, a diferencia de una version anterior cuyo adaptador tenia todos los tensores `lora_B` a cero.

La torre de vision no se reentreno: se mantiene en el archivo `mmproj` en F16 y es obligatoria para entrada de imagen. La exportacion a GGUF requiere llama.cpp b12823 o superior (probado en b12973) y, en LM Studio, el runtime llama.cpp 2.80.1 o superior; versiones anteriores fallan con el error `tensor 'blk.0.ssm_beta.weight' not found`, lo que sugiere la presencia de capas de estado (SSM) en la arquitectura del modelo base. El ajuste se evaluo con `enable_thinking = false`, `repetition_penalty = 1.15`, decodificacion greedy y `max_new_tokens >= 3072` para generacion de archivos completos.

## Capacidades

- Generacion de archivos de composicion completos en Remotion, React y TypeScript (`.tsx`) a partir de un prompt breve.
- Invocacion de herramientas de agente de codigo con seleccion correcta de herramienta y argumentos ajustados al esquema.
- Busqueda de rutas mediante herramientas (`list_dir`, `find_files`, `search_file_line`) en lugar de inventarlas.
- Reintento con argumento corregido tras una llamada fallida.
- Soporte de tool calling compatible con la API de OpenAI a traves de `llama-server --jinja`, que convierte la salida de etiquetas tool_call en `tool_calls`.
- Vision: descripcion de contenido en pantalla a partir de imagenes o fotogramas renderizados, mediante `--mmproj`.
- Capacidades multilingues en ingles y tailandes (los ejemplos de la model card incluyen peticiones en tailandes).
- Generacion de codigo general heredada del ajuste anterior de Remotion.

## Casos de uso

- Agente de codigo para Remotion: el modelo genera archivos `.tsx` completos con exportaciones y comportamiento correcto, adecuado para automatizar la creacion de composiciones de video programatico desde descripciones breves.
- Renderizado automatizado en pipelines: con las reglas de sistema adecuadas, invoca `shell_command` con `npm run render -- <composicion> <salida>` en lugar de encadenar `ffprobe` o `grep`, lo que lo hace util en tareas de CI/CD de generacion de video.
- Edicion guiada de composiciones existentes: localiza cadenas con `search_file_line` y aplica cambios con `edit_file_tool`, apropiado para tareas de refactorizacion acotadas sobre un repositorio conocido.
- Inspeccion visual de fotogramas: con el archivo `mmproj`, analiza capturas o frames renderizados y describe que hay en pantalla, util para control de calidad visual automatizado.
- Asistente de terminal para proyectos React/TypeScript: selecciona herramientas de sistema de archivos y shell con argumentos coherentes, adecuado para entornos de agente locales en hardware modesto.
- Prototipado en portatil con GPU de consumo: al caber en 6 GB de VRAM en Q4_K_M, sirve para desarrollo y pruebas de agentes sin infraestructura dedicada.
- Soporte multilingue ingles-tailandes en asistentes de codigo: los ejemplos de la model card muestran peticiones en tailandes resueltas con llamadas correctas, util para equipos con ese par de idiomas.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en RTX 4050 Laptop (6 GB), 4 bits, greedy, 10 prompts de tool calling (5 con esquema estilo Bionic y 5 con un esquema de 4 herramientas no visto en entrenamiento):

| Metrica | Version anterior | Esta version |
|---|---|---|
| La llamada cumple el esquema | 10/10 | 10/10 |
| Herramienta correcta para la peticion | 8/10 | 10/10 |
| Argumentos sensatos (esquema y politica) | 8/10 | 9/10 |
| Esquema de 4 herramientas no visto, argumentos sensatos | 4/5 | 5/5 |
| Calidad de codigo Remotion (cierre, exportaciones, comportamiento) | 0,867 | 0,867 (sin regresion) |

Comparativa de politica con y sin reglas en el prompt (misma maquina, greedy, misma peticion):

| Adaptador | Sin regla | Con regla |
|---|---|---|
| Modelo base | `ffprobe ... | grep` | `list_dir` (ignora la peticion) |
| Esta version | `ffprobe ... | grep` | `npm run render -- GeneratedTitleCard output/...mp4` |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo de texto Q4_K_M ocupa 2,62 GiB y el `mmproj` F16 ocupa 641 MiB; con overhead de contexto, cabe en GPUs de 6 GB (validado en RTX 4050 Laptop).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 4050, 3060, 4060, 4070); en A100 o H100 se puede aumentar el contexto y el paralelismo.
- Cabe en GPU consumer: si, desde 6 GB en cuantizacion Q4_K_M.
- Despliegue: llama.cpp (b12823 o superior), `llama-server` con `--jinja` para tool calling compatible con OpenAI, `llama-mtmd-cli` para vision, LM Studio con runtime llama.cpp 2.80.1 o superior.
- Contexto practico: cargar entre 8192 y 16384 tokens; el valor declarado de 262144 agota la memoria en maquinas normales.
- Latencia y throughput: no disponibles de forma numerica; el autor solo reporta ejecucion en CPU sin offload de GPU para el smoke test y en RTX 4050 para las evaluaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B Remotion tool use (este) | 4,33 B | 262144 declarados (8192-16384 recomendado) | Tool calling de agente de codigo y Remotion/React, con vision | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4,33 B | no disponible | Modelo generalista multimodal | Apache 2.0 | Pesos originales en Hugging Face |
| qwen35-4b-remotion (version anterior del mismo autor) | 4,33 B | no disponible | Remotion sin tool calling efectivo (adaptador con `lora_B` a cero) | Apache 2.0 | GGUF en Hugging Face |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Las dos reglas de politica (renderizar antes de inspeccionar y no inventar rutas) no estan garantizadas por los pesos: deben incluirse en el prompt de sistema o en la descripcion de la herramienta para obtener el comportamiento esperado.
- La regla sobre rutas alcanza los argumentos de herramienta, pero no impide que el modelo escriba una ruta inventada dentro de un comando de shell; el autor lo describe como limitacion conocida.
- El ajuste se entreno sobre 9 trayectorias de herramientas, un volumen muy reducido que limita la generalizacion a esquemas y flujos muy distintos.
- El contexto declarado de 262144 no es practico: cargarlo agota la memoria en equipos convencionales.
- Requiere versiones recientes de llama.cpp o del runtime de LM Studio; versiones antiguas fallan al cargar.
- El archivo `mmproj` es obligatorio para vision; sin el, el modelo funciona solo con texto.
- Idiomas soportados limitados a ingles y tailandes; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion en rutas, nombres de scripts y APIs de Remotion fuera del dominio de entrenamiento.
- El modelo esta especializado en el repositorio CollageKit Remotion; su comportamiento en otros proyectos React puede degradarse.
- Con `enable_thinking` activado el comportamiento no esta validado segun la model card.
- No se han publicado evaluaciones de sesgo; al derivar de Qwen3.5-4B hereda los sesgos del modelo base.
- Uso comercial permitido por la licencia Apache 2.0, sin restricciones adicionales indicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamesedit/qwen3.5-4b-tooluse-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Version anterior de Remotion: https://huggingface.co/jamesedit/qwen3.5-4b-remotion-tooluse-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai
