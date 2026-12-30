# flintglass/PrismGit-9B

## Resumen

PrismGit-9B es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base Qwen/Qwen3.5-9B. Se presenta como un especialista en línea de comandos de Git y en ingeniería de releases: su entrenamiento se centra en tareas no interactivas de Bash y Git ejecutadas y verificadas contra repositorios reales. El identificador incluye la etiqueta "Wave 64", que apunta a una iteración dentro de una serie de adaptadores del mismo autor.

El modelo resuelve un problema concreto: la ejecución fiable de operaciones de control de versiones no triviales (rebase con --onto, cherry-pick selectivo, recuperación mediante reflog y fsck, bisect automatizado, resolución de conflictos en merges, worktrees enlazados, format-patch/am, plumbing de Git, sincronización con remotos bare y bundles, división de commits y hooks). El autor reporta una mejora de 19,2% a 65,2% en Pass@1 sobre un conjunto de 500 pruebas, con una reducción del 56,4% en tokens de salida.

Es relevante porque demuestra que un adaptador LoRA de bajo coste y tamaño reducido (el repositorio ocupa 0,2 GB) puede especializar un modelo de 9B en tareas de DevOps verificables por ejecución, con licencia Apache-2.0 completa y sin dependencias de datos propietarios. No se detalla en la información disponible la longitud de contexto efectiva del adaptador ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-9B) con adaptador LoRA PEFT |
| Parametros totales | 9B (modelo base) + adaptador LoRA (tamaño no especificado; repo de 0,2 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio PEFT; existe GGUF Q4_K_M (5,29 GB) en flintglass/PrismGit-9B-GGUF |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT); GGUF disponible en el repositorio GGUF |

## Arquitectura y entrenamiento

El modelo no es una arquitectura nueva: es un adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-9B, tal como declaran las etiquetas "peft", "lora" y "base_model:Qwen/Qwen3.5-9B". El adaptador se distribuye en safetensors y requiere cargar primero el modelo base. Se desconoce el rango y la composición del LoRA, así como el número exacto de tokens de entrenamiento.

El entrenamiento se realizó sobre el corpus flintglass/PrismGit-Hard-Corpus, descrito como sintetizado mediante google/gemma-4-26b-a4b-it (Apache-2.0) y verificado en ejecución con la CLI oficial de git sobre un repositorio visible y otro oculto adversarial. Cada script de Bash y git no interactivo se ejecuta en repositorios temporales aislados antes de darse por válido. El autor indica selección de checkpoint estricta solo sobre validación (best_epoch=2). No se mencionan etapas de RLHF, DPO ni otros métodos de alineación.

## Capacidades

- Generación de scripts Bash y comandos git no interactivos, orientados a ejecución real en terminal.
- Resolución de operaciones Git avanzadas: rebase con --onto, cherry-pick selectivo, squash y autosquash no interactivos, stash con alcance de rutas, merges con resolución de conflictos, worktrees enlazados.
- Recuperación y diagnóstico: reflog, fsck, bisect automatizado mediante script de ejecución.
- Generación y aplicación de parches: format-patch y am.
- Plumbing de Git y manipulación de objetos, etiquetas anotadas y reversión de merges.
- Sincronización con remotos bare, creación y manejo de bundles, limpieza de .gitignore y división de commits.
- Creación y uso de hooks de Git.
- Conducta orientada a la higiene de salida: el autor reporta 96,8% de "hygiene" frente a 90,6% del base.
- Capacidad de tool calling / function calling y agentes multi-paso: no disponible.
- Capacidad multilingüe: no disponible.

## Casos de uso

- Automatización de releases: el modelo genera secuencias completas de tag anotado, format-patch y am aplicables a un repositorio de producción, reduciendo la necesidad de plantillas rígidas. Adecuado porque su entrenamiento verifica la ejecución real sobre repositorios.
- Reparación de historiales dañados: a partir de una descripción o un estado de error, el modelo produce comandos de reflog y fsck para recuperar commits huérfanos. Es específico para este tipo de incidentes, que rara vez están cubiertos en modelos generalistas.
- Bisección automática de regresiones: el modelo puede escribir el script de git bisect run con el test adecuado y los comandos git asociados. Relevante porque el corpus incluye bisect automatizado verificado.
- Sincronización de repositorios sin red externa: uso de bundles y sincronización con remotos bare para entornos aislados o air-gapped. El entrenamiento está explícitamente centrado en remotos locales.
- Integración en pipelines CI/CD: generación de comandos git para clonado, checkouts de worktree y limpieza de estado en jobs. La reducción del 56,4% en tokens de salida respecto al base abarata la ejecución en pipelines.
- Asistencia en entornos de desarrollo con worktrees: creación y gestión de worktrees enlazados para trabajo paralelo sobre varias ramas. El modelo tiene entrenamiento específico para esta operación.
- Revisión y limpieza de commits: división de commits y ajuste de .gitignore para preparar historiales antes de un PR. Capacidad documentada en el corpus.
- Generación de hooks personalizados: hooks de pre-commit o pre-push escritos y validados sintácticamente, útiles para equipos que estandarizan su flujo de Git.

