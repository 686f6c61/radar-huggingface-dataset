# jamesedit/qwen3.5-4b-remotion-tooluse-GGUF

## Resumen

Qwen3.5-4B Remotion — tool use es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-4B, publicado por el usuario jamesedit. Está especializado en dos tareas concretas: generar ficheros de composición completos en Remotion (React + TypeScript, extensión `.tsx`) a partir de un prompt breve, y ejecutar correctamente llamadas a herramientas de agente de código (selección de herramienta, argumentos conformes al esquema, búsqueda de rutas en lugar de invención y reintento con argumentos corregidos). Conserva la torre de visión del modelo base, distribuida en un fichero `mmproj` separado que no fue reentrenado.

El modelo se distribuye únicamente en formato GGUF cuantizado a 4 bits (Q4_K_M), con un peso de 2,62 GiB para el modelo de texto y 641 MiB para el proyector de visión. Está pensado para ejecutarse en llama.cpp (build b12823 o superior) y en LM Studio con runtime llama.cpp 2.80.1 o superior, y funciona en hardware de consumo modesto: el autor reporta pruebas en una RTX 4050 Laptop con 6 GB de VRAM.

La relevancia de esta ficha radica en que corrige un problema documentado del build anterior (`qwen35-4b-remotion`), cuyos tensores `lora_B` estaban a cero y por tanto no aprendían ninguna llamada a herramienta. Este build parte de un checkpoint realmente entrenado y añade dos épocas más sobre 9 trayectorias de tool calling capturadas. La licencia es Apache 2.0 y los idiomas declarados son inglés y tailandés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen/Qwen3.5-4B; incluye tensores de estado recurrente tipo SSM, según el error `blk.0.ssm_beta.weight` reportado) |
| Parametros totales | 4.326.350.848 (4,33 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens declarados en el GGUF; el autor recomienda cargar 8.192–16.384 en equipos convencionales |
| Tipos de cuantizacion | Q4_K_M (modelo de texto); `mmproj` en f16 |
| Idiomas soportados | inglés (en) y tailandés (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero `mmproj` separado para visión |
| Modelo base | Qwen/Qwen3.5-4B |
| Metodo de ajuste | LoRA (max abs de `lora_B` = 0,005993) |
| Tamano del repo | 3,5 GB |
| Descargas | 741 |
| Fecha de creacion | 2026-12-04 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal de 4,33 mil millones de parámetros con torre de visión. Sobre él se aplicó un ajuste LoRA que continúa el trabajo del build previo `qwen35-4b-remotion`. El autor documenta que aquel adaptador anterior tenía todos los tensores `lora_B` exactamente a cero, de modo que al fusionarlo se recuperaban los pesos base y el modelo nunca había aprendido a invocar herramientas. Este build parte de un checkpoint con adaptador entrenado de verdad y lo extiende dos épocas adicionales sobre 9 trayectorias de tool calling capturadas.

La torre de visión no se reentrenó y se mantiene en un fichero `mmproj` independiente que es obligatorio para la entrada de imágenes. El entrenamiento y la evaluación se realizaron con `enable_thinking = false`, `repetition_penalty = 1.15`, decodificación greedy y `max_new_tokens >= 3072` al generar ficheros completos. El autor advierte que el modo de razonamiento (thinking) habilitado degrada el comportamiento, aunque el texto de la model card queda truncado en ese punto.

Una innovación destacable es la separación explícita entre conocimiento en pesos y políticas en prompt: la selección de herramienta reside en los pesos, pero dos reglas de política (ejecutar primero el comando de render del proyecto y no inventar rutas) deben declararse en el system prompt o en la descripción del esquema para que el modelo las respete de forma fiable.

## Capacidades

- Generación de ficheros `.tsx` completos de composiciones Remotion (React + TypeScript) a partir de un prompt corto.
- Llamada a herramientas de agente de código: selección de herramienta adecuada, argumentos conformes al esquema JSON, búsqueda de rutas con `list_dir`, `find_files` o `search_file_line` en lugar de invención.
- Reintento con argumento corregido tras una llamada fallida, en lugar de repetir la llamada errónea.
- Generalización a esquemas de herramientas no vistos durante el entrenamiento (evaluado con un esquema de 4 herramientas).
- Capacidad de visión conservada: descripción del contenido real de un fotograma renderizado a través de `--mmproj`.
- Salida de tool calls en formato `<tool_call>` convertible a `tool_calls` de OpenAI mediante `--jinja` en llama.cpp.
- Soporte multilingüe limitado a inglés y tailandés; los ejemplos de prueba incluyen prompts en tailandés.
- Modo de razonamiento (etiquetas think) disponible en el modelo base, aunque el autor recomienda desactivarlo.

## Casos de uso

- Generación de composiciones Remotion en producción: el modelo escribe ficheros `.tsx` completos con cierre y exports correctos a partir de una descripción breve, lo que permite prototipar tarjetas de título, transiciones y animaciones sin escribir el boilerplate manualmente.
- Agente de código integrado en un repositorio Remotion: con el system prompt adecuado, ejecuta el comando de render del proyecto (`npm run render -- <composición> <salida>`) como primer paso, en lugar de encadenar `ffprobe` con `grep`, lo que reduce fallos en pipelines de CI/CD.
- Edición asistida de texto en composiciones: ante una petición como cambiar una cadena en una tarjeta, invoca `search_file_line` con la ruta y el término de búsqueda correctos, localizando la ocurrencia antes de editar.
- Depuración visual de composiciones: con el `mmproj` cargado, el modelo recibe una captura de un fotograma renderizado y describe qué hay realmente en pantalla, útil para verificar que la animación coincide con lo esperado.
- Automatización de tareas de mantenimiento en el repositorio: selecciona entre herramientas como `apply_patch`, `read_file`, `shell_command`, `find_files` o `edit_file_tool` según la intención del usuario, con argumentos que respetan el esquema declarado.
- Asistente local en hardware de consumo: al ocupar 2,62 GiB en Q4_K_M, puede desplegarse en un portátil con GPU de 6 GB (RTX 4050 Laptop según el autor) o incluso en CPU sin offload, lo que facilita entornos de desarrollo sin acceso a infraestructura en la nube.
- Evaluación de robustez de esquemas de herramientas: sirve como banco de pruebas para comprobar cómo se comporta un modelo de 4B ante esquemas nuevos, dado que el autor midió 5/5 argumentos sensatos con un esquema de 4 herramientas no visto en entrenamiento.

## Benchmarks y rendimiento

El autor publica una evaluación propia sobre RTX 4050 Laptop (6 GB), 4 bits, greedy, con 10 prompts de tool calling (5 con esquema estilo Bionic y 5 con un esquema de 4 herramientas no entrenado):

| Metrica | Build anterior | Este build |
|---|---|---|
| La llamada coincide con el esquema | 10/10 | 10/10 |
| Herramienta correcta para la petición | 8/10 | 10/10 |
| Argumentos sensatos (esquema + política) | 8/10 | 9/10 |
| Esquema no visto de 4 herramientas, argumentos sensatos | 4/5 | 5/5 |
| Calidad de código Remotion (cierre / exports / comportamiento) | 0,867 | 0,867 (sin regresión) |

Comparativa de política con y sin regla en el prompt (misma máquina, greedy):

| Adaptador | Sin regla | Con regla |
|---|---|---|
| Modelo base | `ffprobe … \| grep` | `list_dir` (ignora la petición) |
| Este build | `ffprobe … \| grep` | `npm run render -- GeneratedTitleCard output/…mp4` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,62 GiB para el modelo de texto en Q4_K_M más 641 MiB para el `mmproj` en f16; en total unos 3,3 GiB de pesos, más overhead de contexto KV.
- GPU recomendadas: el autor valida el funcionamiento en RTX 4050 Laptop (6 GB). Cualquier GPU consumer con 6 GB o más debería alojar el modelo; con 8 GB o más hay margen para contexto amplio.
- Cabe en GPU consumer: sí, en tarjetas de 6 GB en adelante (RTX 4050/4060/3060, etc.). También funciona en CPU sin offload, según el smoke test del autor.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`, `llama-server`), LM Studio (runtime llama.cpp 2.80.1+). Se requiere llama.cpp b12823 o superior; el export se probó en b12973. Versiones anteriores fallan con `tensor 'blk.0.ssm_beta.weight' not found`.
- Contexto práctico: cargar los 262.144 tokens declarados agota la memoria en equipos convencionales; el autor recomienda 8.192–16.384.
- Latencia y throughput: no disponible (no se publican cifras de tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B Remotion — tool use (este) | 4,33 B | 262.144 declarados (8K–16K recomendado) | Fine-tune LoRA para Remotion/React y tool calling de agente de código, con visión | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4,33 B | no disponible en la informacion | Modelo generalista multimodal | no disponible en la informacion | Hugging Face |
| qwen35-4b-remotion (build anterior del mismo autor) | 4,33 B | no disponible en la informacion | Remotion, sin tool calling efectivo (`lora_B` a cero) | no disponible en la informacion | GGUF en Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La selección de herramienta está en los pesos, pero dos políticas (render primero, no inventar rutas) no son fiables sin declararlas en el system prompt o en la descripción del esquema; el autor lo mide explícitamente.
- La regla 2 alcanza a los argumentos de la herramienta, pero no puede impedir una ruta inventada escrita dentro de un comando de shell; es una limitación conocida, no una garantía.
- El modo de razonamiento (etiquetas think) habilitado degrada el comportamiento; el autor recomienda `enable_thinking = false`.
- El ajuste se entrenó sobre solo 9 trayectorias de tool calling, lo que limita la generalización a dominios y esquemas muy alejados del entorno Remotion/CollageKit.
- Idiomas declarados únicamente inglés y tailandés; el rendimiento en castellano no está evaluado.
- Requiere llama.cpp b12823+ o LM Studio con runtime llama.cpp 2.80.1+; versiones anteriores fallan al cargar el modelo.
- El fichero `mmproj` es obligatorio para visión; sin él el modelo funciona solo con texto y no ve imágenes.
- Cargar el contexto completo de 262.144 tokens agota la memoria en equipos normales.
- Riesgo de alucinación de rutas y nombres de script persistente pese al entrenamiento, según reconoce el autor.
- No se han publicado evaluaciones de sesgos ni de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales que conviene revisar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamesedit/qwen3.5-4b-remotion-tooluse-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Build anterior del mismo autor: `qwen35-4b-remotion` (referenciado en la model card; URL exacta no disponible en la información proporcionada)
- Repositorio Remotion: no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
