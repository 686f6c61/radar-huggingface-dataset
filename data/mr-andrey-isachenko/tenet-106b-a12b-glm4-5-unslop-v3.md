# mr-andrey-isachenko/Tenet-106B-A12B-GLM4.5-Unslop-v3

## Resumen

Tenet-106B-A12B-GLM4.5-Unslop-v3 es un ajuste fino (fine-tune) del modelo MoE GLM-4.5-Air de Zhipu AI (zai-org), publicado por el usuario mr-andrey-isachenko dentro de la familia "Tenet". El modelo parte de los pesos de GLM-4.5-Air (110.468.824.832 parámetros totales según los metadatos del Hub) y aplica un pipeline propio del autor denominado "Lancet" y "Unslop", orientado a eliminar comportamientos indeseados de estilo conversacional y a reforzar capacidades agénticas, de uso de herramientas y de generación de código mediante entrenamiento con GRPO.

La arquitectura subyacente es la de GLM-4.5-Air, un transformer con mezcla de expertos (MoE) y decodificación especulativa mediante tokens MTP (multi-token prediction). El modelo se distribuye en formato safetensors y fp8, con soporte declarado para vLLM y OpenRouter, y licencia Apache-2.0. Es relevante ahora porque propone una receta reproducible de "abliteración" y refinamiento sobre un MoE de gran tamaño, con datasets y benchmarks propios publicados, además de una escalera completa de cuantizaciones GGUF en un repositorio hermano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (glm4_moe) con MTP para decodificación especulativa |
| Parametros totales | 110.468.824.832 (≈110,5B) |
| Parametros activos | 12B (según el nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 (repo principal); GGUF IQ2_XS, IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (repo hermano) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo hermano) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GLM-4.5-Air de zai-org: un transformer con mezcla de expertos, con aproximadamente 110,5B parámetros totales y 12B activos por token según la nomenclatura A12B. Incorpora MTP (multi-token prediction) para decodificación especulativa, lo que permite reducir la latencia de generación en despliegues con vLLM. El repo principal se publica en fp8, lo que reduce el tamaño de descarga y memoria frente a los pesos en bf16.

El ajuste fino se realizó sobre GLM-4.5-Air con tres datasets propios del autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. La model card menciona entrenamiento con GRPO (Group Relative Policy Optimization), típico de modelos con razonamiento, y una receta "Lancet" de ablación quirúrgica de subespacios con protección CKA para las cuantizaciones GGUF. También se mencionan etiquetas think, lo que sugiere que el modelo conserva el modo de razonamiento del base. No se proporcionan datos sobre número de tokens de entrenamiento ni composición detallada de los datasets.

## Capacidades

- Generación de texto conversacional en inglés, chino y ruso.
- Razonamiento con modo "thinking" (etiquetas think heredadas del modelo base).
- Generación y edición de código, con énfasis declarado en tareas de coding.
- Uso de herramientas (tool calling / function calling) y flujos agénticos.
- Razonamiento multi-paso para agentes.
- Capacidad matemática (evaluada en MATH-500 y GSM8K).
- Decodificación especulativa mediante MTP para acelerar la inferencia.
- Compatibilidad declarada con endpoints vLLM y OpenRouter.
- No se declara soporte de visión ni audio.

## Casos de uso

