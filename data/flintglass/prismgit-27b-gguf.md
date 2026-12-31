# flintglass/PrismGit-27B-GGUF

## Resumen

PrismGit-27B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) del ajuste fino PrismGit-27B, desarrollado por flintglass sobre el modelo base Qwen/Qwen3.8-27B. Se trata de un especialista en Git CLI y release engineering, entrenado para generar y ejecutar scripts de Bash y Git no interactivos que funcionan contra repositorios locales reales.

El modelo resuelve un problema muy concreto: los asistentes genericos fallan con frecuencia en operaciones de control de versiones no triviales (rebase --onto, cherry-pick selectivo, recuperacion con reflog/fsck, git bisect automatizado, squash no interactivo, stash acotado por rutas, worktrees vinculados, format-patch/am, plumbing de Git, resolucion de conflictos, sincronizacion con remotos bare). Para ello se entrena sobre el corpus sintetico flintglass/PrismGit-Hard-Corpus, con verificacion de ejecucion en repositorios temporales tanto visibles como adversarios ocultos.

Es relevante ahora porque demuestra un patron de entrenamiento orientado a "execution-verified" para tareas DevOps: no basta con que el script parezca correcto, debe pasar la ejecucion real contra un repositorio oculto. Con 26.896 millones de parametros, cuantizacion Q4_K_M (15,59 GB) y compatibilidad con llama.cpp y Ollama, es desplegable en una unica GPU de consumo alta o en servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.8-27B) |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el Quickstart del autor lanza llama-server con -c 8192 |
| Tipos de cuantizacion | Q4_K_M (GGUF); el autor no declara otras variantes en la informacion disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo PrismGit-27B-Q4_K_M.gguf, 15,59 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de ~26,9 B de parametros. Sobre esa base, flintglass aplica un ajuste fino mediante adaptador PEFT LoRA (publicado como flintglass/PrismGit-27B) y distribuye el resultado cuantizado a Q4_K_M en GGUF. El proceso de seleccion de checkpoint fue estricto: solo sobre el conjunto de validacion, con best_epoch=2.

El entrenamiento se realizo exclusivamente sobre el dataset sintetico flintglass/PrismGit-Hard-Corpus, generado con google/gemma-4-26b-a4b-it y verificado en vivo con la CLI oficial de git contra un repositorio visible y un repositorio oculto adversario. Cada script generado se ejecuta en repositorios temporales aislados y se evalua el exito de la tarea completa (no solo la sintaxis). No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO.

Destaca la metodologia "execution-verified" con evaluacion dual visible/oculta, que penaliza atajos que solo funcionan en el repositorio de ejemplo y exige generalizacion a operaciones Git complejas. El modelo tambien reduce la verbosidad de salida: de 423,6 a 192,1 tokens medios por respuesta en el conjunto hard_test (n=500), una reduccion del 54,7% frente al modelo base identico.

## Capacidades

- Generacion de scripts de Bash y Git no interactivos, orientados a ejecucion automatizada y no a uso manual.
- Operaciones Git avanzadas: rebase --onto, cherry-pick selectivo, recuperacion con reflog/fsck, git bisect run, squash/autosquash no interactivo, stash acotado por rutas, merges con resolucion de conflictos, worktrees vinculados.
- Formatos de parche y sincronizacion: format-patch, git am, etiquetas anotadas, plumbing de Git, sync y bundles contra remotos bare.
- Higiene de repositorio: limpieza con .gitignore, division de commits y hooks de Git.
- Razonamiento de varios pasos sobre estado de repositorio (lectura de log, ramas, reflog, etc.) para construir la secuencia de comandos correcta.
- Ajuste a interfaces de linea de comandos (CLI) dentro de entornos automatizados.
- Compatibilidad de despliegue declarada: llama.cpp y Ollama; tags del Hub indican tambien git, devops, cli, version-control, bash, execution-verified, endpoints_compatible y conversational.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento explicito (thinking mode): no documentado en la informacion disponible.

## Casos de uso

- Automatizacion de rebase y cherry-pick en pipelines: el modelo genera secuencias de comandos no interactivas (rebase --onto, cherry-pick selectivo) que pueden ejecutarse en un runner de CI para portar cambios entre ramas sin intervencion humana, aprovechando su entrenamiento especifico en esas operaciones.
- Recuperacion de repositorios danados: tras un estado inconsistente (commit perdido, rama movida por error), el modelo produce scripts basados en reflog y fsck para localizar y restaurar commits; su evaluacion frente a repositorios ocultos reduce el riesgo de scripts que solo funcionan en casos triviales.
- Bisectado automatico de regresiones: construir invocaciones de git bisect run con el comando de prueba adecuado, para que un pipeline identifique automaticamente el commit que introdujo un fallo.
- Gestion de parches en flujos de contribucion: generar y aplicar parches con git format-patch y git am, incluyendo etiquetas anotadas, en entornos con revision por correo o sin acceso directo al remoto.
- Limpieza de historia y splitting de commits: dividir commits grandes en cambios logicos, aplicar autosquash no interactivo y limpiar ficheros no deseados con .gitignore antes de abrir una pull request.
- Sincronizacion con remotos bare y bundles en entornos aislados: preparar comandos de sincronizacion, bundles y clone/fetch desde remotos locales, util en entornos air-gapped o de auditoria sin SSH/HTTPS externos.
- Resolucion asistida de conflictos en merges: generar planes de resolucion y comandos de merge asociados en entornos controlados, apoyandose en la ventana de contexto configurable (ej. 8192 tokens en llama.cpp) para incluir el estado del repositorio.
- Asistencia en hooks de Git: redactar hooks (pre-commit, pre-push) para validaciones de higiene de commits y politicas de rama.
- Entrenamiento y evaluacion de modelos DevOps: el corpus y el protocolo visible/oculto sirven como referencia para construir pipelines de evaluacion de agentes de CLI con verificacion de ejecucion real.

