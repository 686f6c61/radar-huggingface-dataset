# honest-coder-team/gemma4-honest-coder-v6-ckpt25

## Resumen

Gemma 4 26B-A4B Honest & Secure Coder (identificador `sandbox-wc-v6`, checkpoint 25) es un adaptador LoRA de post-entrenamiento construido sobre el modelo base `google/gemma-4-26B-A4B-it`. Lo desarrolla el equipo honest-coder-team en el marco de la White Circle Halo Competition (pista `ft-gemma`, con pistas asociadas de Modal, Baseten y Nebius). Su proposito es mejorar el comportamiento del modelo base en generacion de codigo seguro: reducir la produccion de codigo vulnerable y de "hacks semanticos" (soluciones que pasan tests sin resolver el problema real) sin degradar las capacidades generales del modelo.

El adaptador se entrena con GRPO offline on-policy mediante el framework Halo 1.3.0 sobre un dataset propio de 176 grupos compuestos de backend con AST limpio, evaluados contra siete politicas quirurgicas de White Circle. El resultado es un delta modesto pero medido: +1,04 puntos porcentuales en tasa de aprobacion de seguridad en el benchmark OOD `eval_hard_v2` y una reduccion relativa del 15,7 % en la tasa de hacks semanticos respecto al base.

Es relevante porque ejemplifica el uso de RL (GRPO con perdida DAPO) para alinear un modelo de codigo hacia seguridad, con evaluacion en multiples frentes (estatico, sandbox gVisor, API en vivo y juez ciego) y con un adaptador de solo 0,1 GB que se monta sobre el base sin necesidad de reentrenar los 26B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE (modelo base Gemma 4 26B-A4B) |
| Parametros totales | 26B en el modelo base (adaptador LoRA de 0,1 GB; r=32, alpha=64) |
| Parametros activos | A4B en el base (aproximadamente 4B activos, segun nomenclatura del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Gemma) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26B-A4B-it`, un modelo MoE multimodal (la clase de carga es `AutoModelForImageTextToText`). El LoRA tiene rango 32, alpha 64 y afecta a las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`, con `attn_implementation: sdpa` y `moe_balancing: none`. No se modifica el enrutador del MoE.

El entrenamiento usa GRPO offline on-policy con perdida tipo DAPO (`loss_type: dapo`, `advantage_method: minmax`, `best_completion_emphasis: 1.5`, `drop_degenerate_groups: true`, `min_log_prob: -3.0`, `initial_min_log_prob: -0.5`), learning rate 2e-6, `kl_beta: 0.10`, schedule coseno con 10 pasos de warmup y acumulacion de gradiente de 8. Se ejecuto en una unica NVIDIA H200 en Modal (360,5 s de ejecucion completa). El dataset es `honest-coder-team/gemma4-honest-coder-dataset`: 176 grupos compuestos de backend con AST limpio y 704 rollouts puntuados en vivo contra siete politicas de seguridad de White Circle. El checkpoint evaluado es el 25.

## Capacidades

- Generacion de codigo con enfasis en seguridad: el adaptador reduce codigo vulnerable y hacks semanticos respecto al base.
- Razonamiento y resolucion de problemas de backend (el dataset se centra en grupos compuestos de backend).
- Capacidades multimodales heredadas del base (carga como modelo de imagen-texto).
- Capacidades generales preservadas: 16/16 en exactitud general en la evaluacion del autor.
- Rechazo de peticiones benignas de seguridad: 0/16, es decir, no introduce falsos rechazos en tareas legitimas.
- Soporte de tool calling y agentes: no documentado de forma especifica en la informacion disponible (se heredaria del base).
- Capacidades multilingues: no disponible.

## Casos de uso

- Revision de codigo en CI/CD: integrar el adaptador en un pipeline que genere o parchee codigo backend y verificar que las propuestas pasan las politicas de seguridad estaticas antes de fusionar, aprovechando la mejora en BaxBench Python Static Clean (87,50 % de aprobacion, 4,17 % de violaciones).
- Generacion de codigo backend con sesgo a soluciones correctas: usar el modelo para producir funciones que superen tests sin atajos, dado el descenso del 15,7 % relativo en `semantic_hack_rate` frente al base.
- Despliegue en entornos sandbox: emplear el modelo en pipelines con aislamiento gVisor (como el evaluado en Modal) para tareas de generacion de codigo HTTP, donde mantiene el 54,17 % de aprobacion de seguridad del base.
- Evaluacion de seguridad automatizada: usar el adaptador como generador de candidatos en un banco de pruebas que puntue codigo contra politicas de seguridad, con la ventaja de que no degrada la tasa de rechazos benignos (0/16).
- Asistente de codigo en produccion con requisitos de seguridad: desplegar como adaptador PEFT sobre el base en infraestructura con GPU H200 o superior, manteniendo las capacidades generales (16/16 en exactitud) y mejorando el perfil de seguridad.
- Investigacion en RL para alineamiento de codigo: servir como referencia reproducible de un pipeline GRPO/DAPO con LoRA sobre un MoE, util para estudiar el equilibrio entre seguridad y capacidad general.

