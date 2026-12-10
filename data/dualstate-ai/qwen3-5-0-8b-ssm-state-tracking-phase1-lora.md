# dualstate-ai/qwen3.5-0.8b-ssm-state-tracking-phase1-lora

## Resumen

El repositorio `dualstate-ai/qwen3.5-0.8b-ssm-state-tracking-phase1-lora` contiene un adaptador LoRA de PEFT entrenado sobre el modelo base `Qwen/Qwen3.5-0.8B`, una arquitectura hibrida que combina 18 capas de atencion lineal Gated DeltaNet con 6 capas de atencion completa (proporcion 3:1). Lo desarrolla el equipo DualState AI en el marco de su investigacion DualState Hub sobre compresion de estado en modelos de espacio de estados (SSM) frente a atencion lineal hibrida. No es un modelo de proposito general: es un artefacto de investigacion reproducible orientado a medir el seguimiento de estado verbatim y el bypass de la cache KV.

El problema que aborda es acotado y experimental: comprobar si adaptar las capas de atencion lineal (que mantienen un estado recurrente de tamano fijo) aporta ventaja sobre adaptar solo las capas de atencion completa (que mantienen una cache KV de crecimiento lineal) en tareas de recuperacion de asignaciones clave-valor. La hipotesis pre-registrada se falsifico de forma honesta: la mejora fue de solo +0,83 puntos porcentuales (1 de 144 casos) a cambio de 5,1 veces mas parametros entrenables.

