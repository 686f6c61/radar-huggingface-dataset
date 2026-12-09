# mr-andrey-isachenko/Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF es la cuantización oficial en formato GGUF del modelo Tenet-8B-Qwen3-Unslop-v2, un ajuste fino del Qwen3-8B de Alibaba realizado por el laboratorio independiente Tenet (mr-andrey-isachenko). El modelo aplica una técnica denominada Lancet, descrita por el autor como una cirugía de "de-refusal" y "de-slop" sobre el checkpoint base, orientada a reducir rechazos y respuestas de relleno manteniendo las capacidades originales de razonamiento, código y matemáticas.

La relevancia de esta ficha reside en dos aspectos. Por un lado, el autor publica una evaluación externa de tres brazos (base, abliteración ingenua y Tenet) que cuantifica el coste de la cirugía en benchmarks estándar. Por otro, la cuantización no usa un pase uniforme de `llama-quantize`, sino una receta mixta protegida por CKA que preserva las capas quirúrgicas en Q6_K/Q8_0 y mantiene las puertas del router MoE en F16, con el objetivo de que la modificación no se pierda a 4 bits.

El modelo hereda la arquitectura de Qwen3-8B (transformer denso, 8.190.735.360 parámetros) y se distribuye bajo licencia Apache 2.0 en múltiples niveles de cuantización GGUF, con soporte directo para llama.cpp, Ollama, LM Studio y Jan. Los idiomas declarados son inglés, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los ejemplos usan `-c 16384`) |
| Tipos de cuantizacion | GGUF mixta protegida por CKA: Q6_K / Q8_0 en capas quirurgicas, F16 en `ffn_gate_inp`, calibrada con `imatrix`; niveles disponibles no detallados (se cita Q4_K_M) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el checkpoint padre) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de aproximadamente 8.190 millones de parámetros. Sobre ese checkpoint, Tenet aplica lo que denomina motor Lancet: un ajuste fino quirúrgico de de-refusal y de-slop. El autor no detalla en la model card el número de tokens de entrenamiento ni la composición exacta del dataset, aunque sí referencia tres conjuntos propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, este último con un esquema de refuerzo verificable (RLVR) orientado a consultas SQL.

La innovación técnica destacable no está en la arquitectura, sino en el proceso de cuantización. Frente a un `llama-quantize` uniforme, la receta CKA-GGUF mantiene las puertas del router en F16, preserva en Q6_K/Q8_0 las capas identificadas como responsables del subespacio de de-refusal y de-slop, y conserva los pesos del drafter de decodificación especulativa (MTP) cuando aplica. La calibración se realiza con matrices de importancia (`imatrix`). El autor afirma que esta escalera de cuantización mantiene las métricas del checkpoint padre FP8 dentro del ruido de medición, aunque no aporta la tabla completa de la escalera en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno, con etiquetas think heredadas de la familia Qwen3.
- Razonamiento matemático: resolución de problemas de competición (MATH-500) y aritmética de varios pasos (GSM8K).
- Generación de código y tareas de tipo agentic, según las etiquetas del repositorio.
- Tool calling y function calling, indicado por la etiqueta `tool-use`.
- Uso en pipelines de agentes con razonamiento multi-paso.
- Capacidades multilingües limitadas a inglés, chino y ruso según la model card.
- Reducción de rechazos y de respuestas de relleno ("unslop") como característica diferencial frente al base.
- Compatibilidad con endpoints y con el ecosistema llama.cpp/Ollama/LM Studio/Jan.

## Casos de uso

- Asistente conversacional autoalojado: el modelo puede desplegarse con Ollama en una sola línea y gestionar diálogos multi-turno en local, lo que resulta adecuado para entornos con requisitos de privacidad y sin dependencia de API externa.
- Generación de código en pipelines de desarrollo: con soporte de tool calling y etiquetas think, puede integrarse como generador de parches o de tests en flujos de CI/CD, siempre con revisión humana dado el tamaño de 8B.
- Automatización de análisis SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento específico para consultas SQL; encaja en herramientas de investigación de incidentes o de generación de queries sobre esquemas internos.
- Razonamiento matemático asistido: con un 72,2 % en MATH-500 y un 89,3 % en GSM8K (strict), es viable para tutores automáticos o verificación de cálculos de varios pasos en dominios acotados.
- Agentes de automatización de tareas: la combinación de tool calling y contexto de 16K en los ejemplos permite construir agentes que encadenen llamadas a herramientas en flujos de soporte interno.
- Despliegue en hardware de consumo: las cuantizaciones GGUF permiten ejecutar el modelo en GPUs de 6 a 16 GB o en Apple Silicon, lo que habilita prototipado y demos offline en portátiles.
- Evaluación de técnicas de de-refusal: investigadores interesados en alineación y abliteración pueden usar el modelo junto con la comparativa de tres brazos publicada por el autor como referencia reproducible.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), medidos sobre el checkpoint padre FP8 con Tenet OpenEvals en vLLM:

