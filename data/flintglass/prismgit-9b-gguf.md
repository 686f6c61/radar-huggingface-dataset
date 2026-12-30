# flintglass/PrismGit-9B-GGUF

## Resumen
PrismGit-9B es un ajuste fino especializado en tareas de Git CLI e ingenieria de release, desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-9B (arquitectura densa de aproximadamente 8.950 millones de parametros). El modelo resuelve un problema muy concreto: generar scripts no interactivos de Bash y git que funcionen correctamente en escenarios de control de versiones complejos, como rebase --onto, cherry-pick selectivo, recuperacion mediante reflog/fsck, bisect automatizado, squash no interactivo, merges con resolucion de conflictos, worktrees enlazados y sincronizacion con remotos bare.

La relevancia del modelo radica en su metodologia de entrenamiento: cada script generado se ejecuta en vivo dentro de repositorios temporales aislados, tanto en un repositorio visible como en uno oculto adversario, lo que eleva la tasa de exito All-Git Pass@1 del 19,20% del modelo base al 65,20% en el ajuste, reduciendo a la vez la longitud media de salida un 56,4%. Es un ejemplo claro de especializacion vertical sobre un modelo abierto de 9B, con distribucion en GGUF Q4_K_M (5,29 GB) para su uso en llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el quickstart usa -c 8192) |
| Tipos de cuantizacion | Q4_K_M (publicada en el repo GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo PrismGit-9B-Q4_K_M.gguf) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de 8,95B parametros, sobre el que se aplica un ajuste fino del tipo PEFT LoRA (adaptador publicado en flintglass/PrismGit-9B) entrenado exclusivamente con el corpus sintetico flintglass/PrismGit-Hard-Corpus. Dicho corpus se sintetizo con google/gemma-4-26b-a4b-it (licencia Apache-2.0) y se verifico mediante ejecucion real con la CLI oficial de git sobre dos repositorios por tarea: uno visible y otro oculto adversario. Entre los escenarios cubiertos figuran rebase --onto, cherry-pick selectivo, recuperacion con reflog y fsck, git bisect run automatizado, squash/autosquash no interactivo, stash acotado por rutas, merges con conflictos, worktrees enlazados, format-patch/am, etiquetas anotadas, plumbing de Git, revert de merges, sincronizacion y bundles con remotos bare, limpieza de .gitignore, division de commits y hooks de Git.

La seleccion de checkpoint se realizo estrictamente sobre el conjunto de validacion (best_epoch=2). No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la documentacion disponible; el autor declara que todo el proceso, corpus incluido, es 100% Apache-2.0.

## Capacidades
- Generacion de scripts de Bash y comandos git no interactivos orientados a operaciones reales de control de versiones.
- Resolucion de escenarios avanzados: rebase --onto, cherry-pick selectivo, git bisect run, stash con alcance de ruta, squash/autosquash y merges con conflictos.
- Recuperacion de estado de repositorio mediante reflog, fsck y revert de merges.
- Trabajo con remotos bare locales, bundles y etiquetas anotadas, asi como plumbing de Git.
- Flujos de higiene de repositorio: limpieza con .gitignore, division de commits y hooks.
- Perfil de verificación por ejecucion ("execution-verified"): el entrenamiento prioriza salidas cortas y ejecutables, con una reduccion del 56,4% en tokens de salida frente al base.
- Capacidad conversacional (etiqueta conversational en el Hub) y compatibilidad con endpoints y con llama.cpp/Ollama.

## Casos de uso
- Automatizacion de mantenimiento de repositorios: generar scripts que apliquen rebase --onto o cherry-pick selectivos sobre ramas de mantenimiento, reduciendo errores manuales en operaciones delicadas de historial.
- Recuperacion ante desastres de repositorio: el modelo conoce practicas con reflog y fsck, por lo que puede producir scripts para restaurar commits perdidos o reparar referencias rotas.
- Localizacion de regresiones en CI: genera pipelines con git bisect run automatizado, integrables en jobs de integracion continua que identifiquen el commit que introduce un fallo.
- Higiene y preparacion de releases: creacion de scripts para dividir commits, limpiar .gitignore, crear etiquetas anotadas y sincronizar con remotos bare mediante bundles.
- Gestion de ramas y worktrees en monorepos: automatizacion de worktrees enlazados y merges con resolucion de conflictos para equipos que mantienen multiples ramas activas.
- Asistentes de desarrollador integrados en CLI: el modelo produce salidas cortas (201,8 tokens de media) que encajan en herramientas de terminal o en agentes de coding que invocan git como herramienta.
- Formacion y evaluacion interna: uso del modelo y del corpus como referencia para medir la fiabilidad de asistentes en tareas de Git verificables por ejecucion.