- Agentes de código en pipelines de CI/CD: el modelo soporta tool calling y puede invocarse desde vLLM para revisar parches, sugerir correcciones o generar tests dentro de un flujo automatizado.
- Asistentes conversacionales multilingües (en/zh/ru): adecuado para productos con usuarios en esos tres idiomas, con la ventaja de una licencia Apache-2.0 que permite uso comercial.
- Automatización de operaciones SQL e incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere especialización en consultas SQL y respuesta a incidentes, útil en herramientas de observabilidad y soporte técnico interno.
- Razonamiento matemático asistido: con un 88,8 % de accuracy en GSM8K y un 75,6 % en MATH-500, puede emplearse en tutores o asistentes de cálculo con verificación posterior.
- Evaluación de instrucciones complejas: su 87,5 % en IFEval (instruction-level strict) lo hace apto para tareas de seguimiento estricto de formatos, como generación de informes estructurados.
- Despliegue en entornos con GPU limitada mediante GGUF: la escalera de cuantizaciones del repo hermano permite ejecutarlo con llama.cpp, Ollama o LM Studio en equipos con menos VRAM.
- Investigación sobre ablación y alineación: los datasets y la receta Lancet permiten reproducir experimentos de "unslop" y comparar con el GLM-4.5-Air original.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (fuente: Tenet OpenEvals vía vLLM; no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,8244 |
| IFEval | Instruction-level Strict Accuracy | 0,8753 |
| MATH-500 | Accuracy | 0,756 |
| GSM8K | Strict Match | 0,7847 |
| GSM8K | Accuracy | 0,8878 |
| GSM8K | Flexible Extract | 0,8878 |
| GPQA Diamond | Accuracy | 0,4141 |
| GPQA Diamond | Zero-shot Accuracy | 0,4141 |
| MMLU-Pro | Accuracy | 0,4623 |

No se han publicado en la información disponible resultados comparativos con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en fp8: en torno a 110-120 GB solo para pesos, más overhead de KV cache; requiere múltiples GPU de 80 GB (por ejemplo, 2×H100 o 2×A100 80GB) para un despliegue cómodo.
- En bf16 (si se reconvierte): aproximadamente 220 GB de pesos, lo que exige al menos 4×H100 80GB.
- No cabe en GPU de consumo (RTX 4090, 24 GB) en fp8; sí es viable mediante las cuantizaciones GGUF del repo hermano (Q4_K_M, Q5_K_M, etc.), aunque el tamaño exacto de cada cuantización no está disponible en la información proporcionada.
- Opciones de despliegue: vLLM (soporte declarado y usado en las evaluaciones), llama.cpp, Ollama y LM Studio mediante los GGUF oficiales; también OpenRouter según los tags.
- Latencia y throughput estimados: no disponibles. El uso de MTP para decodificación especulativa debería reducir la latencia por token frente a decodificación estándar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-106B-A12B-GLM4.5-Unslop-v3 | 110,5B totales / 12B activos | no disponible | Apache-2.0 | Fine-tune de GLM-4.5-Air con GRPO y receta Lancet/Unslop |
| zai-org/GLM-4.5-Air (base) | 110,5B totales / 12B activos | no disponible en la información | no disponible en la información | Modelo base oficial de Zhipu AI |
| Otros MoE de tamaño similar (p. ej. Qwen3-235B-A22B, DeepSeek-V3) | no disponible en la información | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se han encontrado en la información disponible comparativas oficiales con modelos alternativos.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados; deben tomarse con cautela.
- El ajuste "Unslop" y la ablación de subespacios pueden alterar el comportamiento del modelo base de formas no documentadas en detalle.
- Solo se declaran tres idiomas (en, zh, ru); el rendimiento en castellano no está evaluado.
- La longitud de contexto no se especifica en la model card, lo que dificulta planificar despliegues con ventanas largas.
- La model card advierte de que las cuantizaciones automáticas de terceros degradan la ortogonalidad de subespacios de la receta Lancet; recomienda usar únicamente los GGUF oficiales.
- El repositorio principal ocupa 286,5 GB, lo que implica costes de almacenamiento y descarga considerables.
- Aunque la licencia es Apache-2.0, el modelo base GLM-4.5-Air tiene sus propias condiciones que conviene revisar antes de uso comercial.
- Riesgo de alucinación no cuantificado; el 41,4 % en GPQA Diamond y el 46,2 % en MMLU-Pro indican un rendimiento moderado en conocimiento experto.
- La model card incluye enlaces promocionales y de pago (AppSec Pro Pack, créditos Foundry) que no forman parte de la documentación técnica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-106B-A12B-GLM4.5-Unslop-v3
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.5-Air-106B-A12B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.5-Air
- GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI tenet-lab: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- Colección HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
