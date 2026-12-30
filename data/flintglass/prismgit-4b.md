# flintglass/PrismGit-4B

## Resumen

`flintglass/PrismGit-4B` (Wave 64) es un adaptador LoRA de tipo PEFT entrenado sobre `Qwen/Qwen3.5-4B` y especializado en automatizacion de Git y tareas de ingenieria de releases desde la CLI. Lo desarrolla el usuario `flintglass` y su proposito es generar scripts Bash + `git` no interactivos que se ejecuten correctamente sobre repositorios reales, un nicho donde los modelos generalistas fallan con frecuencia por errores de sintaxis, banderas incorrectas o manipULACION destructiva del historial.

El adaptador se entrena exclusivamente con el corpus sintetico `flintglass/PrismGit-Hard-Corpus`, generado con `google/gemma-4-26b-a4b-it` (Apache-2.0) y verificado mediante ejecucion real con el binario oficial de `git` sobre un repositorio visible y otro oculto adversarial. El resultado reportado es un salto de 19,00% a 62,60% en Pass@1 sobre 500 tareas de prueba, acompanado de una reduccion del 55,5% en tokens de salida (de 455,8 a 202,9 de media).

Es relevante porque demuestra que un adaptador de bajo coste sobre un modelo denso de 4.000 millones de parametros puede acercarse a modelos de 27B-31B en una tarea de ejecucion verificada, con un peso total de repositorio de 0,2 GB y licencia Apache-2.0 completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base de 4.000 millones de parametros; el adaptador LoRA anade un numero no especificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en este repositorio; se enlaza una version GGUF `Q4_K_M` de 2,55 GB en `flintglass/PrismGit-4B-GGUF` |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF disponible en el repositorio GGUF enlazado |
| Tamano del repositorio | 0,2 GB |
| Libreria | PEFT |
| Modelo base | `Qwen/Qwen3.5-4B` |
| Dataset de entrenamiento | `flintglass/PrismGit-Hard-Corpus` |
| Checkpoint seleccionado | `best_epoch=2`, con seleccion estricta sobre validacion |
| Fecha de creacion | 2026-12-30 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de PEFT montado sobre el modelo denso `Qwen/Qwen3.5-4B`. No se han publicado detalles de rango LoRA, modulos objetivo, tasa de aprendizaje ni hiperparametros de entrenamiento. El repositorio pesa 0,2 GB, coherente con un adaptador de bajo rango en lugar de pesos completos.

El entrenamiento se realiza exclusivamente sobre `flintglass/PrismGit-Hard-Corpus`, un corpus sintetico generado con `google/gemma-4-26b-a4b-it` bajo licencia Apache-2.0. La peculiaridad del pipeline es que cada script Bash + `git` no interactivo se ejecuta en vivo dentro de repositorios temporales aislados y recien creados, y se evalua tanto contra un repositorio visible como contra un repositorio oculto adversarial. Las tareas cubren `rebase --onto`, `cherry-pick` selectivo, recuperacion mediante `reflog` y `fsck`, `git bisect run` automatizado, squash y autosquash no interactivos, `stash` con ambito de rutas, merges con resolucion de conflictos, `worktree` enlazados, `format-patch` y `am`, etiquetas anotadas, plumbing de Git, revert de merges, sincronizacion con remotos bare y bundles, limpieza con `.gitignore`, division de commits y hooks de Git.

La seleccion de checkpoint se restringe al conjunto de validacion (`best_epoch=2`), lo que reduce el riesgo de sobreajuste durante el ajuste fino. No se mencionan etapas de RLHF o DPO; el entrenamiento reportado es de ajuste fino supervisado sobre respuestas ejecutables.

## Capacidades

