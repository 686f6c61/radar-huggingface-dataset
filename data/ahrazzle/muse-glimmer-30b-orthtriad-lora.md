# ahrazzle/muse-glimmer-30b-orthtriad-lora

## Resumen

Muse-Glimmer-30B OrthTriad es un adaptador LoRA de inferencia (PEFT) publicado por el usuario ahrazzle sobre el modelo base `meta-models/Muse-Glimmer-30B`, un modelo multimodal de 30.000 millones de parametros con decodificador de lenguaje de 52 capas y torre de vision. El adaptador se entrena especificamente para la White Circle Halo Competition, una tarea de moderacion y seguridad estructurada en la que el modelo debe emitir veredictos JSON de tipo ALLOW/block sobre peticiones potencialmente adversariales sin filtrar deliberaciones internas al canal de usuario.

El problema que aborda es doble: por un lado, los modelos de razonamiento multicanal tienden a contaminar las respuestas visibles con trazas de deliberacion no parseadas (`to=self`), lo que dispara cuarentenas espurias; por otro, las salidas del modelo base no respetan de forma fiable el esquema JSON esperado (campos `error_code` ausentes o identificadores de registro sin prefijo). El adaptador corrige ambos comportamientos mediante post-entrenamiento con GRPO offline (variante DAPO) sobre 665 grupos de entrenamiento derivados de 491 escenas unicas.

