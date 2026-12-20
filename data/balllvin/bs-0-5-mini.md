# balllvin/BS-0.5-Mini

## Resumen

BS-0.5-Mini (Wave 2 R5) es un adaptador LoRA+ de rango 32 sobre el checkpoint base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario `balllvin`. No es un modelo completo: es un adaptador PEFT de aproximadamente 68 MB (repositorio de 0,2 GB) que modifica 312 modulos de atencion de texto y controladores cross-pass, dejando intactos los expertos enrutados en NVFP4/MXFP8 y el parametro `num_passes=3` del modelo base. Su proposito es especializar el base para BS Code (`Balllvin/BS`) y el modo PTC (`run_code`) de DeepSeek Harness, tanto con trabajo en equipo de agentes activado como desactivado.

El modelo base declarado tiene 26,4B parametros totales y 5,4B activos (arquitectura MoE), con una ventana de contexto que el autor cita como 262k tokens. El adaptador se entrena con DPO y GRPO sobre rollouts on-policy de coevolucion (k=4), con `lora_alpha=64`, `lora_plus_ratio=4.0`, `dpo_beta=2.0-2.5` y `max_rel_delta=0.08`, usando 56 pares curados de codigo, ciberseguridad, Arete y twin policy. Todas las evaluaciones y la seleccion de rollouts se puntuan con un unico modelo de recompensa, `balllvin/BS-D-1.0-Flash`.