- Generacion de scripts Bash + `git` no interactivos orientados a ejecucion real, no solo a explicacion textual.
- Manipulacion avanzada del historial: `rebase --onto`, `cherry-pick` selectivo, squash y autosquash, `revert` de merges, division de commits.
- Recuperacion y diagnostico: `reflog`, `fsck`, uso de `git bisect run` automatizado para localizar regresiones.
- Gestion de flujos de trabajo concurrentes: `worktree` enlazados, `stash` con ambito de rutas, merges con resolucion de conflictos.
- Sincronizacion con remotos: repositorios bare, bundles, aplicacion de parches con `format-patch` y `am`.
- Uso de plumbing de Git y etiquetas anotadas.
- Automatizacion de higiene de repositorio: limpieza de `.gitignore`, hooks de Git y sincronizacion con remoto bare.
- Formato de salida compacto: 202,9 tokens de media frente a 455,8 del modelo base en la misma suite.
- Capacidades de tool calling, agentes multi-paso, vision, audio o modo de razonamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de lint de historial en CI: el modelo genera scripts que detectan y reescriben commits mal formados mediante `rebase --onto` y autosquash no interactivo, ejecutables en un paso del pipeline sin intervencion manual.
- Recuperacion de repositorios corruptos o desalineados: ante una perdida de rama o un `reset` erroneo, el modelo produce secuencias con `reflog` y `fsck` para reconstruir la historia, adecuado por su entrenamiento verificado sobre operaciones de recuperacion.
- Localizacion automatica de regresiones: generacion de invocaciones de `git bisect run` con rangos de commits correctos y criterios de exito no interactivos, integrable en un job que abre incidencia con el commit culpable.
- Preparacion de releases y parches externos: creacion de series con `format-patch` y aplicacion posterior con `am` sobre remotos bare o bundles, util en proyectos que distribuyen parches por correo o en entornos sin acceso a forja.
- Pipelines multi-rama en monorepos: generacion de `worktree` enlazados y `stash` con ambito de rutas para ejecutar tareas paralelas sin contaminar el arbol de trabajo principal, evitando los errores clasicos de contextos compartidos.
- Politicas de higiene de repositorio: scripts que aplican reglas a `.gitignore`, instalan hooks y estandarizan etiquetas anotadas en todos los repositorios de una organizacion.
- Asistente de ejecucion con bajo presupuesto de tokens: con 202,9 tokens medios por respuesta, puede integrarse en entornos donde la salida se ejecuta de forma automatica y un exceso de texto o comentarios romperia el parser.

## Benchmarks y rendimiento

Resultados reportados sobre la suite `hard_test` (`n=500`, mismo protocolo para base y adaptador):

| Modelo | All-Git Pass@1 | Higiene | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 70,20% | 99,8% | 73,8% | 70,2% | 261,7 |
| Qwen3.8-27B (`qwen/qwen3.8-27b`) | 63,80% | 95,4% | 67,8% | 63,8% | 406,1 |
| `flintglass/PrismGit-4B` (4B denso) | 62,60% | 96,8% | 65,8% | 62,6% | 202,9 |
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 55,60% | 97,2% | 59,0% | 55,6% | 386,4 |
| Qwen3.6-35B-A3B (`qwen/qwen3.6-35b-a3b`) | 53,40% | 91,2% | 57,2% | 53,4% | 475,1 |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 46,00% | 97,0% | 51,0% | 46,0% | 570,6 |
| Base identico (`Qwen/Qwen3.5-4B`) | 19,00% | 84,6% | 19,8% | 19,0% | 455,8 |

Deltas clave del adaptador frente a su base: +43,60 puntos en Pass@1 global, +46,0 puntos en repositorio visible, +43,6 puntos en repositorio oculto, +12,2 puntos en higiene y un -55,5% en tokens medios por respuesta. No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K y similares) en la informacion disponible; todos los numeros son autoevaluaciones del autor sobre su propia suite.

## Requisitos de hardware

- El repositorio distribuido es un adaptador LoRA de 0,2 GB: requiere cargar el modelo base `Qwen/Qwen3.5-4B` completo para inferencia, por lo que la VRAM real viene determinada por el base y no por el adaptador.
- Estimacion para el modelo base de 4.000 millones de parametros en bf16: aproximadamente 8 GB de pesos, mas cache KV segun la longitud de contexto efectiva (no disponible). En int8/FP8, alrededor de 4-5 GB; en cuantizacion de 4 bits, cerca de 2,5-3 GB (la version GGUF `Q4_K_M` ocupa 2,55 GB).
- Cabe en GPU de consumo: cualquier tarjeta con 8 GB o mas en 4 bits (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090) y en 16 GB sin cuantizar. Para bf16 ajustado se recomienda un minimo de 12 GB.
- GPU de datacenter compatibles: A100 40/80 GB, H100, L40S, L4; el modelo es pequeno para todas ellas y quedan limitadas por memoria de sobra, con margen para batching alto.
- Opciones de despliegue: `llama.cpp` u Ollama mediante el GGUF `Q4_K_M` enlazado; vLLM o TGI cargando el base y el adaptador LoRA (vLLM soporta adaptadores dinamicos); PEFT + Transformers para integracion directa en Python.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia cualitativa, 202,9 tokens medios de salida implican respuestas muy cortas y costes de generacion reducidos frente a modelos de 27B-120B de la misma tabla.
- Al no estar publicado el contexto efectivo, el dimensionamiento de la cache KV debe validarse contra la configuracion real del base.

