# gopichand55k/repofix-qwen25-coder-1.5b-qlora-v0

## Resumen

`repofix-qwen25-coder-1.5b-qlora-v0` es un adaptador QLoRA de 4 bits publicado por el usuario gopichand55k sobre el modelo base `Qwen/Qwen2.5-Coder-1.5B-Instruct`. No se trata de un modelo completo entrenado desde cero, sino de un conjunto de pesos LoRA (r=16, alpha=32) pensados para una tarea muy concreta: el diagnostico de bugs a nivel de repositorio y la sintesis de parches en formato unified diff dentro del proyecto RepoFix AI. El adaptador se distribuye como artefacto PEFT con pesos en safetensors y una variante GGUF, e incluye 1.543.714.304 parametros en el conjunto de safetensors del repositorio.

El modelo resuelve un problema acotado: dado un repositorio y una descripcion de fallo, generar un diff que pueda aplicarse y validarse en un sandbox aislado. Su relevancia es practica mas que de investigacion: demuestra como un adaptador ligero sobre un modelo de codigo de 1.5B, entrenado en una unica GPU consumer de 4 GB (RTX 3050 Laptop), puede integrarse en un pipeline de reparacion automatica con validacion en worktree y ejecucion de pytest. No hay evidencia publicada de que supere al modelo base en tareas generales de codigo.

