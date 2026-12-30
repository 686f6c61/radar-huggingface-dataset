# flintglass/Gemma-4-E4B-PrismGit-GGUF

## Resumen

Gemma-4-E4B-PrismGit-GGUF es la distribucion cuantizada en formato GGUF del ajuste fino Gemma-4-E4B-PrismGit, publicado por el usuario flintglass sobre el modelo base google/gemma-4-e4b-it. El modelo se presenta como un especialista de linea de comandos de Git y de ingenieria de releases ("Live Git CLI & Release Engineering Specialist"), orientado a generar comandos y scripts de Bash con git que funcionan realmente en ejecucion, no solo que son sintacticamente plausibles.

El ajuste se realizo sobre el corpus sintetico flintglass/PrismGit-Hard-Corpus, con cada script verificado mediante ejecucion real en repositorios temporales aislados, tanto en un repositorio visible como en un repositorio oculto adversarial. La distribucion GGUF permite inferencia local con llama.cpp y Ollama, y la ficha recoge un salto de 33,80% a 64,40% en la tasa de exito Pass@1 en la prueba privada del autor, junto con una reduccion del 71,0% en tokens de salida.

Con una licencia Apache-2.0 y pesos en cuantizacion Q4_K_M de 4,94 GB, el modelo apunta a flujos de DevOps donde la precision en operaciones de git (rebase, cherry-pick, bisect, reflog, worktrees) importa mas que la conversacion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de google/gemma-4-e4b-it, sin detalle en la informacion) |
| Parametros totales | 7.463.013.674 (64-bit) segun metadatos del Hub; el autor lo describe como "4B Effective (Gemma 4 E4B)" |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de quickstart usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en el repo, archivo de 4,94 GB) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tambien existe el adaptador PEFT LoRA en formato PEFT) |

## Arquitectura y entrenamiento

La arquitectura interna no se detalla en la model card: se hereda de google/gemma-4-e4b-it y la informacion aportada no especifica si se trata de transformer denso, MoE o esquema hibrido. El metadato de pesos del Hub indica 7.463.013.674 parametros, mientras que el autor etiqueta el modelo como "4B Effective", denominacion que sugiere un diseno de parametros efectivos en lugar de un recuento lineal.

El ajuste es un LoRA PEFT sobre el modelo base instructivo, entrenado de forma exclusiva con el dataset sintetico flintglass/PrismGit-Hard-Corpus, generado a su vez con google/gemma-4-26b-a4b-it y verificado con la CLI oficial de git en repositorios visibles y ocultos. El proceso de seleccion de checkpoint fue estricto: solo validacion, con `best_epoch=2`. No se reporta volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF ni DPO. La innovacion tecnica destacable es el ciclo de verificacion por ejecucion (execution-verified): cada script no interactivo de Bash y git se ejecuta en repositorios temporales aislados antes de aceptarse como ejemplo valido, cubriendo operaciones como `rebase --onto`, `cherry-pick` selectivo, recuperacion con `reflog`/`fsck`, `git bisect run` automatizado, squash/autosquash no interactivo, `stash` con ambito de rutas, merges con resolucion de conflictos, worktrees enlazados, `format-patch`/`am`, tags anotados, plumbing de git, reverts de merges, sincronizacion con remotos bare y bundles, limpieza con `.gitignore`, division de commits y hooks.

## Capacidades

- Generacion de comandos y scripts de Bash con git, verificados por ejecucion real en el corpus de entrenamiento.
- Razonamiento de flujos de Git de alta complejidad: `rebase --onto`, `cherry-pick` selectivo, `reflog`/`fsck`, `git bisect run`, worktrees enlazados y plumbing de bajo nivel.
- Resolucion de conflictos de merge y gestion no interactiva de operaciones que normalmente piden interaccion al usuario.
- Ingenieria de releases: `format-patch`/`am`, tags anotados, bundles y sincronizacion con remotos bare.
- Higiene de repositorio: limpieza con `.gitignore`, division de commits y hooks de git.
- Salida concisa: el autor reporta una reduccion del 71,0% en tokens de salida promedio frente al modelo base en su prueba privada (de 667,0 a 193,3), lo que favorece el uso por CLI.
- Orientado a conversacion y despliegue con llama.cpp y Ollama; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Soporte de tool calling, agentes multi-paso, vision, audio o modo de razonamiento explicito: no disponible en la informacion.

## Casos de uso

- Asistente de terminal para operaciones destructivas de git: el modelo genera la secuencia exacta de comandos para un `rebase --onto` o un `cherry-pick` selectivo sin intervencion manual, con la ventaja de que fue entrenado y validado sobre ejecuciones reales en repositorios temporales.
- Automatizacion de `git bisect`: el modelo puede construir una llamada a `git bisect run` con el script de comprobacion adecuado, reduciendo la investigacion manual de regresiones en integracion continua.
- Recuperacion de estado tras errores: ante un historial reescrito o un merge fallido, el modelo propone secuencias basadas en `git reflog` y `git fsck` para recuperar commits y referencias perdidas.
- Generacion de scripts de release: produccion de pipelines con `git format-patch` y `git am`, tags anotados y bundles para transferir historial entre entornos aislados sin acceso a remotos externos.
- Gestion de ramas y worktrees en monorepos: creacion de worktrees enlazados y stash con ambito de rutas para tareas paralelas, con comandos que no requieren editor interactivo.
- Limpieza y reescritura del historial antes de una auditoria: division de commits, aplicacion de hooks y depuracion de `.gitignore` mediante scripts repetibles.
- Integracion como backend local de un asistente CLI de DevOps: al estar en GGUF Q4_K_M y responder en unos 193 tokens de media en la prueba del autor, encaja en despliegues con Ollama o llama-server sin salida a la nube.

