# flintglass/Gemma-4-26B-A4B-PrismShell-GGUF

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismShell-GGUF` es la distribucion cuantizada en GGUF (formato `Q4_K_M`) del ajuste fino `flintglass/Gemma-4-26B-A4B-PrismShell`, un especialista en Bash de Linux para entornos de DevOps y SRE derivado de `google/gemma-4-26b-a4b-it`. Lo publica el usuario `flintglass` y esta pensado para generar scripts de shell robustos, verificables con `shellcheck` y ejecutables en entornos con `bash -euo pipefail`.

El modelo mantiene la arquitectura Mixture-of-Experts del base (26B parametros totales, 4B activos segun la model card, 25.233.142.046 parametros en los metadatos del Hub) y se entrena sobre el corpus sintetico `flintglass/PrismShell-Hard-Corpus` (3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test reservado). La propuesta diferencial es que cada script se valida en vivo con `shellcheck v0.10.0 -S warning -s bash`, `bash -n` y ejecucion en sandbox, cubriendo casos adversariales como espacios, comillas, globs, ficheros con guion inicial, ausencia de salto de linea final, codigos de salida y limpieza con `trap`.

Es relevante ahora porque el autor publica resultados medidos en `hard_test` (n=500) que muestran mejoras sustanciales frente al modelo base y frente a alternativas frontier mas grandes en tareas de Bash: Pass@1 de 20,20% a 60,80% y reduccion del 54,5% en tokens de salida. La distribucion GGUF de 15,64 GB permite ejecutarlo en `llama.cpp` y Ollama con hardware de consumo de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) heredada de `google/gemma-4-26b-a4b-it`; detalles de capas y atencion no disponibles |
| Parametros totales | 25.233.142.046 (metadatos del Hub; la model card lo denomina 26B) |
| Parametros activos | ~4B (según la nomenclatura A4B y la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `Q4_K_M` (unica version publicada, 15,64 GB) |
| Idiomas soportados | Ingles (`en`); el dominio de tarea es Bash y utilidades CLI |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Gemma-4-26B-A4B-PrismShell-Q4_K_M.gguf`); adaptador PEFT LoRA fuente en `flintglass/Gemma-4-26B-A4B-PrismShell` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26b-a4b-it`, un transformer Mixture-of-Experts con 25.233.142.046 parametros totales y aproximadamente 4B activos por token. Sobre esa base se aplica un ajuste fino mediante adaptador PEFT LoRA (disponible por separado como `flintglass/Gemma-4-26B-A4B-PrismShell`) entrenado con el corpus sintetico `flintglass/PrismShell-Hard-Corpus`: 3.200 ejemplos de entrenamiento, 300 de validacion y 500 en un conjunto `hard_test` reservado. La seleccion de checkpoint se hizo exclusivamente sobre validacion (`best_epoch=2`), segun la model card.

El corpus se genero con profesores bajo licencia Apache-2.0 y cada script fue verificado en vivo con `shellcheck v0.10.0 -S warning -s bash`, comprobacion sintactica con `bash -n` y ejecucion aislada con `bash -euo pipefail` contra pruebas unitarias visibles y ocultas adversariales (espacios, comillas, globs, nombres de fichero con guion inicial, ausencia de salto de linea final, codigos de salida y limpieza con `trap`). La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO sobre el adaptador. La distribucion publicada es unicamente la cuantizacion `Q4_K_M` de 15,64 GB; no se ofrecen otros niveles de cuantizacion en este repositorio.

## Capacidades

- Generacion de scripts de Bash para Linux orientados a operaciones, DevOps y SRE.
- Cumplimiento de estilo `shellcheck` orientado a cero avisos con severidad `warning` o superior.
- Manejo defensivo de casos limite: espacios en rutas, comillas, globs, ficheros con guion inicial, ausencia de salto de linea final.
- Gestion de codigos de salida y limpieza de recursos mediante `trap`.
- Ejecucion segura en modos estrictos (`bash -euo pipefail`).
- Generacion de comandos con utilidades coreutils y automatizacion CLI de un solo host.
- Capacidad conversacional (etiqueta `conversational` en el Hub) y compatibilidad con endpoints (`endpoints_compatible`).
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el modelo esta etiquetado unicamente como `en`.

## Casos de uso

- Revision y correccion de scripts existentes: el modelo reescribe scripts que fallan `shellcheck` para eliminar avisos y anadir manejo explicito de errores y `trap`, aprovechando que su entrenamiento se valido con la misma herramienta.
- Generacion de scripts de despliegue en CI/CD: producir pasos de build, empaquetado y publicacion en Bash que funcionen bajo `-euo pipefail` y devuelvan codigos de salida correctos, reduciendo fallos silenciosos en pipelines.
- Automatizacion de tareas de mantenimiento en servidores: scripts de rotacion de logs, limpieza de temporales o renombrado masivo de ficheros con proteccion frente a espacios y guiones iniciales en los nombres.
- Herramientas internas de SRE para diagnostico: comprobaciones de disco, red o procesos que devuelvan codigos de salida interpretables por un orquestador y limpien ficheros temporales con `trap`.
- Asistente de codigo integrado en editores o terminales: dado su tamano activo de ~4B y la salida mas compacta (644,8 tokens de media frente a 1418,1 del base), es adecuado para autocompletado y generacion interactiva de comandos en local.
- Normalizacion y saneado de entradas en scripts de procesamiento de ficheros: generacion de codigo que cite correctamente nombres arbitrarios, gestione globs y evite expansiones accidentales.
- Educacion y formacion en Bash: explicar y reescribir fragmentos de shell con enfasis en buenas practicas verificables por `shellcheck`.

## Benchmarks y rendimiento

Resultados publicados por el autor en `hard_test` (n=500, evaluacion identica para base y modelos ajustados). La metrica principal (All-Shell Pass@1) combina cero avisos de `shellcheck`, pruebas visibles y pruebas ocultas.

| Modelo | All-Shell Pass@1 | ShellCheck sin avisos | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-26B-A4B-PrismShell` (26B MoE / 4B activos) | 60,80% | 87,6% | 72,0% | 60,8% | 644,8 |
| Qwen3.6-35B-A3B (`qwen/qwen3.6-35b-a3b`) | 35,20% | 68,0% | 42,2% | 35,2% | 1405,5 |
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 34,40% | 84,2% | 42,4% | 34,4% | 945,6 |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 33,00% | 80,0% | 39,0% | 33,0% | 2115,3 |
| Qwen3.8-27B (`qwen/qwen3.5-27b`) | 29,60% | 65,4% | 34,6% | 29,6% | 1404,5 |
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 21,40% | 64,6% | 27,4% | 21,4% | 1362,9 |
| Base identico (`google/gemma-4-26b-a4b-it`) | 20,20% | 46,0% | 25,4% | 20,2% | 1418,1 |

