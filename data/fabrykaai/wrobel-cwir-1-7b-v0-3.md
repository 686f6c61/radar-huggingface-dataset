# FabrykaAI/Wrobel-Cwir-1.7B-v0.3

## Resumen

Wrobel-Cwir-1.7B-v0.3 es un modelo de lenguaje de 1,73 mil millones de parámetros desarrollado por Fabryka AI / SlayerLab (Arkadiusz Słota), orientado a funcionar como agente autónomo de ingeniería de software dentro de entornos de tool calling multi-turno como Oh-My-Pi (OMP) y runtimes compatibles con OpenAI. Su idioma principal es el polaco y su arquitectura es `Lfm3ForCausalLM`, derivada de LiquidAI/LFM3-1.7B-Base, con 24 capas híbridas ShortConv y Grouped-Query Attention con RoPE de 128.000.

El problema que aborda es el deterioro que sufren los checkpoints de function calling de un solo turno al integrarse en harnesses de agentes coding reales: el modelo predecesor (v0.2) obtenía un 24,64 % (17/69) de aciertos en el benchmark de decisiones OMP v19.7.1, donde se requiere sostener bucles de herramientas de 11K-32K tokens sobre 12 esquemas concurrentes, emitir parches estructurados `@@` con campo obligatorio `i`, coordinar subagentes (`task` → `wait`), formular preguntas estructuradas (`ask`) y abstenerse de llamar herramientas durante diálogo ordinario en polaco.

La versión v0.3 se ha ajustado directamente desde v0.2 con SFT sobre trayectorias multi-turno de 32K verificadas por ejecución, alcanzando un 62,32 % (43/69) en `action_acc` sobre OMP. Es relevante ahora por su reducido requisito de memoria (1,02-1,72 GiB en cuantizaciones `Q4_K_M` / `Q8_0`) y su enfoque en evaluación incremental de decisiones multi-paso, no en chat de un solo turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM (24 capas híbridas: gated ShortConv + Grouped-Query Attention, RoPE 128.000) |
| Parametros totales | 1.728.801.536 (1,73B), embeddings de entrada y salida compartidos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (GGUF disponible en SlayerLab/Wrobel-Cwir-1.7B-v0.3-GGUF); bf16 en safetensors |
| Idiomas soportados | Polaco (principal), ingles |
| Licencia | LFM Open License v1.0 (licencia `other` en el Hub, `license_name: lfm1.0`) |
| Formato de pesos | safetensors (transformers, requires custom_code) y GGUF |

Datos adicionales: linaje `LiquidAI/LFM3-1.7B-Base` → `SlayerLab/Wrobel-1.7B-Preview` → `SlayerLab/Wrobel-Cwir-1.7B-v0.2` → SFT multi-turno v0.3 (32K); SHA256 de pesos bf16 `d656754947043e30133239d48a5a15b7fb8c62ed4081c187fed0d06fb4586dcd`.

## Arquitectura y entrenamiento

La arquitectura es híbrida: 24 capas que combinan convolución de corto alcance con compuerta (ShortConv) y atención de consultas agrupadas (GQA), con codificación posicional rotatoria de 128.000. El ajuste SFT v0.3 se realizó desde `SlayerLab/Wrobel-Cwir-1.7B-v0.2` durante 2 épocas (30 pasos de optimizador, batch global 16, lr pico 2e-5 con decaimiento coseno, warmup 0,10, bf16) sobre 1 GPU NVIDIA H200 (141 GB), con 586 s de tiempo de pared y pico de 36,85 GiB de VRAM. Las secuencias usan ventana de 32.768 tokens con formato aislado de episodio único —sin empaquetado cruzado— para evitar que el estado convolucional de ShortConv se filtre entre episodios; la pérdida de entropía cruzada se enmascara exclusivamente a los tramos de decisión del asistente y de llamadas a herramientas (0,31M tokens con pérdida sobre 3,30M tokens de entrenamiento por época).

La pérdida de validación en OMP bajó de 0,9029 (inicialización v0.2) a 0,6673 (época 1) y 0,6496 (época 2, seleccionada). El dataset congelado (N = 266: 239 de entrenamiento / 27 de validación estratificada) abarca 7 familias de tareas (`code_edit_lark = 70`, `html_game_fix = 38`, `delegate = 37`, `ask_design = 31`, `web_lookup = 30`, `find_read_raw = 20`, `chat_pl = 23`, `identity = 17`). Se generó localmente con un profesor denso de 27,85B de pesos abiertos (`Muse-Glimmer-1.0-30B`, Apache-2.0) y se filtró mediante pruebas unitarias con `bubblewrap` (`unittest` / `node --test`), comprobaciones de DOM y eventos en Chromium headless y 15 controles deterministas de protocolo, descontaminación y PII, sin salidas de modelos cerrados o propietarios.

## Capacidades

