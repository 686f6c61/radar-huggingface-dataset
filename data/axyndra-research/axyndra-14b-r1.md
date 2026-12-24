# Axyndra-Research/Axyndra-14B-R1

## Resumen
Axyndra-14B-R1 es un ajuste fino (SFT) del modelo Qwen3-14B de Alibaba, desarrollado por Axyndra-Research, orientado a razonamiento matemático, código y conversación con modo de razonamiento conciso. El modelo emplea una técnica propia denominada "Anchor Top-64 KL-regularized concise DeepSeek-R1 distillation": destila trazas de razonamiento de DeepSeek-R1 regularizadas con una KL anclada al modelo base, de modo que el modelo aprende a razonar con menos tokens sin degradar capacidades previas.

El resultado declarado por el autor es una reducción del 19–28 % en tokens de pensamiento, mejora de la perplejidad en WikiText-2 de 15,70 a 13,74 (−12,5 %) y superioridad en 8 de 8 celdas de confirmación (n=600) frente a Qwen3-14B sin tocar. Con 14.768.307.200 parámetros en BF16 y licencia Apache 2.0, es relevante ahora como opción ejecutable en hardware de consumo (el entrenamiento se realizó en un Spark GB10 con pico de 31,22 GiB) para tareas de matemáticas y código con presupuesto de tokens acotado.

La arquitectura heredada es la de Qwen3-14B (transformer denso), y el checkpoint se distribuye ya fusionado y sin envoltorios LoRA, listo para transformers, vLLM y SGLang.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-14B) |
| Parámetros totales | 14.768.307.200 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la ficha (los benchmarks se evalúan a 4.096 y 8.192 tokens) |
| Tipos de cuantización | No publicados por el autor del modelo; el checkpoint es BF16 (compatible con cuantizaciones estándar de GGUF/AWQ/GPTQ del ecosistema) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 29,5 GB de repo, 280/280 capas lineales fusionadas, 0 envoltorios LoRA) |

## Arquitectura y entrenamiento
Axyndra-14B-R1 parte de Qwen/Qwen3-14B y se obtiene mediante SFT con LoRA de rango 32 y alpha 64, seguido de fusión permanente de los adaptadores. El entrenamiento consta de 300 pasos sobre 4.800 trazas concisas y verificadas de DeepSeek-R1, filtradas con una comprobación anti-fuga de exactitud y de 13-gramas contra todos los conjuntos de evaluación y 1.609 elementos sellados de confirmación (overlap_count_after_filter=0).

La innovación técnica es la regularización Anchor Top-64 KL con beta_anchor=0.5, que ancla la distribución del modelo a la del modelo base durante la destilación. Los datos provienen de los datasets nvidia/OpenMathReasoning y open-r1/Mixture-of-Thoughts. El entrenamiento se ejecutó en un Spark GB10 con pico de memoria de 31,22 GiB, pérdida final de SFT de 0,4413, mean_anchor_kl de 0,0052 y dw de 2,084. En retención, la NLL de chat en holdout baja de 2,9859 a 2,7302 (−0,256) con mean_kl de 0,00447.

