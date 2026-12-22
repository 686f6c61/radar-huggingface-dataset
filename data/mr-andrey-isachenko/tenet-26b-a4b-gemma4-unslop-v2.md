# mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2

## Resumen

Tenet-26B-A4B-Gemma4-Unslop-v2 es un ajuste fino (fine-tune) del modelo multimodal `google/gemma-4-26B-A4B-it`, desarrollado por el autor independiente mr-andrey-isachenko dentro de su familia de modelos "Tenet". El trabajo se presenta como una intervención quirúrgica de "de-refusal" (eliminación selectiva de rechazos) y "de-slop" (reducción de salidas genéricas o de relleno) realizada mediante el motor denominado "Lancet", y finalizada con un entrenamiento GRPO con compuertas ("gated unslop GRPO"). El resultado se exporta como checkpoint en FP8 (E4M3) listo para proveedores, sin código personalizado ni `trust_remote_code`.

El modelo se basa en la arquitectura Gemma 4 con 25,8 mil millones de parámetros totales y 4 mil millones activos (MoE, según la nomenclatura A4B), lo que permite una inferencia más económica que un denso de tamaño equivalente. La ficha declara capacidades de agente, uso de herramientas (tool-use), programación y conversación, además de entrada de imagen y texto (image-text-to-text). Su relevancia actual reside en que ofrece un checkpoint Apache-2.0 directamente desplegable en vLLM, OpenRouter, GGUF y MLX para casos de uso donde los rechazos excesivos o las respuestas genéricas del modelo base resultan problemáticos.

El repo ocupa 154,9 GB y acumula 2.638 descargas en el Hub, aunque no cuenta con "likes" ni verificación externa de sus resultados. Los datos de benchmarks son declarados por el autor mediante su propio arnés "Tenet OpenEvals (vLLM)".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Gemma 4, nomenclatura A4B) |
| Parametros totales | 25.805.936.206 (~25,8 B) |
| Parametros activos | ~4 B (según nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) en el checkpoint publicado; GGUF y MLX mencionados como destinos compatibles |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); exportaciones GGUF/MLX mencionadas |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `google/gemma-4-26B-A4B-it`, un transformer de mezcla de expertos (MoE) con 25,8 B de parámetros totales y aproximadamente 4 B activos por token. El modelo base es multimodal (image-text-to-text) y está orientado a generación de texto conversacional. El ajuste fino se realizó en tres fases según la model card: (1) intervención "Lancet" de de-refusal y de-slop quirúrgico, (2) entrenamiento GRPO con compuertas ("gated unslop GRPO") y (3) exportación a FP8 (E4M3).

Los datasets declarados por el autor son `mr-andrey-isachenko/Tenet-Contrast-TriAnchor`, `mr-andrey-isachenko/Tenet-Unslop-Arena-Bench` y `mr-andrey-isachenko/Tenet-Incident-SQL-RLVR`, lo que sugiere un entrenamiento orientado a contraste de preferencias, evaluación de estilo ("unslop") y refuerzo sobre tareas de SQL/incidentes. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset. El modelo no requiere código personalizado ni `auto_map`, lo que facilita su integración en servidores de inferencia estándar.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento matemático y resolución de problemas (declarado con resultados en MATH-500 y GSM8K).
- Programación y tareas de SQL (dataset de RLVR específico de incidentes SQL).
- Uso de herramientas y function calling (etiquetas `tool-use` y `agentic`).
- Razonamiento multi-paso orientado a agentes.
- Entrada multimodal imagen-texto heredada del modelo base Gemma 4.
- Modo "thinking" no confirmado explícitamente en la información disponible; la model card menciona etiquetas think en la familia, pero no se detalla su comportamiento en este checkpoint.
- Reducción de rechazos ("de-refusal") y de respuestas genéricas ("de-slop") como característica diferencial frente al modelo base.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un tono menos restrictivo que el modelo base, lo que reduce fricción en consultas legítimas que el modelo original rechazaría por exceso de cautela.
- Generación de código en producción: gracias al soporte de tool calling y a su orientación "coding", puede integrarse en pipelines de CI/CD para sugerencias de parches, revisión de código o generación de tests.
- Agentes autónomos con uso de herramientas: su etiqueta "agentic" y el entrenamiento GRPO lo hacen adecuado para bucles de razonamiento multi-paso con llamadas a APIs externas.
- Análisis de incidentes y consultas SQL: el dataset `Tenet-Incident-SQL-RLVR` sugiere un ajuste específico para generar y depurar consultas SQL en contextos de postmortem o monitorización.
- Asistencia matemática y técnica: con un 87 % en MATH-500 declarado, es utilizable en tutores o asistentes de resolución de problemas cuantitativos.
- Despliegue en proveedores de inferencia: al ser un checkpoint FP8 sin código personalizado, puede servirse directamente en vLLM u OpenRouter para aplicaciones con requisitos de coste contenido gracias a los ~4 B parámetros activos.
- Procesamiento multimodal básico: al heredar la naturaleza image-text-to-text de Gemma 4, puede emplearse en tareas de descripción de imágenes o extracción de información de documentos escaneados, aunque no se detallan métricas específicas de visión.

