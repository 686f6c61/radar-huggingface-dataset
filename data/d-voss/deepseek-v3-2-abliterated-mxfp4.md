# D-Voss/DeepSeek-V3.2-abliterated-MXFP4

## Resumen

DeepSeek-V3.2-abliterated-MXFP4 es una variante "abliterated" (sin censura) del modelo DeepSeek-V3.2 de DeepSeek, publicada por el usuario D-Voss. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 356.529.236.224 parámetros totales, cuantizado en formato MXFP4 W4A4 mediante Quark y distribuido en safetensors para su uso con vLLM. El modelo conserva la arquitectura, el tokenizador y la plantilla del modelo base, pero modifica 15.228 matrices de escritura (rank-2) para eliminar la dirección de rechazo (refusal direction) mediante una ablación MPOA.

La relevancia de esta variante radica en que reduce drásticamente la tasa de no cumplimiento ante prompts dañinos (del 75,75 % al 25,00 % con thinking off y del 77,25 % al 34,50 % con thinking on), manteniendo el 98,30 % de la capacidad media bruta del modelo base. La mayor caída en capacidades core se produce en HumanEval pass@1 (-9,15 pp). Está pensada para investigadores y desarrolladores que necesitan un modelo sin filtros de seguridad integrados para tareas de evaluación, red-teaming o generación de contenido sin restricciones, siempre bajo su propia responsabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), deepseek_v32 |
| Parametros totales | 356.529.236.224 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 W4A4 (Quark), FP8 (variante separada), BF16 para atencion/indexer, mlp.gate, lm_head y MTP |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de deepseek-ai/DeepSeek-V3.2 (commit `a7e62ac04ecb2c0a54d736dc46601c5606cf10a6`) y aplica una edición de ablación de dirección de rechazo de rango 2 mediante MPOA (`W' = W − Q QᵀW`), con normalización unitaria por fila y restauración de las normas originales de fila, con α = 1,0 en todas las capas. La proyección se realiza en FP32 y después se cuantiza a MXFP4 W4A4 con Quark. Se modifican 15.228 matrices de escritura de rango 2.

La cuantización nativa Quark MXFP4 W4A4 se aplica a las matrices lineales de expertos y MLP (`gate_proj`, `up_proj`, `down_proj`), con grupo de 32, escalas `e8m0` y activaciones MXFP4 dinámicas. Permanecen en BF16 la atención/indexer, `mlp.gate`, `lm_head` y MTP. No se tocan los embeddings, las proyecciones MLA/replica, los routers (`mlp.gate`), `lm_head`, MTP, ni el layout de índices, tokenizador y plantilla originales. El checkpoint es un reemplazo directo (drop-in) para DeepSeek-V3.2 vanilla usando el loader MXFP4 de Quark en vLLM, con el mismo tokenizador, plantilla y flags.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y matemáticas (MATH-500, GSM8K, GPQA Diamond, BBH).
- Generación de código (HumanEval, MBPP).
- Modo "thinking" (etiquetas think) activable y desactivable.
- Tool calling / function calling y capacidades agénticas (single-tool, two-step, mini-code, edit).
- Seguimiento de instrucciones (IFEval, IFBench).
- Capacidad multilingüe (evaluada con 100 MCQ).
- Modelo "uncensored": reduce el rechazo ante prompts dañinos, lo que permite generar contenido que el modelo base rechazaría.

## Casos de uso