## Capacidades
- Generación de texto en inglés con modo de razonamiento (etiquetas think) y modo sin razonamiento.
- Razonamiento matemático de competición (MATH-500, AIME 2024/2025, AMC 2023) y matemáticas escolares (GSM8K).
- Generación de código (HumanEval, MBPP) tanto en modo thinking como en modo directo.
- Conversación multi-turno con fluidez preservada (NLL de chat en holdout reducida).
- Uso eficiente de tokens de pensamiento: reducción del 19–28 % frente al base, con mejor precisión bajo presupuestos ajustados (2.048 y 4.096 tokens).
- Compatibilidad con el formato de chat y plantilla de Qwen3 (apply_chat_template).
- Despliegue en transformers, vLLM (v0.27.1 usado por el autor), SGLang y Text Generation Inference.
- No se declaran capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso
- Resolución de problemas matemáticos de competición en un asistente de estudio: el modelo alcanza 86,8 % en MATH-500 y 85 % en AMC 2023 con 8.192 tokens, lo que lo hace adecuado para explicar paso a paso ejercicios de nivel olímpico.
- Tutoría con restricción de coste: con presupuesto de 4.096 tokens mantiene 75 % en MATH-500 usando 2.311 tokens de media frente a 3.016 del base, útil cuando el coste por consulta importa.
- Generación y corrección de código en pipelines internos: 33/35 en HumanEval y 24/25 en MBPP en modo nothink_512 sin regresión respecto al base, apto para autocompletado y revisión de fragmentos.
- Evaluación comparativa de métodos de destilación: el checkpoint y el ledger público permiten reproducir la matriz de confirmación y comparar contra Qwen3-14B bajo los mismos presupuestos.
- Despliegue local en estación de trabajo con GPU de consumo: el checkpoint BF16 y la existencia de variantes cuantizables permiten servir el modelo en entornos sin clúster, dado que el entrenamiento cupo en 31,22 GiB.
- Chat conversacional en inglés con razonamiento opcional: la NLL de chat en holdout mejora de 2,9859 a 2,7302, por lo que sirve como asistente general que expone el modo de pensamiento solo cuando se solicita.
- Análisis de razonamiento bajo presupuesto ajustado (think_2048): pasa de 17 a 24 en HumanEval y de 44 a 49 en GSM8K frente al base, adecuado para entornos con límite estricto de tokens de salida.

## Benchmarks y rendimiento

Matriz de confirmación (n=600 por presupuesto, vLLM v0.27.1, greedy, evaluación estricta tras la etiqueta think; datos declarados por el autor):

| Modelo | Presupuesto | MATH-500 (500) | Tokens/traza | AIME 2025 (30) | AIME 2024 (30) | AMC 2023 (40) | Olimpiada /100 | WikiText-2 PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen3-14B | 4096 | 298 (59,6 %) | 3016 / 188 | 0 (0,0 %) | 1 (3,3 %) | 14 (35,0 %) | 15 | 15,70 |
| Axyndra-14B-R1 | 4096 | 375 (75,0 %) | 2311 / 108 | 4 (13,3 %) | 3 (10,0 %) | 19 (47,5 %) | 26 | 13,74 |
| Base Qwen3-14B | 8192 | 412 (82,4 %) | 3940 / 66 | 7 (23,3 %) | 11 (36,7 %) | 25 (62,5 %) | 43 | 15,70 |
| Axyndra-14B-R1 | 8192 | 434 (86,8 %) | 2844 / 41 | 10 (33,3 %) | 12 (40,0 %) | 34 (85,0 %) | 56 | 13,74 |

Suites de desarrollo sin regresión y de presupuesto ajustado:

| Modelo | Arm | MATH L3–5 (30) | AIME24 (30) | AMC23 (40) | GSM8K (50) | MBPP (25) | HumanEval (35) |
|---|---|---:|---:|---:|---:|---:|---:|
| Base Qwen3-14B | nothink_512 | 9 | 0 | 5 | 49 | 24 | 33 |
| Axyndra-14B-R1 | nothink_512 | 11 | 1 | 5 | 49 | 24 | 33 |
| Base Qwen3-14B | think_2048 | 5 | 0 | 5 | 44 (1057 t) | 17 | 17 |
| Axyndra-14B-R1 | think_2048 | 10 | 0 | 9 | 49 (657 t) | 20 | 24 |

Perplejidad en WikiText-2 (4.096 tokens): 13,74 en Axyndra-14B-R1 frente a 15,70 en el base. No se han publicado resultados de MMLU ni de otras tareas generales en la información disponible.