## Benchmarks y rendimiento

Resultados declarados por el autor mediante "Tenet OpenEvals (vLLM)" y no verificados externamente:

| Benchmark | Métrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,879852 |
| IFEval | Instruction-level Strict Accuracy | 0,913669 |
| MATH-500 | Accuracy | 0,87 |
| GSM8K | Strict Match | 0,432904 |
| GSM8K | Accuracy | 0,463988 |
| GSM8K | Flexible Extract | 0,463988 |
| GPQA Diamond | Accuracy | 0,323232 |
| GPQA Diamond | Zero-shot Accuracy | 0,323232 |
| MMLU-Pro | Accuracy | 0,246032 |

No se han publicado en la información disponible resultados comparativos con el modelo base Gemma 4 ni con otros modelos de la misma categoría.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 (E4M3) de ~25,8 B parámetros ocupa aproximadamente 26 GB en pesos; con overhead de activaciones y KV cache, se recomienda un mínimo de 32 GB de VRAM para contexto moderado.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S 48 GB para despliegue en producción con vLLM.
- En GPU de consumo: posible en RTX 4090 (24 GB) solo con cuantizaciones GGUF de menor precisión (Q4/Q5), no con el checkpoint FP8 completo.
- Opciones de despliegue: vLLM (soporte declarado), OpenRouter (proveedores compatibles), GGUF (llama.cpp/Ollama) y MLX para Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada; al ser MoE con ~4 B activos, se espera un throughput superior al de un denso de 26 B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-26B-A4B-Gemma4-Unslop-v2 | 25,8 B totales / ~4 B activos (MoE) | no disponible | Apache-2.0 | Hugging Face (FP8, GGUF, MLX) |
| google/gemma-4-26B-A4B-it (base) | 25,8 B totales / ~4 B activos (MoE) | no disponible | Gemma Terms (no Apache-2.0) | Hugging Face |
| Modelos MoE de ~26 B de otros fabricantes | no disponible | no disponible | variable | no disponible |

La comparativa directa con el modelo base no puede establecerse en términos de rendimiento porque el autor no publica resultados del base en la misma configuración de evaluación. La diferencia principal es la licencia (Apache-2.0 frente a los términos de Gemma) y la intervención de de-refusal/de-slop.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El ajuste de "de-refusal" puede incrementar el riesgo de generar contenido que el modelo base rechazaría por políticas de seguridad; debe evaluarse en el contexto de uso concreto.
- Los resultados en GSM8K (46,4 %) y MMLU-Pro (24,6 %) son notablemente bajos para un modelo de 26 B, lo que sugiere que el ajuste puede haber degradado capacidades de razonamiento general.
- Solo se declaran tres idiomas (en, zh, ru); el rendimiento en castellano no está documentado.
- La longitud de contexto no está especificada; debe consultarse la del modelo base Gemma 4 antes de asumir ventanas largas.
- El tamaño del repo (154,9 GB) indica que contiene múltiples artefactos además del checkpoint FP8; conviene revisar qué ficheros descargar.
- Aunque la licencia es Apache-2.0, el modelo deriva de Gemma 4, cuyos términos originales pueden imponer restricciones adicionales que conviene revisar legalmente antes de uso comercial.
- No hay evidencia de evaluación en tareas multimodales (visión) pese a la naturaleza image-text-to-text heredada.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web: https://tenet-lab.org
- Colección Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Space inspector FP8/Abliteration: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Foundry: https://foundry.tenet-lab.org
