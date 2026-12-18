# mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3

## Resumen

Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3 es un ajuste fino del modelo MoE Qwen/Qwen4-35B-A3B publicado por el usuario mr-andrey-isachenko bajo el proyecto Tenet. Su objetivo es eliminar comportamientos de rechazo (de-refusal) y de "slop" (verbosidad y relleno en las respuestas) mediante la herramienta Lancet y un proceso final de GRPO con compuertas, sin degradar el razonamiento como ocurre con la ablación ingenua de pesos.

El modelo se distribuye como checkpoint completo en safetensors BF16, sin código personalizado ni `trust_remote_code`, y es compatible directamente con vLLM, proveedores de OpenRouter, GGUF y MLX. Los metadatos del Hub indican 56.823.261.843 parámetros de pesos completos y un repositorio de 113,7 GB, coherente con un MoE de gran tamaño en BF16. La longitud de contexto y los parámetros activos no están disponibles en la información proporcionada.

Su relevancia radica en combinar un modelo base MoE agéntico con tool calling, decodificación especulativa (MTP) y modo de pensamiento, orientado a casos de uso de agentes, programación y conversación multilingüe (inglés, chino y ruso).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (tag `qwen4_moe`), con MTP para decodificación especulativa |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (tag `fp8`), GGUF (ladder CKA-GGUF y LoRA GGUF nativo de 281 KB), MLX; BF16 en el checkpoint principal |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint BF16 completo), GGUF, LoRA GGUF |

## Arquitectura y entrenamiento

El modelo parte del MoE Qwen/Qwen4-35B-A3B y aplica un ajuste fino en dos fases: primero una edición quirúrgica de pesos con el motor Lancet para eliminar rechazos y relleno, y después un GRPO con compuertas (gated unslop GRPO) como fase final. El autor lo presenta como una alternativa a la ablación ingenua, que suele dañar el razonamiento. Se mencionan además tres conjuntos de datos propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR.

La arquitectura conserva las capacidades del base: MoE con decodificación especulativa mediante MTP, soporte de tool use y modo agéntico, y pipeline image-text-to-text según los tags. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni detalles de RLHF/DPO.

## Capacidades

- Generación de texto conversacional en inglés, chino y ruso.
- Razonamiento matemático y de conocimiento general (resultados en MATH-500, GSM8K, GPQA Diamond y MMLU-Pro).
- Programación y tareas de SQL (dataset Tenet-Incident-SQL-RLVR).
- Tool calling y function calling, con tags explícitos de `tool-use` y `agentic`.
- Razonamiento multi-paso orientado a agentes.
- Modo de pensamiento (etiquetas think) y decodificación especulativa MTP.
- Capacidades de imagen-texto según el tag `image-text-to-text`.
- Comportamiento de-refusal y de-slop para reducir rechazos innecesarios y respuestas vacías.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno en inglés, chino y ruso con un comportamiento de-refusal que evita rechazos innecesarios ante consultas legítimas; la longitud de contexto exacta no está disponible, por lo que conviene validar el límite en producción.
- Generación de código en producción: el soporte de tool calling y modo agéntico permite integrarlo en pipelines de CI/CD para revisión de código, generación de parches y ejecución de herramientas.
- Agentes autónomos multi-paso: los tags `agentic` y `mtp` lo hacen adecuado para bucles de razonamiento con llamadas a herramientas y decodificación especulativa que reduce latencia.
- Análisis de incidentes y consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere uso en diagnóstico de incidentes y generación de consultas SQL sobre bases de datos operativas.
- Asistencia matemática y científica: con 86,8 % en MATH-500 y 69,7 % en GPQA Diamond, es viable para tutoría y resolución de problemas técnicos.
- Evaluación de instrucciones y formato: el 85,0 % de precisión estricta a nivel de instrucción en IFEval lo hace útil para tareas que exigen seguir formatos estrictos.
- Despliegue en entornos con cuantización: la disponibilidad de FP8, GGUF y MLX permite ejecutarlo en infraestructura con VRAM limitada o en Mac.

## Benchmarks y rendimiento

Datos declarados por el autor (Tenet OpenEvals sobre vLLM, no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,785582 |
| IFEval | Instruction-level Strict Accuracy | 0,85012 |
| MATH-500 | Accuracy | 0,868 |
| GSM8K | Strict Match | 0,854435 |
| GSM8K | Accuracy | 0,949204 |
| GSM8K | Flexible Extract | 0,949204 |
| GPQA Diamond | Accuracy / Zero-shot | 0,69697 |
| MMLU-Pro | Accuracy | 0,764881 |

No se han publicado resultados comparativos con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 56,8 mil millones de parámetros en BF16 el checkpoint completo ronda los 113 GB, por lo que la inferencia en BF16 requiere múltiples GPU o una GPU de gran memoria.
- Opciones de cuantización: FP8, GGUF (ladder CKA-GGUF) y MLX, que reducen sustancialmente los requisitos.
- GPU recomendadas: no especificadas por el autor; por tamaño, se orienta a A100/H100 o configuraciones multi-GPU para BF16, y a consumer GPU solo con cuantización.
- Despliegue: vLLM, proveedores de OpenRouter, GGUF y MLX; sin `trust_remote_code` ni código personalizado.
- Latencia y throughput: no disponibles; se menciona decodificación especulativa MTP como mecanismo de aceleración.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos alternativos en la información proporcionada. Como referencia estructural, el modelo base es Qwen/Qwen4-35B-A3B, del que este es un ajuste fino; no se han publicado métricas de otros modelos comparables en la ficha.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados (`verified: false`).
- La ablación de rechazos puede incrementar el riesgo de respuestas inapropiadas o de alucinación en dominios sensibles; conviene aplicar filtros y políticas de contenido en producción.
- Idiomas soportados limitados a inglés, chino y ruso; el español no figura entre los idiomas declarados.
- Longitud de contexto y parámetros activos no disponibles, lo que dificulta planificar cargas de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero deben revisarse las obligaciones de atribución y las condiciones del modelo base.
- El repositorio de 113,7 GB exige infraestructura de almacenamiento y ancho de banda considerables.
- El proyecto incluye un paquete comercial ("AppSec Pro Pack") y enlaces a versiones v4 más recientes; verificar la versión recomendada antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- Colección Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Space de auditoría FP8 y abliteración: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Foundry: https://foundry.tenet-lab.org
- Versión v4 GGUF: https://huggingface.co/tenet-lab/Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF
