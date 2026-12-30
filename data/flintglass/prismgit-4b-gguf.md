# flintglass/PrismGit-4B-GGUF

## Resumen

PrismGit-4B es un ajuste fino de tipo LoRA (PEFT) desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-4B, orientado a la generacion y ejecucion verificada de comandos de Git y a tareas de ingenieria de releases, como ramas de mantenimiento, cherry-pick selectivo, rebase, bisect o gestion de tags anotados. La ficha que nos ocupa, flintglass/PrismGit-4B-GGUF, es la version cuantizada en formato GGUF (archivo Q4_K_M de 2,55 GB, repo total de 2,7 GB) lista para usarse con llama.cpp y Ollama.

El modelo tiene 4.205.751.296 parametros y una arquitectura transformer densa heredada del base, sin parametros activos tipo MoE. Su utilidad practica esta en el nicho DevOps: scripts de Bash y Git generados por el modelo son ejecutados de forma no interactiva en repositorios temporales aislados, con un repositorio visible y otro oculto adversarial, para evitar overfitting al entorno de entrenamiento.

Es relevante ahora porque consigue una tasa de exito Pass@1 del 62,60% en el benchmark hard_test (n=500) frente al 19,00% del Qwen3.5-4B base, superando a modelos mucho mayores como DeepSeek-V3.2 (55,60%) o GPT-OSS-120B (46,00%), con una licencia 100% Apache-2.0 y un consumo medio de 202,9 tokens por respuesta. Ese rendimiento y el bajo coste de despliegue en una sola GPU consumer lo posicionan como candidato para automatizacion de flujos de versionado en local o en CI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (base Qwen/Qwen3.5-4B); ajuste fino PEFT LoRA exportado a GGUF |
| Parametros totales | 4.205.751.296 (4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el quickstart sugiere `-c 8192` en llama.cpp |
| Tipos de cuantizacion | Q4_K_M (archivo `PrismGit-4B-Q4_K_M.gguf`, 2,55 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (ademas existe el adaptador LoRA PEFT en `flintglass/PrismGit-4B`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen/Qwen3.5-4B, con 4,2B parametros y sin mezcla de expertos. Sobre ese base se aplico un ajuste fino LoRA (PEFT) cuyo adaptador esta publicado por separado en flintglass/PrismGit-4B. La version GGUF de esta ficha es la cuantizacion Q4_K_M del modelo resultante, no un modelo nuevo.

Los datos de entrenamiento proceden en su totalidad del dataset sintetico flintglass/PrismGit-Hard-Corpus, generado con el modelo Apache-2.0 google/gemma-4-26b-a4b-it. El proceso clave es la verificacion por ejecucion: cada script de Bash + git no interactivo se ejecuta en repositorios temporales aislados, contra un repo visible y contra otro oculto adversarial, cubriendo casos como `rebase --onto`, `cherry-pick` selectivo, recuperacion via `reflog`/`fsck`, `git bisect run` automatizado, autosquash no interactivo, `stash` con rutas, merges con resolucion de conflictos, `worktree` enlazados, `format-patch`/`am`, tags anotados, plumbing de Git, reverts de merges, sync con remotos bare y bundles, limpieza de `.gitignore`, split de commits y hooks de Git. La seleccion de checkpoint se hizo estrictamente sobre validacion (`best_epoch=2`). No hay informacion disponible sobre RLHF, DPO u otros pasos de alineacion adicionales.

## Capacidades

- Generacion de scripts de Bash y comandos de Git no interactivos para automatizacion de versionado.
- Ejecucion verificada de flujos complejos de Git: rebase, cherry-pick, bisect, stash, worktree, bundles, hooks y plumbing.
- Razonamiento paso a paso orientado a DevOps y release engineering (el tag `execution-verified` sugiere entrenamiento con salida validada por ejecucion).
- Redaccion concisa: 202,9 tokens medios frente a 455,8 del base, casi la mitad.
- Capacidad conversacional (`conversational` en tags) y compatibilidad con endpoints.
- Multilenguaje natural no documentado; el dominio funcional es Bash/Git.
- Sin soporte descrito de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Automatizacion de releases: generar scripts que etiquen, empaqueten con `format-patch`/`am` y publiquen en un remoto bare; el modelo maneja tags anotados y bundles.
- Resolucion asistida de conflictos en merges y rebases: propone comandos concretos y secuencias seguras de resolucion, util en pipelines que requieren `autosquash` no interactivo.
- Recuperacion de repositorios: genera secuencias de `reflog` y `fsck` para reconstruir commits perdidos tras un reset o rebase fallido.
- Localizacion de regresiones con `git bisect run`: el modelo produce el script de bisect automatizado y el comando de cierre del bisect.
- Gestion de ramas y worktrees en flujos CI: scripts para crear worktrees enlazados, hacer cherry-pick selectivo y limpiar ramas obsoletas.
- Hooks y control de calidad en pre-commit/pre-push: redaccion de hooks de Git y scripts de limpieza de `.gitignore` antes de commitear.
- Asistencia en local para desarrolladores: ejecucion con llama.cpp u Ollama en portatil o estacion de trabajo gracias al archivo Q4_K_M de 2,55 GB, sin necesidad de envio de datos a la nube.

## Benchmarks y rendimiento

Resultados aportados por el autor sobre `hard_test` (`n=500`, mismo procedimiento sobre base y modelo entrenado):

| Modelo | All-Git Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 70,20% | 99,8% | 73,8% | 70,2% | 261,7 |
| Qwen3.8-27B | 63,80% | 95,4% | 67,8% | 63,8% | 406,1 |
| **flintglass/PrismGit-4B (4B Dense)** | **62,60%** | 96,8% | 65,8% | 62,6% | 202,9 |
| DeepSeek-V3.2 | 55,60% | 97,2% | 59,0% | 55,6% | 386,4 |
| Qwen3.6-35B-A3B | 53,40% | 91,2% | 57,2% | 53,4% | 475,1 |
| GPT-OSS-120B | 46,00% | 97,0% | 51,0% | 46,0% | 570,6 |
| Qwen/Qwen3.5-4B (base identico) | 19,00% | 84,6% | 19,8% | 19,0% | 455,8 |

La mejora frente al base es de +43,60 puntos en Pass@1 y una reduccion del 55,5% en tokens medios de salida. El autor indica seleccion de checkpoint solo por validacion (`best_epoch=2`).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3 GB con la cuantizacion Q4_K_M (2,55 GB de pesos mas overhead de contexto y KV cache); con requerimientos de contexto completo conviene reservar 4-6 GB.
- GPU compatibles: cualquier GPU consumer con 4 GB o mas, incluidas GTX 1650/RTX 3050 8 GB, RTX 3060/4060 y superiores; tambien A100/H100 para despliegues de alta concurrencia con vLLM (ver nota de compatibilidad).
- Cabe en GPU consumer: si, la cuantizacion Q4_K_M de 2,55 GB es apropiada para portatiles y tarjetas de gama media/baja.
- Opciones de despliegue: llama.cpp (llama-server/llama-cli), Ollama; los tags indican compatibilidad con endpoints y llama.cpp/Ollama. El soporte de vLLM no esta documentado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Si se conoce el consumo medio de salida (202,9 tokens por respuesta) y el comando de ejemplo usa `-c 8192`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Git Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismGit-4B (GGUF) | 4,2B densos | no disponible (ejemplo `-c 8192`) | 62,60% | Apache-2.0 | GGUF + LoRA PEFT en HF |
| Gemma-4-31B-IT | 31B | no disponible | 70,20% | no disponible en la informacion dada | `google/gemma-4-31b-it` |
| DeepSeek-V3.2 | no disponible | no disponible | 55,60% | no disponible | `deepseek/deepseek-v3.2` |
| GPT-OSS-120B | 120B | no disponible | 46,00% | no disponible | `openai/gpt-oss-120b` |
| Qwen/Qwen3.5-4B (base) | 4B densos | no disponible | 19,00% | no disponible | base en HF |

PrismGit-4B consigue un Pass@1 muy superior a su base y a modelos 10-30 veces mayores (DeepSeek-V3.2, GPT-OSS-120B, Qwen3.6-35B-A3B) en la tarea especifica, a costa de menor calidad de higiene (96,8%) que Gemma-4-31B-IT (99,8%). Solo Gemma-4-31B-IT lo supera (70,20%), pero a un coste de inferencia mucho mayor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: los benchmarks se realizan sobre repositorios locales sin remotos remotos SSH/HTTPS ni editores TUI interactivos; el rendimiento fuera de ese alcance puede degradarse.
- Alcance limitado al dominio Git/Bash: no hay evidencia de capacidades generales fuera de ese nicho.
- Idiomas: no disponibles; el dataset es sintetico de comandos Git en ingles en su mayoria.
- Contexto: la longitud de contexto de Qwen3.5-4B no esta documentada en la ficha; el ejemplo usa 8192 tokens.
- Licencia: Apache-2.0 permite uso comercial, pero quien reciba el modelo debe verificar la licencia del base Qwen/Qwen3.5-4B.
- Modelo recien publicado (0 descargas, 0 likes en el momento de la ficha): sin validacion comunitaria ni verificaciones independientes.
- Disclosure sintetico: los datos de entrenamiento son sinteticos (generados por un modelo) y los resultados son declarados por el autor; conviene reproducir antes de usos sensibles.
- Seleccion de checkpoint hecha solo con validacion, lo que reduce el riesgo de overfitting a test, pero no hay test publico externo.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismGit-4B-GGUF
- Adaptador LoRA PEFT: https://huggingface.co/flintglass/PrismGit-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGit-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Generador del dataset sintetico citado: https://huggingface.co/google/gemma-4-26b-a4b-it