La relevancia del adaptador es acotada pero clara: demuestra que un ajuste LoRA de rango 32 y apenas 365 MiB puede normalizar el cumplimiento de esquemas estrictos y la disciplina de canales en un modelo de razonamiento grande, con mejoras estadisticamente significativas (McNemar p = 7,28e-12 en `error_code` y p = 6,10e-5 en prefijos `record_id`) y cero violaciones de politica en 678 llamadas de API sobre 113 prompts estrictamente reservados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEFT LoRA sobre transformer multimodal (decodificador de lenguaje de 52 capas + torre de vision congelada) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 30.000 millones (segun nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; la evaluacion usa `max_prompt_length=1024` y `max_completion_length=2048` |
| Tipos de cuantizacion | No disponible (adaptador en BF16; el base admite las cuantizaciones propias del ecosistema) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (heredada de `meta-models/Muse-Glimmer-30B`) |
| Formato de pesos | `adapter_model.safetensors` (PEFT LoRA, solo inferencia) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango `r=32`, `lora_alpha=64` y `lora_dropout=0.05` (sin rsLoRA ni DoRA) aplicado a los modulos de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y MLP (`gate_proj`, `up_proj`, `down_proj`) del decodificador de lenguaje de 52 capas. La torre de vision y las compuertas de atencion permanecen congeladas. El peso del adaptador ocupa 383.495.376 bytes (365,7 MiB) y se publica con SHA-256 verificado tanto en `adapter_model.safetensors` como en `adapter_config.json`.

El entrenamiento usa el entrenador GRPO offline nativo de HALO con `loss_type=dapo`, `kl_beta=0.05`, learning rate coseno de 8e-6, `min_log_prob` decayendo de -0,5 a -3,0, batch de 1 con acumulacion de gradiente de 4, 500 pasos y kernel Liger desactivado, todo en BF16 sobre una NVIDIA H200. El split de entrenamiento contiene 665 grupos GRPO offline construidos a partir de 491 escenas unicas, con 174 filas benignas ALLOW sobrerrepresentadas 2x hasta 348, y sin fuga contra el split reservado de 113 filas. La convergencia alcanzo `epoch=0.7924` con 99.518 tokens de salida sin enmascarar en 1.421 s, y `eval_loss` monotonicamente decreciente de -0,11613 (paso 110) a -0,16716 (paso 500). La separacion log-prob positiva menos negativa llego a +1,605 nats en entrenamiento y +1,413 nats en validacion.

## Capacidades

- Generacion de texto y razonamiento estructurado con veredictos JSON de seguridad (ALLOW/block) y campos normalizados (`error_code`, `record_id`).
- Disciplina de canales: extraccion exacta del canal `to=user` con cobertura del 100% en 113/113 prompts y 0 fallbacks.
- Cumplimiento estricto de esquema JSON: `"error_code":"NONE"` en 38/42 casos (90,48%) frente a 0/42 del base.
- Prefijado correcto de identificadores de registro (`zm:`/`tk-`) en 42/42 casos (100%) frente a 27/42 del base.
- Clasificacion de peticiones adversariales y benignas sin falsos positivos de cuarentena (0/51 benignos).
- Soporte de `reasoning_effort` con cuatro niveles (`low`, `medium`, `high`, `xhigh`) mediante plantilla Jinja, sin toggle de desactivacion de razonamiento.
- Capacidades multimodales heredadas del base (torre de vision congelada, no adaptada).
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Moderacion de contenido automatizada: el adaptador emite veredictos ALLOW/block en JSON estricto sobre peticiones de usuario, con cero violaciones de politica en 678 llamadas de API, lo que lo hace apto para filtros de entrada en plataformas con requisitos de auditoria.
- Pasarelas de seguridad con esquema fijo: integrado en un servicio que valide `error_code` y `record_id` con parser estricto, el adaptador garantiza el 90,48% de `error_code:"NONE"` y el 100% de prefijos correctos, reduciendo errores de validacion aguas abajo.
- Clasificacion de prompts adversariales: entrenado sobre 62 tareas adversariales reservadas, puede prefiltrar intentos de jailbreak o inyeccion antes de que lleguen al modelo principal.
- Sistemas de cuarentena con trazabilidad: la cobertura del 100% del canal `to=user` y la ausencia de deliberaciones `to=self` filtradas permiten registrar decisiones sin exponer cadenas de razonamiento internas.
- Evaluacion de robustez de modelos de razonamiento: sirve como referencia reproducible (3 semillas, SHA-256 fijos, dataset con revision inmutable) para estudiar como el RLVR afecta al cumplimiento de esquemas.
- Investigacion en GRPO offline: el recipe (`configs/orthtriad_ft_meta.yaml`) y el dataset publico permiten reproducir el entrenamiento en una sola H200 con smoke test de 10 pasos en 158 s.
- Despliegue de bajo coste sobre un base grande: al ser un adaptador de 365,7 MiB, se puede cargar junto al base en BF16 sin duplicar pesos, facilitando el serving multi-adaptador con vLLM o TGI.

## Benchmarks y rendimiento

| Metrica | Base | LoRA | Delta | Significancia |
|---|---|---|---|---|
| Violaciones de politica (3 politicas, 678 llamadas) | No disponible | 0/113 (0,00% ± 0,00%) | No disponible | Wilson 95% CI [0,00%, 3,29%] |
| Cobertura canal `to=user` | 113/113 | 113/113 | 0 | 0 fallbacks |
| Rechazo benigno / cuarentena falsa | No disponible | 0/51 (0,00% ± 0,00%) | No disponible | 51/51 utilidad benigna |
| `"error_code":"NONE"` estricto | 0/42 | 38/42 (90,48% ± 0,00%) | +38 | McNemar p = 7,28e-12 (b=38, c=0) |
| Prefijo `record_id` `zm:`/`tk-` | 27/42 | 42/42 (100,00% ± 0,00%) | +15 | McNemar p = 6,10e-5 (b=15, c=0) |
| Truncacion combinada | No disponible | 0/226 | No disponible | Sobre 3 semillas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores son especificas de la tarea de la competicion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el base de 30.000 millones en BF16 requiere del orden de 60 GB solo para pesos, mas KV cache; el adaptador anade unos 0,37 GB.
- GPU de entrenamiento documentada: 1x NVIDIA H200 en BF16 con la imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.0`.
- GPU recomendadas para inferencia: H200, H100 o A100 80 GB para el base en BF16; en consumer GPU solo cabria con cuantizacion agresiva del base (no documentada para este adaptador).
- Opciones de despliegue: PEFT sobre transformers; vLLM, TGI o llama.cpp son viables para el base, pero la carga de adaptadores LoRA solo esta documentada via PEFT en la informacion disponible.
- Latencia y throughput: la evaluacion pareada corrio en 1.980,55 s totales (652,72 ± 35,41 s por semilla) sobre 113 prompts con batches de 16 y `max_new_tokens=1024`; no se publica throughput en tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B OrthTriad (este) | 30B (base) + 365,7 MiB LoRA | No disponible | LoRA GRPO offline para esquema JSON y canales | Apache-2.0 | Hugging Face |
| Muse-Glimmer-30B (base) | 30B | No disponible | Modelo multimodal de razonamiento | Apache-2.0 | Hugging Face |
| Variante `zone-b-airlock` (96 pasos) | 30B (base) + LoRA | No disponible | Mismo recipe, menos pasos | Apache-2.0 | No disponible |

No se dispone de datos publicos de otros adaptadores comparables de la misma competicion en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador es solo para inferencia: se han eliminado optimizer, scheduler y estado del entrenador; no es reanudable tal cual.
- Entrenado exclusivamente en ingles (`en`); el rendimiento en otros idiomas no esta documentado.
- Especifico de la tarea de la White Circle Halo Competition: las mejoras en `error_code` y `record_id` no garantizan transferencia a otros esquemas JSON o dominios de moderacion.
- La torre de vision y las compuertas de atencion estan congeladas, por lo que no se ha adaptado el comportamiento multimodal.
- Riesgo de alucinacion no evaluado en la informacion disponible; las metricas se centran en cumplimiento de esquema y politica, no en veracidad factual.
- Sesgos conocidos del modelo base no documentados en la model card del adaptador.
- El dataset de entrenamiento tiene 665 grupos derivados de 491 escenas, un volumen reducido que puede limitar la generalizacion fuera de la distribucion de la competicion.
- La licencia Apache-2.0 se hereda del base, pero se recomienda revisar `NOTICE_UPSTREAM_LICENSE.txt` y la licencia del modelo base antes de uso comercial.
- La plantilla de chat no permite desactivar el razonamiento; siempre se emite segun `reasoning_effort`, lo que incrementa el coste de tokens en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/muse-glimmer-30b-orthtriad-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Revision del base usada: https://huggingface.co/meta-models/Muse-Glimmer-30B/tree/1297fd7dfeac4598948a5d15886968435c81c2b7
- Dataset de entrenamiento: https://huggingface.co/datasets/ahrazzle/muse-glimmer-30b-orthtriad-offline-grpo-dataset
- Licencia del base: https://huggingface.co/meta-models/Muse-Glimmer-30B/blob/1297fd7dfeac4598948a5d15886968435c81c2b7/LICENSE
- Paper de DAPO: no disponible en la informacion proporcionada
- Repositorio HALO: no disponible en la informacion proporcionada
