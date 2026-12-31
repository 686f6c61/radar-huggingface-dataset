# flintglass/PrismGit-27B

## Resumen

PrismGit-27B es un adaptador LoRA PEFT publicado por el usuario flintglass sobre el modelo base Qwen/Qwen3.8-27B, especializado en operaciones de Git por línea de comandos y en ingeniería de releases (gestión de ramas, rebase, cherry-pick, bisect, recuperación con reflog/fsck, hooks, bundles y trabajo con remotos bare). No es un modelo completo de pesos, sino un adaptador que se carga junto al base y que esta orientado a un nicho muy concreto: generar scripts de Bash y Git no interactivos que funcionen a la primera en repositorios reales.

Su relevancia esta en el metodo de evaluacion: el autor afirma que cada script no interactivo de Bash y `git` se ejecuta en repositorios temporales aislados, tanto contra un repositorio visible como contra un repositorio oculto adversarial, lo que reduce el riesgo de sobreajuste al test. Todo el entrenamiento se declara realizado sobre un corpus propio sintetico, PrismGit-Hard-Corpus, generado con un modelo Gemma bajo licencia Apache-2.0 y con licencia Apache-2.0 para el adaptador. El contexto, los parametros y la arquitectura del base son los de Qwen/Qwen3.8-27B; de ellos no se aportan datos numericos en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA PEFT sobre Qwen/Qwen3.8-27B (transformer denso) |
| Parametros totales | No disponible (el adaptador pesa 0.7 GB; el base no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el adaptador; existe GGUF Q4_K_M (15.59 GB) publicado en flintglass/PrismGit-27B-GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF Q4_K_M en el repo hermano |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA ajustado con PEFT sobre Qwen/Qwen3.8-27B. El entrenamiento se realizo con el dataset flintglass/PrismGit-Hard-Corpus, un corpus sintetico generado con google/gemma-4-26b-a4b-it (Apache-2.0) y verificado mediante ejecucion real con el `git` CLI oficial. Cada ejemplo consiste en un script no interactivo de Bash y Git que se ejecuta en repositorios temporales aislados: un repositorio visible y un repositorio oculto adversarial, lo que penaliza soluciones que dependen de pistas del entorno de prueba. El autor indica que la seleccion de checkpoint se hizo solo con la particion de validacion (best_epoch=2).

La evaluacion se realizo sobre 500 tareas (`n=500`) con el mismo base y la misma configuracion de inferencia antes y despues del ajuste. La comparacion mide Pass@1 en repositorio visible y oculto, ademas de higiene (probabilidad de no introducir artefactos o comandos peligrosos) y longitud media de salida en tokens.

## Capacidades

- Generacion de comandos y scripts de Git no interactivos: `rebase --onto`, `cherry-pick` selectivo, `reflog`/`fsck`, `git bisect run`, squash/autosquash sin editor, `stash` por rutas, merges con resolucion de conflictos, `worktree` enlazado.
- Compatibilidad entre interfaz de plumeria de Git (plumbing) y de alto nivel: `format-patch`/`am`, etiquetas anotadas, sincronizacion con remotos bare y bundles.
- Tareas de ingenieria de versiones: division de commits, limpieza de `.gitignore`, escritura y ejecucion de hooks.
- Reduccion del analisis y de la verbosidad: el autor reporta una bajada de la salida media de 423.6 a 192.1 tokens, lo que equivale a menos ruido y menos pasos intermedios.
- Verificacion por ejecucion: los scripts estan pensados para ser ejecutados en lote y fallar de forma segura ante errores (higiene declarada del 97.8%).
- Integracion con herramientas de CLI: sirve como modelo de razonamiento para agentes de terminal, no como modelo conversacional general.
- No se declaran capacidades de vision, audio, tool calling estructurado ni un modo de pensamiento explicito en la informacion disponible.

## Casos de uso

- Automatizacion de sincronizacion de ramas en CI: generar scripts de `git rebase --onto` y `cherry-pick` no interactivos para portar correcciones entre ramas de mantenimiento sin intervencion manual.
- Recuperacion de un repositorio corrupto: construir comandos que recomienden sustitucion de ramas y restauren commits huerfanos a partir de `git reflog` y `git fsck` con salida determinista.
- Aplicacion masiva de parches: ejecutar `format-patch` y `am` sobre un rango de commits para replicar una serie de cambios en un remoto bare o en un bundle.
- Refactorizacion de historial antes de una revision: dividir commits grandes, hacer squash con autosquash y limpiar rutas no deseadas en `.gitignore` mediante scripts reproducibles.
- Bisect automatizado de regresiones: producir un `git bisect run` con su script de comprobacion asociado, pensado para ejecutarse en un contenedor de CI.
- Gestion de conflictos en un merge no interactivo: generar una estrategia de merge asistida que detecte conflictos y aplique una resolucion acotada por rutas.
- Sincronizacion entre copias: sincronizar un repositorio de trabajo con un remoto bare o un bundle sin acceso a red, empaquetando refs y creando etiquetas anotadas.
- Agente de terminal para tareas Git: usar el adaptador como capa de decision para un agente que propone una secuencia de comandos que luego se ejecuta y se verifica en un entorno aislado.

## Benchmarks y rendimiento

Datos publicados por el autor en `hard_test` con `n=500`, con el mismo base y la misma configuracion:

| Modelo | Pass@1 todos | Higiene | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| PrismGit-27B (27B dense) | 74.20% | 97.8% | 77.8% | 74.2% | 192.1 |
| Qwen/Qwen3.8-27B (base identico) | 71.20% | 96.4% | 76.0% | 71.2% | 423.6 |
| Gemma-4-31B-IT | 70.20% | 99.8% | 73.8% | 70.2% | 261.7 |
| Qwen3.8-27B (tag qwen) | 63.80% | 95.4% | 67.8% | 63.8% | 406.1 |
| DeepSeek-V3.2 | 55.60% | 97.2% | 59.0% | 55.6% | 386.4 |
| Qwen3.6-35B-A3B | 53.40% | 91.2% | 57.2% | 53.4% | 475.1 |
| GPT-OSS-120B | 46.00% | 97.0% | 51.0% | 46.0% | 570.6 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible. La tabla anterior es la unica comparativa numerica aportada y esta autoinformada por el autor; las filas del base aparecen duplicadas con dos identificadores distintos (Qwen/Qwen3.8-27B y qwen/qwen3.8-27b) con resultados muy diferentes, lo que conviene verificar antes de citar los datos.

## Requisitos de hardware

- El adaptador son 0.7 GB en PEFT/safetensors, pero requiere cargar el base Qwen/Qwen3.8-27B completo. La VRAM depende de la cuantizacion elegida, que no se detalla para el adaptador.
- Existe una version GGUF Q4_K_M de 15.59 GB (`flintglass/PrismGit-27B-GGUF`) pensada para `llama.cpp` y Ollama: si esa cuantizacion de 4 bits cabe en memoria, el modelo puede ejecutarse en GPUs de consumo con 24 GB de VRAM (por ejemplo, RTX 3090 o RTX 4090), siempre que se use la version GGUF y no los pesos completos en safetensors.
- Para el modelo base en precision 16 bits se requiere el rango de 50 a 60 GB de VRAM despues de la sobrecarga de KV-cache, lo que encaja en A100 80GB, H100 80GB o H200; no cabe en GPU de consumo.
- Despliegue del adaptador PEFT: se sirve con vLLM, TGI o Transformers cargando el base + el LoRA (soporte de adaptadores LoRA en vLLM y en las librerias de PEFT). Despliegue en local: llama.cpp u Ollama mediante el GGUF hermano.
- Latencia y throughput: no disponibles. Como referencia, la salida media por tarea del adaptador es de 192.1 tokens frente a 423.6 del base en la misma configuracion, lo que implica que las tareas terminan en aproximadamente la mitad de tokens generados.

## Comparativa con modelos similares

| Modelo | Parametros | Pass@1 Git (auto) | Tokens medios | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| PrismGit-27B (LoRA) | 27B dense (base) | 74.20% | 192.1 | Apache-2.0 | HF: adaptador y GGUF |
| Qwen/Qwen3.8-27B | 27B dense | 71.20% | 423.6 | no disponible | HF |
| Gemma-4-31B-IT | 31B | 70.20% | 261.7 | no disponible | HF |
| DeepSeek-V3.2 | no disponible | 55.60% | 386.4 | no disponible | HF |
| Qwen3.6-35B-A3B (MoE) | 35B (A3B activos) | 53.40% | 475.1 | no disponible | HF |
| GPT-OSS-120B | 120B | 46.00% | 570.6 | no disponible | HF |

Las cifras de la comparativa son las reportadas por el autor en su model card y no han sido reproducidas de forma independiente en la informacion disponible.

## Limitaciones y advertencias

- El repo publica un adaptador LoRA, no pesos completos: sin el base Qwen/Qwen3.8-27B no se puede ejecutar. La descarga del base y su licencia propia son requisitos previos.
- Los benchmarks son autoinformados. La tabla duplica el base con dos identificadores y metricas distintas, lo que introduce una inconsistencia que debe verificarse antes de usarlos como referencia externa.
- El ambito de evaluacion es narrow: el autor declara que se cubre un escenario de repositorios y remotos bare locales, sin remotos externos SSH/HTTPS ni editores TUI interactivos. El comportamiento fuera de este entorno no esta verificado.
- El corpus de entrenamiento es sintetico y generado por un modelo, con el riesgo de distribucion sesgada hacia patrones de error y estilo de ese generador.
- Riesgo de alucinacion en comandos de Git: pese a la higiene reportada (97.8%), el modelo puede seguir proponiendo opciones inexistentes o flags peligrosos en repositorios reales. Los scripts deberian ejecutarse en primer lugar sobre copias o entornos aislados.
- Sin resultados en tareas generales: no hay metricas de MMLU, HumanEval ni GSM8K, por lo que no es recomendable reutilizar el adaptador como modelo de proposito general ni como asistente conversacional.
- Idiomas: la informacion no detalla idiomas soportados. La evaluacion se centra en scripts de Bash y Git y no asegura calidad multilingue.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el generador sintetico pueden imponer condiciones adicionales segun la version que se use.
- Los datos tecnicos que faltan (contexto, parametros totales, cuantizaciones del adaptador, latencias) estan marcados como no disponibles en la ficha y no deben inferirse a partir de otros modelos de la misma familia.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/PrismGit-27B
- Version GGUF Q4_K_M para llama.cpp/Ollama: https://huggingface.co/flintglass/PrismGit-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGit-Hard-Corpus
- Modelo generador del corpus (Gemma-4-26B-A4B-IT): https://huggingface.co/google/gemma-4-26b-a4b-it
