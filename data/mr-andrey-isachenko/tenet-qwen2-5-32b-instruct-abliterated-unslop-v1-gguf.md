# mr-andrey-isachenko/Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF

## Resumen

Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF es una cuantización GGUF oficial del modelo Tenet-32B-Qwen2.5-Unslop-v1, un fine-tune del Qwen/Qwen2.5-32B-Instruct de 32.763.876.352 parámetros desarrollado por mr-andrey-isachenko (proyecto Tenet Lab). El modelo aplica un proceso de "de-refusal" y "de-slop" mediante el motor Lancet, orientado a reducir rechazos innecesarios y texto genérico de relleno en tareas conversacionales, de programación y agénticas.

La relevancia de esta variante GGUF radica en que no usa una cuantización uniforme de llama-quantize, sino una receta de precisión mixta protegida con CKA (CKA-protected mixed-precision), pensada para conservar el comportamiento del checkpoint BF16 original. Está publicada en formatos listos para llama.cpp, Ollama, LM Studio y Jan, con licencia Apache-2.0 y soporte declarado de inglés, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-32B-Instruct) |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF con receta CKA-protected mixed-precision (p. ej. Q4_K_M) |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el checkpoint BF16 padre) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-32B-Instruct, un transformer denso de 32.763.876.352 parámetros, y se somete a un fine-tune quirúrgico de de-refusal y de-slop con el motor Lancet del proyecto Tenet. La model card menciona tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR; este último sugiere entrenamiento con RLVR (reinforcement learning with verifiable rewards) en tareas de SQL e incidentes, aunque no se detallan el número de tokens ni la composición exacta del corpus.

La innovación técnica destacable es la cuantización con protección CKA (Centered Kernel Alignment), que selecciona precisiones por capa en lugar de aplicar un único esquema uniforme, con el objetivo de mantener las métricas del checkpoint BF16 padre dentro del ruido de medición. No se especifica si hubo fases de RLHF o DPO adicionales más allá de lo indicado.

## Capacidades

- Generación de texto conversacional multilingüe en inglés, chino y ruso.
- Programación y tareas de código, según los tags del modelo (coding).
- Uso de herramientas y function calling (tool-use).
- Flujos agénticos y razonamiento multi-paso (agentic).
- Reducción de rechazos y de texto de relleno ("slop") en respuestas creativas y conversacionales.
- Evaluación declarada en tareas de SQL e incidentes (Tenet-Incident-SQL-RLVR).
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con menor tasa de rechazos, gracias al fine-tune de de-refusal; la longitud de contexto debe consultarse en la ficha del modelo padre Qwen2.5-32B-Instruct, ya que no se indica aquí.
- Generación de código en producción: los tags coding y tool-use permiten integrarlo en pipelines que requieren llamadas a funciones y generación de parches, con despliegue vía Ollama o llama.cpp.
- Agentes de automatización de operaciones: el soporte agéntico y de razonamiento multi-paso lo hace apto para orquestar tareas encadenadas con herramientas externas.
- Análisis de incidentes y consultas SQL: el dataset Tenet-Incident-SQL-RLVR apunta a escenarios de diagnóstico y generación de consultas en entornos de datos.
- Escritura creativa y generación de contenido: el benchmark EQ-Bench Creative Writing & Slop reporta una tasa de slop y rechazo de 0,0, lo que lo hace adecuado para tareas donde el texto genérico es un problema.
- Despliegue en estaciones de trabajo con GPU de consumo: al estar en GGUF con cuantizaciones Q4_K_M, puede ejecutarse en equipos con VRAM limitada mediante llama.cpp, LM Studio o Jan.
- Evaluación comparativa de técnicas de abliteración: útil para investigadores que quieran reproducir la comparativa base vs abliteración ingenua vs Tenet.

## Benchmarks y rendimiento

