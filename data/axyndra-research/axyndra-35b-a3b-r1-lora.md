# Axyndra-Research/Axyndra-35B-A3B-R1-LoRA

## Resumen

Axyndra-35B-A3B-R1-LoRA es un adaptador PEFT LoRA publicado por Axyndra-Research sobre el modelo base Qwen/Qwen4-35B-A3B-FP8. Se trata de un artefacto de investigación que documenta de forma explícita el "límite de régimen" del ajuste supervisado (SFT) con trazas off-policy de DeepSeek-R1: mejora la fluidez y ciertas métricas de razonamiento a 2048 tokens, pero degrada el rendimiento en matemáticas de Olimpiada cuando se amplía el presupuesto de "think" a 4096 tokens.

El adaptador se entrena con datos matemáticos y de razonamiento de nvidia/OpenMathReasoning y open-r1/Mixture-of-Thoughts, y se aplica sobre las capas de atención híbrida y Gated DeltaNet del modelo base (100 capas objetivo, r=32, alpha=64). El repositorio ocupa 0,1 GB y contiene únicamente los pesos del adaptador (adapter_model.safetensors), por lo que no es un modelo autónomo sino un complemento que requiere el modelo base FP8.

Es relevante ahora porque expone de forma cuantitativa un fenómeno poco documentado en la literatura abierta: destilar trazas de razonamiento más largas que las nativas del modelo base perjudica la precisión en tareas de alta dificultad. La propia model card lo plantea como una divulgación honesta del "regime boundary" y propone como siguiente línea el finetuning con Dual-LoRA Catalyzed y RLVR con sandbox on-policy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen4-35B-A3B-FP8 (MoE con capas de atención híbrida y Gated DeltaNet) |
| Parametros totales | No disponible para el adaptador (r=32, alpha=64 sobre 100 capas); modelo base: 35B (MoE A3B) |
| Parametros activos | No disponible en la informacion proporcionada (denominacion A3B sugiere ~3B activos en el modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base se distribuye en FP8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT / LoRA adapter) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre 100 capas del modelo base Qwen4-35B-A3B-FP8, concretamente sobre los módulos q_proj, k_proj, v_proj, o_proj, in_proj_qkv y out_proj. El modelo base es una arquitectura MoE con atención híbrida y capas Gated DeltaNet, tal como indican las etiquetas moe y gdn y el número de capas objetivo. El adaptador no incluye los pesos base, sino únicamente deltas LoRA (0,1 GB en el repositorio).

El entrenamiento se realizó en el run PB-E005-SFT-35B-GB10 con 200 pasos sobre 3.200 trazas, usando los datasets nvidia/OpenMathReasoning y open-r1/Mixture-of-Thoughts. Las métricas de entrenamiento reportadas son delta_w_frob=1.0454 y mean_kl=0.0305. La model card indica que las trazas destiladas provienen de DeepSeek-R1 (off-policy) y que la mediana de longitud es p50=1.403 tokens. No se menciona RLHF, DPO ni RLVR en este adaptador; de hecho, la model card propone RLVR on-policy como trabajo futuro. La verificación incluyó una auditoría de fuga cero (overlap_count_after_filter=0) sobre todos los conjuntos de evaluación y 1.609 ítems sellados.

## Capacidades

