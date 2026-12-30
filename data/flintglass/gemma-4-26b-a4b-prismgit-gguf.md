# flintglass/Gemma-4-26B-A4B-PrismGit-GGUF

## Resumen

`Gemma-4-26B-A4B-PrismGit-GGUF` es la publicacion en formato GGUF de un ajuste fino realizado por el usuario flintglass sobre el modelo base `google/gemma-4-26b-a4b-it`. Se trata de un especialista en Git CLI y tareas de release engineering, entrenado sobre el corpus sintetico `flintglass/PrismGit-Hard-Corpus` y licenciado bajo Apache-2.0. El modelo hereda la arquitectura de mezcla de expertos (MoE) del base, con 25.233.142.046 parametros totales y aproximadamente 4B activos por token segun la propia nomenclatura del autor.

La relevancia del ajuste radica en su enfoque de verificacion por ejecucion: cada script no interactivo de Bash y `git` generado durante el entrenamiento y la evaluacion se ejecuta en repositorios temporales aislados frente a un repositorio visible y otro oculto adversarial. Esto produzca ganancias medibles en tareas concretas de Git (por ejemplo, `rebase --onto`, `cherry-pick` selectivo, recuperacion con `reflog`/`fsck`, `git bisect run`, trabajo con worktrees y hooks), alejandose de evaluaciones puramente textuales.

El repositorio contiene un unico archivo `Gemma-4-26B-A4B-PrismGit-Q4_K_M.gguf` de 15,64 GB, listo para `llama.cpp` y Ollama. Es interesante ahora porque ofrece una alternativa ligera y cuantizada para integrarse en pipelines DevOps o agentes CLI que operen con Git local sin depender de una API remota, con una ventana de contexto inferior a la del modelo base no verificada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) heredada de `google/gemma-4-26b-a4b-it` (detalles internos no disponibles) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | Aproximadamente 4B (segun la nomenclatura "A4B"; cifra exacta no disponible) |
| Longitud de contexto | No disponible en la model card; la configuracion de ejemplo en `llama-server` usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado: 15,64 GB) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Gemma-4-26B-A4B-PrismGit-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26b-a4b-it`, un modelo MoE con 25.233.142.046 parametros totales y aproximadamente 4B activos por token, segun se desprende del identificador "26B-A4B" y de los metadatos del Hub. Sobre el se aplico un ajuste fino supervisado tipo PEFT LoRA (adaptador en `flintglass/Gemma-4-26B-A4B-PrismGit`), cuyo resultado se ha convertido a GGUF Q4_K_M. No se especifican en la informacion disponible el detalle de capas, el mecanismo de atencion ni si se empleo RLHF o DPO.

El entrenamiento se realizo sobre el corpus sintetico `flintglass/PrismGit-Hard-Corpus`, generado con el propio Gemma-4-26B-A4B-IT bajo licencia Apache-2.0 y verificado de forma viva con el cliente oficial `git` en repositorios temporalmente creados. La innovacion principal del ajuste es el proceso de verificacion por ejecucion: cada script Bash/`git` no interactivo se prueba frente a un repositorio visible y a otro oculto adversarial, cubriendo operaciones complejas como `rebase --onto`, `cherry-pick` selectivo, recuperacion con `reflog`/`fsck`, `git bisect run`, squash/autosquash no interactivo, stash con ambito de rutas, merges con resolucion de conflictos, worktrees enlazados, `format-patch`/`am`, tags anotadas, plumbing de Git, reversiones de merges, sincronizacion con remotos bare, bundles, limpieza de `.gitignore`, division de commits y hooks de Git. La seleccion del checkpoint fue estricta usando solo el split de validacion (`best_epoch=2`).

## Capacidades

- Generacion de guiones de Bash y `git` para tareas no interactivas de control de versiones.
- Resolucion de operaciones Git avanzadas: `rebase --onto`, `cherry-pick` selectivo, `git bisect run`, `reflog`/`fsck`, worktrees enlazados, hooks y plumbing.
- Ejecucion verificada frente a repositorios visibles y adversariales ocultos, orientada a reducir alucinaciones en comandos.
- Formato conversacional (etiqueta `conversational` en los metadatos del Hub) con posibilidad de encadenar varios pasos sobre un repositorio local.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub) para despliegue como servicio.
- No se documentan capacidades de vision, audio ni modo thinking explicitas para este ajuste.
- El soporte multilingue no esta documentado; los ejemplos de la model card son scripts y comandos en ingles.

## Casos de uso

- Automatizacion de `git bisect` en CI: registrar el resultado de pruebas en un rango de commits y dejar que el modelo redacte el `git bisect run` no interactivo, ejecutandolo posteriormente en un job de integracion continua con el repositorio en solo lectura.
- Limpieza y rescate de ramas en produccion: ante un historial corrupto o un rebase fallido, generar una secuencia con `reflog`, `fsck`, stash con ambito de rutas y `cherry-pick` selectivo para recuperar los commits perdidos sin intervencion manual.
- Sincronizacion con remotos bare y bundles: construir scripts que generen `git bundle`, sincronicen con un remoto local y apliquen `format-patch`/`am` para entornos aislados sin acceso SSH/HTTPS.
- Gestion de worktrees para revisiones paralelas: emitir comandos para crear, listar y eliminar worktrees enlazados junto con cambios acotados por rutas y tags anotadas.
- Reescribir historial antes de publicar: automatizar squash no interactivo, autosquash, division de commits y limpieza de `.gitignore` en un pipeline previo al merge.
- Asistente CLI de operaciones Git para desarrolladores: integrarlo en una shell o plugin de terminal para explicar comandos y proponer variantes seguras (dry-run primero) con salida concisa, aprovechando la reduccion de tokens de salida documentada.
- Automatizacion de releases: generar scripts de etiquetado anotado, `format-patch` por release, subida a bundle y comprobaciones de hooks pre-push antes de cerrar una version.

## Benchmarks y rendimiento

Resultados publicados por el autor en el `hard_test` (`n=500`), comparando el ajuste con el modelo base y otros modelos de referencia:

| Modelo | All-Git Pass@1 | Higiene | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-26B-A4B-PrismGit` (26B MoE, 4B activos) | 71,20% | 98,4% | 75,4% | 71,2% | 200,2 |
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 70,20% | 99,8% | 73,8% | 70,2% | 261,7 |
| Qwen3.8-27B (`qwen/qwen3.8-27b`) | 63,80% | 95,4% | 67,8% | 63,8% | 406,1 |
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 55,60% | 97,2% | 59,0% | 55,6% | 386,4 |
| Gemma-4-26B-A4B-IT base (`google/gemma-4-26b-a4b-it`) | 54,60% | 99,0% | 58,6% | 54,6% | 593,6 |
| Qwen3.6-35B-A3B (`qwen/qwen3.6-35b-a3b`) | 53,40% | 91,2% | 57,2% | 53,4% | 475,1 |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 46,00% | 97,0% | 51,0% | 46,0% | 570,6 |