## Benchmarks y rendimiento

Datos publicados por el autor en su prueba `hard_test` con `n=500`, comparando el modelo base y el ajustado bajo condiciones identicas. La metrica es Pass@1 de todos los scripts de Git, con un repositorio visible y otro oculto adversarial.

| Modelo | Pass@1 global | Higiene | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 70,20% | 99,8% | 73,8% | 70,2% | 261,7 |
| Gemma-4-E4B-PrismGit (este modelo) | 64,40% | 97,8% | 68,0% | 64,4% | 193,3 |
| Qwen3.8-27B | 63,80% | 95,4% | 67,8% | 63,8% | 406,1 |
| DeepSeek-V3.2 | 55,60% | 97,2% | 59,0% | 55,6% | 386,4 |
| Qwen3.6-35B-A3B | 53,40% | 91,2% | 57,2% | 53,4% | 475,1 |
| GPT-OSS-120B | 46,00% | 97,0% | 51,0% | 46,0% | 570,6 |
| Base identico (Gemma-4-E4B-IT) | 33,80% | 98,2% | 36,8% | 33,8% | 667,0 |

Mejora del ajuste frente al base: +30,60 puntos en Pass@1 global y -71,0% de tokens de salida. No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Peso del archivo GGUF: 4,94 GB en Q4_K_M; el repositorio completo ocupa 5,3 GB.
- VRAM estimada para inferencia: aproximadamente 6-7 GB funcionales en Q4_K_M al sumar peso y cache KV con contexto de 8192, cifra estimada y no publicada por el autor.
- GPU recomendadas: cualquier GPU con >=8 GB de VRAM, como RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070 o superiores; A100/H100 solo si se requiere concurrencia alta.
- Cabe en GPU de consumo: si, con holgura en tarjetas de 8 GB o mas a contexto de 8192; en tarjetas de 6 GB hay que reducir el contexto.
- Opciones de despliegue: llama.cpp (`llama-server -hf ...:Q4_K_M`), Ollama (`ollama run hf.co/flintglass/Gemma-4-E4B-PrismGit-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF; la etiqueta `endpoints_compatible` indica compatibilidad con endpoints de estilo OpenAI.
- Latencia y throughput: no disponibles; el unico dato proximo es el promedio de 193,3 tokens de salida por respuesta en la prueba del autor, lo que reduce el tiempo de generacion frente al base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 Git (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismGit | 7,46 B segun Hub (4B efectivos segun el autor) | no disponible | 64,40% | Apache-2.0 | Hugging Face (GGUF y LoRA PEFT) |
| Gemma-4-E4B-IT (base) | 7,46 B segun Hub | no disponible | 33,80% | Apache-2.0 | Hugging Face |
| Gemma-4-31B-IT | no disponible en la informacion | no disponible | 70,20% | no disponible | Hugging Face |
| Qwen3.8-27B | 27 B | no disponible | 63,80% | no disponible | Hugging Face |
| DeepSeek-V3.2 | no disponible en la informacion | no disponible | 55,60% | no disponible | Hugging Face |

## Limitaciones y advertencias

- El benchmark es autodeclarado por el autor y sintetico: los repositorios y remotos son locales, sin remotos SSH/HTTPS externos ni editores TUI interactivos, por lo que el rendimiento en entornos reales con autenticacion o ganchos de red puede diferir.
- El modelo fue entrenado solo con el corpus PrismGit-Hard-Corpus; es razonable esperar degradacion fuera del dominio de Git y Bash (tareas generales de conversacion, codigo no relacionado, vision).
- Riesgo de alucinacion de subcomandos u opciones de git: aunque la verificacion por ejecucion reduce el problema, el 32,0% de fallos en el repositorio visible indica que las respuestas largas siguen siendo falibles.
- Idiomas: los idiomas soportados no estan declarados; la documentacion y el corpus no garantizan un buen rendimiento en castellano.
- Licencia Apache-2.0 sin restricciones conocidas para uso comercial, pero la provenance del dataset sintetico conviene auditarla si se va a redistribuir derivados en un entorno regulado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de produccion ni mantenimiento a largo plazo por parte del autor.
- Los parametros efectivos (4B) frente a los totales del Hub (7,46 B) no se explican en la model card; hay que verificar su impacto real en memoria antes de planificar infraestructura.
- El modelo no esta disenado para ejecutar comandos por si mismo: el guardarrail contra operaciones destructivas (force push, reset --hard) debe implementarse en la capa que invoque el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismGit-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/Gemma-4-E4B-PrismGit
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGit-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