- Generación de texto en polaco e inglés, con especial foco en conversación polaca de múltiples turnos.
- Llamada a herramientas (tool calling / function calling) con sintaxis XML propia de LFM3, válida en el 98,55 % de los casos evaluados.
- Operación como agente multi-paso dentro de `oh-my-pi` (OMP v19.7.1), con 12 herramientas: `read, bash, edit, ask, eval, glob, grep, task, wait, todo, web_search, write`.
- Emisión de parches unificados con sintaxis `@@` (100 % de validez en tareas `edit`) y campo obligatorio de intención `i` (100 % de presencia).
- Coordinación de subagentes (`task` → `wait`) y formulación de preguntas estructuradas de aclaración (`ask`).
- Contención en diálogo plano: evita invocar herramientas cuando el usuario mantiene una conversación normal en polaco (2/2 en el desglose de `chat_pl`).
- Identidad de la interfaz OMP TUI, con NFD/NFC normalizado (`Wróbel-Ćwir`, 100 % en la evaluación de identidad).
- Edición de código y corrección de ficheros HTML/juegos mediante herramientas de lectura/escritura y ejecución.
- Inferencia local con llama.cpp (`--jinja`, decodificación greedy, `enable_thinking = False`).
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito (`thinking` desactivado en la evaluación).

## Casos de uso

- Agente de edición de código en local: el modelo recibe un repositorio y una tarea de parche, emite llamadas `read`/`grep`/`edit` con hunks `@@` y campo `i`, y verifica el resultado con `bash` y pruebas unitarias. Adecuado por su entrenamiento específico en trayectorias de 32K tokens y en formato de parche validado al 100 %.
- Coordinación de subagentes en pipelines largos: el modelo delega subtareas con `task` y espera resultados con `wait`, capacidad que pasa del 33,3 % (4/12) en v0.2 al 100 % (12/12) en v0.3 sobre la familia `delegate`.
- Atención al usuario en polaco con intervención mínima del agente: en conversación ordinaria el modelo no dispara herramientas (2/2 en `chat_pl`), lo que permite usarlo como asistente conversacional en polaco dentro de la misma interfaz de agente.
- Búsqueda y consulta web estructurada: encadena `web_search` con `read`/`grep` para responder preguntas con contexto de 32K tokens (5/8 en `web_lookup` en 1.7B v0.3).
- Depuración de juegos HTML en el navegador: usa `bash`, `edit` y `eval` para corregir fallos de DOM y eventos, con verificación mediante Chromium headless en el dataset de entrenamiento (6/12 en `html_game_fix`).
- Clarificación de requisitos en diseño de software: en lugar de inventar una implementación, emite preguntas estructuradas mediante `ask` (4/6 en `ask_design`).
- Despliegue en estaciones de desarrollo con poca VRAM: con pesos en `Q4_K_M` el modelo ocupa del orden de 1,02 GiB y en `Q8_0` del orden de 1,72 GiB, lo que permite ejecutar rutinas de agente en CPU o en GPU consumer de gama media.

## Benchmarks y rendimiento

Todos los datos proceden de la evaluación del autor en GGUF `Q8_0` con llama.cpp (`b13561`, `--jinja`), decodificación greedy (`temperature = 0.0`, `enable_thinking = False`).

Benchmark de decisiones OMP v19.7.1 (27 episodios, 69 turnos):

| Metrica | 1.7B v0.2 | 1.7B v0.3 | 2.5B v0.3 |
|---|---:|---:|---:|
| `action_acc` global (n = 69) | 24,64 % (17/69) | 62,32 % (43/69) | 60,87 % (42/69) |
| Campo obligatorio `i` presente | 73,21 % | 100,00 % | 100,00 % |
| Sintaxis `@@` en `edit` | 66,67 % | 100,00 % | 100,00 % |
| Sintaxis XML de tool call LFM3 valida | 91,30 % | 98,55 % | 98,55 % |
| Identidad OMP TUI (`Wróbel-Ćwir` NFC) | 0,00 % | 100,00 % | 100,00 % |

Desglose por familia de tarea (recuentos exactos, n por familia pequeño):

| Familia (n turnos) | 1.7B v0.2 | 1.7B v0.3 | 2.5B v0.3 |
|---|---:|---:|---:|
| `code_edit_lark` (21) | 8/21 (38,1 %) | 10/21 (47,6 %) | 10/21 (47,6 %) |
| `delegate` (12) | 4/12 (33,3 %) | 12/12 (100,0 %) | 12/12 (100,0 %) |
| `html_game_fix` (12) | 2/12 (16,7 %) | 6/12 (50,0 %) | 5/12 (41,7 %) |
| `web_lookup` (8) | 3/8 (37,5 %) | 5/8 (62,5 %) | 6/8 (75,0 %) |
| `ask_design` (6) | 0/6 (0,0 %) | 4/6 (66,7 %) | 2/6 (33,3 %) |
| `find_read_raw` (6) | 0/6 (0,0 %) | 2/6 (33,3 %) | 3/6 (50,0 %) |
| `chat_pl` restraint (2) | 0/2 (0,0 %) | 2/2 (100,0 %) | 2/2 (100,0 %) |
| `identity` (2) | 0/2 (0,0 %) | 2/2 (100,0 %) | 2/2 (100,0 %) |

