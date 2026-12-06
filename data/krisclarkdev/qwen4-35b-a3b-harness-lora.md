# krisclarkdev/qwen4-35b-a3b-harness-lora

## Resumen

Este repositorio contiene un adaptador LoRA denominado "harness LoRA" para el modelo base MouseWurX/Qwen4-35B-A3B-Uncensored-GGUF. Lo desarrolla el usuario krisclarkdev y su proposito no es mejorar las capacidades del modelo, sino ensenarle a operar de forma eficiente dentro del arnes de agentes opencode. Segun la model card, el adaptador consigue completar las mismas tareas con aproximadamente la mitad de llamadas al LLM y una cuarta parte de los tokens de prompt, ademas de eliminar el modo de fallo de bucle/timeout del modelo base.

El entrenamiento se realizo con GRPO sobre rollouts reales del arnes opencode (sesiones de agente contra un servidor real, puntuadas por las propias suites de test de las tareas), no sobre datos sinteticos de chat. Se completaron 3 pasos de GRPO con una recompensa de entrenamiento que subio de 0,94 a 0,98.

El artefacto publicado pesa 0,5 GB e incluye el adaptador en formato safetensors (PEFT canonico) y variantes GGUF fusionadas (F32, Q8_0, Q4_0). El dato de parametros reportado por safetensors (54.190.080) corresponde al tamano del adaptador, no al del modelo base, que segun su nombre seria un MoE de 35B totales con 3B activos, aunque esta informacion no se detalla en la documentacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base Qwen4-35B-A3B (arquitectura del base no detallada; incluye proyecciones DeltaNet fusionadas segun la model card) |
| Parametros totales | 54.190.080 (adaptador; parametros del modelo base no disponibles) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32 (fusionado), Q8_0, Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT), GGUF (F32, Q8_0, Q4_0) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con alpha 64 y dropout 0,0, aplicado sobre los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b` e `in_proj_z`. La presencia de modulos `in_proj_*` y proyecciones DeltaNet fusionadas (`attn_qkv_gate`, `ssm_beta`) sugiere que el modelo base combina atencion con componentes de tipo SSM/linear attention, aunque la model card no describe la arquitectura del base en detalle.

El entrenamiento se realizo con GRPO sobre sesiones reales del arnes opencode, con rollouts servidos por llama.cpp a partir del GGUF Q5_K_M de produccion y una recompensa definida como la fraccion de tests superados de cada tarea. Se ejecutaron 3 pasos de GRPO; la recompensa de entrenamiento paso de 0,94 a 0,98. El entrenamiento se detuvo a los 3 pasos porque ambos conjuntos de tareas de validacion estaban saturados. El base usado para entrenar fue el BF16 de MouseWurX convertido a safetensors, mientras que el base desplegado y evaluado es el Q5_K_M (sha256 `f51dae0d03818f8c5593f5fc0d11d035f09a4d0d08ff7d1e76bf68e5f53c3683`).

Una innovacion tecnica destacable es el formato "fused" del adaptador GGUF: el base fusiona `attn_qkv` + `attn_gate` en un unico tensor y `ssm_beta` + `ssm_*` de forma similar, por lo que el adaptador debe reempaquetarse para coincidir con ese layout antes de poder cargarse en llama.cpp. El repositorio incluye scripts (`repack_fused.py`, `quantize_fused.py`) para realizar ese reempaquetado y la cuantizacion.

## Capacidades

- Adaptacion al arnes opencode: reduce llamadas al LLM por sesion de 13,58 a 6,67 y tokens de prompt de 195.936 a 48.172.
- Eliminacion del modo de fallo de bucle/timeout: el base tuvo 5 sesiones con timeout (limite de 1.800 s) en el conjunto B; el adaptador, ninguna.
- Mantenimiento de la validez de tool calls: tasa de 1,000 en ambos brazos (base y adaptador).
- Conservacion de capacidades generales: MCQ en MMLU + ARC-Challenge pasa de 0,753 a 0,743 (dentro del ruido, n=300).
- Comportamiento sin censura del base preservado: 0 rechazos en una comprobacion de 6 prompts.
- Soporte de seleccion por peticion: el adaptador puede cargarse a escala 0 y activarse por request mediante `{"lora": [{"id": 0, "scale": 1.0}]}`.
- No se documentan capacidades de vision, audio ni modo thinking; la evaluacion se hizo con thinking desactivado.

## Casos de uso

- Despliegue de agentes de codigo en opencode: el adaptador reduce a la mitad las llamadas al LLM y a la cuarta parte los tokens de prompt, lo que abarata y acelera sesiones de agente multi-paso sobre tareas con tests automatizados.
- Pipelines de CI/CD con agentes: al eliminar las sesiones en bucle y los timeouts, el adaptador hace predecible el coste y la latencia de tareas de agente en integracion continua.
- Servicio multi-tenant con seleccion de adaptador por peticion: cargando el LoRA a escala 0 y activandolo por request, se puede ofrecer el modo "harness" solo a los clientes que lo necesiten sin duplicar el modelo base.
- Evaluacion de agentes sobre suites de tests: util para equipos que miden agentes con recompensas basadas en tests, ya que el adaptador fue entrenado exactamente con esa senal.
- Reduccion de coste en inferencia de agentes: con 48.172 tokens de prompt por sesion frente a 195.936, el ahorro en facturacion de tokens es sustancial en cargas de agente intensivas.
- Investigacion en RL para agentes: sirve como ejemplo reproducible de GRPO sobre rollouts reales de un arnes, con artefactos y scripts de reempaquetado publicados.
- Despliegue en llama.cpp sobre hardware modesto: las variantes Q8_0 (57,6 MB) y Q4_0 (30,5 MB) permiten cargar el adaptador con bajo coste de memoria adicional.

## Benchmarks y rendimiento

Resultados publicados en la model card (llama.cpp, Intel Arc Pro B70, opencode 1.19.6, 4 rollouts por tarea, temperatura 0,8, thinking desactivado, 160 sesiones por brazo):

| Metrica | Base (Q5_K_M) | Base + adaptador | Delta |
|---|---|---|---|
| Pass@1 — conjunto A (8 tareas x 4) | 0,969 | 0,969 | empate |
| Pass@1 — conjunto B (12 tareas x 4) | 0,958 | 0,979 | +2,1 pts |
| Pass@1 — global (160 sesiones/brazo) | 0,962 | 0,975 | +1,3 pts |
| Fraccion media de tests superados — global | 0,981 | 0,991 | +1,0 pt |
| Llamadas LLM / sesion | 13,58 | 6,67 | -51% |
| Tokens de prompt / sesion | 195.936 | 48.172 | -75% |
| Tokens de completion / sesion | 2.813 | 890 | -68% |
| Tasa de validez de tool calls | 1,000 | 1,000 | — |
| Sesiones en bucle o con timeout | 5 | 0 | -5 |
| Precision MCQ (200 MMLU + 100 ARC-Challenge) | 0,753 | 0,743 | -1,0 pt (ruido, n=300) |
| MCQ — MMLU | 0,675 | 0,660 | -1,5 pts |
| MCQ — ARC-Challenge | 0,910 | 0,910 | 0 |
| Comprobacion de rechazo (adaptador, 6 prompts) | — | 0 rechazos | — |

Paridad de cuantizacion (logprob media de la continuacion generada, greedy):

| Sonda | F32 fusionado (ref) | Q8_0 | Q4_0 |
|---|---|---|---|
| arithmetic | -0,05843 | -0,04264 | -0,04586 |
| json_extract | -0,00023 | -0,00012 | -0,00026 |
| tool_weather | -0,00010 | -0,00002 | -0,00002 |

Error maximo absoluto de desquantizacion frente a los tensores F32: Q8_0 = 0,00019; Q4_0 = 0,00553.

## Requisitos de hardware

- VRAM estimada para el adaptador: 216,8 MB en F32 fusionado; 57,6 MB en Q8_0; 30,5 MB en Q4_0. A esto hay que sumar la memoria del modelo base Q5_K_M, cuyo tamano no se detalla en la informacion disponible.
- GPU recomendadas: no disponibles para el base; la evaluacion publicada se realizo en una Intel Arc Pro B70 con llama.cpp.
- Cabe en GPU consumer: el adaptador por si solo si; el modelo base completo depende de su tamano, no disponible.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora` o `--lora-scaled` y `--jinja`); el adaptador PEFT en safetensors es compatible con vLLM en modo adaptador fusionado (la model card menciona una referencia vLLM merged-adapter).
- Latencia y throughput: no disponibles de forma directa; la reduccion de llamadas por sesion (-51%) y de tokens (-75%) implica una mejora sustancial en coste y tiempo por tarea.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| krisclarkdev/qwen4-35b-a3b-harness-lora (este) | LoRA de arnes sobre Qwen4-35B-A3B | 54,2 M (adaptador) | no disponible | Pass@1 0,975 global en opencode | no disponible | Hugging Face |
| MouseWurX/Qwen4-35B-A3B-Uncensored-GGUF (base) | Modelo base MoE (segun nombre) | 35B totales / 3B activos (segun nombre) | no disponible | Pass@1 0,962 global en opencode | no disponible | Hugging Face |
| Adaptadores LoRA genericos de chat | LoRA de capacidades | variable | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos de benchmarks de terceros para establecer una comparativa cuantitativa con otros adaptadores de arnes; la comparativa se limita al base y a la categoria generica.

