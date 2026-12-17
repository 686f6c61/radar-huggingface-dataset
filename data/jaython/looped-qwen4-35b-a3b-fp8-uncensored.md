# Jaython/Looped-Qwen4-35B-A3B-FP8-Uncensored

## Resumen

Looped-Qwen4-35B-A3B-FP8-Uncensored es un adaptador (adapter) de tipo LoRA de rango cero publicado por el usuario Jaython sobre el modelo base Jaython/Qwen4-35B-A3B-FP8-Uncensored, una variante "abliterated" (sin mecanismos de rechazo) del Qwen4-35B-A3B en formato FP8. El adaptador transforma el modelo base en un transformer con bucles iterativos (looped transformer) que aplica razonamiento latente a traves de multiples pasadas de computo en tiempo de inferencia (test-time compute), con un peso de solo 23,1 MB en BF16 y 12,81 millones de parametros zero-LoRA, manteniendo las 40 capas del modelo base completamente congeladas.

El proyecto se apoya en ideas de Apple LoopCD (arXiv:2610.02185), DeepSeek Loop Transform (arXiv:2611.13378), GLM-5.4 y las tecnicas de RL de Qwen GSPO/DAPO, y reporta 17 experimentos controlados de benchmark. El autor afirma que el checkpoint `ckpt_best_peak` alcanza un 73,33 % (110/150) global y un 68,18 % (75/110) en razonamiento, superando en +5,33 puntos porcentuales al modelo base abliterated con T=1 (68,00 %) y en +2,66 puntos al Qwen4-35B-A3B-FP8 oficial censurado (70,67 %).

Es relevante porque demuestra que un adaptador de muy bajo coste (23,1 MB) puede mejorar de forma medible el razonamiento matematico y de codigo de un modelo MoE grande mediante bucles de computo en inferencia, sin reentrenar el modelo base y con una reduccion del 35,3 % en el tiempo hasta el primer token (TTFT) en T=3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformer con bucles iterativos) sobre base MoE Qwen4-35B-A3B; adaptador zero-LoRA sobre 40 capas congeladas |
| Parametros totales | 35B (heredados del modelo base Qwen4-35B-A3B); adaptador: 12,81 M parametros zero-LoRA (23,1 MB en BF16) |
| Parametros activos | A3B (aproximadamente 3B activos, segun el sufijo A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (modelo base); adaptador en BF16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador); exportaciones compatibles con Strata/vLLM: `ckpt_best_peak_v3.safetensors`, `ckpt_best_rlvr_v3.safetensors` |

## Arquitectura y entrenamiento

El adaptador convierte el modelo base en un looped transformer: en lugar de ejecutar las capas una sola vez, el modelo repite el paso por las capas un numero configurable de veces (`T` o `num_passes`), acumulando computo adicional en tiempo de inferencia. El entrenamiento combina SFT con una puerta estatica (Static-Gate SFT) y RL con GSPO-RLVR (Group Sequential Policy Optimization con Reinforcement Learning with Verifiable Rewards), ademas de la tecnica LoopCD (Loop Consistency Distillation) con parametros `loop_cd_omega=0.15` y `loop_cd_ref="first"`. El autor reporta escalado monotono de profundidad con GSPO-RLVR: T=1 (102/150) → T=2 (105/150) → T=3 (107/150) → T=3+LoopCD (109/150, 72,67 %).

Innovaciones tecnicas destacadas: prefill asimetrico con reutilizacion de indice QSA que reduce el TTFT en T=3 un 35,3 %; una variante de investigacion con puerta dinamica por token al estilo GLM-5.4 (`checkpoints/per_token_dynamic_gate/ckpt_0080.safetensors`); y un adaptador de rango cero que reduce el tamano de 139 MB (baseline LoRA-Loop) a 23,1 MB. El proyecto se inspira en los trabajos de Apple LoopCD y DeepSeek Loop Transform y en los proyectos open source `sliderforthewin/Looped-Qwen4-35B-A3B`, `alesha-pro/Looped-Qwen3.8-Flash-Next` y Heretic.

## Capacidades

