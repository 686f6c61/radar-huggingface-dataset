# flintglass/Gemma-4-26B-A4B-PrismGit

## Resumen

Gemma-4-26B-A4B-PrismGit es un adaptador LoRA (PEFT) desarrollado por flintglass sobre el modelo base google/gemma-4-26b-a4b-it, especializado en operaciones de Git por línea de comandos y en ingeniería de releases (gestión de ramas, rebases, cherry-picks, bisect, hooks, worktrees y sincronización con remotos). El objetivo es producir scripts no interactivos de Bash y git correctos y ejecutables, un nicho donde los modelos generalistas fallan con frecuencia por comandos incompletos o no idempotentes.

La propuesta es relevante porque traslada el ajuste fino a un dominio muy concreto y verificable mediante ejecución real: cada script del corpus de entrenamiento se ejecuta en repositorios temporales aislados, tanto en un repositorio visible como en uno oculto con casos adversariales. El autor reporta mejoras sustanciales respecto al base: Pass@1 agregado del 54,60 % al 71,20 % (+16,60 puntos) y una reducción del 66,3 % en tokens de salida (de 593,6 a 200,2 de media).

El adaptador se publica bajo licencia Apache-2.0, ocupa aproximadamente 0,1 GB y existe una versión GGUF `Q4_K_M` (15,64 GB) para llama.cpp y Ollama publicada por el mismo autor. La arquitectura subyacente declarada es MoE de 26B parámetros totales con 4B activos (según la comparativa de la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según la model card del adaptador; heredada del base google/gemma-4-26b-a4b-it) |
| Parametros totales | 26B |
| Parametros activos | 4B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (versión publicada aparte, 15,64 GB); no disponible para el adaptador PEFT |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA); GGUF Q4_K_M en el repositorio -GGUF |
| Modelo base | google/gemma-4-26b-a4b-it |
| Libreria | PEFT |
| Tamano del repositorio | 0,1 GB |
| Dataset de entrenamiento | flintglass/PrismGit-Hard-Corpus |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) sobre google/gemma-4-26b-a4b-it, un modelo base descrito por el autor como MoE de 26B parámetros totales y 4B activos. El adaptador se entrena exclusivamente sobre flintglass/PrismGit-Hard-Corpus, un corpus sintético generado con el propio modelo base (Apache-2.0) y validado mediante ejecución real con la CLI oficial de git.

La característica diferencial del entrenamiento es la verificación por ejecución: cada script no interactivo de Bash + git se ejecuta en repositorios temporales aislados frente a dos entornos, un repositorio visible y un repositorio oculto adversarial. Los casos cubiertos incluyen `rebase --onto`, `cherry-pick` selectivo, recuperación con `reflog` y `fsck`, `git bisect run` automatizado, squash y autosquash no interactivos, `stash` con ámbito de rutas, merges con resolución de conflictos, `worktree` enlazado, `format-patch` y `am`, tags anotados, plumbing de git, revert de merges, sincronización con remotos bare y bundles, limpieza con `.gitignore`, división de commits y hooks de git.

La selección de checkpoint es estricta y solo de validación (`best_epoch=2`). No se indica en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de scripts de Bash y git no interactivos, correctos y ejecutables en repositorios reales.
- Operaciones avanzadas de reescritura de historial: `rebase --onto`, squash y autosquash, división de commits, `cherry-pick` selectivo.
- Recuperación de repositorios: `reflog`, `fsck` y reversión de merges.
- Automatización de búsqueda de regresiones con `git bisect run`.
- Gestión de trabajo en paralelo con `worktree` enlazado y `stash` con ámbito de rutas.
- Sincronización con remotos bare, bundles, `format-patch` y `am`.
- Manejo de hooks de git y limpieza de repositorios con `.gitignore`.
- Uso de plumbing de git y tags anotados.
- Salidas significativamente más concisas que el modelo base (200,2 tokens de media frente a 593,6).
- Capacidad multilingüe y soporte de tool calling: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de CI/CD para reescritura de historial: el adaptador genera scripts de `rebase --onto` y squash que se validan en pipelines antes de aplicarse a ramas protegidas, reduciendo la dependencia de interacción manual en operaciones de riesgo.
- Bots de soporte a desarrolladores en Slack o GitLab: el modelo puede resolver consultas como «recupera un commit borrado con reflog» o «cómo reverto un merge» devolviendo comandos ejecutables y concisos, con 200 tokens de media por respuesta.
- Agentes de mantenimiento de repositorios: un agente puede encadenar tareas de limpieza de `stash`, división de commits y sincronización con remoto bare usando los scripts generados como pasos verificables.
- Herramientas de resolución de conflictos en integración continua: la cobertura de merges con resolución de conflictos y de `bisect run` permite generar recetas automáticas para localizar el commit que introdujo una regresión.
- Migración de historiales entre repositorios: el dominio cubre `format-patch`/`am`, bundles y remotos bare, útil para trasladar parches entre organizaciones o entornos aislados.
- Asistentes de revisión de código centrados en higiene de repositorio: la métrica de higiene reportada (98,4 %) indica que el modelo tiende a evitar comandos destructivos o no idempotentes, algo crítico en scripts que se ejecutan sin supervisión.
- Generación de hooks de pre-commit y pre-push: el modelo puede proponer hooks que apliquen comprobaciones de estilo o de seguridad sobre los commits antes de publicarlos.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre `hard_test` (`n=500`, comparación entre el mismo modelo base y el adaptador entrenado):

