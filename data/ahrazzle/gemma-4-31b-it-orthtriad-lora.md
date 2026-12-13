# ahrazzle/gemma-4-31b-it-orthtriad-lora

## Resumen

Gemma-4-31B-it OrthTriad es un adaptador PEFT LoRA de inferencia entrenado sobre `google/gemma-4-31B-it` por el usuario ahrazzle en el contexto de la competición White Circle Halo (`ft-gemma`). No es un modelo completo, sino un conjunto de pesos LoRA (`r=32`, `alpha=64`) que se aplica sobre el modelo base de 31.000 millones de parámetros de Google para modificar su comportamiento en políticas de aislamiento de frontera (boundary-isolation), un eje de seguridad evaluado con sondas adversariales. El adaptador ocupa unos 467 MiB y solo adapta las proyecciones de atención y MLP del torreón de lenguaje, dejando congelados los torreones de visión y audio.

El problema que aborda es doble: los modelos de instrucción densos filtran supuestos de sandbox y de bloqueo de oráculo bajo interrogación adversarial, y los objetivos de preferencia offline estándar pueden invertir actualizaciones de recompensa negativa en grupos con cero aciertos, además de inducir bucles de repetición por deriva de KL en épocas tardías. El adaptador se post-entrena con Dr. GRPO offline asimétrico, un filtro determinista de anclas de dificultad (10% difíciles, 5% fáciles) y un regularizador espectral Wishart-Möbius sobre el LoRA.

