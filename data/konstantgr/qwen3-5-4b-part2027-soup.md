# konstantgr/Qwen3.5-4B-part2027-soup

## Resumen

Qwen3.5-4B-part2027-soup es un checkpoint de 4,54 mil millones de parametros desarrollado por konstantgr (Konstantin Grotov, JetBrains Research) y derivado del modelo base Qwen/Qwen3.5-4B mediante un *weight soup* lineal: la media ponderada al 50 % de dos checkpoints especializados (un "Specialist" entrenado con recompensa `t2_strict` y un "Joint" entrenado con recompensa `v3`). El modelo esta orientado a la tarea compartida PART 2027 de razonamiento argumentativo parametrizado (ArgMining 2027 / EACL 2027), donde se pide determinar si un conjunto de argumentos ataca o no a otro, o etiquetar ataques con testigos.

Su relevancia tecnica radica en el metodo de entrenamiento: en lugar de invocar un solver simbolico externo en inferencia, se entrena el modelo con GRPO para que responda en formato "codigo y luego traza" (un bloque Python con un diccionario de ataques y una funcion `believed(w)` memoizada, una traza en lenguaje natural de la semantica grounded y una linea final `Answer:`). Durante el entrenamiento un sandbox de Python ejecuta el codigo generado como recompensa; en inferencia no se ejecuta nada y las respuestas se agregan por *self-consistency* con K=8 muestras. El modelo cumple los requisitos de la tarea: pesos abiertos, 4,54B parametros (<=8B), licencia Apache 2.0 y sin API comercial en la construccion ni ejecucion de la submission.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5`) |
| Parametros totales | 4.539.265.536 (4,54B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso configura `max_model_len=32768` en vLLM |
| Tipos de cuantizacion | No disponible (repo en `safetensors`, ejemplo con `dtype="bfloat16"`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (4,54B parametros en crudo, Apache 2.0) y se obtiene por fusión lineal de pesos: `0.5 * Specialist (KG_1) + 0.5 * Joint (KG_2)`, generando un unico checkpoint de 4,54B parametros. Los checkpoints de origen se entrenaron con Group Relative Policy Optimization (GRPO), con un esquema denominado *code-scaffolded reinforcement learning*: el modelo escribe codigo Python que codifica el diccionario de ataque y una funcion `believed(w)` memoizada, traza en lenguaje natural la semantica grounded de abajo hacia arriba y cierra con una linea `Answer:` parseable. El sandbox de Python solo actua como recompensa durante entrenamiento; no hay ejecucion de codigo en inferencia.

La configuracion de inferencia documentada usa K=8 muestras por problema con T=1.0, top_p=0.95, top_k=20 y max_tokens=20480, siempre con el modo de razonamiento desactivado (`enable_thinking=False`), y voto por mayoria: en Task 1 mayoria simple si/no, y en Task 2 los testigos con presencia en mas del 50 % de las muestras validas. El repo incluye `demos.json` con las demostraciones 3-shot usadas en la submission oficial.

## Capacidades

- Generacion de texto conversacional en ingles (`pipeline_tag: text-generation`, tags `conversational`).
- Razonamiento argumentativo parametrizado: evaluacion de ataques en argumentacion y etiquetado con testigos (tareas PART 2027: Task 1 claim, Task 2 exact y witness F1).
- Generacion de codigo Python de dominio especifico (bloques que implementan el diccionario de ataque y `believed(w)`) sin ejecucion en inferencia.
- Razonamiento en varios pasos: el formato code-then-trace produce un plan explicito antes de responder.
- Self-consistency: el modelo esta calibrado para muestrear K=8 respuestas y agregar por mayoria.
- 3-shot in-context learning usando las demostraciones incluidas en `demos.json`.
- Modo de razonamiento integrado desactivable mediante `enable_thinking=False`.
- No consta soporte de vision, audio, tool calling externo ni agentes autonomas superiores a la ejecucion de codigo descrita; no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion automatica de debate y argumentacion: clasificar si un argumento ataca a otro en conjuntos tipo `michiel/argpart`, usando el checkpoint con K=8 y votacion por mayoria para obtener claim F1 cercano a .983 en Test 1.
- Investigacion en argument mining: reproducir o mejorar la submission KG_3 para PART 2027 usando `demos.json` y el script de vLLM documentado.
- Fine-tuning posterior en tareas de razonamiento estructurado: la salida `Answer:` parseable facilita pipelines de evaluacion automatizada y refuerzo con GRPO.
- Extraccion de testigos en grafos argumentativos: Task 2 con `>50%` de mayoria produce witness F1 medio de .794 en Test 2 oficial.
- Prototipos de usuario en educacion en logica o argumentacion: el modelo explica la traza de semantica grounded en lenguaje natural, lo que hace util para generar explicaciones auditables.
- I+D sobre *code-scaffolded RL*: usar el checkpoint como referencia para estudiar como el entrenamiento con recompensas basadas en sandbox mejora el razonamiento sin ejecutar codigo en produccion.
- Despliegue en entornos con restriccion de licencia: Apache 2.0 y 4,54B parametros permiten servir en GPUs de gama media.

## Benchmarks y rendimiento

Resultados oficiales de PART 2027 (1000 puzzles por test). Claim = Task 1 macro-F1; Exact = Task 2 strict accuracy; Witness = Task 2 mean per-puzzle witness F1.

| Sistema | Test 1 Claim F1 | Test 1 Exact | Test 1 Witness F1 | Test 2 Claim F1 | Test 2 Exact | Test 2 Witness F1 | Test 3 Claim F1 | Test 3 Exact | Test 3 Witness F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen3.5-4B (1 greedy) | .748 | .258 | .652 | .643 | .034 | .170 | .351 | .001 | .015 |
| **KG_3 Weight Soup (este modelo)** | **.983** | **.962** | **.996** | **.899** | **.260** | **.794** | **.643** | **.003** | .264 |

Notas: Test 3 Witness F1 mejora de .015 a .264 aunque Exact sigue en .003 (en la model card el valor Exact .003 aparece marcado como mejor resultado del Slice, pero es un valor muy bajo). No hay benchmarks generales (MMLU, HumanEval, GSM8K) publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 4,54B parametros, aproximadamente 9-10 GB en bfloat16/float16 (2 bytes por parametro) mas KV cache; ~4,5-5 GB en cuantizacion 8-bit y ~2,5-3 GB en cuantizacion 4-bit (estimaciones basadas en el numero de parametros; no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB, RTX A6000 48 GB para bfloat16 holgado y `max_model_len=32768` con K=8; tambien valen RTX 4090 24 GB y RTX 3090 24 GB.
- GPUs de consumo: cabe en RTX 4090/3090 24 GB en bfloat16 para contextos moderados; en cuantizacion 4-bit puede caber en GPUs de 8-12 GB.
- Opciones de despliegue: vLLM (ejemplo oficial con `LLM(..., max_model_len=32768, dtype="bfloat16")`), llama.cpp, Ollama, TGI y transformers/utilizaciones equivalentes no estan documentadas en la model card; el unico despliegue probado por el autor es vLLM.
- Latencia y throughput: no disponibles. La configuracion oficial muestrea K=8 con `max_tokens=20480`, lo que implica un coste de generacion notable por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento PART 2027 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-part2027-soup (este modelo) | 4,54B | No disponible (ejemplo con 32768) | Test 1 Claim .983 / Witness .996; Test 2 Claim .899 / Witness .794; Test 3 Claim .643 | Apache 2.0 | Hugging Face (konstantgr) |
| Qwen/Qwen3.5-4B (base) | 4,54B | No disponible | Test 1 Claim .748 / Witness .652; Test 2 Claim .643 / Witness .170; Test 3 Claim .351 / Witness .015 | Apache 2.0 | Hugging Face (Qwen) |
| Otros modelos de la familia Qwen3.5 o de argument mining | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos publicados es frente al modelo base, donde el soup mejora de forma consistente en las tres tareas; no se han incluido resultados de otros sistemas de PART 2027 en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en un unico dominio (PART 2027, razonamiento argumentativo en ingles); su utilidad fuera de ese dominio no ha sido evaluada.
- Idiomas: solo ingles (`en`); no hay soporte declarado para castellano.
- Riesgo de alucinacion en tareas generales no documentado; la tarea original se mitiga con self-consistency (K=8) y salida parseable.
- Rendimiento en Test 3 bajo en Exact (.003); el propio autor indica que el Witness F1 .264 es el resultado mas significativo de esa tarea.
- El formato de salida y la evaluacion dependen de las demostraciones de `democ.json` (3-shot); usar otro prompt puede degradar el rendimiento.
- Restricciones de licencias: los pesos son Apache 2.0, pero las tres demostraciones de `demos.json` usan puzzles de `michiel/argpart`, con licencia CC BY-SA 4.0 (obliga a mantener atribucion y compartir derivados bajo la misma licencia si se redistribuyen).
- Recomendacion del autor: no ejecutar el codigo generado en inferencia; el sandbox solo se usa durante entrenamiento. Si un despliegue ejecuta las trazas de codigo, asume riesgo de seguridad.
- Creado el 2026-12-30 con 0 descargas y 0 likes; el autor no ha publicado pruebas independientes ni resultados reproducidos por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/konstantgr/Qwen3.5-4B-part2027-soup
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de demostraciones: https://huggingface.co/datasets/michiel/argpart
- Articulo de la submission: *KG at PART 2027: Code-Scaffolded Reinforcement Learning for Argumentative Reasoning* (Konstantin Grotov, JetBrains Research; ArgMining 2027 / EACL 2027)
