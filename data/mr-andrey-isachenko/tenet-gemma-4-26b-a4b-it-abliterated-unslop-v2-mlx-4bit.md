# mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit

## Resumen

Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit es una conversión a 4 bits en formato MLX de Tenet-26B-A4B-Gemma4-Unslop-v2, un ajuste fino del modelo google/gemma-4-26B-A4B-it realizado por mr-andrey-isachenko mediante su motor Lancet, orientado a eliminar rechazos y "slop" (respuestas genéricas o de relleno) del modelo base. El modelo conserva la arquitectura MoE del Gemma 4 original, con 26B parámetros totales y ~4B activos por token, y añade capacidad de visión (pipeline image-text-to-text).

La conversión se ha realizado con la receta Strata-MLX de precisión mixta, en lugar de un `mlx_lm.convert` uniforme a 4 bits, y está pensada para ejecutarse de forma nativa en Apple Silicon mediante `mlx`, `mlx-lm` y `mlx-vlm`, con integración en LM Studio. El repositorio ocupa 17,2 GB e incluye pesos en safetensors.

Es relevante para desarrolladores que trabajan en Mac con chip Apple y necesitan un modelo multimodal MoE de gran tamaño con comportamiento conversacional más directo, licencia Apache-2.0 y soporte multilingüe en inglés, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), basada en google/gemma-4-26B-A4B-it |
| Parametros totales | 26B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | ~4B (A4B, según el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (receta Strata-MLX de precisión mixta) |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer con arquitectura MoE de 26B parámetros totales y aproximadamente 4B activos por token, con capacidad multimodal de imagen y texto. Sobre esa base, el autor aplica el ajuste Tenet-26B-A4B-Gemma4-Unslop-v2, descrito como un fine-tune quirúrgico de "de-refusal / de-slop" mediante el motor Lancet, orientado a reducir rechazos innecesarios y respuestas de relleno.

Los datasets declarados en la model card son mr-andrey-isachenko/Tenet-Contrast-TriAnchor, mr-andrey-isachenko/Tenet-Unslop-Arena-Bench y mr-andrey-isachenko/Tenet-Incident-SQL-RLVR, lo que sugiere datos de contraste, evaluación de estilo conversacional y refuerzo con verificación (RLVR) sobre dominios SQL/incidentes. No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. La cuantización a 4 bits se realiza con la receta Strata-MLX de precisión mixta, que asigna bits de forma no uniforme según la sensibilidad de cada capa.

## Capacidades

- Generación de texto conversacional en inglés, chino y ruso.
- Razonamiento y matemáticas (evaluado en MATH-500 y GSM8K).
- Capacidad de visión: pipeline image-text-to-text, con soporte de entrada de imágenes y texto.
- Comportamiento "unslop": respuestas más directas y con menos relleno genérico que el modelo base.
- Reducción de rechazos ("abliterated") en consultas legítimas que el modelo base podría declinar.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modelo está etiquetado como conversacional.
- Capacidad de etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac con Apple Silicon: el modelo se ejecuta nativamente con `mlx-lm` y `mlx-vlm`, aprovechando la arquitectura MoE (4B activos) para mantener latencia baja en un portátil o Mac Studio con memoria unificada.
- Análisis de imágenes con descripción textual: al ser image-text-to-text, puede recibir capturas, diagramas o documentos escaneados y generar resúmenes o respuestas en inglés, chino o ruso.
- Atención al cliente multilingüe: el soporte de en, zh y ru permite atender consultas en esos tres idiomas con un único modelo desplegado en local, sin depender de APIs externas.
- Generación de código y consultas SQL en pipelines de datos: el dataset Tenet-Incident-SQL-RLVR sugiere especialización en tareas SQL e incidentes; puede usarse para redactar consultas, diagnosticar errores o generar scripts en un entorno controlado.
- Prototipado rápido en LM Studio: el modelo está etiquetado para LM Studio y Apple Silicon, lo que facilita pruebas de prompting y evaluación de comportamiento conversacional sin infraestructura de GPU.
- Investigación sobre alineación y rechazos: al ser un fine-tune "abliterated / unslop", es útil para estudiar cómo cambia el comportamiento de rechazo y el estilo de respuesta respecto al Gemma 4 base, comparando con los benchmarks publicados.
- Evaluación de cuantización mixta: la receta Strata-MLX permite comparar la calidad de una cuantización 4-bit no uniforme frente a una cuantización uniforme en tareas de instrucciones (IFEval) y matemáticas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados), fuente "Tenet OpenEvals (vLLM)":

| Benchmark | Metrica | Valor |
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

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 17,2 GB en 4 bits; en memoria unificada de Apple Silicon se recomienda al menos 24 GB para dejar margen al contexto y a la carga del modelo.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada; el modelo está etiquetado para Apple Silicon y LM Studio. No está pensado para GPUs NVIDIA con CUDA, ya que los pesos son MLX.
- Cabe en consumer GPU: sí, en Mac con 24 GB o más de memoria unificada; no es un formato para GPUs NVIDIA de consumo.
- Opciones de despliegue: `mlx`, `mlx-lm`, `mlx-vlm` y LM Studio. No se indica soporte para vLLM, llama.cpp, Ollama o TGI en este repositorio (los benchmarks se declaran ejecutados con vLLM, pero los pesos publicados son MLX 4-bit).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit | 26B totales / ~4B activos | no disponible | apache-2.0 | MLX safetensors 4-bit | Fine-tune unslop/abliterated de Gemma 4, multimodal, solo Apple Silicon |
| google/gemma-4-26B-A4B-it | 26B totales / ~4B activos | no disponible | no disponible en la información | safetensors | Modelo base oficial; comportamiento estándar de rechazo y estilo |
| Tenet-26B-A4B-Gemma4-Unslop-v2 | 26B totales / ~4B activos | no disponible | no disponible en la información | no disponible | Versión sin cuantizar de la que deriva este repositorio |
| Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF | 14B (según nombre) | no disponible | apache-2.0 | GGUF (~9,66 GiB) | Alternativa más pequeña del mismo autor, en GGUF |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados; además se ejecutaron con vLLM, no con el runtime MLX que usa este repositorio, por lo que el rendimiento real en Apple Silicon puede diferir.
- El ajuste "abliterated / unslop" reduce rechazos de forma deliberada, lo que puede aumentar el riesgo de respuestas inapropiadas o de contenido que el modelo base habría filtrado.
- Riesgo de alucinación inherente a modelos de 26B con 4B activos; los resultados de GSM8K (46%) y MMLU-Pro (24,6%) son bajos y deben tenerse en cuenta en tareas de razonamiento complejo.
- Idiomas soportados limitados a inglés, chino y ruso; no se declara soporte de español.
- La cuantización a 4 bits introduce pérdida de precisión adicional respecto al modelo sin cuantizar.
- Los pesos son exclusivamente MLX: no son directamente utilizables en vLLM, llama.cpp u Ollama sin conversión.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base google/gemma-4-26B-A4B-it, cuyo término de licencia no se detalla en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Versión sin cuantizar: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI: https://pypi.org/project/tenet-lab/
- Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Colección HF Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