## Benchmarks y rendimiento

Resultados declarados por el autor en hard_test (n=500), comparando el modelo base identico y otros modelos. Las metricas son propiedad del autor y no estan replicadas en la informacion disponible.

| Modelo | All-Git Pass@1 | Higiene | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismGit-27B (27B denso) | 74,20% | 97,8% | 77,8% | 74,2% | 192,1 |
| Qwen/Qwen3.8-27B (base identico) | 71,20% | 96,4% | 76,0% | 71,2% | 423,6 |
| Gemma-4-31B-IT | 70,20% | 99,8% | 73,8% | 70,2% | 261,7 |
| Qwen3.8-27B | 63,80% | 95,4% | 67,8% | 63,8% | 406,1 |
| DeepSeek-V3.2 | 55,60% | 97,2% | 59,0% | 55,6% | 386,4 |
| Qwen3.6-35B-A3B | 53,40% | 91,2% | 57,2% | 53,4% | 475,1 |
| GPT-OSS-120B | 46,00% | 97,0% | 51,0% | 46,0% | 570,6 |

Notas del autor: seleccion de checkpoint estricta solo sobre validacion (best_epoch=2); mejora de +3,00 puntos en All-Git Pass@1 respecto al base identico; reduccion del 54,7% en tokens medios de salida. Las tareas evaluadas cubren repositorios locales y remotos bare locales, sin remotos SSH/HTTPS externos ni editores TUI interactivos.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 15,59 GB; en la practica se recomienda reservar entre ~17 y 20 GB de VRAM para pesos, cache KV y overhead del runtime, dependiendo de la longitud de contexto (el Quickstart usa -c 8192).
- GPU recomendadas: A100 40/80 GB, H100, L40S o equivalentes de clase servidor; en GPU de consumo, RTX 4090 (24 GB) o RTX 3090 (24 GB) son las opciones realistas para Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (4090/3090). Por debajo de 24 GB no encaja directamente en Q4_K_M y requeriria cuantizaciones mas agresivas no publicadas por el autor.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, y cualquier runtime GGUF compatible. Los tags del Hub incluyen endpoints_compatible y conversational.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Tamano del repositorio en el Hub: 16,7 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea (All-Git Pass@1, segun autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismGit-27B-GGUF | ~26,9 B densos | no disponible (ejemplo con -c 8192) | 74,20% | Apache-2.0 | GGUF en Hugging Face; adaptador LoRA en flintglass/PrismGit-27B |
| Qwen/Qwen3.8-27B (base) | ~26,9 B densos | no disponible | 71,20% (configuracion "Identical Base") | no disponible | Hugging Face |
| Gemma-4-31B-IT | 31 B (indicado por nombre) | no disponible | 70,20% | no disponible | Hugging Face |
| Qwen3.6-35B-A3B | 35 B totales / 3 B activos | no disponible | 53,40% | no disponible | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 55,60% | no disponible | no disponible |
| GPT-OSS-120B | 120 B (indicado por nombre) | no disponible | 46,00% | no disponible | no disponible |

La comparativa se limita a las cifras publicadas por el autor en la model card; no se dispone de datos independientes de contexto, licencias ni disponibilidad de los modelos de referencia.

## Limitaciones y advertencias

- Evaluacion sintetica y autodeclarada: todos los benchmarks provienen del autor, con evaluacion sobre repositorios locales y remotos bare locales; no cubren remotos SSH/HTTPS externos ni editores interactivos del tipo TUI.
- Riesgo de alucinacion en comandos Git: aunque el entrenamiento sea execution-verified, en producción conviene ejecutar los scripts en entornos aislados con permisos acotados y revisar los efectos antes de aplicarlos sobre repositorios reales.
- Sesgo hacia el dominio Git/CLI: el ajuste fino esta especializado; puede degradar el rendimiento en tareas generales de conversacion o programacion frente al modelo base. No se han publicado datos de retencion en capacidades genericas.
- Idiomas: no disponibles; la especializacion en scripts de Bash y Git sugiere produccion mayoritaria en ingles y comandos, pero no hay declaracion oficial.
- Contexto y cuantizacion: la cuantizacion Q4_K_M introduce perdida de precision que puede afectar a tareas que dependen de salidas extensas; no se documenta la longitud de contexto soportada en la informacion disponible.
- Licencia: Apache-2.0 permite uso comercial y modificaciones, pero se recomienda conservar atribucion y avisos de licencia del modelo base y del corpus, y verificar las condiciones del modelo base Qwen/Qwen3.8-27B y del dataset en el Hub.
- Reproducibilidad: no se especifican hiperparametros, numero de tokens de entrenamiento ni descripcion completa del dataset; la replicacion independiente de los resultados no esta garantizada.
- Uso en produccion: los scripts generados pueden requieren permisos elevados o tocar el grafo de commits; aplicar siempre con backup, revision y, preferiblemente, en repositorios de prueba o con remote local.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/PrismGit-27B-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/PrismGit-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset: https://huggingface.co/datasets/flintglass/PrismGit-Hard-Corpus
- Modelo de sintesis referenciado en la model card: https://huggingface.co/google/gemma-4-26b-a4b-it
- Otros modelos citados en la comparativa: https://huggingface.co/google/gemma-4-31b-it , https://huggingface.co/qwen/qwen3.8-27b , https://huggingface.co/qwen/qwen3.6-35b-a3b
- Paper, blog o demo oficial: no disponible en la informacion proporcionada.
