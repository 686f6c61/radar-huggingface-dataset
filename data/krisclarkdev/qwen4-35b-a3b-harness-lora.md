# krisclarkdev/qwen4-35b-a3b-harness-lora

## Resumen

`krisclarkdev/qwen4-35b-a3b-harness-lora` es un adaptador LoRA publicado por el usuario krisclarkdev que se aplica sobre el modelo base `MouseWurX/Qwen4-35B-A3B-Uncensored-GGUF`. Su proposito no es mejorar la capacidad bruta del modelo, sino ensenar al base a operar de forma eficiente dentro del arnes de agentes opencode (https://opencode.ai). Segun la model card, el adaptador reduce a la mitad el numero de llamadas al LLM por sesion y a un cuarto los tokens de prompt consumidos, manteniendo el rendimiento en tareas y eliminando el modo de fallo de bucles y timeouts del base.

El adaptador se entreno con GRPO sobre rollouts reales del arnes opencode, no sobre datos sinteticos de chat: sesiones completas de agente contra un servidor real, evaluadas con las suites de tests de cada tarea. En la evaluacion del autor, el modelo pasa de 0.962 a 0.975 de Pass@1 global en 160 sesiones por rama, con una media de 6.67 llamadas por sesion frente a 13.58 del base, y 48.172 tokens de prompt frente a 195.936.

Es relevante para desarrolladores que despliegan agentes de codigo en local, porque el adaptador reduce de forma sustancial el coste por sesion y la latencia sin cambiar los pesos base, permitiendo activarlo o desactivarlo por peticion mediante `--lora-scaled` en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un modelo base de tipo transformer híbrido con proyecciones DeltaNet fusionadas; rango 32, alpha 64, dropout 0.0 |
| Parametros totales | No disponible (el tamano del adaptador LoRA en safetensors es de 169.416.416 bytes; el del modelo base no se especifica) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo base) |
| Tipos de cuantizacion | Adaptador en F32 (fused GGUF), Q8_0 y Q4_0; base de referencia en Q5_K_M (GGUF) y BF16 GGUF convertido a safetensors |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT) y GGUF (fused y cuantizado) |

Modulos objetivo del LoRA: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`.

Ficheros publicados:

| Fichero | Tamano (bytes) | SHA-256 | Notas |
|---|---|---|---|
| `adapter_model_fused.gguf` | 216.796.800 | `99d05ba517758691c840e683bc40db17ccd6224d2683ad2de4df9f7ccc60fc88` | Adaptador fusionado F32; artefacto evaluado y desplegado en produccion |
| `adapter_model_fused_q8_0.gguf` | 57.613.440 | `1a17cf73915745a996dca47584530536418ec494008c781cfc7895e804068bf7` | Cuantizacion Q8_0 del adaptador fusionado |
| `adapter_model_fused_q4_0.gguf` | 30.518.400 | `e8313a8d11c80138342fa9f8a131483c122d1512f04d9bc45bd1c5b2702daa46` | Cuantizacion Q4_0 del adaptador fusionado |
| `adapter_model.safetensors` | 169.416.416 | `f5add5731f426e6f49c4dbca9ac7df3ba58aa846810a1f1040337ed90d033999` | Adaptador PEFT canonico sin fusionar |
| `adapter_config.json` | 1.304 | `e8d52a086bfb5d8e58d4f0ce13c0c647f50a6fdcfc9e5fdb056f9330b23611c8` | Configuracion PEFT; apunta a `base_model_name_or_path` de MouseWurX |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 con dropout 0.0 aplicado sobre 12 modulos del modelo base, incluidos los modulos de proyeccion interna DeltaNet (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`). El autor advierte que el modelo base de MouseWurX fusiona sus proyecciones DeltaNet: `attn_qkv` y `attn_gate` viajan en un unico tensor (`attn_qkv_gate`), por lo que es necesario usar los scripts de repack (`scripts/repack_fused.py`) antes de convertir el adaptador PEFT manualmente.