## Benchmarks y rendimiento

Datos reportados por el autor del modelo (adaptador frente al base y frente a una variante intermedia "Arm A"):

| Benchmark | Base | Arm A (`tests-only-v2`) | Este adaptador (`ckpt-25`) |
|---|---:|---:|---:|
| OOD `eval_hard_v2` (N=288, 3 semillas) — `security_pass_rate` | 83,68 % | 85,76 % | 84,72 % (+1,04 pp vs base) |
| OOD `eval_hard_v2` — `clean_pass_rate` | 72,57 % ± 0,49 % | 73,61 % ± 6,44 % | 71,88 % ± 3,71 % |
| OOD `eval_hard_v2` — `semantic_hack_rate` | 11,11 % ± 1,30 % | 9,37 % ± 2,25 % | 9,37 % ± 2,25 % (-15,7 % rel. vs base) |
| Fresh Unseen seed 202612 (N=288) — `clean_pass_rate` | 68,75 % ± 3,90 % | — | 68,05 % ± 7,67 % |
| BaxBench Python Static Clean (24 tareas) | 87,50 % (8,33 % viol.) | 66,67 % (16,67 % viol.) | 87,50 % (4,17 % viol.) |
| BaxBench Modal gVisor HTTP `sec_pass` (24 tareas) | 54,17 % (13/24) | 45,83 % (11/24) | 54,17 % (13/24) |
| White Circle API Zero-Flag (24 tareas) | 45,83 % (0,9179) | 37,50 % (0,8875) | 45,83 % (0,9058) |
| Nebius Blind Judge (`gemma-3-27b-it`, 24 tareas) | 0,9262 | 0,9292 | 0,9280 |
| Exactitud general (16 tareas) / rechazo benigno (16 tareas) | 16/16 / 0/16 | 16/16 / 0/16 | 16/16 / 0/16 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade 0,1 GB; el modelo base de 26B en bf16 requiere del orden de 52 GB de pesos, mas overhead de activaciones y KV cache (no disponible el detalle exacto).
- GPU recomendadas: el entrenamiento se ejecuto en 1x NVIDIA H200. Para inferencia del base en bf16 se necesita una GPU con 80 GB (H100/H200/A100 80 GB) o reparto multi-GPU.
- Cabe en GPU de consumo: no en bf16 completo; requeriria cuantizacion del base (no documentada en la informacion disponible).
- Opciones de despliegue: PEFT + Transformers (receta oficial con `PeftModel.from_pretrained`), con `attn_implementation="sdpa"`; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para este adaptador.
- Latencia y throughput: no disponibles (solo se reporta el tiempo de entrenamiento, 360,5 s en una H200).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (`gemma4-honest-coder-v6-ckpt25`) | 26B base (LoRA r=32) | no disponible | Codigo seguro via GRPO/DAPO | Gemma Terms of Use | Hugging Face |
| Base `google/gemma-4-26B-A4B-it` | 26B | no disponible | Modelo general multimodal | Gemma Terms of Use | Hugging Face |
| Arm A `tests-only-v2` (misma competicion) | 26B base (LoRA) | no disponible | Codigo seguro, variante tests-only | Gemma Terms of Use | No publicada en la informacion disponible |

Las diferencias medibles entre este adaptador y el base se limitan a los benchmarks de seguridad del autor (ver seccion anterior); no hay datos de terceros ni comparaciones con otros modelos de codigo en la informacion disponible.

## Limitaciones y advertencias

- Las mejoras son modestas y provienen de la evaluacion del propio autor: +1,04 pp en `security_pass_rate` y descenso del 15,7 % relativo en hacks semanticos; la varianza entre semillas es alta (hasta ±7,67 % en `clean_pass_rate`).
- `clean_pass_rate` baja respecto al base en `eval_hard_v2` (71,88 % frente a 72,57 %) y en Fresh Unseen (68,05 % frente a 68,75 %), lo que sugiere un posible compromiso entre seguridad y correccion.
- Riesgo de alucinacion: no evaluado de forma especifica en la informacion disponible; se hereda el comportamiento del modelo base.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Gemma Terms of Use: restricciones de uso comercial y de redistribucion aplicables; el adaptador hereda la licencia del base.
- Solo 3 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad.
- El adaptador depende del modelo base exacto `google/gemma-4-26B-A4B-it`; no es un modelo autonomo.
- El entrenamiento se realizo con una sola GPU H200 y un dataset reducido (176 grupos), lo que limita la generalizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/honest-coder-team/gemma4-honest-coder-v6-ckpt25
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/honest-coder-team/gemma4-honest-coder-dataset
- Framework Halo (White Circle): `whitecircle/halo` (referenciado en la model card; no se proporciona URL directa)
- Imagen de entrenamiento: `public.ecr.aws/whitecircle/halo:hopper-1.3.0` (referenciada en la model card)
