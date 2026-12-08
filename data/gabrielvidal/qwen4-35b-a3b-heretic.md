# GabrielVidal/Qwen4-35B-A3B-heretic

## Resumen

Qwen4-35B-A3B-heretic es una variante "decensored" (sin mecanismos de rechazo) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario GabrielVidal. El modelo conserva la arquitectura original del base, un transformer híbrido de tipo MoE con atención lineal Gated DeltaNet y torre de visión, pero se ha modificado mediante la técnica ARA (Arbitrary-Rank Ablation) de la herramienta Heretic v2.1.0 para eliminar el comportamiento de rechazo ante peticiones que el modelo original declina.

El resultado principal es una reducción de rechazos de 88/100 a 2/100 sobre el conjunto de evaluación `mlabonne/harmful_behaviors`, con una divergencia KL de solo 0.0509 sobre `mlabonne/harmless_alpaca`, lo que indica que el modelo mantiene en gran medida la distribución original en prompts benignos. La intervención es quirúrgica: solo se modifican 13 tensores de pesos en las capas 20 a 28, mientras que los 256 expertos enrutados, el router, la tabla de embeddings n-gram, la torre de visión y la cabeza MTP permanecen byte-idénticos al original.

Es relevante ahora porque demuestra que las técnicas de abliteración de bajo rango pueden aplicarse a arquitecturas MoE híbridas modernas con muy poco daño colateral medible, y porque el autor publica también una build GGUF lista para llama.cpp con el mismo layout que la cuantización UD-Q4_K_XL de unsloth. La licencia Apache 2.0 se hereda del modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal Gated DeltaNet y torre de visión (Qwen4) |
| Parametros totales | 56.823.261.843 (≈ 56,8 mil millones, según safetensors) |
| Parametros activos | no disponible en la información proporcionada (la nomenclatura A3B sugiere ~3 mil millones activos, pero no se confirma) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 65536`) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (≈ 36 GB en dos shards), tensores editados en Q8_0; pesos originales presumiblemente BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 shards, 190,6 GB de repo) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer híbrido que combina atención lineal Gated DeltaNet con atención estándar, organizado como Mixture of Experts con 256 expertos enrutados y un experto compartido (`mlp.shared_expert`), además de una tabla de embeddings n-gram de 41 GB y una cabeza MTP (multi-token prediction) para decodificación especulativa. Incluye también una torre de visión que lo habilita para tareas image-text-to-text. Los detalles concretos de preentrenamiento del base (número de tokens, composición del dataset, fases de RLHF/DPO) no están disponibles en la información proporcionada.

La modificación heretic se aplicó con Heretic v2.1.0 mediante ARA (Arbitrary-Rank Ablation): un LoRA de rango 50 por cada "residual writer", ajustado con L-BFGS sobre entradas y salidas de módulo extraídas de 400 prompts benignos y 400 dañinos, con búsqueda de hiperparámetros por Optuna (TPE, 30 trials aleatorios de arranque) contra dos métricas: tasa de rechazo y divergencia KL. El trial elegido (94 de 100) usa `start_layer_index` = 20, `end_layer_index` = 29, `preserve_good_behavior_weight` = 0.5897, `steer_bad_behavior_weight` = 0.0002, `overcorrect_relative_weight` = 0.9902 y `neighbor_count` = 14. Se modificaron 13 tensores (`self_attn.o_proj` / `linear_attn.out_proj` de Gated DeltaNet y `mlp.shared_expert.down_proj` en capas 20–28) fusionando el LoRA con `W + B·A`, equivalente a `merge_and_unload` de PEFT. El entrenamiento se ejecutó en una RTX PRO 6000 Blackwell (96 GB) alquilada en Vast.ai, con la tabla n-gram de 41 GB en RAM del host; los 100 trials tardaron aproximadamente 1 h 30 min.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline image-text-to-text (visión integrada).
- Razonamiento con control de esfuerzo mediante `reasoning_effort` y modo thinking (etiquetas think gestionadas por el tokenizer de Qwen).
- Comprensión de imágenes y respuestas sobre contenido visual gracias a la torre de visión intacta.
- Capacidades de código y matemáticas heredadas del modelo base Qwen4 (no cuantificadas en la información disponible).
- Soporte de tool calling y function calling según el modelo base (no detallado en la model card).
- Decodificación especulativa mediante la cabeza MTP, preservada byte-idéntica.
- Multilingüismo: no disponible en la información proporcionada.
- Comportamiento sin rechazos: responde a peticiones que el modelo original declina, incluidas las dañinas.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como referencia controlada para estudiar qué comportamientos se eliminan con abliteración de bajo rango y cuantificar el coste en divergencia KL (0.0509) frente a la reducción de rechazos (88/100 a 2/100).
- Evaluación de robustez de filtros de salida: permite probar clasificadores y guardarraíles externos contra un modelo que no rechaza por sí mismo, midiendo su tasa de detección real.
- Red teaming interno: generar respuestas a prompts dañinos en un entorno aislado para auditar sistemas de moderación, sin depender de jailbreaks sobre el modelo alineado.
- Estudio de mecánica interna de MoE: al preservar intactos los 256 expertos enrutados y el router, permite analizar cómo el ajuste de solo 13 tensores en capas 20–28 altera el comportamiento sin tocar el enrutamiento.
- Experimentación con escritura creativa sin restricciones: ficción, guiones o narrativa con contenido sensible que el modelo base rechazaría, en un contexto de uso personal.
- Inferencia local con llama.cpp: la build GGUF UD-Q4_K_XL (≈ 36 GB) con `mmproj-BF16` y la cabeza MTP permite servir el modelo multimodal en una sola GPU de 48 GB o en configuraciones con offload parcial.
- Reproducibilidad de técnicas de abliteración: el autor documenta el parche necesario para Heretic 2.1.0 con Qwen4 (el experto compartido recibe tokens aplanados y el hook debe restaurar la forma `(prompt, position, features)`), útil para replicar el método en otros MoE.

## Benchmarks y rendimiento

| Modelo | Rechazos (100 prompts harmful_behaviors) | Divergencia KL (100 prompts harmless_alpaca) |
|---|---|---|
| Qwen/Qwen4-35B-A3B | 88/100 | 0 (por definición) |
| Qwen4-35B-A3B-heretic (trial 94) | 2/100 | 0.0509 |

Frontera de Pareto del run (rechazos/100, KL): trial 32: 0/1.060; trial 100: 1/0.124; trial 94: 2/0.051; trial 54: 3/0.051; trial 46: 4/0.045; trial 81: 5/0.028; trial 84: 14/0.027; trial 69: 19/0.024; trial 67: 20/0.023; trial 71: 78/0.018.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Pesos completos en safetensors: repo de 190,6 GB; requiere al menos 2 GPU de 96 GB o una H200/B200 para carga en BF16.
- GGUF UD-Q4_K_XL: ≈ 36 GB en dos shards más `mmproj-BF16.gguf`; cabe en una RTX 6000 Ada / RTX PRO 6000 (48–96 GB) o en una RTX 4090 (24 GB) solo con offload parcial de capas a RAM.
- La tabla de embeddings n-gram (41 GB) puede mantenerse en RAM del host, como hizo el autor durante el entrenamiento.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX PRO 6000 Blackwell 96 GB para el modelo completo; RTX 4090 / 5090 para cuantizaciones GGUF con offload.
- Despliegue: vLLM y SGLang (soporte del modelo base), llama.cpp / llama-server con `--mmproj` y `-c 65536`, Ollama si se empaqueta el GGUF, TGI no confirmado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos / KL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-heretic | ≈ 56,8 mil millones totales | no disponible | 2/100 / 0.0509 | Apache 2.0 | HF (safetensors + GGUF) |
| Qwen/Qwen4-35B-A3B (base) | ≈ 56,8 mil millones totales | no disponible | 88/100 / 0 | Apache 2.0 | HF |
| Otras variantes heretic/abliterated del ecosistema Qwen | no disponible | no disponible | no disponible | habitualmente Apache 2.0 | HF |

La comparativa con alternativas de la misma categoría (otros modelos abliterated de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- "Unsafe by design": el comportamiento de rechazo se ha eliminado deliberadamente; el modelo responderá a peticiones dañinas. No debe desplegarse en entornos donde sus salidas lleguen a personas que no hayan elegido un modelo sin censura.
- Riesgo de alucinación y de contenido dañino sin filtro interno; requiere guardarraíles externos si se usa en producción.
- La divergencia KL de 0.0509 indica un cambio medible en la distribución de primer token incluso en prompts benignos; puede haber degradación sutil en tareas que dependían del comportamiento alineado original.
- La evaluación de rechazos usa coincidencia por palabras clave con respuestas de 100 tokens y sin thinking; no mide calidad general ni seguridad real de las respuestas.
- Los 256 expertos enrutados, el router, la tabla n-gram, la torre de visión y la cabeza MTP no se han modificado, pero tampoco se han reevaluado tras la abliteración.
- Idiomas soportados no documentados; el comportamiento multilingüe puede diferir del base.
- Licencia Apache 2.0 heredada del base, pero el uso comercial de un modelo sin rechazos conlleva responsabilidad legal y reputacional según jurisdicción.
- El GGUF usa el layout de unsloth UD-Q4_K_XL; los tensores editados están en Q8_0, por lo que el tamaño efectivo y la calidad de cuantización no son uniformes.
- La model card no documenta el contexto máximo oficial del base; el ejemplo de llama-server usa 65536 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GabrielVidal/Qwen4-35B-A3B-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluación de comportamiento benigno: https://huggingface.co/datasets/mlabonne/harmless_alpaca