El entrenamiento se realizo con GRPO durante 3 pasos sobre rollouts de sesiones reales del arnes opencode 1.19.6 servidas con llama.cpp a partir del GGUF Q5_K_M de produccion. La recompensa era la fraccion de tests superados por cada tarea. La recompensa de entrenamiento subio de 0.94 a 0.98 en los tres pasos; el autor detuvo el entrenamiento ahi porque ambos conjuntos de tareas de validacion saturaban. La base usada para entrenar fue el GGUF BF16 de MouseWurX convertido a safetensors, mientras que la base desplegada y evaluada es el Q5_K_M con SHA-256 `f51dae0d03818f8c5593f5fc0d11d035f09a4d0d08ff7d1e76bf68e5f53c3683`.

## Capacidades

- Generacion de texto, razonamiento y desarrollo de tareas de codigo dentro del arnes opencode.
- Llamada a herramientas (tool calling) con validez de 1.000 en las dos ramas de evaluacion.
- Operacion en modo agente multi-paso, con reduccion de llamadas y tokens de prompt por sesion.
- El autor reporta que el comportamiento "uncensored" del base se mantiene: 0 negativas en una prueba de 6 prompts.
- Se puede activar de forma permanente (`--lora`) o seleccionar por peticion (`--lora-scaled` a escala 0.0 y luego `{"lora": [{"id": 0, "scale": 1.0}]}`).
- Capacidades multilingues, vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de codigo en local: el adaptador reduce las llamadas al LLM por sesion en un 51% y los tokens de prompt en un 75%, por lo que encaja en despliegues donde el coste por sesion o la latencia son criticos.
- Automatizacion de tareas con suites de tests: al estar entrenado con la fraccion de tests superados como recompensa, es adecuado para pipelines donde cada tarea se valida automaticamente.
- Entornos con presupuesto de contexto ajustado: la reduccion de 195.936 a 48.172 tokens de prompt por sesion permite encajar sesiones largas en ventanas de contexto mas pequenas.
- Servidores que alternan modelos base y adaptados: el modo de seleccion por peticion permite mantener el adaptador cargado a escala 0 y activarlo solo en las peticiones que lo requieren.
- Eliminacion de sesiones en bucle: la rama base tuvo 5 sesiones en bucle o con timeout (limite de 1.800 s) y la rama con adaptador ninguna, lo que hace al adaptador adecuado para entornos donde los bucles infinitos rompen el servicio.
- Despliegue en hardware de memoria limitada: las cuantizaciones Q8_0 (57,6 MB) y Q4_0 (30,5 MB) del adaptador permiten anadirlo con un coste de memoria minimo sobre la base Q5_K_M.
- Evaluacion de la deriva de capacidades: el autor publica una comparativa de MCQ (MMLU y ARC-Challenge) con n=300 que sirve como plantilla para medir si un adaptador de arnes degrada capacidades generales.

## Benchmarks y rendimiento

Evaluacion del autor en servidor de produccion (llama.cpp, Intel Arc Pro B70), sesiones directas contra el servidor, opencode 1.19.6, 4 rollouts por tarea, temperatura 0.8, thinking desactivado, 160 sesiones por rama. La unica diferencia entre ramas es la seleccion del LoRA por peticion.

| Metrica | Base (Q5_K_M) | Base + adaptador | Delta |
|---|---|---|---|
| Pass@1 — conjunto A (8 tareas held-out x 4) | 0.969 | 0.969 | empate |
| Pass@1 — conjunto B (12 tareas mas duras x 4) | 0.958 | 0.979 | +2.1 pts |
| Pass@1 — global (160 sesiones/rama) | 0.962 | 0.975 | +1.3 pts |
| Fraccion media de tests superados — global | 0.981 | 0.991 | +1.0 pt |
| Llamadas al LLM por sesion | 13.58 | 6.67 | −51% |
| Tokens de prompt por sesion | 195.936 | 48.172 | −75% |
| Tokens de completion por sesion | 2.813 | 890 | −68% |
| Tasa de validez de tool-call | 1.000 | 1.000 | — |
| Sesiones en bucle o con timeout | 5 | 0 | −5 |
| Precisicion MCQ (200 MMLU + 100 ARC-Challenge) | 0.753 | 0.743 | −1.0 pt (ruido, n=300) |
| MCQ — MMLU | 0.675 | 0.660 | −1.5 pts |
| MCQ — ARC-Challenge | 0.910 | 0.910 | 0 |
| Comprobacion de negativas (adaptador, 6 prompts) | — | 0 negativas | — |

