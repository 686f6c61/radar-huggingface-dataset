# flintglass/Gemma-4-E4B-PrismGit

## Resumen
Gemma-4-E4B-PrismGit es un adaptador LoRA (PEFT) desarrollado por flintglass y entrenado sobre el modelo base google/gemma-4-e4b-it, que lo convierte en un especialista en CLI de Git y tareas de ingeniería de versiones. El adaptador se distribuye con licencia Apache-2.0 y, segun la model card, ha sido entrenado exclusivamente sobre el corpus sintetico flintglass/PrismGit-Hard-Corpus, verificado ejecutando scripts no interactivos de Bash y git en repositorios temporales aislados, tanto visibles como ocultos adversariales.

La relevancia de la propuesta reside en su evaluacion: el adaptador eleva la tasa de exito Pass@1 de tareas Git del 33,80% del modelo base al 64,40%, con una reduccion del 71% en tokens de salida, bajo un regimen mixto de evaluacion (repositorio visible e historias ocultas de rebase, cherry-pick, bisect, stash, worktrees, hooks y plumbing de Git). La arquitectura es la del modelo base; el adaptador añade solo 0,3 GB de pesos sobre el gemma-4-e4b-it.

No hay informacion disponible sobre el contexto, el numero de parametros totales o los idiomas del modelo base; todos los datos concretos de arquitectura y entrenamiento del adaptador son los que figuran en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-e4b-it) con adaptador PEFT LoRA |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el adaptador; la model card menciona una version GGUF Q4_K_M (4,94 GB) en un repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT LoRA sobre safetensors (tamano del repo: 0,3 GB) |
| Modelo base | google/gemma-4-e4b-it |
| Dataset de entrenamiento | flintglass/PrismGit-Hard-Corpus |
| Libreria | peft |

## Arquitectura y entrenamiento
El adaptador emplea LoRA sobre el modelo base google/gemma-4-e4b-it, heredando la arquitectura y capacidad del modelo Gemma 4 E4B, del cual no se disponen detalles de parametros ni contexto en la informacion proporcionada. La model card indica que el entrenamiento se realizo al 100% sobre el corpus sintetico flintglass/PrismGit-Hard-Corpus, generado con google/gemma-4-26b-a4b-it y validado mediante ejecucion real con la CLI oficial de git en repositorios temporales, tanto visibles como ocultos adversariales.

El proceso de seleccion de checkpoint fue exclusivamente por validacion (best_epoch=2 rigoroso). La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo tecnicas como RLHF o DPO. Tampoco se describe ninguna innovacion adicional de arquitectura (atencion lineal, decodificacion especulativa, etc.).

## Capacidades
- Generacion de scripts de Bash y git no interactivos para tareas de ingenieria de versiones.
- Resolucion de historias complejas de Git: rebase --onto, cherry-pick selectivo, recuperacion con reflog/fsck, git bisect run automatizado, squash/autosquash no interactivo, stash con ambito de rutas, merges con conflictos, worktrees enlazados, format-patch/am, etiquetas anotadas, plumbing de Git, revert de merges, sincronizacion con remotos bare/bundles, limpieza de .gitignore, division de commits y hooks de Git.
- Razonamiento multi-paso y ejecucion verificada contra repositorios visibles y ocultos.
- Soporte de tool calling / function calling no disponible de forma explicita en la informacion proporcionada.
- Modo thinking (etiquetas think) no disponible en la informacion proporcionada.
- Capacidades multilingues no disponibles.
- Capacidad especial: especialista en CLI de Git y release engineering, evaluado con repositorios locales y remotos bare locales sin SSH/HTTPS remoto ni editores TUI interactivos.

## Casos de uso
- Automatizacion de release engineering: el adaptador puede generar scripts de git (branching, tagging anotado, format-patch/am) que se ejecutan en pipelines de integracion y entrega continua. Su entrenamiento centrado en scripts no interactivos lo hace adecuado para entornos sin intervencion humana.
- Recuperacion de errores en repositorios: genera comandos para recuperar commits borrados o conflictos mediante reflog/fsck o bisect. La evaluacion con historias ocultas y adversariales respalda su utilidad en depuracion real.
- Gestion de ramas y cherry-pick selectivo: produce comandos de rebase --onto y cherry-pick acotados sin intervencion manual, reduciendo la tasa de error frente al modelo base.
- Limpieza y sincronizacion de repositorios: automatiza la limpieza de .gitignore y la sincronizacion con remotos bare o bundles locales, util en entornos aislados sin remotos remotos.
- Revision de commits y hooks: genera scripts de hooks de Git y dividir commits de forma no interactiva, aplicable en flujos de pre-commit y validacion de politicas de repositorio.
- Ejecucion verificada en sandboxes: al reducir un 71% la salida en tokens (193,3 de media frente a 667,0 del base), es adecuado para pipelines con restricciones de coste o de latencia en los que se ejecutan scripts en contenedores aislados; se valida contra repositorios temporales.
- Despliegue via adaptador PEFT o GGUF Q4_K_M: puede integrarse en agentes de desarrollo que manipulan repositorios locales sin llamar a remotos externos.