- Generación de texto en inglés con capacidad de razonamiento explícito mediante etiquetas think.
- Razonamiento matemático de competición (MATH-500, AMC, AIME, GSM8K) evaluado a 2048 y 4096 tokens de presupuesto de pensamiento.
- Generación de código y resolución de problemas de programación (HumanEval, MBPP).
- Control del esfuerzo de razonamiento a través del parámetro reasoning_effort en el chat template del tokenizador de Qwen4 (por ejemplo, "high").
- Integración con el ecosistema peft y transformers mediante trust_remote_code=True.
- Compatibilidad con el tokenizador Qwen4, con la advertencia de que la etiqueta de cierre de pensamiento tiene token ID 248069 y está marcada como special=True, por lo que se debe decodificar con skip_special_tokens=False y recortar manualmente las etiquetas de control.
- Capacidades de visión, audio o tool calling: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre destilación de razonamiento: el adaptador sirve como artefacto reproducible para medir el impacto de trazas off-policy de DeepSeek-R1 sobre un modelo base con razonamiento nativo más conciso, usando el código y el ledger públicos del proyecto.
- Evaluación comparativa de adaptadores LoRA: permite reproducir los pares base/adaptado en MATH-500, MBPP, HumanEval, GSM8K, AMC 2023 y AIME 2024 con el protocolo indicado (greedy, think_2048 y think_4096).
- Experimentos académicos sobre "regime boundary": útil para estudiar por qué el aumento del presupuesto de pensamiento no se traduce en mejora cuando se destilan trazas más largas que las nativas.
- Ajuste de fluidez y chat: el adaptador reduce el NLL de retención de chat un 17,1% y la perplejidad en WikiText-2 un 7,0% respecto al base, lo que puede interesar en tareas de generación en inglés donde la fluidez sea prioritaria.
- Refinamiento de código en dominios de dificultad media: con Pass@1 de 96,0% en MBPP y 97,1% en HumanEval a 2048 tokens, es adecuado para pipelines de generación de código en inglés con problemas de nivel estándar.
- Reproducción científica y auditoría: al incluir el SHA-256 del archivo adapter_model.safetensors y una auditoría de fuga cero sobre 1.609 ítems, el adaptador es apto como referencia verificable en estudios de replicación.
- Punto de partida para experimentos posteriores: la model card señala los caminos C–D (Dual-LoRA Catalyzed y RLVR on-policy) como continuación natural sobre este mismo modelo base.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index, no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Razonamiento matematico (greedy, think_2048) | MATH-500 Dev L3-L5 (30) | Accuracy | 80,0 % |
| Generacion de codigo (greedy, think_2048) | MBPP Dev (25) | Pass@1 | 96,0 % |
| Generacion de codigo (greedy, think_2048) | HumanEval Dev (35) | Pass@1 | 97,1 % |
| Modelado de lenguaje | WikiText-2 (4096 tok) | Perplejidad | 11,35 |

Comparación base frente a adaptado reportada en la model card (greedy, post-etiqueta think estricto):

| Metrica / configuracion | Base Qwen4-35B-A3B-FP8 | Axyndra-35B-A3B-R1-LoRA | Delta |
|---|---:|---:|---:|
| Chat Retention NLL (↓) | 1,5340 | 1,2722 | −17,1 % |
| WikiText-2 PPL (↓, 4096 tok) | 12,21 | 11,35 | −7,0 % |
| think_2048 · MATH-500 dev (30) | 76,7 % | 80,0 % | +3,3 pp |
| think_2048 · MBPP (25) | 92,0 % | 96,0 % | +4,0 pp |
| think_2048 · HumanEval (35) | 97,1 % | 97,1 % | 0,0 pp |
| think_2048 · GSM8K (50) | 98,0 % | 96,0 % | −2,0 pp |
| think_2048 · AMC 2023 (40) | 82,5 % | 77,5 % | −5,0 pp |
| think_2048 · AIME 2024 (30) | 43,3 % | 36,7 % | −6,6 pp |
| think_4096 · MATH-500 dev (30) | 86,7 % | 83,3 % | −3,4 pp |
| think_4096 · AIME 2024 (30) | 66,7 % | 56,7 % | −10,0 pp |
| think_4096 · AMC 2023 (40) | 90,0 % | 85,0 % | −5,0 pp |

## Requisitos de hardware

- VRAM del adaptador: despreciable por sí mismo (repositorio de 0,1 GB). La VRAM real la determina el modelo base Qwen/Qwen4-35B-A3B-FP8, cargado en FP8.
- VRAM del modelo base: no se proporciona una cifra oficial en la información disponible. Un MoE de 35B en FP8 ocupa aproximadamente 35 GB de pesos, más overhead de activaciones y KV cache; el autor no publica mediciones.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del base FP8, se requeriría al menos una GPU con 40–48 GB o más, o configuraciones multi-GPU; el autor no lo especifica.
- Cabe en GPU de consumo: no disponible. Con el base en FP8 no es esperable en GPU de consumo estándar (16–24 GB), pero el autor no lo ha documentado.
- Opciones de despliegue: peft más transformers con trust_remote_code=True es el único flujo documentado en la model card. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El adaptador solo reporta métricas de calidad (accuracy, Pass@1, PPL, NLL).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Axyndra-35B-A3B-R1-LoRA | LoRA sobre Qwen4-35B-A3B-FP8 | Adaptador r=32 sobre base 35B (A3B) | No disponible | MATH-500 (think_2048): 80,0 %; MBPP: 96,0 %; HumanEval: 97,1 % | Apache-2.0 | HF (`Axyndra-Research/Axyndra-35B-A3B-R1-LoRA`) |
| Base Qwen/Qwen4-35B-A3B-FP8 | MoE | ~35B (A3B) | No disponible | MATH-500 (think_2048): 76,7 %; MBPP: 92,0 %; HumanEval: 97,1 % | No disponible en la informacion proporcionada | HF |
| Axyndra-4B-R1 | LoRA (mencionado como hermano) | 4B | No disponible | No disponible | No disponible en la informacion proporcionada | HF |
| Axyndra-4B-R1-CatRLVR / Axyndra-4B-R1-Catalyzed | LoRA (mencionados como hermanos) | 4B | No disponible | No disponible | No disponible en la informacion proporcionada | HF |

