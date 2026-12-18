# mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-MLX-4bit

## Resumen

Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Tenet-24B-Mistral3.1-Unslop-v2, un fine-tune de Mistral-Small-3.1-24B-Instruct-2503 desarrollado por el usuario mr-andrey-isachenko. El ajuste se presenta como una "ablación quirúrgica" (de-refusal / de-slop) mediante el motor Lancet, orientada a eliminar rechazos y respuestas vacías típicas de modelos alineados de forma conservadora.

El modelo base, Mistral-Small-3.1-24B-Instruct-2503, es un transformer multimodal (texto e imagen) de Mistral AI con 24 mil millones de parámetros y ventana de contexto de 128 000 tokens. Esta conversión MLX 4-bit está pensada para ejecutarse de forma nativa en Apple Silicon mediante `mlx`, `mlx-lm` y `mlx-vlm`, y también es compatible con LM Studio.

Es relevante porque combina dos cosas poco habituales: una cuantización mixta (receta Strata-MLX en lugar de un `mlx_lm.convert` uniforme) y una evaluación abierta publicada por el autor en el model-index (IFEval, MATH-500, GSM8K, GPQA Diamond, MMLU-Pro). La licencia Apache-2.0 y la disponibilidad pública del repo (16,0 GB) facilitan su uso tanto en investigación como en producción local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Mistral 3, texto + imagen), modelo base Mistral-Small-3.1-24B-Instruct-2503 |
| Parametros totales | 24B (modelo base; recuento no verificado por el autor en esta conversión) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 000 tokens (modelo base Mistral-Small-3.1) |
| Tipos de cuantizacion | 4-bit MLX, receta Strata-MLX de precisión mixta |
| Idiomas soportados | Inglés, chino, ruso (según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), librería `mlx` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Mistral-Small-3.1-24B-Instruct-2503: un transformer decoder-only de 24B parámetros con capacidades de visión (pipeline `image-text-to-text`) y una ventana de contexto de 128 000 tokens. Sobre esa base, el autor aplica un proceso de fine-tuning que describe como "Lancet" (ablación quirúrgica de rechazos y de "slop", es decir, respuestas genéricas o vacías), y posteriormente una cuantización a 4 bits mediante la receta Strata-MLX de precisión mixta, en lugar de la conversión uniforme estándar de `mlx_lm.convert`.

En cuanto a datos de entrenamiento, la model card referencia tres datasets del propio autor: `mr-andrey-isachenko/Tenet-Contrast-TriAnchor`, `mr-andrey-isachenko/Tenet-Unslop-Arena-Bench` y `mr-andrey-isachenko/Tenet-Incident-SQL-RLVR`. No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `conversational`, `text-generation`).
- Comprensión de imágenes y texto (`image-text-to-text`, `vision`), heredada del modelo base Mistral-Small-3.1.
- Razonamiento matemático y resolución de problemas (evaluado en MATH-500 y GSM8K).
- Seguimiento de instrucciones (evaluado en IFEval).
- Capacidades multilingües en inglés, chino y ruso.
- Comportamiento "unslop": el autor indica que el ajuste reduce rechazos y respuestas evasivas, lo que se traduce en respuestas más directas.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni de agentes multi-paso.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo puede ejecutarse de forma nativa con `mlx-lm` o `mlx-vlm` en un Mac con chip M-series, gestionando conversaciones multi-turno con contexto de hasta 128 000 tokens del modelo base.
- Análisis de documentos con imágenes: gracias a la capacidad de visión heredada, puede procesar capturas, diagramas o páginas escaneadas junto con texto, útil para extracción de información en flujos de trabajo locales.
- Generación de respuestas técnicas sin rechazos innecesarios: el ajuste "de-refusal" lo hace adecuado para aplicaciones donde el modelo base tendría a rechazar solicitudes legítimas (por ejemplo, análisis de seguridad o discusión de temas sensibles en contextos profesionales).
- Razonamiento matemático en entornos educativos o de prototipado: con un 89,84 % de precisión en GSM8K, es utilizable para resolver problemas aritméticos y explicar pasos intermedios.
- Evaluación comparativa de técnicas de cuantización: al ser una conversión Strata-MLX 4-bit con benchmarks publicados, sirve como referencia para investigadores que comparan recetas de cuantización en Apple Silicon.
- Prototipado de aplicaciones multimodales en local: al ser compatible con LM Studio y MLX, permite integrar el modelo en aplicaciones de escritorio sin depender de APIs en la nube.
- Investigación sobre alineación y comportamiento de modelos: el modelo y sus datasets asociados (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench) permiten estudiar cómo el fine-tuning afecta a la tasa de rechazo y a la calidad de las respuestas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, fuente: Tenet OpenEvals vLLM):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,757856 |
| IFEval | Instruction-level Strict Accuracy | 0,827338 |
| MATH-500 | Accuracy | 0,512 |
| GSM8K | Strict Match | 0,851403 |
| GSM8K | Accuracy | 0,898408 |
| GSM8K | Flexible Extract | 0,898408 |
| GPQA Diamond | Accuracy | 0,393939 |
| GPQA Diamond | Zero-shot Accuracy | 0,393939 |
| MMLU-Pro | Accuracy | 0,634921 |

No se han publicado en la información disponible resultados comparativos frente a modelos similares ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 16,0 GB, lo que da una referencia del tamaño de los pesos en disco.
- GPU recomendadas: no disponibles para esta conversión; al ser MLX, está orientada a Apple Silicon (chips M-series) en lugar de GPU NVIDIA.
- Cabe en consumer GPU: no aplica directamente; en Apple Silicon, el tamaño de 16 GB de pesos sugiere que requiere un Mac con al menos 16 GB de memoria unificada, aunque el dato no está confirmado en la información disponible.
- Opciones de despliegue: `mlx`, `mlx-lm`, `mlx-vlm`, LM Studio (según los tags de la model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-MLX-4bit | 24B (base) | 128 000 | Apache-2.0 | MLX 4-bit | Fine-tune de-refusal/de-slop, orientado a Apple Silicon |
| mistralai/Mistral-Small-3.1-24B-Instruct-2503 | 24B | 128 000 | Apache-2.0 | safetensors | Modelo base oficial de Mistral AI, multimodal |
| Tenet-24B-Mistral3.1-Unslop-v2 | 24B (base) | 128 000 | Apache-2.0 | safetensors | Versión sin cuantizar del mismo fine-tune, citada en la model card |

No se dispone en la información proporcionada de benchmarks del modelo base ni de la versión sin cuantizar para comparar directamente el impacto de la cuantización o del fine-tune.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un fine-tune "de-refusal", puede presentar una menor tendencia a rechazar solicitudes, lo que traslada al usuario la responsabilidad de filtrar usos inapropiados.
- Riesgo de alucinación: inherente a los modelos de 24B; no se han publicado evaluaciones específicas de factualidad en la información disponible.
- Limitaciones de contexto o idioma: los idiomas declarados son inglés, chino y ruso; el rendimiento en castellano no está documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base también es Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- Caveats para producción: los benchmarks están declarados por el autor y marcados como no verificados; la cuantización 4-bit puede degradar ligeramente el rendimiento respecto al modelo sin cuantizar; el soporte de tool calling y agentes no está documentado; el formato MLX limita su despliegue a entornos Apple Silicon o a conversiones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503
- Versión sin cuantizar: https://huggingface.co/mr-andrey-isachenko/Tenet-24B-Mistral3.1-Unslop-v2
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web: https://tenet-lab.org
- Colección HF Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