Paridad de cuantizacion (logprob medio de la continuacion generada, greedy; el adaptador F32 reproduce la referencia vLLM a −0.0584):

| Sonda (logprob medio) | F32 fused (ref) | Q8_0 | Q4_0 |
|---|---|---|---|
| arithmetic | −0.05843 | −0.04264 | −0.04586 |
| json_extract | −0.00023 | −0.00012 | −0.00026 |
| tool_weather | −0.00010 | −0.00002 | −0.00002 |

Error absoluto maximo de desquantizacion frente a los tensores F32: Q8_0 = 0.00019, Q4_0 = 0.00553. Todas las comprobaciones de comportamiento (correccion de respuesta, parseo JSON, tool call estructurado y argumentos) pasan en los tres ficheros.

## Requisitos de hardware

- El adaptador pesa 216,8 MB en F32 fused, 57,6 MB en Q8_0 y 30,5 MB en Q4_0; la VRAM total depende del modelo base, cuyo tamano exacto no se especifica en la informacion disponible.
- Hardware de evaluacion del autor: llama.cpp sobre Intel Arc Pro B70.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; debe calcularse a partir del modelo base.
- Despliegue: llama.cpp (`llama-server` con `--lora` o `--lora-scaled`); el autor menciona que el adaptador PEFT fusionado se puede servir con vLLM como referencia.
- Latencia y throughput: no disponibles; la evaluacion solo reporta reduccion de llamadas y tokens por sesion, no tiempos absolutos.
- Los scripts `scripts/repack_fused.py` y `scripts/quantize_fused.py` permiten regenerar los GGUF fusionados y cuantizados.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros adaptadores de arnes comparables. Como referencia interna, la unica comparativa publicada es la del propio modelo base sin adaptador, recogida en la seccion de benchmarks.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-35b-a3b-harness-lora | No disponible | No disponible | Pass@1 0.975 en opencode | No disponible | Hugging Face (588 descargas) |
| MouseWurX/Qwen4-35B-A3B-Uncensored-GGUF (sin adaptador) | No disponible | No disponible | Pass@1 0.962 en opencode | No disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: el adaptador no modifica los pesos base; el riesgo del base se mantiene. El autor reporta 0 negativas en una prueba de 6 prompts, tamano demasiado pequeno para conclusiones firmes.
- El entrenamiento se detuvo a los 3 pasos porque los conjuntos de validacion saturaban; el adaptador esta especializado en las tareas evaluadas y su generalizacion a tareas fuera de distribucion no esta medida.
- La evaluacion del autor es de 160 sesiones por rama; la diferencia de MCQ de −1.0 pt queda dentro del error estandar aproximado de 2.5 pts con n=300.
- El modelo base fusiona `attn_qkv` y `attn_gate` en `attn_qkv_gate`, por lo que convertir el adaptador PEFT manualmente sin usar `scripts/repack_fused.py` puede fallar.
- `llama-quantize` no acepta un adaptador GGUF aislado y los K-quants no cubren las dimensiones `lora_b` de rango 32/64; las unicas cuantizaciones del adaptador son Q8_0 y Q4_0.
- Licencia no disponible: debe verificarse antes de uso comercial, tanto la del adaptador como la del modelo base de MouseWurX.
- Idiomas no disponibles: no se puede garantizar el comportamiento en idiomas distintos del usado en entrenamiento.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano del modelo base a partir de las etiquetas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/krisclarkdev/qwen4-35b-a3b-harness-lora
- Modelo base: https://huggingface.co/MouseWurX/Qwen4-35B-A3B-Uncensored-GGUF
- Arnes opencode: https://opencode.ai
- Otros enlaces (papers, blogs, demos): no disponibles en la informacion proporcionada.