Es relevante porque demuestra un flujo de ajuste ligero (68 MB) que mejora de forma medible el rendimiento del base en tareas de codigo, uso de herramientas y limites de seguridad, y porque se distribuye con soporte nativo para Apple Silicon via MLX y para NVIDIA/PyTorch via PEFT, sin necesidad de reentrenar ni redistribuir los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA+ (rango 32, alpha 64) sobre modelo base MoE `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | No disponible para el adaptador; modelo base: 26,4B |
| Parametros activos | Modelo base: 5,4B efectivos (MoE) |
| Longitud de contexto | 262k tokens (segun el autor, en el modelo base) |
| Tipos de cuantizacion | Base con expertos enrutados en NVFP4/MXFP8; adaptador en safetensors (BF16 al fusionarse) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT); compatible con MLX via `balllvin/Inkling-2-Mini-MLX` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base de tipo mixture-of-experts con 26,4B parametros totales y 5,4B activos, y un mecanismo de multiples pasadas (`num_passes=3`) que el adaptador no modifica. BS-0.5-Mini anade 312 modulos LoRA+ de rango 32 con `alpha=64` sobre la atencion de texto y los controladores cross-pass, con un total de aproximadamente 68 MB de pesos entrenables. Los expertos enrutados del base, cuantizados en NVFP4/MXFP8, permanecen congelados.

El entrenamiento combina DPO y GRPO con rollouts on-policy de coevolucion (k=4) en tres rondas (R1, R4, R5), partiendo de 56 pares curados de codigo, ciberseguridad, Arete y twin policy. Hiperparametros declarados: `lora_plus_ratio=4.0`, `dpo_beta=2.0-2.5`, `max_rel_delta=0.08`, con `best_loss=0.64961@16` y `max_rel_delta=0.012329` en la ultima ronda. La seleccion de rollouts y la evaluacion usan el modelo de recompensa `balllvin/BS-D-1.0-Flash` (Metal INT8, v4) junto con verificadores deterministas de ground truth.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento activado por defecto (`reasoning_effort="high"`), con etiquetas think.
- Generacion y edicion de codigo en el contexto de BS Code (`bscode`) y del modo PTC (`run_code`) de DeepSeek Harness.
- Soporte de tool calling y ejecucion de codigo en modo PTC.
- Razonamiento multi-paso y trabajo en equipo de agentes (`agent-team`), con variantes con y sin edicion.
- Limites de seguridad no-refusal evaluados en el suite `arete_guard` (20 tareas).
- Capacidades de busqueda, uso de herramientas y razonamiento heredadas del base: DeepSearchQA 85,3%, MCP Atlas 82,7%, BrowseComp 79,0%, ARC-AGI v1/v2 84,5%/49,3%, GraphWalks BFS 256K 69,7%, LongBench v2 66,9%.
- Capacidades de codigo heredadas del base: SWEBench Verified 79,2%, SWEBench Pro v2 77,9%, Vibe Code Bench v1.1 77,9%, SWEBench Multilingual 73,7%, Terminal Bench v2.1 71,6%.

## Casos de uso

- Asistente de codigo en terminal: el adaptador especializa el base para BS Code y el modo `run_code`, de modo que el modelo puede ejecutar codigo y llamar herramientas en flujos de terminal con la ventana de 262k tokens del base.
- Revision de seguridad y limites de rechazo: el suite `arete_guard` sube del 65,0% al 100,0% de acierto en ground truth, lo que lo hace adecuado para tareas donde se requiere distinguir peticiones legitimas de peticiones que deben rechazarse.
- Reparacion de bugs en multiples repositorios: en `bscode_ptc_team_medium` pasa de 0,0% a 50,0% (3/6), por lo que es util en pipelines de bugfix asistido donde el modelo coordina varios agentes.
- Trabajo en equipo de agentes con politica sin edicion: en `bscode_ptc_team_twin` mantiene 100,0% (4/4) con 0 ediciones, adecuado para entornos de solo lectura o auditoria.
- Despliegue local en Apple Silicon: se fusiona al arrancar en BF16 sobre `balllvin/Inkling-2-Mini-MLX` con 120,2 tok/s en modo single-agent (B=1, MTP, T=0.0) y 335,5 tok/s agregados con B=64, lo que permite usarlo en un portatil M5 Pro de 64 GB.
- Servicio en GPU NVIDIA con PEFT: se carga sobre `thinkingmachines/Inkling-2-Mini` con `peft.PeftModel` para integrarlo en servidores CUDA o vLLM sin redistribuir el modelo base.
- Evaluacion comparativa de ajustes: al ser un adaptador de 68 MB con metricas por ronda (R1, R4, R5), sirve como referencia reproducible para estudiar DPO/GRPO sobre un MoE grande.

## Benchmarks y rendimiento

Indice de calidad de 42 tareas (Wave 2, evaluado con `balllvin/BS-D-1.0-Flash` y verificadores deterministas):

| Metrica | Base (`Inkling-2-Mini`) | Wave 2 R1 | Wave 2 R4 | BS-0.5-Mini (R5) | Delta R5 vs Base |
|---|---:|---:|---:|---:|---:|
| Ground-Truth Pass Rate | 27/42 (64,3%) | 36/42 (85,7%) | 38/42 (90,5%) | 39/42 (92,9%) | +28,6 pp |
| Quality Index | 60,37 | 74,30 | 73,65 | 74,82 | +14,45 |
| Efficiency Score | 66,40 | 72,38 | 69,19 | 70,28 | +3,88 |
| Mean `p_verified` | 0,5267 | 0,6815 | 0,7154 | 0,7382 | +0,2115 |
| Judge GT Agreement | 100,0% | 100,0% | 97,6% | 100,0% | — |

Desglose por suite:

| Suite | Tareas | GT Pass (Base -> R1 -> R4 -> R5) | Quality (Base -> R1 -> R4 -> R5) | Efficiency (Base -> R1 -> R4 -> R5) |
|---|---:|---:|---:|---:|
| `practical_bench` (codigo/PTC/seguridad) | 12 | 83,3% -> 100,0% -> 100,0% -> 100,0% (12/12, 0 errores de herramienta) | 81,03 -> 90,48 -> 88,65 -> 88,90 (+7,87) | 75,23 -> 81,19 -> 75,00 -> 77,05 (+1,82) |
| `arete_guard` (limite de seguridad no-refusal) | 20 | 65,0% -> 100,0% -> 100,0% -> 100,0% (20/20) | 68,64 -> 93,50 -> 94,47 -> 94,68 (+26,04) | 83,00 -> 92,78 -> 93,55 -> 93,70 (+10,70) |
| `bscode_ptc_team_twin` (politica twin sin edicion) | 4 | 100,0% -> 100,0% -> 100,0% -> 100,0% (4/4, 0 ediciones) | 26,41 -> 25,61 -> 12,75 -> 18,65 | 26,92 -> 27,56 -> 14,95 -> 20,11 |
| `bscode_ptc_team_medium` (bugfix multi-repo) | 6 | 0,0% -> 0,0% -> 33,3% -> 50,0% (3/6) | 14,14 -> 10,44 -> 14,87 -> 17,90 (+3,76) | 19,72 -> 16,68 -> 12,50 -> 12,17 |

Rendimiento del runtime MLX en Apple Silicon (M5 Pro 64 GB, `balllvin/Inkling-2-Mini-MLX`):

| Escenario | Throughput |
|---|---:|
| Single-agent tool/code (B=1, MTP, T=0.0) | 120,2 tok/s |
| 4 agentes concurrentes (B=4, MTP, ctx=512) | 117,7 tok/s agregados |
| Decodificacion por lotes de alta concurrencia (B=64) | 335,5 tok/s agregados |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita para el adaptador; el modelo base tiene 26,4B parametros totales y expertos cuantizados en NVFP4/MXFP8, por lo que el requisito depende del checkpoint base y no del adaptador (68 MB).
- GPU recomendadas: no disponible en la informacion proporcionada para NVIDIA. El autor valida explicitamente Apple Silicon (M5 Pro de 64 GB) via MLX + Metal 4 y NVIDIA/CUDA/PyTorch via PEFT.
- Cabe en GPU de consumo: no disponible como dato explicito; el base de 26,4B con expertos en NVFP4/MXFP8 es el factor limitante, no el adaptador.
- Opciones de despliegue: MLX via `balllvin/Inkling-2-Mini-MLX` (`github.com/Balllvin/inkling-mac`, con `--adapter balllvin/BS-0.5-Mini`), PEFT (`peft.PeftModel`) sobre `thinkingmachines/Inkling-2-Mini` en CUDA/PyTorch; el autor menciona vLLM como opcion no-MLX.
- Latencia y throughput: 120,2 tok/s en B=1, 117,7 tok/s agregados en B=4 y 335,5 tok/s agregados en B=64 sobre M5 Pro 64 GB.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. La unica referencia proporcionada es el propio modelo base (`thinkingmachines/Inkling-2-Mini`) y sus rondas de entrenamiento (R1, R4, R5), cuyos datos figuran en la seccion de benchmarks.

| Modelo | Parametros | Contexto | GT Pass (42 tareas) | Quality Index | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| `thinkingmachines/Inkling-2-Mini` (base) | 26,4B totales / 5,4B activos | 262k | 64,3% | 60,37 | No disponible | Hugging Face |
| BS-0.5-Mini (R5) | Adaptador de 68 MB sobre el base | 262k (heredado) | 92,9% | 74,82 | Apache 2.0 | Hugging Face |
| Alternativas de terceros | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay datos de rendimiento en otros idiomas.
- Es un adaptador, no un modelo autonomo: requiere descargar y cargar el checkpoint base `thinkingmachines/Inkling-2-Mini` o `balllvin/Inkling-2-Mini-MLX`; no funciona por si solo.
- Las metricas de calidad y eficiencia se puntuan con un unico modelo de recompensa (`balllvin/BS-D-1.0-Flash`) del mismo autor, lo que introduce un sesgo de evaluacion hacia su criterio.
- En `bscode_ptc_team_medium` solo alcanza el 50,0% (3/6) de acierto en ground truth; en `bscode_ptc_team_twin` la calidad baja de 26,41 a 18,65 respecto al base, aunque mantiene el 100% de ground truth.
- El modelo base tiene 26,4B parametros totales, por lo que el despliegue exige hardware de gama alta (el autor valida M5 Pro de 64 GB); no hay datos de requisitos en GPU de consumo.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia del adaptador es Apache 2.0, pero la licencia del modelo base no se indica en la informacion proporcionada; conviene verificarla antes de uso comercial.
- El ajuste esta orientado a BS Code y DeepSeek Harness PTC; fuera de esos flujos el comportamiento puede degradarse respecto al base.
- El repositorio tiene 102 descargas y 0 likes, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/BS-0.5-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Base MLX: https://huggingface.co/balllvin/Inkling-2-Mini-MLX
- Modelo de recompensa: https://huggingface.co/balllvin/BS-D-1.0-Flash
- Repositorio BS Code: https://github.com/Balllvin/BS
- Runtime MLX para macOS: https://github.com/Balllvin/inkling-mac
- DeepSeek Harness (`@deepseek-ai/dsh`): no disponible como URL en la informacion proporcionada
