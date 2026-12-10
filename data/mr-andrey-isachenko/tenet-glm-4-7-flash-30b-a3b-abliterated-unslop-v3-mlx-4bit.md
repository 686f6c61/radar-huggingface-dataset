# mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-MLX-4bit

## Resumen

Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del fine-tune Tenet-30B-A3B-GLM4.7-Unslop-v3, que a su vez parte del modelo zai-org/GLM-4.7-Flash. Lo publica mr-andrey-isachenko, un laboratorio de investigación independiente de una sola persona que opera bajo la marca Tenet. El modelo está pensado para ejecutarse de forma nativa en Apple Silicon mediante las librerías mlx, mlx-lm y mlx-vlm, y también se puede cargar en LM Studio.

La propuesta central es un ajuste quirúrgico de "de-refusal" y "de-slop" (eliminación de rechazos y de respuestas de relleno) aplicado sobre el checkpoint base GLM-4.7-Flash, seguido de una receta de cuantización mixta denominada Strata-MLX en lugar de una conversión uniforme a 4 bits con mlx_lm.convert. La arquitectura subyacente es un transformer de tipo mezcla de expertos (MoE) con 29.943.393.920 parámetros totales y aproximadamente 3.000 millones activos por token, lo que explica el sufijo A3B.

Es relevante ahora porque demuestra un patrón de despliegue local en hardware de consumo Apple: un MoE de casi 30.000 millones de parámetros comprimido a un repositorio de 18,4 GB que cabe en Macs con memoria unificada de gama alta. La licencia Apache-2.0 y el soporte declarado de inglés, chino y ruso lo sitúan como opción para prototipado y automatización de tareas de código y SQL en entornos sin GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag glm4_moe_lite), con decodificación especulativa MTP |
| Parámetros totales | 29.943.393.920 |
| Parámetros activos | aproximadamente 3.000 millones (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits con receta mixta Strata-MLX (routers MoE en BF16/8 bits, resto comprimido); existe escalera GGUF en repositorio aparte |
| Idiomas soportados | inglés, chino, ruso |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash es un transformer de mezcla de expertos con unos 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste de cómputo por paso frente a un modelo denso del mismo tamaño. Incorpora predicción multi-token (MTP) y decodificación especulativa, dos técnicas que aceleran la generación al permitir proponer y verificar varios tokens por iteración. La etiqueta glm4_moe_lite indica una variante ligera de la familia MoE de GLM.

Sobre ese checkpoint, el autor aplica un fine-tune denominado Lancet, descrito como una cirugía de de-refusal y de-slop, entrenado con tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El último sugiere entrenamiento con refuerzo verificable (RLVR) orientado a tareas de SQL sobre incidentes. La conversión a 4 bits usa la receta Strata-MLX, que mantiene en BF16 o 8 bits las partes frágiles del checkpoint (los routers MoE ffn_gate_inp y los expertos compartidos) y solo comprime la capacidad "fría". No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO más allá del RLVR mencionado.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat propia.
- Razonamiento matemático: resuelve problemas de aritmética y matemáticas de competición (GSM8K, MATH-500).
- Generación de código y SQL: la model card incluye ejemplos de tool calls en DuckDB SQL para consultas sobre inicios de sesión fallidos.
- Soporte de tool calling y function calling, orientado a agentes que consultan bases de datos.
- Razonamiento multi-paso y agentes, apoyado en el modo de predicción multi-token y decodificación especulativa.
- Multilingüe en inglés, chino y ruso.
- Capacidad de seguir instrucciones con formato estricto (evaluado en IFEval).
- Ejecución nativa en Apple Silicon vía MLX y en LM Studio.

## Casos de uso

- Generación de SQL en producción: el modelo puede emitir tool calls en DuckDB SQL a partir de lenguaje natural, como consultas de inicios de sesión fallidos, y encaja en pipelines de analítica donde se necesita traducir preguntas a consultas verificables.
- Automatización de respuesta a incidentes: el fine-tune se entrenó con Tenet-Incident-SQL-RLVR, por lo que está orientado a tareas de diagnóstico que combinan razonamiento y consultas a bases de datos de logs.
- Asistente de código en local para desarrolladores con Mac: al ejecutarse con mlx-lm y caber en memoria unificada de gama alta, permite autocompletado y explicación de código sin enviar datos a la nube.
- Atención al cliente automatizada: gestiona conversaciones multi-turno en inglés, chino y ruso, útil para soporte en esas tres lenguas con un único modelo.
- Tutoría de matemáticas: con un 84,99 % de acierto en GSM8K y 72,2 % en MATH-500, sirve para resolver y explicar problemas paso a paso en entornos educativos.
- Prototipado de agentes con herramientas: el soporte de function calling y el modo MTP permiten construir agentes que encadenan llamadas a APIs y consultas a bases de datos con latencia reducida.
- Evaluación de instrucciones estrictas: su 84,29 % en IFEval a nivel de instrucción lo hace adecuado para tareas de extracción y formateo con restricciones de formato.

## Benchmarks y rendimiento

Resultados declarados por el autor, medidos sobre el checkpoint padre en FP8 y reproducidos en la conversión 4 bits dentro del margen de ruido de medición. No están verificados de forma independiente.

| Benchmark | Métrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,77634 |
| IFEval | Instruction-level Strict Accuracy | 0,842926 |
| MATH-500 | Accuracy | 0,722 |
| GSM8K | Strict Match | 0,847612 |
| GSM8K | Accuracy | 0,849886 |
| GPQA Diamond | Accuracy (zero-shot) | 0,313131 |
| MMLU-Pro | Accuracy | 0,583333 |

## Requisitos de hardware

- VRAM o memoria unificada: el repositorio ocupa 18,4 GB, por lo que se necesita al menos esa cantidad de memoria libre; en la práctica, unos 20 GB para margen de contexto y caché.
- Hardware objetivo: Apple Silicon con memoria unificada de gama alta (familias M2 Pro/Max, M3 Pro/Max, M4 Pro/Max con 24 GB o más). El modelo está empaquetado para MLX y no está pensado para GPU NVIDIA de forma nativa.
- GPU de consumo: no cabe en GPUs de consumo con 8-16 GB. Para ese rango el autor remite a modelos más pequeños de su catálogo (Qwen3.6-16B-A3B, Gemma-4-14B-A4B, Gemma-4-E4B, Qwen3.5-4B).
- Despliegue: mlx-lm (CLI y API de Python), mlx-vlm y LM Studio. Para CUDA, Linux o Windows con llama.cpp u Ollama existe una escalera GGUF separada en el repositorio Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-GLM-4.7-Flash-30B-A3B (este) | 29,94 B | ~3 B | no disponible | Apache-2.0 | MLX 4 bits, GGUF aparte |
| zai-org/GLM-4.7-Flash | no disponible | ~3 B | no disponible | no disponible | checkpoint original |
| Tenet-Qwen3.6-16B-A3B | 16 B | ~3 B | no disponible | no disponible | GGUF, 9,7 GiB |
| Tenet-Gemma-4-14B-A4B | 14 B | ~4 B | no disponible | no disponible | GGUF, 9,7 GiB |

La comparativa directa de rendimiento con alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El fine-tune elimina deliberadamente comportamientos de rechazo (de-refusal), lo que puede reducir las salvaguardas del modelo base ante peticiones sensibles; requiere revisión propia antes de exponerlo a usuarios finales.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente; proceden del checkpoint padre en FP8, no de esta conversión concreta.
- GPQA Diamond (0,31) y MMLU-Pro (0,58) indican un conocimiento experto y de razonamiento avanzado limitado; no es adecuado para tareas de alta especialización científica sin verificación.
- Solo cubre inglés, chino y ruso; no hay soporte declarado de castellano.
- La longitud de contexto no está documentada, lo que dificulta dimensionar despliegues con documentos largos.
- Es una conversión MLX: en CUDA, Linux o Windows requiere acudir a la variante GGUF, con posible pérdida de fidelidad respecto a la receta Strata-MLX.
- Proyecto de un solo investigador con 0 likes y 322 descargas: menor garantía de mantenimiento y soporte que un modelo de laboratorio grande.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base GLM-4.7-Flash, cuya licencia no se detalla en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-MLX-4bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Fine-tune padre: https://huggingface.co/mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3
- Variante GGUF: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Organización Tenet: https://huggingface.co/tenet-lab
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- PyPI: https://pypi.org/project/tenet-lab/
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI: https://doi.org/10.5281/zenodo.24845085