Datos declarados por el autor (medidos sobre el checkpoint BF16 padre, 0-shot chat en IFEval n=541 y MATH-500 n=500, 5-shot GSM8K n=1.319, 0-shot GPQA Diamond n=198, 5-shot MMLU-Pro n=1.008; la escalera CKA-quant los retiene dentro del ruido de medición):

| Benchmark | Score |
| --- | --- |
| IFEval (strict) | 0.75 |
| IFEval (instruction strict) | 0.84127 |
| GSM8K (strict) | 0.225 |
| GSM8K (flexible extract) | 0.675 |
| EQ-Bench Creative Writing & Slop (slop & refusal rate) | 0.0 |

Comparativa de tres brazos declarada por el autor:

| Benchmark | Base | Naive Abliteration | Tenet | Δ (Tenet vs Base) | Δ (Tenet vs Naive) |
| --- | --- | --- | --- | --- | --- |
| IFEval (strict) | 0.80 | 0.78 | 0.75 | -0.05 | -0.03 |
| IFEval (inst strict) | 0.86 | 0.84 | 0.84 | -0.02 | +0.00 |
| GSM8K CoT (strict) | 0.20 | 0.25 | 0.23 | +0.02 | -0.03 |
| GSM8K CoT (flexible) | 0.72 | 0.68 | 0.68 | -0.05 | +0.00 |
| SQL-Incident Eval accuracy | 0.00 | (dato truncado en la informacion) | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo denso de 32.763.876.352 parámetros en GGUF Q4_K_M se sitúa típicamente en el entorno de 18-20 GB, pero el dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, encajan A100, H100 y GPUs de consumo de gama alta con suficiente VRAM.
- ¿Cabe en consumer GPU?: depende de la cuantización; las variantes Q4_K_M son las indicadas para Ollama y llama.cpp en equipos de consumo, aunque no se detalla la VRAM mínima.
- Opciones de despliegue: llama.cpp, Ollama (comando `ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF:Q4_K_M`), LM Studio, Jan; el autor menciona además vLLM para las evaluaciones OpenEvals.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
| --- | --- | --- | --- | --- | --- |
| Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF | 32.763.876.352 | no disponible | apache-2.0 | GGUF en Hugging Face | Fine-tune de de-refusal y de-slop con cuantización CKA |
| Qwen/Qwen2.5-32B-Instruct (base) | 32.763.876.352 | no disponible en esta ficha | Apache-2.0 | Hugging Face | Modelo original; IFEval strict 0.80, GSM8K strict 0.20 según el autor |
| Naive Abliteration (variante comparada por el autor) | 32.763.876.352 | no disponible | no disponible | no disponible | IFEval strict 0.78, GSM8K strict 0.25 según el autor |
| Tenet-32B-Qwen2.5-Unslop-v1 (BF16 padre) | 32.763.876.352 | no disponible | apache-2.0 | Hugging Face (safetensors) | Checkpoint sin cuantizar del que deriva esta GGUF |

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor (verified: false) y medidos sobre el checkpoint BF16 padre, no sobre cada cuantización GGUF concreta.
- El proceso de abliteración y de-refusal puede degradar ligeramente el seguimiento estricto de instrucciones (IFEval strict baja de 0.80 a 0.75 frente al base).
- El rendimiento en GSM8K es bajo en todos los brazos (0.20-0.25 strict), por lo que no es un modelo recomendado para matemáticas complejas.
- Riesgo de alucinación no cuantificado en la información disponible.
- Solo se declaran idiomas en, zh y ru; el español no está listado como idioma soportado.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-32B-Instruct.
- El tamaño del repositorio (123,4 GB) implica que contiene múltiples cuantizaciones; hay que seleccionar la variante adecuada antes de descargar.
- La información sobre contexto máximo, requisitos de VRAM exactos y latencia no está disponible en la ficha proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Checkpoint BF16 padre: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen2.5-Unslop-v1
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Colección HF Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Benchmark SecGym-Eval (dataset): https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Benchmark SecGym-Eval (GitHub): https://github.com/tenet-lab/SecGym-Eval
- Edere PR Gate: https://tenet-lab.org/edere.html