El adaptador tiene 5.514.240 parametros entrenables (0,728 % del backbone) y cubre las 24 capas del modelo base. Su relevancia es metodologica: documenta con mediciones en vivo el consumo de memoria del estado recurrente (18,84 MiB invariantes) frente a la cache KV (de 3,12 a 45,87 MiB entre 256 y 4.096 tokens), y demuestra que en retrieval verbatim la atencion completa puede leer la asignacion final directamente de su cache sin perdida, eludiendo el estado comprimido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer hibrido: 18 capas Gated DeltaNet (atencion lineal) + 6 capas full attention, 3:1 |
| Parametros totales | 5.514.240 entrenables en el adaptador (0,728 % del backbone); backbone de 752.392.512 parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado con <= 512 tokens; evaluado hasta 4.096 tokens (8x extrapolacion); contexto maximo del backbone no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento y evaluacion en bfloat16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-0.8B`, un modelo hibrido de 752.392.512 parametros con 18 capas Gated DeltaNet y 6 capas de atencion completa. El adaptador raiz (State-Aware Hybrid LoRA) inyecta LoRA en modulos de ambas familias: `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj` para las capas lineales, y `q_proj`, `k_proj`, `v_proj`, `o_proj` para las de atencion completa. El adaptador de control (`./adapter_attn/`) solo toca las 6 capas de atencion completa, con 1.081.344 parametros entrenables (0,143 % del backbone).

La configuracion PEFT es r=16, lora_alpha=32, lora_dropout=0,05 y bias="none". El entrenamiento consistio en 60 pasos de optimizador con batch_size=4, AdamW (lr=1,5e-4, weight_decay=0,01, grad clip 1,0), semilla 42, sobre 240 ejemplos sinteticos de flujos clave-valor del tipo `SET <KEY> = <4-digit>.`, estrictamente con <= 512 tokens y con pools de claves disjuntos entre entrenamiento y evaluacion. Se ejecuto en una AMD Radeon AI Pro R9700 (32 GiB VRAM, ROCm). La innovacion tecnica destacable no es el adaptador en si, sino la instrumentacion: medicion en vivo de `past_key_values` y del estado recurrente fijo, y el diseno de una ablacion controlada con hipotesis pre-registrada y evaluacion de extrapolacion de longitud hasta 8x.

## Capacidades

- Seguimiento de estado verbatim: recuperacion de asignaciones clave-valor sobre secuencias sinteticas de tipo `SET KEY = VAL`.
- Extrapolacion de longitud: mantiene precision alta hasta 4.096 tokens pese a entrenar con <= 512 (hasta 8x).
- Tolerancia a sobreescritura: soporta escenarios de estres con 48 claves y 192 mutaciones.
- Adaptacion hibrida: modula tanto capas de atencion lineal como de atencion completa.
- No soporta tool calling ni function calling de forma verificada.
- No soporta agentes ni razonamiento multi-paso mas alla de la tarea de tracking.
- Capacidades multilingues: solo ingles (en).
- No dispone de modo thinking, vision ni audio documentados.
- Capacidad de computo de estado no verbatim: limitada; segun el autor, no se transfiere a computacion acumulativa silenciosa (p. ej. XOR multi-paso sin cadena de pensamiento).

## Casos de uso

- Investigacion sobre SSM frente a atencion lineal: sirve como artefacto reproducible para estudiar el equilibrio entre estado recurrente de tamano fijo y cache KV creciente en modelos hibridos, con scripts y metricas incluidas.
- Auditoria de consumo de memoria: los datos de estado fijo (18,84 MiB) frente a cache KV (3,12 a 45,87 MiB) permiten modelar el coste de inferencia en despliegues de contexto largo.
- Reproduccion de experimentos academicos: el repositorio incluye `run_state_ablation.py`, `ablation_results.json` y el informe `qwen35_ssm_ablation_report.md`, lo que facilita replicar la ablacion con semilla fija.
- Benchmarking de tecnicas PEFT: comparar LoRA hibrido (5,51 M) frente a LoRA solo atencion (1,08 M) en tareas de retrieval controladas y medir la relacion coste/beneficio en parametros.
- Estudio del bypass de cache KV: analizar por que adaptar solo las capas de atencion completa basta para retrieval verbatim, con implicaciones para el diseno de arquitecturas hibridas.
- Docencia y formacion tecnica: ilustra de forma practica las diferencias entre atencion completa y atencion lineal en terminos de memoria y recuperacion de informacion, con figuras y grabaciones disponibles.
- Validacion de hipotesis pre-registradas: ejemplo metodologico de falsificacion honesta de una hipotesis en investigacion de modelos.

## Benchmarks y rendimiento

Resultados verificados de held-out con semilla 42 y 144 casos de exact-match por split (24 por split):

| Split | Tokens medios | Estado fijo (18L) | Cache KV (6L) | Base sin ajuste | Attn-Only LoRA (1,08M) | Hybrid LoRA (5,51M) |
|---|---:|---:|---:|---:|---:|---:|
| len_256 (in-dist) | 257,2 | 18,84 MiB | 3,12 MiB | 62,5 % (15/24) | 100,0 % (24/24) | 100,0 % (24/24) |
| len_512 (in-dist max) | 486,4 | 18,84 MiB | 5,75 MiB | 25,0 % (6/24) | 95,8 % (23/24) | 100,0 % (24/24) |
| len_1024 (2x extrap) | 988,6 | 18,84 MiB | 11,41 MiB | 45,8 % (11/24) | 100,0 % (24/24) | 100,0 % (24/24) |
| len_2048 (4x extrap) | 1.989,5 | 18,84 MiB | 22,98 MiB | 33,3 % (8/24) | 91,7 % (22/24) | 91,7 % (22/24) |
| len_4096 (8x extrap) | 3.984,0 | 18,84 MiB | 45,87 MiB | 62,5 % (15/24) | 95,8 % (23/24) | 95,8 % (23/24) |
| stress_overwrite (48 claves, 192 mut) | 3.159,4 | 18,84 MiB | 37,08 MiB | 8,3 % (2/24) | 95,8 % (23/24) | 95,8 % (23/24) |
| Media (256..4096) | — | 18,84 MiB | — | 45,83 % | 96,67 % | 97,50 % |

El adaptador hibrido converge mas rapido (2e-6 frente a 5,24e-4 en el paso 10) pero solo supera al de solo atencion en +0,83 pp. La cache KV supera en tamano al estado recurrente completo a partir de aproximadamente 1.608 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone tiene 752 M parametros; en bfloat16 ocupa aproximadamente 1,5 GB de pesos, mas el estado recurrente fijo (18,84 MiB) y la cache KV (hasta 45,87 MiB a 4.096 tokens). Cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM libre; el autor uso una AMD Radeon AI Pro R9700 (32 GiB, ROCm). Compatible con NVIDIA (A100, H100, RTX 4090) y AMD via ROCm.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4090 y equivalentes AMD.
- Opciones de despliegue: transformers + peft (flujo documentado con `merge_and_unload()`). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador PEFT sobre un backbone hibrido, la compatibilidad con esos motores no esta verificada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tarea) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| State-Aware Hybrid LoRA (este) | 5,51 M entrenables (backbone 752 M) | entrenado <= 512, evaluado 4.096 | 97,50 % medio | apache-2.0 | Hugging Face |
| Attn-Only LoRA (control, mismo repo) | 1,08 M entrenables | idem | 96,67 % medio | apache-2.0 | Hugging Face |
| Base Qwen/Qwen3.5-0.8B sin ajuste | 752 M | no disponible | 45,83 % medio | no disponible en esta ficha | Hugging Face |

No se dispone de comparaciones con otros adaptadores de investigacion equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: entrenado sobre flujos sinteticos de variables clave-valor; no esta pensado para chat general ni despliegue en produccion.
- El rendimiento en retrieval verbatim no se transfiere a computacion de estado no verbatim (p. ej. XOR acumulativo silencioso sin cadena de pensamiento), segun el propio autor en la fase 2.
- La hipotesis principal se falsifico: la ventaja sobre el adaptador de solo atencion es marginal (+0,83 pp) con 5,1 veces mas parametros entrenables, por lo que el coste/beneficio es cuestionable.
- Solo soporta ingles.
- Entrenado con secuencias de <= 512 tokens; el rendimiento mas alla de esa longitud es extrapolacion, no entrenamiento.
- Riesgo de alucinacion y sesgos: no documentados especificamente, pero al ser un modelo pequeno (0,8 B) y de dominio sintetico, la fiabilidad fuera de la tarea es baja.
- Licencia apache-2.0 permite uso comercial del adaptador, pero el backbone base tiene su propia licencia que debe verificarse por separado.
- No hay datos publicados sobre cuantizacion ni sobre despliegue en motores de inferencia de alto rendimiento.
- El repositorio tiene 17 descargas y 0 likes, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dualstate-ai/qwen3.5-0.8b-ssm-state-tracking-phase1-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Space de auditoria interactiva (3 fases): https://huggingface.co/spaces/dualstate-ai/qwen35-hybrid-ssm-audit
- Grabacion en vivo fase 1 (YouTube): https://www.youtube.com/watch?v=BkimNFTZzts
- Grabacion en vivo fase 2 (YouTube): https://www.youtube.com/watch?v=G0u9aWKiFq4
- Grabacion en vivo fase 3 (YouTube): https://www.youtube.com/watch?v=Z1OfNhOacuM
- Artefacto fase 2 (referenciado en la model card): `py-1796578264-bfcf02` (Breaking the KV-Cache Bypass)