Tool calling en polaco (`NARZĘDZIA-PL`) e instrucciones (`IFEVAL-PL v4`):

| Benchmark / Eje | 1.7B v0.2 | 1.7B v0.3 | 2.5B v0.3 |
|---|---:|---:|---:|
| `NARZĘDZIA-PL` macro (N = 160, 40×4) | 84,38 % | 81,25 % | 69,37 % |
| Eje `A`: llamada directa a herramienta (n = 40) | 72,5 % (29/40) | 80,0 % (32/40) | 85,0 % (34/40) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- Inferencia en bf16: el entrenamiento usó 36,85 GiB de VRAM de pico sobre H200; para inferencia en bf16 con contexto de 32K se requiere una GPU de gama alta (A100, H100, H200) o partición equivalente.
- Inferencia cuantizada: entre 1,02 y 1,72 GiB de memoria según cuantización (`Q4_K_M` / `Q8_0`), según declara el autor.
- GPU consumer: con 1,02-1,72 GiB de pesos el modelo cabe en cualquier GPU consumer con al menos 4 GB de VRAM (por ejemplo RTX 3060, RTX 4060, RTX 4090) y también en CPU.
- Opciones de despliegue: llama.cpp (versión b13561, opción `--jinja`), GGUF de `SlayerLab/Wrobel-Cwir-1.7B-v0.3-GGUF`; en formato original, transformers con `custom_code`. Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- Latencia y throughput: no disponible (no se han publicado mediciones de tokens por segundo).
- Consideración de contexto: el entrenamiento se hizo con ventana de 32.768 tokens y formato de episodio aislado; el uso de empaquetado entre episodios puede degradar el estado convolucional de ShortConv.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OMP v19.7.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wrobel-Cwir-1.7B-v0.2 | 1,73B | 32K | 24,64 % (17/69) | LFM 1.0 | safetensors en Hub |
| Wrobel-Cwir-1.7B-v0.3 | 1,73B | 32K | 62,32 % (43/69) | LFM 1.0 | safetensors y GGUF |
| Wrobel-Cwir-2.5B-v0.3 | 2,46B (36 capas) | 32K | 60,87 % (42/69) | LFM 1.0 | safetensors y GGUF |
| LiquidAI/LFM3-1.7B-Base | 1,7B | no disponible en la informacion | no disponible | no disponible | safetensors en Hub |

La comparación directa con modelos de la misma categoría (unos 1,7B de parámetros orientados a polaco o a tool calling) está limitada: el autor solo referencia su propio linaje y el modelo base `LiquidAI/LFM3-1.7B-Base`. No se dispone de resultados comparativos con otras familias en el mismo harness OMP.

## Limitaciones y advertencias

- Sesgos conocidos: no hay estudios de sesgo publicados en la informacion disponible; el modelo se ha entrenado sobre un dataset pequeño (N = 266 episodios) generado por un profesor y filtrado por controles deterministas, no sobre datos web a gran escala.
- Riesgo de alucinación: sin evaluación específica de factualidad. En tareas como `find_read_raw` (2/6) y `code_edit_lark` (10/21) la precisión de las decisiones del agente es modesta, por lo que las herramientas y los resultados deben verificarse externamente.
- Limitaciones de contexto e idioma: la ventana de trabajo es 32.768 tokens; el comportamiento fuera de ese rango no se ha caracterizado. El foco es el polaco y el inglés; otros idiomas no están declarados como soportados.
- Especificidad del harness: el ajuste se hizo para OMP v19.7.1 con 12 herramientas y sintaxis XML de tool calling LFM3. El rendimiento en otros harnesses o con otros esquemas de herramientas puede diferir sustancialmente.
- `enable_thinking` debe estar desactivado en la evaluación reportada; los resultados con el modo de razonamiento activo no se han publicado.
- Licencia: LFM Open License v1.0 (etiquetada como `other`); es necesario revisar el fichero LICENSE incluido para condiciones de uso comercial y redistribución.
- Datos de evaluación con n pequeño: los recuentos por familia oscilan entre 2 y 21 turnos, por lo que las diferencias entre versiones pueden tener gran varianza muestral.
- Requiere código personalizado en transformers (`custom_code`), lo que implica dependencia de `trust_remote_code` al cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FabrykaAI/Wrobel-Cwir-1.7B-v0.3
- Modelo base intermedio: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.2
- Cuantizaciones GGUF: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.3-GGUF
- Hermano de mayor profundidad: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.3
- Modelo base original: LiquidAI/LFM3-1.7B-Base (referenciado en la model card; no se proporciona URL directa)
- Licencia: fichero LICENSE del repositorio del modelo
- Otros enlaces (paper, blog, repositorio de análisis diferencial): no disponibles en la búsqueda web.