## Requisitos de hardware
- Inference en BF16: pesos de 29,5 GB, por lo que se requiere aproximadamente 32 GB de VRAM o más, contando caché KV y activaciones.
- Cuantización a 8 bits: entorno de 15–16 GB; cuantización a 4 bits: entorno de 8–10 GB (estimaciones estándar para 14,7B, no publicadas por el autor).
- GPU recomendadas en BF16: A100 40/80 GB, H100 80 GB, L40S 48 GB. En hardware de consumo, RTX 4090 (24 GB) o RTX 3090 no admiten BF16 completo sin cuantizar o descarga a CPU.
- Entrenamiento: el ajuste se realizó en un Spark GB10 con pico de 31,22 GiB, lo que indica que el proceso completo cupo en un sistema de 32 GB.
- Despliegue: compatible con transformers, vLLM (v0.27.1 probado por el autor), SGLang y Text Generation Inference; al ser un checkpoint estándar de Qwen3, es convertible a GGUF para llama.cpp y Ollama.
- Latencia y throughput: no disponibles en la ficha. Como referencia, el modelo reduce el número de tokens generados por traza de 3.940/66 a 2.844/41 en el presupuesto de 8.192, lo que implica menor tiempo de generación que el base a igualdad de hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 (8192) | AIME 2025 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Axyndra-14B-R1 | 14,7B denso | No disponible | 86,8 % | 33,3 % | Apache 2.0 | Hugging Face, safetensors BF16 |
| Qwen3-14B (base) | 14,7B denso | No disponible | 82,4 % | 23,3 % | Apache 2.0 | Hugging Face, safetensors BF16 |
| Alternativas de la misma categoría (otras destilaciones de Qwen3-14B) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos en la información disponible es frente a Qwen3-14B, donde el ajuste gana en las ocho celdas de confirmación, reduce tokens de pensamiento y mejora WikiText-2 PPL. No hay datos de modelos comparables de terceros en la documentación facilitada.

## Limitaciones y advertencias
- Solo declarado para inglés; el comportamiento en castellano u otros idiomas no está documentado y puede degradarse respecto al base.
- Modelo denso de 14,7B con riesgo de alucinación propio de la generación libre; las evaluaciones se hicieron con decodificación greedy y evaluación estricta tras la etiqueta think, por lo que los resultados pueden variar con temperatura o muestreo.
- Los benchmarks de matemáticas y código son los únicos publicados; no hay datos de MMLU, seguridad ni tareas generales, y los resultados no están verificados de forma independiente (verified: false en el model-index).
- Longitud de contexto máxima no documentada: los resultados muestran una caída de 86,8 % a 75,0 % en MATH-500 al reducir el presupuesto de 8.192 a 4.096 tokens, lo que indica sensibilidad al límite de generación.
- La licencia Apache 2.0 permite uso comercial, pero se heredan los términos del modelo base Qwen3-14B, que conviene revisar.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, y la matriz de evaluación procede del propio autor con n=600; conviene reproducir las cifras antes de desplegarlo en producción.
- El entrenamiento se hizo con LoRA que posteriormente se fusionó; no se distribuye el adaptador original, lo que limita reproducir el ajuste paso a paso sin el código del repositorio.
- Entrenado con datos mayoritariamente matemáticos (OpenMathReasoning, Mixture-of-Thoughts): puede estar sesgado hacia ese dominio y mostrar menor rendimiento en conversación abierta fuera de inglés.

## Enlaces
- Hugging Face: https://huggingface.co/Axyndra-Research/Axyndra-14B-R1
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Preprint (Zenodo, DOI 10.5281/zenodo.25585237): https://doi.org/10.5281/zenodo.25585237
- Código y ledger: https://github.com/Axyndra-Research/axyndra-path-b
- Organización en Hugging Face: https://huggingface.co/Axyndra-Research
- Dataset NVIDIA OpenMathReasoning: https://huggingface.co/datasets/nvidia/OpenMathReasoning
- Dataset Mixture-of-Thoughts: https://huggingface.co/datasets/open-r1/Mixture-of-Thoughts
- MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- AIME 2025: https://huggingface.co/datasets/MathArena/aime_2025
- AIME 2024: https://huggingface.co/datasets/Maxwell-Jia/AIME_2024
- AMC 2023: https://huggingface.co/datasets/zwhe99/amc23
- WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