| Modelo | All-Git Pass@1 | Higiene | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| flintglass/Gemma-4-26B-A4B-PrismGit (26B MoE, 4B activos) | 71,20 % | 98,4 % | 75,4 % | 71,2 % | 200,2 |
| google/gemma-4-31b-it | 70,20 % | 99,8 % | 73,8 % | 70,2 % | 261,7 |
| qwen/qwen3.8-27b | 63,80 % | 95,4 % | 67,8 % | 63,8 % | 406,1 |
| deepseek/deepseek-v3.2 | 55,60 % | 97,2 % | 59,0 % | 55,6 % | 386,4 |
| google/gemma-4-26b-a4b-it (base idéntico) | 54,60 % | 99,0 % | 58,6 % | 54,6 % | 593,6 |
| qwen/qwen3.6-35b-a3b | 53,40 % | 91,2 % | 57,2 % | 53,4 % | 475,1 |
| openai/gpt-oss-120b | 46,00 % | 97,0 % | 51,0 % | 46,0 % | 570,6 |

La mejora frente al modelo base es de +16,60 puntos en Pass@1 agregado, con una reducción del 66,3 % en tokens de salida. El autor indica que los benchmarks son autocontenidos en repositorios locales, sin remotos SSH/HTTPS externos ni editores TUI interactivos.

## Requisitos de hardware

- VRAM estimada para el adaptador PEFT: no disponible de forma exacta; el repositorio ocupa 0,1 GB, pero requiere cargar el modelo base de 26B parámetros totales.
- VRAM estimada con la versión GGUF Q4_K_M (15,64 GB): aproximadamente 16 GB de memoria, por lo que cabe en GPUs de consumo como RTX 4090 (24 GB), RTX 3090 (24 GB) y en configuraciones con memoria unificada en Apple Silicon de 24 GB o más.
- GPU recomendadas para despliegue de mayor rendimiento: A100 40/80 GB, H100 80 GB o GPUs de 24 GB con cuantización Q4_K_M.
- Opciones de despliegue: llama.cpp y Ollama mediante la versión `flintglass/Gemma-4-26B-A4B-PrismGit-GGUF`; vLLM y TGI requieren cargar el base junto con el adaptador LoRA (no se detalla compatibilidad en la información disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Git Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismGit | 26B MoE (4B activos) | No disponible | 71,20 % | Apache-2.0 | PEFT LoRA + GGUF Q4_K_M |
| Gemma-4-31B-IT | No disponible | No disponible | 70,20 % | No disponible | Modelo generalista |
| Qwen3.8-27B | No disponible | No disponible | 63,80 % | No disponible | Modelo generalista |
| DeepSeek-V3.2 | No disponible | No disponible | 55,60 % | No disponible | Modelo generalista |
| Gemma-4-26B-A4B-IT (base) | 26B MoE (4B activos) | No disponible | 54,60 % | Apache-2.0 | Modelo base |

La principal diferencia frente a los modelos generalistas es la especialización en git: el adaptador supera en 16,60 puntos a su base y se sitúa por encima de Gemma-4-31B-IT y Qwen3.8-27B en la métrica All-Git Pass@1, con menor longitud de salida. La licencia Apache-2.0 del adaptador y del base facilita su distribución comercial, frente a modelos cuyas licencias no se detallan.

## Limitaciones y advertencias

- El dominio evaluado es exclusivamente Git y Bash no interactivo; la utilidad para tareas generales puede degradarse respecto al modelo base.
- Los benchmarks se ejecutan sobre repositorios locales y remotos bare, sin remotos SSH/HTTPS ni editores TUI interactivos; el rendimiento en esos entornos no está validado.
- El corpus de entrenamiento es sintético y generado por el propio modelo base: puede introducir sesgos de estilo o formas de invocar git preferidas, y no cubre configuraciones corporativas atípicas.
- Tasa de error del 28,8 % en All-Git Pass@1: cualquier script debe validarse en un repositorio de pruebas antes de ejecutarse en producción.
- Riesgo de alucinación en flags poco frecuentes de git o en versiones concretas de la CLI; conviene fijar la versión de git en los entornos de destino.
- Datos no disponibles: longitud de contexto, idiomas soportados, número de tokens de entrenamiento y detalles de la etapa de alineación.
- Al ser un adaptador PEFT, el despliegue exige cargar el modelo base google/gemma-4-26b-a4b-it, cuya licencia y restricciones deben verificarse por separado (el adaptador declara Apache-2.0).
- La licencia Apache-2.0 permite uso comercial, pero el autor no detalla términos adicionales ni avisos de atribución específicos.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismGit
- Versión GGUF para llama.cpp/Ollama: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismGit-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGit-Hard-Corpus
