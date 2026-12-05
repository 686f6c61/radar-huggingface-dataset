# jstarks/Qwen4-35B-A3B-Weight-Space-Programming

## Resumen

Qwen4-35B-A3B Weight-Space Programming es un adaptador LoRA en formato GGUF desarrollado por el usuario jstarks para el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. El adaptador no modifica la arquitectura ni los pesos del modelo base: se aplica en tiempo de inferencia sobre la capa `output.weight` y esta disenado para corregir debilidades concretas del modo no-thinking en tareas agenticas, como el enrutamiento de llamadas a herramientas, la generacion de comandos de shell y la recuperacion ante errores.

La innovacion tecnica principal es el uso de una proyeccion de Woodbury en subespacio dual con resolucion exacta en FP64 y regularizacion ridge sobre el espacio nulo, calculada a partir de estados ocultos normalizados de 2048 dimensiones extraidos del `lm_head`. El resultado es un adaptador de rango 18 que ocupa solo 17,19 MiB y que, segun el autor, mejora la puntuacion global de una auditoria de 160 tareas del 85,6% al 88,1% sin degradar el rendimiento en modo thinking.

Es relevante ahora porque demuestra una via de bajo coste computacional para especializar modelos MoE grandes en comportamiento agentico mediante programacion en espacio de pesos, en lugar de fine-tuning completo o RLHF. El adaptador se distribuye bajo licencia Apache-2.0 y requiere llama.cpp en version b12973 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 18) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 4.506.624 (adaptador); modelo base: 35.000 millones (aproximado, segun nomenclatura) |
| Parametros activos | 3.000 millones (modelo base, segun nomenclatura A3B) |
| Longitud de contexto | 8192 tokens (configuracion recomendada `--fit-ctx 8192`) |
| Tipos de cuantizacion | GGUF (adaptador); modelo base en Q4_K_M y MTP en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El adaptador se construye mediante una resolucion cerrada de Woodbury en subespacio dual con ridge sobre el espacio nulo, calculada en FP64 exacta. El proceso parte de estados ocultos normalizados de 2048 dimensiones (`emb[:2048]`) obtenidos del `lm_head` mediante `llama-server.exe --embeddings --pooling last`, y utiliza las plantillas Jinja exactas de Qwen4 a traves del endpoint `/apply-template`. El ajuste se realiza sobre 45 prompts de preservacion (con `iso_norm_ret = 0.98895` y `pres_leak_rms = 0.0000`) y 33 ejemplos de steering disjuntos, lo que produce un adaptador de rango 18 sobre `output.weight`.

El modelo base Qwen4-35B-A3B es un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos, e incluye un modulo MTP (multi-token prediction) que actua como modelo borrador para decodificacion especulativa. El adaptador no altera los pesos del modelo base ni su tokenizador: se aplica como delta de bajo rango en la capa de salida, con un factor de escala recomendado de 0,50. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre el uso de RLHF o DPO en el mismo.

## Capacidades

- Generacion de texto y razonamiento en modo thinking y no-thinking, heredadas del modelo base.
- Razonamiento matematico (evaluado en GSM8K con 38/40 aciertos) y generacion de codigo (evaluado en HumanEval con 28/30 aciertos).
- Soporte de tool calling y function calling, con mejora especifica en el enrutamiento de llamadas (`S3_ROUTER` pasa de 3/5 a 5/5).
- Comportamiento agentico multi-paso, incluyendo generacion de comandos de shell (`EST_NL2BASH` pasa de 12/20 a 15/20).
- Recuperacion ante errores en flujos agenticos (`S9_ERR_RECOV`).
- Capacidad de decodificacion especulativa mediante el modulo MTP del modelo base.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de automatizacion de shell: el adaptador mejora la generacion de comandos `ls`/`find` y reduce la reticencia a explorar el sistema de archivos, lo que lo hace adecuado para asistentes de terminal y pipelines de operaciones.
- Enrutamiento de herramientas en asistentes conversacionales: la mejora en `S3_ROUTER` (de 60% a 100%) lo hace util para sistemas que deben decidir que herramienta invocar en cada turno sin modo thinking.
- Agentes de codigo en produccion: mantiene el rendimiento en HumanEval (28/30) mientras mejora el comportamiento agentico, por lo que puede integrarse en pipelines de CI/CD que requieran llamadas a herramientas y ejecucion de comandos.
- Recuperacion ante errores en flujos multi-paso: la correccion de rechazos en prosa en `S9_ERR_RECOV` permite construir agentes que reintentan y corrigen sin intervencion humana.
- Despliegue en hardware de consumo: al ser un adaptador de 17,19 MiB sobre un modelo Q4_K_M, puede ejecutarse con llama.cpp en equipos con GPU de gama alta para consumidor.
- Evaluacion de tecnicas de programacion en espacio de pesos: el repositorio incluye scripts de auditoria, construccion y barrido de Pareto, util para investigadores que quieran replicar o extender el metodo.
- Asistentes con modo thinking preservado: el adaptador mantiene el 93,3% en tareas de razonamiento thinking, por lo que puede usarse en aplicaciones que alternan entre modos segun la tarea.