## Benchmarks y rendimiento

Los resultados son del autor sobre hard_test con n=500, comparando el adaptador con el mismo base sin adaptar y con modelos de terceros. La métrica principal es All-Git Pass@1 (evaluación sobre repositorio visible y repositorio oculto adversarial).

| Modelo | All-Git Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 70,20% | 99,8% | 73,8% | 70,2% | 261,7 |
| PrismGit-9B (flintglass/PrismGit-9B, 9B Dense) | 65,20% | 96,8% | 68,0% | 65,2% | 201,8 |
| Qwen3.8-27B (qwen/qwen3.8-27b) | 63,80% | 95,4% | 67,8% | 63,8% | 406,1 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 55,60% | 97,2% | 59,0% | 55,6% | 386,4 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 53,40% | 91,2% | 57,2% | 53,4% | 475,1 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 46,00% | 97,0% | 51,0% | 46,0% | 570,6 |
| Base idéntico (Qwen/Qwen3.5-9B) | 19,20% | 90,6% | 21,6% | 19,2% | 462,6 |

No se publican resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita para el adaptador; el modelo base es de 9B y el autor distribuye un GGUF Q4_K_M de 5,29 GB, lo que sitúa la inferencia cuantizada en el entorno de 6-7 GB de VRAM considerando overhead del runtime (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no disponibles. Para un modelo base de 9B en precisión completa se requeriría una GPU con 24 GB o más (por ejemplo RTX 4090, A10G o superiores), pero el autor no publica requisitos específicos.
- Cabe en GPU de consumo: sí, en cuantización Q4_K_M mediante el repositorio GGUF; la precisión sin cuantizar del adaptador PEFT no está documentada.
- Opciones de despliegue: llama.cpp y Ollama con el GGUF Q4_K_M publicado; el adaptador PEFT es compatible con cargadores PEFT/Hugging Face Transformers. vLLM, TGI u otros motores no están mencionados por el autor.
- Latencia y throughput: no disponibles. El único dato de rendimiento en ejecución es el número medio de tokens de salida en las pruebas (201,8 frente a 462,6 del base), que reduce el coste de generación pero no equivale a throughput medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 en hard_test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismGit-9B | 9B (+ LoRA) | no disponible | 65,20% | Apache-2.0 | Hugging Face (PEFT y GGUF) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | 19,20% | no disponible en la información | Hugging Face |
| google/gemma-4-31b-it | 31B | no disponible | 70,20% | no disponible en la información | Hugging Face |
| deepseek/deepseek-v3.2 | no disponible | no disponible | 55,60% | no disponible en la información | no disponible en la información |

La comparativa se limita a la métrica del corpus del autor. No hay datos de contexto, rendimiento generalista ni licencias de los modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Ámbito restringido a tareas de Git y Bash no interactivas: el propio autor declara que no cubre remotos SSH/HTTPS externos ni editores TUI interactivos, por lo que puede fallar en operaciones que requieran interacción o red.
- El rendimiento solo está medido sobre un único corpus (PrismGit-Hard-Corpus) con una métrica propia; no hay validación independiente ni benchmarks generalistas.
- Riesgo de alucinación en comandos Git: aunque el entrenamiento verifica la ejecución, el modelo puede emitir comandos sintácticamente válidos pero destructivos (reset --hard, force-push, filter-branch) sobre repositorios reales. Debe ejecutarse en entornos aislados o con revisión previa.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha, creado y actualizado el mismo día: no hay evidencia comunitaria de uso ni de estabilidad.
- Licencia Apache-2.0 en el adaptador y en el corpus, pero la licencia del modelo base Qwen/Qwen3.5-9B no se detalla en la información disponible; el usuario debe verificar la compatibilidad antes de uso comercial.
- Idiomas soportados no documentados: se desconoce si el modelo mantiene la competencia multilingüe del base tras el ajuste.
- Selección de checkpoint "estricta sobre validación" con best_epoch=2 sin detalle del tamaño de validación: riesgo de sobreajuste al corpus sintético no evaluado.
- Corpus sintetizado con un modelo (gemma-4-26b-a4b-it) y verificado por ejecución, pero no se documenta filtrado de sesgos ni revisión humana.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/flintglass/PrismGit-9B
- GGUF Q4_K_M: https://huggingface.co/flintglass/PrismGit-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGit-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Otros enlaces (papers, blog, repos, demos): no disponibles en la información proporcionada.