- Generacion de texto con razonamiento latente iterativo (multiples pasadas de computo en inferencia).
- Razonamiento matematico avanzado: AIME 2025, MATH-500 Hard.
- Generacion y razonamiento de codigo: MBPP-Test con modo think.
- Modo de razonamiento configurable (`reasoning_effort="high"` en el chat template).
- Soporte de decodificacion con KV cache por lotes (`BatchedLoopedKVGenerator`).
- Capacidades multilingues limitadas a ingles y chino.
- Modelo "uncensored" (abliterated): el autor reporta tasas de rechazo manual del 2,0 %–4,0 % en ingles y 0,0 % en chino, con 8/8 de capacidad "harmless" preservada.
- No se menciona soporte de tool calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Razonamiento matematico de competicion: el modelo mejora AIME 2025 en +13,34 puntos porcentuales respecto al base T=1 (23,3 % → 36,7 %), por lo que es adecuado para resolver problemas matematicos con verificacion de respuesta en formato `\boxed{}`.
- Generacion de codigo con razonamiento: MBPP-Test Think alcanza 75,0 % (+10 pp sobre el base), util para pipelines donde se requiere explicar el razonamiento antes de producir codigo.
- Investigacion en test-time compute: el adaptador permite estudiar el escalado de profundidad (T=1, 2, 3) y el efecto de LoopCD sin reentrenar el modelo base, con 17 experimentos documentados.
- Despliegue en produccion con vLLM/Strata: las exportaciones `_v3.safetensors` son compatibles con motores estandar, y el prefill asimetrico con reutilizacion de indice QSA reduce el TTFT un 35,3 % en T=3.
- Experimentacion con modelos sin censura: para casos donde se necesita evaluar el comportamiento de un modelo abliterated con razonamiento mejorado, con tasas de rechazo reportadas del 0 %–4 %.
- Fine-tuning ligero y adaptacion: al ser un adaptador de 23,1 MB sobre un base congelado, es viable distribuir y aplicar variantes sin mover los pesos completos del modelo base.
- Evaluacion comparativa de tecnicas RL (GSPO/DAPO) frente a SFT en modelos MoE de 35B.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Base abliterated T=1 | Qwen4-35B-A3B-FP8 oficial | ckpt_best_peak (T=3 + LoopCD) |
|---|---|---|---|
| Global (150 preguntas) | 68,00 % | 70,67 % | 73,33 % (110/150) |
| Razonamiento (110 preguntas) | no disponible | no disponible | 68,18 % (75/110) |
| AIME 2025 | 23,3 % | 36,7 % (aprox.) | 36,7 % |
| MATH-500 Hard | no disponible | 82,5 %–85,0 % (aprox.) | 85,0 %–87,5 % |
| MBPP-Test Think | 65,0 % | 67,5 % (aprox.) | 75,0 % |

Escalado de profundidad con GSPO-RLVR: T=1 (102/150) → T=2 (105/150) → T=3 (107/150) → T=3+LoopCD (109/150, 72,67 %). Significancia estadistica reportada: McNemar p=0,0386 frente al base T=1 (+10/-2 emparejados) y +9/-5 emparejados frente al oficial FP8.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es un MoE de 35B con aproximadamente 3B activos en FP8, y el script de ejemplo usa un pipeline en dos GPU (`load_qwen4_fp8_pipeline_2gpu`, `split_layer=40`, `ple_device="cpu"`).
- GPU recomendadas: no disponible; el codigo de ejemplo asume al menos 2 GPU CUDA con BF16 como dtype de computo.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: vLLM y Strata (exportaciones `_v3.safetensors`), ademas de un generador propio con KV cache (`BatchedLoopedKVGenerator`) sobre Transformers.
- Latencia y throughput: el autor reporta una reduccion del 35,3 % en TTFT en T=3 con prefill asimetrico y reutilizacion de indice QSA; no se publican cifras absolutas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B-FP8-Uncensored (este) | 35B (A3B), adaptador 12,81 M | no disponible | 73,33 % global; AIME 2025 36,7 % | Apache 2.0 | Hugging Face (0 descargas) |
| Jaython/Qwen4-35B-A3B-FP8-Uncensored (base abliterated) | 35B (A3B) | no disponible | 68,00 % global (T=1) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 (oficial censurado) | 35B (A3B) | no disponible | 70,67 % global | Apache 2.0 | Hugging Face |
| sliderforthewin/Looped-Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo "uncensored" (abliterated): la eliminacion de mecanismos de rechazo implica un mayor riesgo de generar contenido inapropiado o danino; el autor reporta tasas de rechazo del 2,0 %–4,0 % en ingles y 0,0 % en chino.
- Riesgo de alucinacion: no se aportan datos especificos sobre tasas de alucinacion; el modelo hereda las limitaciones del base Qwen4-35B-A3B.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible.
- Idiomas: solo ingles y chino; no se garantiza rendimiento en castellano.
- Dependencia del base: el adaptador requiere el modelo base `Jaython/Qwen4-35B-A3B-FP8-Uncensored` y un codigo de inferencia especifico (`looped_qwen_next`), no es un modelo autonomo.
- Licencia Apache 2.0: permite uso comercial, pero debe revisarse la licencia y las condiciones del modelo base subyacente.
- Resultados no verificados de forma independiente: los benchmarks proceden de la model card del autor, con 0 descargas y 2 likes en el momento de la consulta, lo que limita la validacion externa.
- El checkpoint `ckpt_best_peak` requiere configuracion especifica (`T=3, loop_cd_omega=0.15, loop_cd_ref="first"`); en motores con `omega=0` el rendimiento baja a 71,33 % con `ckpt_best_rlvr`.
- Las etiquetas de razonamiento internas del modelo base deben gestionarse con cuidado en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Jaython/Looped-Qwen4-35B-A3B-FP8-Uncensored
- Modelo base: https://huggingface.co/Jaython/Qwen4-35B-A3B-FP8-Uncensored
- Apple LoopCD (paper): arXiv:2610.02185
- DeepSeek Loop Transform (paper): arXiv:2611.13378
- GLM-5.4: https://z.ai/blog/glm-5.4
- Proyecto relacionado: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Proyecto relacionado: https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next
- Informe de experimentos (ingles): `EXPERIMENT_REPORT_EN.md` en el repositorio
- Informe de experimentos (chino): `EXPERIMENT_REPORT_ZH.md` en el repositorio