## Benchmarks y rendimiento

| Metrica (160 tareas) | Baseline Q4_K_M + MTP | WSP LoRA (escala 0,50) | Delta |
|---|---:|---:|---:|
| Total global (160 tareas) | 137/160 (85,6%) | 141/160 (88,1%) | +2,5% (+4 tareas) |
| NT_agent100 (100 tareas no-thinking) | 81/100 (81,0%) | 85/100 (85,0%) | +4,0% (+4 tareas) |
| TH_probe60 (60 tareas thinking) | 56/60 (93,3%) | 56/60 (93,3%) | 0,0% (preservado) |
| S3_ROUTER (no-thinking) | 3/5 (60,0%) | 5/5 (100,0%) | +40,0% |
| EST_NL2BASH (no-thinking) | 12/20 (60,0%) | 15/20 (75,0%) | +15,0% (avg_tok 90,6 -> 77,0) |
| EST_GSM8K (no-thinking + thinking, 40 tareas) | 38/40 (95,0%) | 38/40 (95,0%) | Preservado |
| EST_HUMANEVAL (no-thinking + thinking, 30 tareas) | 28/30 (93,3%) | 28/30 (93,3%) | Preservado |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Qwen4-35B-A3B en Q4_K_M, que por su tamano requiere varias decenas de GB.
- GPU recomendadas: no disponible; el modelo base de 35.000 millones de parametros en Q4_K_M no cabe en GPU de consumo individual y requiere configuraciones multi-GPU o GPU de datacenter (A100, H100).
- Cabe en consumer GPU: el adaptador en si (17,19 MiB) es trivial, pero el modelo base Q4_K_M no cabe en una RTX 4090 individual.
- Opciones de despliegue: llama.cpp version b12973 o superior, con `llama-server` y los flags `--lora-scaled`, `--spec-type draft-mtp`, `--fit on --fit-ctx 8192 --jinja`.
- Latencia y throughput: no disponible; el autor reporta una reduccion de tokens medios en `EST_NL2BASH` de 90,6 a 77,0 con el adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento agentico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B + WSP LoRA | 35B totales / 3B activos | 8192 | 141/160 (88,1%) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B baseline | 35B totales / 3B activos | 8192 | 137/160 (85,6%) | Apache-2.0 | Hugging Face |
| Otros adaptadores LoRA para Qwen4 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Aplicar el adaptador con escala mayor o igual a 1,0 sesga en exceso las llamadas a herramientas y verbos de shell en `EST_NL2BASH` (35/50 con escala 1,0 y 28/50 con escala 1,5); la escala 0,50 es el punto optimo de Pareto.
- `S5_TURN2_JSON` empeora de 3/3 a 2/3 en modo no-thinking, aunque el modo thinking se mantiene en 56/60.
- El adaptador solo modifica `output.weight`; no corrige sesgos ni alucinaciones internas del modelo base.
- Requiere llama.cpp b12973 o superior y flags especificos; no es compatible con otros runtimes sin conversion.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- No hay informacion sobre sesgos conocidos, limitaciones de idioma ni evaluaciones de seguridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de los resultados reportados por el autor.
- El adaptador esta disenado para el modo no-thinking agentico; su uso en otros dominios no ha sido evaluado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/jstarks/Qwen4-35B-A3B-Weight-Space-Programming
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del modelo base: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