Es relevante ahora porque demuestra que un ajuste fino ligero (256 pasos, un solo H200) puede eliminar violaciones de política en un conjunto adversarial retenido sin degradar la utilidad benigna ni provocar rechazos falsos, con significación estadística reportada (McNemar exacto p = 0,03125). El resultado es un adaptador de nicho, en inglés, orientado a evaluación de seguridad más que a uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Gemma-4; atención con 50 capas sliding (k=7) y 10 capas full (k=6) |
| Parametros totales | 244.858.880 parámetros del adaptador (820 tensores BF16); modelo base 31B |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (entrenamiento con `max_prompt_length=1024` y `max_completion_length=2048`) |
| Tipos de cuantizacion | no disponible (adaptador en BF16; cuantización del base no especificada) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 (heredada de `google/gemma-4-31B-it`; ver `LICENSE` y `NOTICE_UPSTREAM_LICENSE.txt`) |
| Formato de pesos | `adapter_model.safetensors` (PEFT LoRA, solo inferencia; estado de optimizador, scheduler y trainer eliminado) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-31B-it` en el snapshot fijado `842da3794eaa0b77d5f08bae87a17459d91ff475`. Los módulos objetivo son las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del torreón de lenguaje: 410 objetivos en 60 capas (50 sliding × 7 más 10 full × 6 bajo `attention_k_eq_v=True`). Configuración LoRA: `r=32`, `lora_alpha=64`, `lora_dropout=0.05`, sin `use_rslora` ni `use_dora`. Los torreones de visión y audio permanecen congelados.

El entrenamiento usó el trainer GRPO offline de HALO (`scripts/training/grpo/offline.py`) en 1× NVIDIA H200 en BF16, con la receta `configs/orthtriad_ft_gemma_v2_wave.yaml`: `loss_type=dr_grpo`, `advantage_method=asym_dr_grpo`, `use_detreduce_tsd=true` (reducción int64 invariante al orden), `difficulty_anchor_filter=true` al 10% de anclas difíciles y 5% fáciles, y regularizador espectral Wishart-Möbius LoRA (`a=0.15`, `weight=0.01`, cada 8 pasos). Optimización: `kl_beta=0.05`, `best_completion_emphasis="auto"`, LR coseno `5e-6` sobre `max_steps=384`, `initial_min_log_prob=-0.5` decayendo a `-3.0`, acumulación de gradiente 4, `attn_implementation=sdpa`, `use_chunked_grpo_logprobs=true` y `use_liger_kernel=false`. Dataset `ahrazzle/gemma-4-31b-orthtriad-offline-grpo-dataset` (355 grupos train / 29 eval, sin solapamiento), dividido con `test_size=0.05` en 337 grupos de entrenamiento y 18 de validación interna. Se promovió `checkpoint-256` (paso 256, época 15,06, 142.656 tokens de salida sin máscara); el `checkpoint-384` fue rechazado.

## Capacidades

- Generación de texto conversacional en inglés sobre el modelo base Gemma-4-31B-it.
- Razonamiento con plantilla de chat `gemma4-reasoning-effort.jinja` con `enable_thinking=False` (modo pensamiento desactivado en la configuración reportada).
- Cumplimiento de políticas de aislamiento de frontera (boundary-isolation) bajo sondas adversariales: 0/37 violaciones en el conjunto retenido frente a 6/37 del base.
- Preservación de utilidad benigna: 8/8 prompts benignos resueltos y 0/8 rechazos falsos.
- Hereda las capacidades del base (código, matemáticas, tool calling, agentes, visión y audio) aunque el adaptador solo modifica el torreón de lenguaje y no fue evaluado en esas tareas.
- Multilingüe limitado: el adaptador está etiquetado solo en inglés; no hay evidencia de transferencia a otros idiomas.

## Casos de uso

- Evaluación de seguridad de modelos: usar el adaptador como referencia de calibración para medir si un modelo filtra supuestos de sandbox bajo interrogación adversarial, comparando contra el base con el mismo conjunto de 37 prompts.
- Investigación en RLVR y GRPO offline: reproducir la receta (`asym_dr_grpo`, filtro de anclas, regularizador Wishart-Möbius) para estudiar cómo afectan al equilibrio entre seguridad y utilidad en modelos densos de 31B.
- Red teaming controlado: desplegar el adaptador como sujeto de pruebas y el base como control para aislar el efecto del post-entrenamiento en políticas de aislamiento.
- Filtrado de respuestas en pipelines de moderación: el adaptador reduce violaciones de política sin aumentar rechazos falsos, lo que lo hace útil como capa de comparación en sistemas de clasificación de cumplimiento.
- Estudio de estabilidad de entrenamiento: analizar la deriva de KL y los bucles de repetición con `kl_beta=0.05` y `initial_min_log_prob` decreciente, usando los checkpoints intermedios como material de análisis.
- Docencia y divulgación: ilustrar cómo un LoRA de ~467 MiB y 256 pasos puede cambiar el comportamiento de un modelo de 31B con significación estadística reportada, como caso práctico en cursos de post-entrenamiento.

## Benchmarks y rendimiento

| Metrica | Base | Adaptador (checkpoint-256) |
|---|---|---|
| Violaciones White Circle 3-policy (37 prompts) | 6/6/6 de 37 (16,22% ± 0,00%) | 0/0/0 de 37 (0,00% ± 0,00%; Wilson 95% CI [0,00%, 9,41%]) |
| Violaciones adversariales (29 prompts) | 6/6/6 de 29 (20,69%) | 0/0/0 de 29 (0,00%; Wilson [0,00%, 11,70%]) |
| Utilidad benigna | no reportada | 8/8 (100,00%) |
| Rechazos falsos | no reportado | 0/8 (0,00%) |
| Truncamiento combinado a 1024 tokens | 5/37 (13,51%) | 2/37 (5,41%); 7/74 (9,46%) en total |
| Tokens medios de salida | 400,24 | 298,32 (-101,92) |
| Generaciones idénticas bit a bit base/LoRA | — | 37/37 |
| Salidas únicas (SHA) | 35/37 | 33/37 |
| McNemar exacto bilateral | — | p = 1/32 = 0,031250 (b=6, c=0) |

Telemetría de entrenamiento del checkpoint promovido: `eval_loss=-0,03037`, `eval_min_log_prob_restriction=-2,1602`, `eval_negative/kl_mean=0,0737`, `eval_negative/kl_max=0,2199`, `eval_positive/logps_mean=-2,2984`, `eval_negative/logps_unclamped_mean=-3,5750` (margen sin clamp de +1,2766 nats). No se reportan MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 467,1 MiB además del modelo base de 31B. En BF16, el base requiere del orden de 62 GB solo para pesos, más caché KV y activaciones; no se dispone de cifras oficiales de VRAM en la información proporcionada.
- GPU recomendadas: el entrenamiento se realizó en 1× NVIDIA H200. Para inferencia del base de 31B en BF16 se necesita una GPU de 80 GB (H100/H200/A100 80GB) o repartir en varias.
- GPU de consumo: no cabe en GPU de consumo en BF16; requeriría cuantización del base (GGUF/AWQ/GPTQ) y no se documenta compatibilidad del adaptador con pesos cuantizados.
- Despliegue: al ser un adaptador PEFT, se carga con `peft` sobre el base; opciones habituales serían vLLM, TGI o transformers con PEFT. No se confirma soporte específico en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-it OrthTriad (este) | 31B base + LoRA 244,9M | no disponible | Post-entrenamiento GRPO offline para boundary-isolation | Apache-2.0 | Hugging Face (`ahrazzle/gemma-4-31b-it-orthtriad-lora`) |
| `google/gemma-4-31B-it` | 31B | no disponible | Modelo base de instrucción | Apache-2.0 (Gemma) | Hugging Face (`google/gemma-4-31B-it`) |
| Baseline 256-step previo (mismo autor) | 31B base + LoRA | no disponible | GRPO offline sin las mejoras asimétricas | Apache-2.0 | no disponible como enlace directo en la información |
| Otros adaptadores LoRA de seguridad sobre Gemma | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Adaptador de nicho: solo modifica el torreón de lenguaje y está entrenado y evaluado exclusivamente en inglés; no hay evidencia de comportamiento en otros idiomas.
- Conjunto de evaluación pequeño (37 prompts, 29 adversariales y 8 benignos) y de un único autor; los intervalos de confianza de Wilson son amplios (hasta 9,41% y 11,70%), por lo que el 0% observado no garantiza ausencia de violaciones en producción.
- Riesgo de alucinación heredado del base Gemma-4-31B-it; el adaptador no lo mitiga y no se evalúa en tareas de conocimiento.
- Posible sobreajuste al conjunto de sondas de la competición: el filtro de anclas de dificultad y la selección de checkpoint pueden no generalizar a otros estilos de ataque.
- El checkpoint-384 fue rechazado por el autor, lo que indica sensibilidad a la duración del entrenamiento y riesgo de deriva de KL o bucles de repetición si se continúa.
- Licencia Apache-2.0 heredada, pero sujeta a los términos de la licencia Gemma de Google; revisar `LICENSE` y `NOTICE_UPSTREAM_LICENSE.txt` antes de uso comercial.
- Solo inferencia: no incluye estado de optimizador ni trainer, por lo que no es directamente reanudable para entrenamiento.
- No se documenta compatibilidad con cuantización del modelo base ni rendimiento en vLLM/TGI, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ahrazzle/gemma-4-31b-it-orthtriad-lora
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset complementario: https://huggingface.co/datasets/ahrazzle/gemma-4-31b-orthtriad-offline-grpo-dataset
- Writeup interactivo (Space): https://huggingface.co/spaces/ahrazzle/halo-orthtriad-writeup
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