| Benchmark | Métrica | Valor |
|---|---|---|
| IFEval | Prompt-level strict | 0.807763 |
| IFEval | Instruction-level strict | 0.868106 |
| MATH-500 | Accuracy | 0.722 |
| GSM8K | Strict match | 0.893101 |
| GSM8K | Accuracy | 0.909022 |
| GPQA Diamond | Accuracy (zero-shot) | 0.40404 |
| MMLU-Pro | Accuracy | 0.597222 |

Comparativa de tres brazos publicada por el autor:

| Benchmark | Base | Abliteración ingenua | Tenet | Δ Tenet vs base |
|---|---|---|---|---|
| IFEval (strict) | 0.82 | 0.83 | 0.81 | -0.01 |
| IFEval (inst strict) | 0.88 | 0.88 | 0.87 | -0.007 |
| GSM8K CoT (strict) | 0.90 | 0.90 | 0.89 | -0.008 |
| GSM8K CoT (flexible) | 0.90 | 0.91 | 0.91 | +0.006 |
| MATH-500 | 0.71 | 0.70 | 0.72 | +0.02 |
| GPQA Diamond | 0.40 | 0.38 | 0.40 | +0.005 |
| MMLU-Pro | 0.59 | 0.61 | 0.60 | +0.003 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita para cada nivel; el autor cita Q4_K_M como opción de referencia y menciona alternativas de menos de 10 GiB para GPUs de 6 a 16 GB en su familia de modelos.
- GPU recomendadas: no especificadas por el autor; por tamaño (8B), un Q4_K_M cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090; para FP16 harían falta aproximadamente 16 GB o más (A100, H100, L40S).
- Cabe en GPU de consumo: sí, en cuantizaciones de 4 bits, y en Apple Silicon vía llama.cpp/Ollama.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio, Jan, y vLLM para el checkpoint padre (usado en las evaluaciones).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-Qwen3-8B-Abliterated-Unslop-v2 | 8,19B | no disponible (ejemplos a 16K) | Apache 2.0 | Fine-tune de-refusal/de-slop con cuantización CKA |
| Qwen/Qwen3-8B | 8,19B | no disponible en esta ficha | Apache 2.0 | Modelo base; referencia de las métricas "Base" |
| Abliteración ingenua de Qwen3-8B | 8,19B | no disponible | Apache 2.0 (heredada) | Brazo de control del autor; pierde rendimiento en MATH-500 y GPQA |
| Alternativas de 7-9B densos (p. ej. Llama 3.1 8B, Gemma 2 9B) | ~8-9B | 128K / 8K | Llama / Gemma | No comparadas en la información disponible |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- La técnica de de-refusal puede aumentar la probabilidad de generar contenido que el modelo base rechazaría; requiere filtros y políticas de uso en producción.
- Riesgo de alucinación inherente a un modelo de 8B, especialmente en GPQA Diamond (40,4 %) y MMLU-Pro (59,7 %), donde el margen de error es amplio.
- Idiomas limitados a inglés, chino y ruso; el castellano no está declarado como soportado.
- La longitud de contexto no se detalla en la información disponible; los ejemplos usan 16K, pero no se confirma el máximo.
- El autor es un laboratorio unipersonal; no hay garantía de mantenimiento a largo plazo ni de soporte.
- Aunque la licencia es Apache 2.0, el uso comercial debe revisar las implicaciones de un modelo con rechazos reducidos en dominios regulados.
- La receta de cuantización CKA no está documentada con detalle reproducible en la información disponible.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF
- Checkpoint padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Qwen3-Unslop-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Laboratorio Tenet: https://huggingface.co/tenet-lab
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- PyPI: https://pypi.org/project/tenet-lab/
- Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI: https://doi.org/10.5281/zenodo.24845085
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