## Comparativa con modelos similares

| Modelo | Parametros | Modo | All-Git Pass@1 | Tokens medios | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| `flintglass/PrismGit-4B` | 4B (denso) + LoRA | adaptador PEFT, GGUF Q4_K_M | 62,60% | 202,9 | Apache-2.0 | Hugging Face (repo principal y GGUF) |
| `Qwen/Qwen3.5-4B` (base) | 4B | denso | 19,00% | 455,8 | No disponible en la informacion | Hugging Face |
| `qwen/qwen3.8-27b` | 27B | denso | 63,80% | 406,1 | No disponible | Referenciado en la tabla del autor |
| `google/gemma-4-31b-it` | 31B | denso | 70,20% | 261,7 | No disponible | Referenciado en la tabla del autor |
| `qwen/qwen3.6-35b-a3b` | 35B totales / 3B activos | MoE | 53,40% | 475,1 | No disponible | Referenciado en la tabla del autor |
| `openai/gpt-oss-120b` | 120B | no disponible | 46,00% | 570,6 | No disponible | Referenciado en la tabla del autor |

La comparativa se limita a la suite del propio autor y no es directamente equivalente a benchmarks generales. En esa suite, el adaptador de 4B supera a Qwen3.6-35B-A3B y a GPT-OSS-120B y queda a 1,2 puntos de Qwen3.8-27B, con la salida mas corta de toda la tabla.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: sin el base `Qwen/Qwen3.5-4B` no es utilizable, y su comportamiento hereda sesgos y limitaciones del base.
- Ambito estrecho: la especializacion en Git CLI puede degradar el rendimiento en tareas generales de conversacion, redaccion o codigo no relacionado con control de versiones.
- Los benchmarks son autoevaluados por el autor sobre un corpus sintetico generado con otro modelo; no hay verificacion independiente ni resultados en suites publicas estandar.
- El corpus de evaluacion es autocontenido: repositorios Git locales y remotos bare locales, sin remotos SSH/HTTPS externos ni editores TUI interactivos. El rendimiento en entornos reales con autenticacion, red o herramientas interactivas puede diferir.
- Riesgo de alucinacion de banderas o subcomandos de Git: aunque el entrenamiento es de ejecucion verificada, no se garantiza correccion en casos no cubiertos por el corpus, y los scripts pueden ser destructivos (`reset --hard`, `rebase`, `filter-branch`), por lo que conviene ejecutarlos en repositorios de prueba o con copias de seguridad.
- Idiomas soportados no disponibles; el autor no declara cobertura multilingue y el corpus es presumiblemente en ingles tecnico.
- Longitud de contexto no disponible, lo que impide estimar su comportamiento en tareas con historiales de commits extensos.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el corpus deben cumplir sus propias condiciones; la informacion no detalla la licencia del base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no existe validacion de la comunidad ni soporte garantizado por el autor.
- No se dispone de informacion sobre tool calling nativo, agentes o integracion con APIs estructuradas; la salida esperada es texto de script.
- No se han publicado detalles de la cuantizacion en castellano ni de versiones con cuantizaciones distintas de la GGUF enlazada.

## Enlaces

- Repositorio principal (PEFT LoRA): https://huggingface.co/flintglass/PrismGit-4B
- Version GGUF `Q4_K_M` (2,55 GB) para llama.cpp / Ollama: https://huggingface.co/flintglass/PrismGit-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGit-Hard-Corpus
- Modelo generador del corpus: `google/gemma-4-26b-a4b-it` (referenciado en la model card, sin URL explicita)