No hay datos suficientes en la información proporcionada para comparar con modelos de terceros de la misma categoría (adaptadores LoRA de razonamiento sobre MoE de 35B); los únicos términos de comparación con cifras son el modelo base y los hermanos sin métricas publicadas en esta ficha.

## Limitaciones y advertencias

- Regresión en tareas de alta dificultad: el adaptador empeora el rendimiento en AMC 2023 y AIME 2024 (hasta −10,0 pp en AIME con think_4096) y en GSM8K (−2,0 pp). El propio autor lo atribuye a que las trazas off-policy de R1 son más largas que el razonamiento nativo del base.
- Beneficio condicionado al presupuesto de pensamiento: las mejoras se concentran en think_2048; al pasar a think_4096 el balance se invierte en matemáticas.
- Entrenamiento off-policy: las trazas destiladas provienen de DeepSeek-R1 y no del propio modelo, lo que puede introducir un sesgo de distribución de razonamiento distinto al nativo de Qwen4.
- Solo inglés: el campo language declara únicamente en; no hay soporte multilingüe documentado.
- Limitaciones del tokenizador: la etiqueta de cierre de pensamiento está marcada como special=True en Qwen4Tokenizer (ID 248069), por lo que decodificar con skip_special_tokens=True la elimina silenciosamente y puede corromper la evaluación si no se gestiona manualmente.
- Resultados no verificados: todas las cifras del model-index están marcadas como verified=false; las muestras de evaluación son pequeñas (30, 25, 35 y 50 ítems), lo que implica alta varianza.
- Dependencia del modelo base: no funciona sin Qwen/Qwen4-35B-A3B-FP8 y requiere trust_remote_code=True, con las implicaciones de seguridad que ello conlleva.
- Licencia: apache-2.0 para el adaptador, pero el uso comercial depende también de la licencia del modelo base, que no está disponible en la información proporcionada.
- Descargas y adopción muy reducidas (25 descargas, 0 likes en la fecha de actualización), coherente con su naturaleza de artefacto de investigación más que de modelo listo para producción.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de tasas de alucinación; el dominio de entrenamiento es matemático, lo que puede reducir el rendimiento fuera de ese dominio.

## Enlaces

- Hugging Face: https://huggingface.co/Axyndra-Research/Axyndra-35B-A3B-R1-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Preprint Paper #8 (Zenodo): https://doi.org/10.5281/zenodo.25585237
- Código y ledger (GitHub, v1.0.0): https://github.com/Axyndra-Research/axyndra-path-b
- Todos los modelos Path B: https://huggingface.co/Axyndra-Research
- Modelo hermano Axyndra-4B-R1: https://huggingface.co/Axyndra-Research/Axyndra-4B-R1
- Modelo hermano Axyndra-4B-R1-CatRLVR: https://huggingface.co/Axyndra-Research/Axyndra-4B-R1-CatRLVR
- Modelo hermano Axyndra-4B-R1-Catalyzed: https://huggingface.co/Axyndra-Research/Axyndra-4B-R1-Catalyzed
- Datasets citados: nvidia/OpenMathReasoning (https://huggingface.co/datasets/nvidia/OpenMathReasoning), open-r1/Mixture-of-Thoughts (https://huggingface.co/datasets/open-r1/Mixture-of-Thoughts)
- Papers referenciados en las etiquetas: arXiv:2612.34081, arXiv:2106.09685 (LoRA), arXiv:2109.01903, arXiv:2203.05482, arXiv:2212.04089, arXiv:2310.14152, arXiv:2404.00228, arXiv:2402.03300 (DeepSeekMath), arXiv:2503.14476