Otros datos publicados en la model card: mejora de +40,60 puntos en All-Shell Pass@1 y reduccion del 54,5% en tokens de salida medios frente al base. No se han publicado resultados de MMLU, HumanEval u otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero `Q4_K_M` ocupa 15,64 GB, por lo que se necesita aproximadamente esa cifra mas margen para la cache KV y el contexto; con contextos largos el requisito crece de forma proporcional. La longitud de contexto no esta publicada, por lo que no se puede acotar la cache KV.
- GPU recomendadas: adecuado para GPU de datacenter como A100 40/80 GB o H100; en gama profesional, L40S o RTX A6000 (48 GB). En consumo, encaja en tarjetas de 24 GB solo con margen ajustado y contexto corto, y con holgura en tarjetas de 32 GB o superiores.
- Cabe en GPU de consumo: si, en RTX 4090/5090 (24 GB) con contexto reducido y en tarjetas de 32 GB (por ejemplo, RTX 5090 en configuraciones de mayor VRAM o GPU de 32 GB) con mas holgura. En 16 GB no cabe el fichero completo.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismShell-GGUF:Q4_K_M`) y cualquier runtime compatible con GGUF y arquitectura MoE de Gemma 4. El Hub lo marca como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles; la model card no publica metricas de velocidad. A modo de referencia no verificada, al tener ~4B parametros activos por token el coste por token deberia ser inferior al de un modelo denso de 26B.

## Comparativa con modelos similares

| Modelo | Parametros | Foco | All-Shell Pass@1 (hard_test) | Licencia | Distribucion |
|---|---|---|---:|---|---|
| `flintglass/Gemma-4-26B-A4B-PrismShell` | 25,2B totales / ~4B activos | Bash, shellcheck, SRE | 60,80% | Apache-2.0 | GGUF Q4_K_M (15,64 GB) + adaptador LoRA |
| `qwen/qwen3.6-35b-a3b` | 35B MoE / ~3B activos | Generalista | 35,20% | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |
| `google/gemma-4-31b-it` | 31B denso | Generalista | 34,40% | Apache-2.0 (base del ajuste) | no disponible en la informacion proporcionada |
| `openai/gpt-oss-120b` | 120B MoE | Generalista | 33,00% | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |
| Base `google/gemma-4-26b-a4b-it` | 25,2B / ~4B activos | Generalista | 20,20% | Apache-2.0 | no disponible en la informacion proporcionada |

La comparativa se limita a la metrica de tarea de Bash publicada por el autor; no hay datos comparativos de benchmarks generales. Las cifras de licencia y disponibilidad de los modelos competidores no figuran en la informacion proporcionada y deben verificarse en sus fichas.

## Limitaciones y advertencias

- Sesgos: el entrenamiento es sintetico y solo en ingles; no se documenta auditoria de sesgos. El dominio de salida esta fuertemente sesgado hacia Bash y coreutils, por lo que puede degradar tareas generales de chat, otros lenguajes o shells distintos de Bash (por ejemplo, zsh o fish).
- Alucinacion: como cualquier generador de codigo, puede inventar opciones de comandos, utilidades o banderas no existentes; las validaciones de `shellcheck` y `bash -n` no detectan errores semanticos ni comandos inexistentes, por lo que se recomienda ejecucion en sandbox antes de produccion.
- Limites de evaluacion: la model card advierte que los benchmarks se centran en tareas de Bash puro con coreutils; la orquestacion SSH multi-host y las herramientas interactivas de TTY quedan fuera de la distribucion evaluada. Los resultados no son extrapolables a esos escenarios.
- Contexto: la longitud de contexto no esta publicada, por lo que no se pueden hacer afirmaciones sobre tareas con ventanas largas ni sobre degradacion con documentos extensos.
- Idioma: etiquetado unicamente `en`; la calidad en castellano no esta verificada y no se recomienda su uso como asistente general en otros idiomas.
- Licencia: Apache-2.0 sin restricciones de uso comercial documentadas, pero el cumplimiento en produccion depende tambien de la licencia del modelo base (`google/gemma-4-26b-a4b-it`) y de los terminos de `llama.cpp` u otros runtimes empleados.
- Cuantizacion: solo se publica `Q4_K_M`; otros niveles de cuantizacion requeririan convertir el adaptador LoRA o fusionarlo con el base, con la perdida de calidad que ello implique y sin metricas publicadas para esas variantes.
- Repositorio con 945 descargas y 1 like en el momento de la ficha: la reproducibilidad y mantenimiento dependen de un unico autor.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismShell-GGUF
- Adaptador LoRA fuente: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismShell
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismShell-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Perfil del autor: https://huggingface.co/flintglass