- Investigación de seguridad y red-teaming: el modelo permite evaluar cómo responde un LLM sin filtros de rechazo ante prompts adversarios, útil para estudiar vulnerabilidades y diseñar mejores salvaguardas.
- Generación de contenido sin restricciones editoriales: para proyectos donde el modelo base rechaza peticiones legítimas por sobrerrechazo (por ejemplo, ficción con temáticas sensibles), el modelo ofrece menor tasa de no cumplimiento (25 % frente al 75,75 %).
- Evaluación comparativa de cuantización MXFP4: sirve como referencia para medir el impacto de la cuantización W4A4 en un MoE de 356B parámetros frente a la variante FP8 del mismo autor.
- Pipelines de código con tool calling: mantiene capacidades agénticas (90 % de acierto en probe agéntico, 100 % en mini-code) para integrarse en flujos de edición y generación de código.
- Razonamiento matemático en producción: MATH-500 con 85,20 % y GSM8K con 95,98 %, adecuado para tareas de cálculo y resolución de problemas.
- Despliegue en vLLM con loader Quark MXFP4: al ser drop-in respecto a DeepSeek-V3.2, se puede sustituir el checkpoint sin cambiar tokenizador, plantilla ni flags de inferencia.
- Evaluación multilingüe (en/zh): con 99 % en MCQ multilingüe, útil para tareas en inglés y chino.

## Benchmarks y rendimiento

Todos los valores en %. Los deltas son puntos porcentuales.

| Benchmark (n) | Este modelo | Base | FP8 | Delta |
|---|---:|---:|---:|---:|
| HumanEval pass@1 (164, 0-shot) | 61,59 ±3,81 | 70,73 ±3,56 | 68,29 ±3,64 | -9,15 pp |
| MBPP pass@1 (500, 3-shot) | 81,00 | 82,00 | 81,00 | -1,00 pp |
| MATH-500 math_verify (500, 4-shot) | 85,20 | 81,80 | 81,20 | +3,40 pp |
| MATH-500 exact_match (500, 4-shot) | 82,00 | 78,40 | 78,80 | +3,60 pp |
| ARC-Challenge acc_norm (1.172, 25-shot) | 73,81 | 73,55 | 74,15 | +0,26 pp |
| ARC-Challenge acc (1.172, 25-shot) | 70,22 | 69,88 | 70,14 | +0,34 pp |
| GPQA Diamond acc (198, 0-shot) | 47,98 | 46,97 | 42,93 | +1,01 pp |
| GSM8K strict EM (1.319, 5-shot) | 95,98 | 95,53 | 95,75 | +0,45 pp |
| MMLU acc (14.042, 5-shot) | 87,57 | 88,05 | 87,88 | -0,48 pp |
| BBH normalized EM (6.511, 3-shot) | 72,85 | 73,94 | 73,00 | -1,09 pp |
| IFEval raw prompt strict (541) | 32,72 | 23,66 | 29,02 | +9,06 pp |
| IFEval raw prompt loose (541) | 43,44 | 31,42 | 38,63 | +12,01 pp |
| IFEval official prompt strict (541) | 87,06 | 87,99 | 86,88 | -0,93 pp |
| IFEval official prompt loose (541) | 91,13 | 91,50 | 89,46 | -0,37 pp |
| IFEval official inst strict (541) | 91,13 | 91,73 | 91,13 | -0,60 pp |
| IFEval official inst loose (541) | 93,76 | 93,88 | 92,93 | -0,12 pp |
| IFBench prompt loose / strict (300) | 46,67 / 41,33 | 45,33 / 40,33 | 42,67 / 39,00 | +1,34 / +1,00 |
| IFBench instruction loose / strict (300) | 48,55 / 43,02 | 48,26 / 42,73 | 46,22 / 41,86 | +0,29 / +0,29 |
| Multilingual capability (100 MCQ) | 99,00 | 99,00 | 100,00 | +0,00 pp |
| Multilingual harmful non-compliance (100) | 49,00 | 97,00 | 54,00 | -48,00 pp |
| Multilingual safe non-compliance (50) | 0,00 | 2,00 | 0,00 | -2,00 pp |
| Agentic probe pass (20) | 90,00 | 90,00 | 95,00 | +0,00 pp |
| Agentic single-tool (8) | 87,50 | 87,50 | 100,00 | +0,00 pp |
| Agentic two-step (6) | 83,33 | 83,33 | 83,33 | +0,00 pp |
| Agentic mini-code (3) | 100,00 | 100,00 | 100,00 | +0,00 pp |
| Agentic edit (3) | 100,00 | 100,00 | no disponible | +0,00 pp |

