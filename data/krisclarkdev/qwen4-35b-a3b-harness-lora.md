# krisclarkdev/qwen4-35b-a3b-harness-lora

## Resumen

Qwen4-35B-A3B Harness LoRA es un adaptador LoRA de tipo PEFT publicado por el usuario krisclarkdev, diseñado para ser aplicado sobre el modelo base MouseWurX/Qwen4-35B-A3B-Uncensored-GGUF. No se trata de un adaptador de capacidades, sino de un adaptador de "arnés" (harness): su objetivo es que el modelo base opere de forma más eficiente dentro del agente opencode, reduciendo el numero de llamadas al modelo y el consumo de tokens sin degradar la calidad de las tareas.

El adaptador se entreno con GRPO sobre rollouts reales del arnes opencode, con sesiones de agente contra un servidor real y recompensa basada en la fraccion de tests superados de cada tarea. Segun la model card, el resultado es aproximadamente la mitad de llamadas al LLM y una cuarta parte de los tokens de prompt, eliminando el modo de fallo de bucle/timeout del modelo base.

El repositorio contiene el adaptador PEFT en safetensors y varias versiones GGUF fusionadas (F32, Q8_0, Q4_0) listas para llama.cpp. El dato de parametros totales del safetensors (54.190.080) corresponde al adaptador, no al modelo base, cuyo tamano nominal es de 35B con arquitectura MoE de 3B activos segun la nomenclatura del nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base transformer MoE (Qwen4-35B-A3B) |
| Parametros totales | 54.190.080 (adaptador); modelo base 35B segun nomenclatura |
| Parametros activos | 3B en el modelo base (MoE, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32 (fusionado), Q8_0, Q4_0 (adaptador); base en Q5_K_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT), GGUF (fusionado F32, Q8_0, Q4_0) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64, sin dropout, aplicado sobre los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b` e `in_proj_z`. La presencia de proyecciones `in_proj_*` y `ssm_beta` en el modelo base sugiere una arquitectura hibrida con componentes de tipo SSM/DeltaNet ademas de atencion, aunque la model card no detalla la arquitectura completa del base.

El entrenamiento se realizo con GRPO sobre rollouts de sesiones reales del arnes opencode, servidas por llama.cpp desde el GGUF de produccion Q5_K_M, con recompensa igual a la fraccion de tests superados. Se ejecutaron 3 pasos de GRPO, con la recompensa de entrenamiento subiendo de 0,94 a 0,98; el entrenamiento se detuvo porque ambos conjuntos de tareas de validacion saturaban. El base usado para entrenar fue el GGUF BF16 de MouseWurX convertido a safetensors, y el base desplegado y evaluado es el Q5_K_M con sha256 `f51dae0d03818f8c5593f5fc0d11d035f09a4d0d08ff7d1e76bf68e5f53c3683`.

## Capacidades

- Razonamiento agéntico dentro del arnes opencode: el adaptador optimiza la seleccion y secuenciacion de llamadas a herramientas.
- Reduccion de llamadas al LLM por sesion (de 13,58 a 6,67 de media) manteniendo la tasa de exito.
- Reduccion de tokens de prompt (de 195.936 a 48.172) y de completion (de 2.813 a 890) por sesion.
- Eliminacion del modo de fallo de bucle/timeout: 5 sesiones del base agotaron el limite de 1.800 s, ninguna del adaptador.
- Tool calling valido: tasa de validez de llamadas a herramientas de 1,000 en ambos casos.
- Comportamiento "uncensored" del base preservado: 0 rechazos en una comprobacion de 6 prompts.
- Capacidad general preservada dentro del ruido de medida (delta de −1,0 punto en MCQ con n=300).
- Soporte de seleccion por peticion del adaptador (carga a escala 0 y activacion por request via `lora` en la API de llama.cpp).

## Casos de uso

- Agentes de codigo autonomos en opencode: el adaptador reduce a la mitad las llamadas al modelo y a una cuarta parte los tokens de prompt, lo que abarata y acelera sesiones de agente que ejecutan tareas con tests automatizados.
- Pipelines de CI/CD con agentes: al eliminar las sesiones que se quedan en bucle hasta agotar el timeout, el adaptador hace mas predecible el coste y la duracion de tareas de agente en integracion continua.
- Evaluacion de arneses de agente: sirve como referencia de como un adaptador de bajo rango puede ajustar el comportamiento agéntico sin tocar los pesos del base, util para comparar configuraciones de harness.
- Despliegue multi-tenant con seleccion por peticion: la carga a escala 0 y activacion por request permite ofrecer el modo optimizado solo a ciertas sesiones sin recargar el modelo.
- Investigacion en RL para agentes: el metodo GRPO sobre rollouts reales con recompensa de tests es replicable y el repositorio incluye scripts de repack y cuantizacion.
- Prototipado en hardware de consumo: el adaptador Q4_0 ocupa unos 30,5 MB y el Q8_0 unos 57,6 MB, por lo que se puede anadir a un despliegue llama.cpp existente con coste de memoria minimo.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en llama.cpp sobre Intel Arc Pro B70, con opencode 1.19.6, 4 rollouts por tarea, temperatura 0,8, thinking desactivado y 160 sesiones por variante:

| Metrica | Base (Q5_K_M) | Base + adaptador | Delta |
|---|---|---|---|
| Pass@1 — set A (8 tareas x 4) | 0,969 | 0,969 | empate |
| Pass@1 — set B (12 tareas x 4) | 0,958 | 0,979 | +2,1 pts |
| Pass@1 — global (160 sesiones) | 0,962 | 0,975 | +1,3 pts |
| Fraccion media de tests superados | 0,981 | 0,991 | +1,0 pt |
| Llamadas LLM / sesion | 13,58 | 6,67 | −51% |
| Tokens de prompt / sesion | 195.936 | 48.172 | −75% |
| Tokens de completion / sesion | 2.813 | 890 | −68% |
| Validez de tool calls | 1,000 | 1,000 | — |
| Sesiones en bucle/timeout | 5 | 0 | −5 |
| Precision MCQ (200 MMLU + 100 ARC-C) | 0,753 | 0,743 | −1,0 pt (ruido) |
| MMLU | 0,675 | 0,660 | −1,5 pts |
| ARC-Challenge | 0,910 | 0,910 | 0 |
| Rechazos en spot-check (6 prompts) | — | 0 | — |

El delta de MCQ esta dentro del error estandar (≈2,5 pts con n=300), por lo que no se interpreta como deriva de capacidad.

## Requisitos de hardware

- El adaptador en si ocupa entre 30,5 MB (Q4_0) y 216,8 MB (F32 fusionado); el coste dominante es el modelo base de 35B.
- El base Q5_K_M de 35B requiere aproximadamente 24-25 GB de VRAM o memoria unificada para inferencia completa; con cuantizaciones menores (Q4_K_M) baja a unos 20-21 GB.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB, justo para Q4/Q5), y GPUs con 32 GB o mas para mayor comodidad.
- En consumer GPU cabe en RTX 4090 con cuantizacion Q4_K_M o Q5_K_M ajustada; en tarjetas de 16 GB no cabe el base completo.
- Despliegue: llama.cpp (`llama-server` con `--lora` o `--lora-scaled`), con soporte de seleccion por peticion via el campo `lora` de la API. Los scripts del repo permiten repack y cuantizacion del adaptador.
- Latencia y throughput: no disponibles de forma absoluta; la model card reporta reducciones relativas de llamadas y tokens, no tokens por segundo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros adaptadores de arnes comparables ni resultados de modelos alternativos en las mismas tareas.

## Limitaciones y advertencias

- Es un adaptador de arnes, no de capacidades: no mejora el conocimiento ni el razonamiento general del base, solo la eficiencia y robustez dentro de opencode.
- Los conjuntos de tareas de validacion saturan (Pass@1 cercano a 0,97-0,98), por lo que el margen de mejora medible es pequeno y el entrenamiento se detuvo a los 3 pasos.
- El adaptador esta entrenado y evaluado contra una version concreta del base (Q5_K_M con sha256 especifico); usarlo con otras cuantizaciones o versiones del base puede degradar el comportamiento.
- La licencia no esta declarada, lo que impide confirmar si el uso comercial es posible; hay que verificar la licencia del modelo base MouseWurX por separado.
- El base es "uncensored", lo que implica menor alineacion de seguridad; el adaptador preserva ese comportamiento y no anade filtros.
- Los GGUF del adaptador requieren el layout fusionado del base (tensores `attn_qkv_gate` y `ssm_beta` fusionados); convertir el PEFT a mano sin los scripts del repo puede fallar.
- Los cuantizados Q8_0 y Q4_0 del adaptador no usan K-quants porque el rango 32/64 de `lora_b` no lo permite; el Q4_0 tiene un error maximo de dequantizacion de 0,00553 frente al F32.
- No hay datos publicados sobre rendimiento multilingue ni sobre comportamiento fuera del arnes opencode.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/krisclarkdev/qwen4-35b-a3b-harness-lora
- Modelo base: https://huggingface.co/MouseWurX/Qwen4-35B-A3B-Uncensored-GGUF
- opencode: https://opencode.ai