## Benchmarks y rendimiento
Resultados de hard_test (n=500, mismo protocolo para base y modelo ajustado):

| Modelo | All-Git Pass@1 | Higiene | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 70,20% | 99,8% | 73,8% | 70,2% | 261,7 |
| flintglass/PrismGit-9B (9B denso) | 65,20% | 96,8% | 68,0% | 65,2% | 201,8 |
| Qwen3.8-27B (qwen/qwen3.8-27b) | 63,80% | 95,4% | 67,8% | 63,8% | 406,1 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 55,60% | 97,2% | 59,0% | 55,6% | 386,4 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 53,40% | 91,2% | 57,2% | 53,4% | 475,1 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 46,00% | 97,0% | 51,0% | 46,0% | 570,6 |
| Qwen/Qwen3.5-9B (base identico) | 19,20% | 90,6% | 21,6% | 19,2% | 462,6 |

Mejoras declaradas frente al base: +46,00 puntos en All-Git Pass@1, del 21,6%/19,2% al 68,0%/65,2% en tasa visible/oculta, y reduccion del 56,4% en tokens medios de salida (de 462,6 a 201,8). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo Q4_K_M pesa 5,29 GB, por lo que se requiere en torno a 6-8 GB de VRAM o memoria unificada para cargarlo con contexto moderado (el quickstart usa 8192 tokens).
- GPU recomendadas: tarjetas consumer de gama alta (RTX 3060 de 12 GB en adelante, RTX 4070/4080, RTX 4090) son suficientes para Q4_K_M; para mayor contexto o cuantizaciones superiores se recomienda A100, H100 o L40S.
- Cabe en GPU consumer: si, con el GGUF Q4_K_M en GPU de 8 GB o mas; en configuraciones con poca VRAM puede ejecutarse parcialmente en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-server -hf flintglass/PrismGit-9B-GGUF:Q4_K_M), Ollama (ollama run hf.co/flintglass/PrismGit-9B-GGUF:Q4_K_M), compatible con endpoints; vLLM o TGI no estan documentados en la informacion disponible para este repo GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Natureza | All-Git Pass@1 | Tokens medios | Licencia | Disponibilidad |
|---|---|---|---|---:|---|---|
| flintglass/PrismGit-9B | 8,95B denso | Especialista Git CLI | 65,20% | 201,8 | Apache-2.0 | GGUF + adaptador LoRA |
| google/gemma-4-31b-it | ~31B | Generalista | 70,20% | 261,7 | No disponible en la info | No disponible en la info |
| qwen/qwen3.8-27b | ~27B | Generalista | 63,80% | 406,1 | No disponible en la info | No disponible en la info |
| Qwen/Qwen3.5-9B (base) | 8,95B denso | Generalista | 19,20% | 462,6 | No disponible en la info | No disponible en la info |

La diferencia clave frente a generalistas de mayor tamano es la eficiencia: PrismGit-9B iguala o supera a modelos de 27B y 120B en tareas verificables de Git generando menos de la mitad de tokens que el base y cerca de un 50% menos que Qwen3.8-27B.

## Limitaciones y advertencias
- Rendimiento centrado en scripts no interactivos de Bash y git; no cubre editores TUI interactivos ni flujos que requieran intervencion humana.
- Los benchmarks se realizaron sobre repositorios locales y remotos bare locales, sin remotos SSH/HTTPS externos; el rendimiento en entornos reales con autenticacion o red puede diferir.
- Datos de sesgo, idiomas soportados y contexto maximo no estan disponibles en la ficha publicada; conviene verificar el contexto efectivo antes de usar ventanas largas.
- Riesgo de alucinacion en comandos git complejos: aunque el entrenamiento verifica por ejecucion, no hay garantia de correccion en escenarios no representados en el corpus.
- Licencia Apache-2.0 declarada, pero el modelo hereda las condiciones del base Qwen/Qwen3.5-9B, cuyos terminos no se detallan en la informacion disponible; revisar antes de uso comercial en produccion.
- El repo GGUF solo publica Q4_K_M; no se ofrecen otras cuantizaciones ni pesos en safetensors del modelo ajustado.
- Metadatos del Hub indican 0 descargas y 0 likes, por lo que el modelo no tiene validacion comunitaria externa.

## Enlaces
- Repositorio GGUF: https://huggingface.co/flintglass/PrismGit-9B-GGUF
- Adaptador LoRA: https://huggingface.co/flintglass/PrismGit-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGit-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