Del ajuste frente al base se reporta una mejora de +16,60 puntos en All-Git Pass@1 (54,60% a 71,20%) y una reduccion del 66,3% en tokens medios de salida (593,6 a 200,2). Nota metodologica: los benchmarks se realizan sobre repositorios Git locales autocontenidos y remotos bare locales, sin remotos SSH/HTTPS externos ni editores TUI interactivos.

## Requisitos de hardware

- VRAM estimada para inferencia a Q4_K_M: en torno a 16 GB de pesos (el archivo pesa 15,64 GB), mas overhead de contexto; con ventana de 8.192 tokens conviene planificar 18-22 GB totales.
- GPU de datacenter: A100 40/80 GB, H100 80 GB o L40S 48 GB; caben con holgura a Q4_K_M.
- GPU de consumo: RTX 4090 (24 GB) y RTX 3090 (24 GB) pueden ejecutar el checkpoint con contexto moderado; GPUs de 16 GB como RTX 4080 pueden requerir reducir el contexto o descargar capas a CPU.
- CPU/mixto: `llama.cpp` permite descargar capas parcialmente a RAM si la VRAM es insuficiente, a costa de latencia.
- Despliegue: `llama.cpp` (`llama-server -hf flintglass/Gemma-4-26B-A4B-PrismGit-GGUF:Q4_K_M --port 8080 -c 8192`) y Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismGit-GGUF:Q4_K_M`). Para servidores de mayor concurrencia se puede evaluar `vLLM` o `TGI` si existe soporte del formato GGUF/MoE de Gemma 4, aunque no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de tokens por segundo ni de tiempo de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Git Pass@1 | Tokens medios | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `flintglass/Gemma-4-26B-A4B-PrismGit-GGUF` | 25,23B totales (aprox. 4B activos) | No disponible (ejemplo con 8K) | 71,20% | 200,2 | Apache-2.0 | GGUF en Hugging Face |
| `google/gemma-4-26b-a4b-it` (base) | 25,23B totales (aprox. 4B activos) | No disponible | 54,60% | 593,6 | Apache-2.0 | Pesos completos en Hugging Face |
| `google/gemma-4-31b-it` | No disponible | No disponible | 70,20% | 261,7 | Apache-2.0 | Pesos completos en Hugging Face |
| `qwen/qwen3.8-27b` | No disponible | No disponible | 63,80% | 406,1 | No disponible | Pesos completos en Hugging Face |
| `qwen/qwen3.6-35b-a3b` | No disponible | No disponible | 53,40% | 475,1 | No disponible | Pesos completos en Hugging Face |

## Limitaciones y advertencias

- Sesgos: no hay informacion sobre evaluaciones de sesgo o seguridad del ajuste; el modelo hereda los sesgos del base `google/gemma-4-26b-a4b-it`.
- Alucinacion: el ajuste reduce errores gracias a la verificacion por ejecucion, pero la model card indica pasos deterministicos de verificacion; no hay garantia de que las salidas sean correctas en repositorios reales con historiales atipicos.
- Contexto: no se documenta la longitud de contexto del base; la configuracion de ejemplo limita a 8.192 tokens, lo que puede ser insuficiente para diffs o logs extensos.
- Idiomas: no se especifican los idiomas soportados; los ejemplos y corpus son en ingles y los comandos Git, por lo que no se recomienda usarlo como especialista multilingue.
- Licencia: Apache-2.0 permite uso comercial, pero debe respetarse la atribucion al modelo base `google/gemma-4-26b-a4b-it` y a flintglass, y revisar cualquier restriccion adicional del base.
- Alcance de evaluacion: los benchmarks se limitan a repositorios locales y remotos bare locales, sin remotos SSH/HTTPS ni editores TUI; no se evalúan operaciones interactivas.
- Modelo muy reciente y con pocos indicios de traccion (0 descargas, 0 likes en el momento de la consulta); conviene realizar validacion propia antes de desplegarlo en produccion.
- No se documenta cuantizacion mas alla de Q4_K_M, lo que limita el ajuste de calidad/precision segun el hardware disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismGit-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismGit
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGit-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