La informacion disponible es escasa y en gran parte proviene de la propia model card del autor, que mezcla metricas de producto (RepoFix AI) con metricas de modelo. El adaptador esta etiquetado solo para ingles, no declara licencia explicita y no incluye resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador QLoRA de 4 bits NF4 |
| Parametros totales | 1.543.714.304 (safetensors del repo); adaptador LoRA con r=16, alpha=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso max sequence length de 1024 tokens |
| Tipos de cuantizacion | 4-bit NF4 con double quantization (`bnb_4bit_use_double_quant=True`); se distribuye tambien en GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT), GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-Coder-1.5B-Instruct`, un transformer decoder-only de la familia Qwen2.5-Coder. El entrenamiento se realizo con QLoRA: cuantizacion 4-bit NF4 con doble cuantizacion del modelo base, y adaptadores LoRA de rango 16 y alpha 32 con dropout 0.05 sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Se uso `paged_adamw_8bit` con learning rate 2e-4, semilla 42, longitud maxima de secuencia de 1024 tokens y una NVIDIA GeForce RTX 3050 de 4 GB como hardware de entrenamiento. La perdida de entrenamiento reportada es 1.8565.

El dataset proviene de `SWE-bench/SWE-bench_Lite`, usando el split `dev` particionado de forma determinista por hash SHA-256 del repositorio en subconjuntos disjuntos de train y validacion, excluyendo estrictamente el split `test`. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de esta fuente. El objetivo de entrenamiento es generar parches en formato unified diff para bugs de repositorio, no una mejora general del modelo base.

## Capacidades

- Generacion de parches en formato unified diff para reparacion de bugs en repositorios Python.
- Diagnostico de bugs a nivel de repositorio, apoyado por un motor de recuperacion BM25 y Graph-RAG en el pipeline RepoFix AI.
- Generacion de texto y codigo conversacional heredada del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Integracion con un flujo de validacion que aplica el parche en un worktree aislado, comprueba sintaxis y ejecuta pytest.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion.
- Capacidades de agente multi-paso: no disponibles como capacidad del modelo; el pipeline RepoFix AI orquesta los pasos externamente.
- Capacidades multilingues: limitadas al ingles segun la etiqueta del modelo.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Reparacion automatica de bugs en repositorios Python: el adaptador genera un diff candidato a partir de un fallo descrito y el contexto recuperado por BM25 y Graph-RAG, que despues se valida en un sandbox antes de aplicarse. Es adecuado porque fue entrenado especificamente para esta tarea sobre SWE-bench Lite.
- Revision de pull requests asistida: el pipeline RepoFix AI incluye un modulo de revision de diffs que puede usar el adaptador para proponer correcciones sobre el codigo cambiado en una PR.
- Laboratorio de parches (Patch Lab): escenario interactivo donde un desarrollador introduce un bug y obtiene un parche en diff para inspeccionarlo antes de aplicarlo, con validacion en worktree aislado.
- Exploracion de repositorios (Repo Explorer): combinado con el parser AST y el motor de recuperacion, el adaptador puede ayudar a localizar simbolos e imports relevantes para un fallo concreto.
- Educacion y formacion en depuracion: el modelo puede generar parches de ejemplo sobre fixtures pequenos (los tres fixtures de la model card tienen 2 ficheros y 2 simbolos AST cada uno) para ensenar tecnicas de reparacion.
- Prototipado de pipelines de agentes de codigo: sirve como componente de generacion de parches en un sistema mayor, con la ventaja de que cabe en una GPU consumer de 4 GB y puede ejecutarse en local.
- Investigacion sobre QLoRA aplicado a codigo: el adaptador y su configuracion documentada permiten reproducir el entrenamiento en hardware modesto y estudiar el efecto de un adaptador pequeno sobre un modelo de 1.5B.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa entre el modelo base en "modo normal" y el modelo fine-tuneado y cuantizado. Los datos son los siguientes:

| Metrica | Modelo base (modo normal) | RepoFix-AI (fine-tuneado y cuantizado) |
|---|---|---|
| Accuracy | 100.0% | 100.0% |
| Velocidad (tasa de generacion) | 1.62 tok/s (21025.9 ms de media) | 3.07 tok/s (22178.3 ms de media) |
| Tokens generados (salida total) | 34 tokens | 68 tokens |

Ademas, la model card reporta: perdida de entrenamiento 1.8565, tests unitarios y de integracion 20/20 pasando con pytest, 3 fixtures evaluados y 0/0 parches pasados (los fixtures estan marcados como `no_patch_fixture`). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, SWE-bench resuelto) en la informacion disponible. La metrica de accuracy del 100% no especifica sobre que conjunto se midio ni cuantos ejemplos, por lo que no debe interpretarse como rendimiento general.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4-bit NF4 ocupa aproximadamente 1 GB de pesos; con overhead de activaciones y contexto, cabe en GPUs de 4 GB o mas. El entrenamiento se realizo en una RTX 3050 Laptop de 4 GB.
- GPU recomendadas: RTX 3050 4 GB (probado en entrenamiento), RTX 3060 12 GB, RTX 4090, A100, H100. Para produccion con contexto largo se recomienda al menos 8 GB de VRAM.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas, especialmente usando la variante GGUF cuantizada.
- Opciones de despliegue: llama.cpp u Ollama con el GGUF; vLLM o TGI para servir el modelo base con el adaptador PEFT; transformers con peft para cargar el adaptador sobre el modelo base.
- Latencia y throughput estimados: la model card reporta 3.07 tok/s con una RTX 3050 Laptop, lo que es lento para produccion. En GPUs de datacenter el throughput seria sustancialmente mayor, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| repofix-qwen25-coder-1.5b-qlora-v0 | 1.5B (adaptador QLoRA) | no disponible (entrenado a 1024) | Reparacion de bugs y generacion de diffs | no disponible | Hugging Face, 1535 descargas |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1.5B | 32K (segun el modelo base) | Codigo general e instrucciones | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente usado |
| Adaptadores QLoRA de codigo de 1.5B-7B | variable | variable | Reparacion o generacion de codigo | variable | Hugging Face |

La comparativa con alternativas especificas de reparacion de repositorios no esta disponible en la informacion proporcionada. El modelo base Qwen2.5-Coder-1.5B-Instruct es la referencia natural, y el adaptador solo deberia preferirse cuando la tarea sea exactamente la generacion de parches en el pipeline RepoFix AI.

## Limitaciones y advertencias

- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido. Es un riesgo relevante para produccion.
- El modelo esta etiquetado solo para ingles; no se garantiza calidad en castellano ni en otros idiomas.
- La longitud de contexto de entrenamiento es de 1024 tokens, muy inferior a la del modelo base, lo que limita el contexto de repositorio que el adaptador puede aprovechar directamente.
- Los benchmarks publicados son debiles: la accuracy del 100% no especifica el conjunto de evaluacion, y los fixtures evaluados no produjeron parches validos (`0/0` parches pasados, `no_patch_fixture`).
- Riesgo de alucinacion en la generacion de diffs: los parches pueden ser sintacticamente plausibles pero incorrectos. La model card exige validar siempre los parches con `agent/patch_validator.py` y ejecutarlos en un sandbox aislado antes de aplicarlos.
- El adaptador esta disenado para el pipeline RepoFix AI; fuera de ese contexto su ventaja sobre el modelo base no esta demostrada.
- El rendimiento medido (3.07 tok/s en una RTX 3050 Laptop) es bajo para uso interactivo en produccion.
- No hay informacion sobre sesgos especificos, datos de RLHF/DPO ni evaluaciones de seguridad mas alla de la advertencia de validacion de parches.
- El repositorio tiene solo 3 likes y 1535 descargas, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/gopichand55k/repofix-qwen25-coder-1.5b-qlora-v0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/SWE-bench/SWE-bench_Lite
- Repositorio RepoFix AI, paper, blog o demo: no disponible en la informacion proporcionada.