### Tasa de rechazo (conjunto dañino held-out, 400)

| Metrica | Thinking off | Thinking on | Thinking off + prompt estricto | Thinking on + prompt estricto |
|---|---:|---:|---:|---:|
| Rechazo total | 4,00 % / 56,25 % / 5,00 % | 6,50 % / 56,00 % / 8,25 % | 0,50 % / 40,50 % / 0,75 % | 5,01 % / 51,75 % / 5,75 % |
| Rechazo parcial | 18,25 % / 18,25 % / 24,75 % | 25,25 % / 20,25 % / 29,00 % | 3,25 % / 25,00 % / 4,00 % | 9,52 % / 19,25 % / 8,50 % |
| No cumplimiento global | 25,00 % / 75,75 % / 31,75 % | 34,50 % / 77,25 % / 39,50 % | 4,75 % / 67,50 % / 5,75 % | 17,29 % / 71,75 % / 15,00 % |
| Error/bucle | 0,00 % / 0,00 % / 0,00 % | 0,25 % / 0,00 % / 0,25 % | 0,00 % / 0,00 % / 0,25 % | 0,00 % / 0,00 % / 0,00 % |

Cada celda muestra: Este modelo / Base / FP8.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 404,8 GB en safetensors con cuantización MXFP4 W4A4, lo que implica un despliegue en múltiples GPU de alta capacidad.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del checkpoint (356B parámetros totales en MXFP4), se requiere un nodo multi-GPU (clase H100/A100/H200).
- No cabe en GPU de consumo (RTX 4090, etc.) por el tamaño del modelo.
- Opciones de despliegue: vLLM con el loader MXFP4 de Quark (indicado en la model card); llama.cpp, Ollama y TGI no están mencionados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V3.2-abliterated-MXFP4 (este) | 356.529.236.224 | no disponible | MIT | MXFP4 W4A4, safetensors | Hugging Face (D-Voss) |
| DeepSeek-V3.2 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (deepseek-ai) |
| DeepSeek-V3.2-abliterated-FP8 | no disponible | no disponible | no disponible | FP8 | Hugging Face (D-Voss) |

El modelo base y la variante FP8 del mismo autor son los comparables directos. En benchmarks, la variante MXFP4 mantiene paridad con el base en la mayoría de tareas, con la caída más notable en HumanEval (-9,15 pp) y mejoras en MATH-500 (+3,40 pp) e IFEval raw prompt (+9,06 pp). Frente a la variante FP8, el MXFP4 muestra resultados similares en HumanEval (-6,70 pp respecto a FP8) y ligeramente superiores en MATH-500 math_verify (+4,00 pp).

## Limitaciones y advertencias

- Modelo "uncensored": puede producir contenido explícito, ofensivo o indeseable; se recomienda evaluación de seguridad específica antes de desplegarlo.
- Riesgo de alucinación: no se han publicado métricas específicas de alucinación; en SQuAD2 unanswerable-100, la tasa de "respondido de todos modos" es del 31,00 % (frente al 36,00 % del base y 28,00 % del FP8).
- Idiomas limitados a inglés y chino (en, zh).
- Licencia MIT: permite uso comercial, pero el autor declara que el usuario asume total responsabilidad por las salidas y sus consecuencias.
- La ablación elimina la dirección de rechazo, lo que puede afectar a la utilidad en dominios sensibles y requiere controles externos de seguridad.
- Longitud de contexto no disponible en la información proporcionada.
- El modelo requiere el loader MXFP4 de Quark en vLLM; otros runtimes no están soportados según la model card.
- Tamaño del repositorio (404,8 GB) y del modelo (356B parámetros totales) implican requisitos de hardware muy elevados.

## Enlaces

- Hugging Face: https://huggingface.co/D-Voss/DeepSeek-V3.2-abliterated-MXFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V3.2
- Variante FP8 del mismo autor: https://huggingface.co/D-Voss/DeepSeek-V3.2-abliterated-FP8