## Benchmarks y rendimiento

Resultados de hard_test (n=500, modelo base identico frente a entrenado):

| Modelo | All-Git Pass@1 | Higiene | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 70,20% | 99,8% | 73,8% | 70,2% | 261,7 |
| flintglass/Gemma-4-E4B-PrismGit | 64,40% | 97,8% | 68,0% | 64,4% | 193,3 |
| Qwen3.8-27B (qwen/qwen3.8-27b) | 63,80% | 95,4% | 67,8% | 63,8% | 406,1 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 55,60% | 97,2% | 59,0% | 55,6% | 386,4 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 53,40% | 91,2% | 57,2% | 53,4% | 475,1 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 46,00% | 97,0% | 51,0% | 46,0% | 570,6 |
| Identical Base (google/gemma-4-e4b-it) | 33,80% | 98,2% | 36,8% | 33,8% | 667,0 |

Mejora del entrenamiento: Pass@1 +30,60 puntos (33,80% a 64,40%); reduccion de tokens del 71,0%. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para el adaptador: no disponible (0,3 GB de pesos PEFT); requiere cargar el modelo base google/gemma-4-e4b-it completo, cuyos requisitos de VRAM no estan disponibles.
- GPU recomendadas: no disponibles para el adaptador; la model card no especifica GPU.
- Compatibilidad con consumer GPU: no disponible (depende del modelo base y de la cuantizacion).
- Opciones de despliegue: libreria PEFT; existe un GGUF Q4_K_M standalone de 4,94 GB en flintglass/Gemma-4-E4B-PrismGit-GGUF para llama.cpp y Ollama. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles; solo se conoce el promedio de tokens de salida (193,3 frente a 667,0 del base).

## Comparativa con modelos similares

| Modelo | Tamano | All-Git Pass@1 | Higiene | Tokens medios | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Gemma-4-31B-IT | 31B (denominacion del autor) | 70,20% | 99,8% | 261,7 | no disponible | google/gemma-4-31b-it |
| Gemma-4-E4B-PrismGit | E4B (modelo base) | 64,40% | 97,8% | 193,3 | Apache-2.0 | Adaptador PEFT + GGUF Q4_K_M |
| Qwen3.8-27B | 27B | 63,80% | 95,4% | 406,1 | no disponible | qwen/qwen3.8-27b |
| Identical Base (Gemma-4-E4B-IT) | E4B | 33,80% | 98,2% | 667,0 | no disponible | google/gemma-4-e4b-it |

Contexto y parametros exactos de los comparadores no disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- El entrenamiento y la evaluacion son sinteticos y se limitan a repositorios locales y remotos bare locales; no se cubren remotos SSH/HTTPS externos ni editores TUI interactivos.
- La tasa de exito total del 64,40% implica que mas de un tercio de las tareas Git evaluadas fallan; no debe asumirse ejecucion correcta sin verificacion.
- Riesgo de alucinacion en comandos git no presentes en el corpus visible/oculto; la model card muestra una higiene del 97,8% pero el adaptador puede producir comandos no ejecutables.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache-2.0; se recomienda revisar las condiciones de uso del modelo base google/gemma-4-e4b-it, cuya licencia no figura en la informacion proporcionada.
- Caveat de produccion: el checkpoint se selecciono solo por validacion (best_epoch=2), lo que reduce el riesgo de sobreajuste al test, pero la evaluacion es sobre el mismo tipo de datos sinteticos; no hay datos de desempeno fuera de ese dominio.
- El repositorio PEFT no incluye la cuantizacion; para despliegue en consumer necesita cargar el base y, opcionalmente, usar el GGUF Q4_K_M en llama.cpp/Ollama.

## Enlaces
- Adaptador PEFT: https://huggingface.co/flintglass/Gemma-4-E4B-PrismGit
- Version GGUF Q4_K_M: https://huggingface.co/flintglass/Gemma-4-E4B-PrismGit-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset: https://huggingface.co/datasets/flintglass/PrismGit-Hard-Corpus
- Generador del corpus (referencia): https://huggingface.co/google/gemma-4-26b-a4b-it