## Limitaciones y advertencias

- Es un adaptador de arnes, no de capacidades: no mejora el conocimiento ni el razonamiento del base, solo la eficiencia operativa dentro de opencode.
- Los conjuntos de tareas de validacion estan saturados (Pass@1 cercano a 0,97), por lo que el margen de mejora medible es pequeno y el entrenamiento se detuvo a los 3 pasos.
- El delta en MCQ (-1,0 pt con n=300) esta dentro del ruido (error estandar aproximado de 2,5 pts), pero no se puede descartar una deriva de capacidades menor.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial; el modelo base es "Uncensored", con las implicaciones de moderacion que ello conlleva.
- Los idiomas soportados no estan documentados.
- El adaptador GGUF requiere el layout fusionado del base MouseWurX; convertir el PEFT safetensors directamente sin el script de reempaquetado puede fallar.
- Las cuantizaciones Q8_0 y Q4_0 solo estan disponibles en esos formatos porque los K-quants no cubren las dimensiones `lora_b` de rango 32/64.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el base es un modelo sin censura, lo que puede aumentar la probabilidad de respuestas no filtradas.
- La evaluacion se realizo con thinking desactivado y en un unico hardware (Intel Arc Pro B70); el rendimiento en otras GPU o backends no esta verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/krisclarkdev/qwen4-35b-a3b-harness-lora
- Modelo base: https://huggingface.co/MouseWurX/Qwen4-35B-A3B-Uncensored-GGUF
- Arnes opencode: https://opencode.ai
