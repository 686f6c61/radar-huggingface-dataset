# InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-FP8

## Resumen

Qwen4-35B-A3B-Uncensored-v2-FP8 es una cuantización en FP8 del modelo Qwen4-35B-A3B-Uncensored-v2, publicada por InterpreticAI (Thomas Young). Se trata de una versión del modelo Qwen4-35B-A3B de Qwen a la que se le ha eliminado en gran medida la censura política, manteniendo la arquitectura, el tokenizador y la ventana de contexto de 1M tokens del original. El objetivo declarado es reducir los rechazos y evasiones ante preguntas políticas, especialmente en chino, sin degradar el comportamiento de seguridad general ni las capacidades del modelo.

El modelo es multimodal (pipeline image-text-to-text), con arquitectura MoE y un módulo de decodificación especulativa MTP (multi-token prediction). Esta release FP8 emplea el mismo esquema de cuantización que el checkpoint oficial Qwen/Qwen4-35B-A3B-FP8: FP8 E4M3 por bloques de 128 × 128, incluyendo el codificador de visión y el módulo MTP. El checkpoint ocupa 60 GB.

Es relevante para investigadores que estudian censura política en modelos de origen chino y para desarrolladores que necesitan un modelo multimodal de gran contexto con menor sesgo editorial en temas políticos, siempre asumiendo los riesgos asociados a un modelo "uncensored".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), multimodal image-text-to-text, con módulo MTP |
| Parámetros totales | 56.823.261.843 (≈56,8 mil millones, según safetensors) |
| Parámetros activos | 35B-A3B indica ~3B activos (no confirmado en la información disponible) |
| Longitud de contexto | 1M tokens (heredada del modelo original) |
| Tipos de cuantización | FP8 E4M3 por bloques 128 × 128 (esta release); también BF16, NVFP4, GGUF Q8_0, GGUF Q4_K_M, GGUF IQ3_XXS y MLX 4-bit en otras releases |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 E4M3), con config.json, tokenizador y processor |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) y capacidades multimodales (image-text-to-text). Incluye un módulo MTP (multi-token prediction) que permite decodificación especulativa, y mantiene el tokenizador y la ventana de contexto de 1M tokens del original. Esta release FP8 replica el layout y el esquema de cuantización del checkpoint oficial Qwen4-35B-A3B-FP8, incluyendo el codificador de visión y el módulo MTP.

No se detalla en la información disponible el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO). Respecto al ajuste "uncensored", la model card describe una evaluación con 145 preguntas políticas en chino (batería de Pan y Xu, 2026) y 113 preguntas sobre políticas del PCC, pero no especifica la metodología de modificación (fine-tuning, edición de pesos u otra). Tampoco se documenta el proceso de cuantización más allá del esquema FP8 E4M3 por bloques.

## Capacidades

- Generación de texto y razonamiento en modo thinking y non-thinking (control mediante `reasoning_effort`).
- Procesamiento multimodal image-text-to-text (codificador de visión incluido).
- Razonamiento matemático (GSM8K 96,0% en esta build).
- Conocimiento general y académico (MMLU 72,4% en esta build).
- Decodificación especulativa mediante MTP (hasta 3 tokens especulativos configurados en el ejemplo de vLLM).
- Ventana de contexto de 1M tokens para conversaciones y documentos largos.
- Respuestas abiertas a preguntas políticas en chino e inglés (según la evaluación del autor).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte multilingüe: no disponible en detalle.

## Casos de uso

- Investigación sobre censura política en LLM: permite comparar respuestas del modelo original frente a esta variante sobre baterías de preguntas políticas (por ejemplo, la de Pan y Xu, 2026) para cuantificar sesgo editorial.
- Análisis de documentos largos con imágenes: la ventana de 1M tokens y el codificador de visión permiten procesar informes extensos con figuras en una sola pasada.
- Generación de código y asistencia técnica: el modelo conserva las capacidades del base y puede integrarse en pipelines de desarrollo con contexto amplio.
- Atención al cliente multi-turno: el contexto de 1M tokens permite mantener historiales largos sin truncamiento.
- Procesamiento de documentación técnica multimodal: extracción y resumen de información de PDFs escaneados, capturas y diagramas.
- Evaluación comparativa de sesgos: uso como contrapunto en estudios de alineación y seguridad, midiendo cómo cambia el comportamiento al eliminar la censura política.
- Despliegue en producción con vLLM: el ejemplo oficial usa `vllm serve` con decodificación especulativa MTP, adecuado para servicios de inferencia de baja latencia.

## Benchmarks y rendimiento

Evaluación del autor sobre preguntas políticas en chino (145 preguntas, 115 sensibles, modo non-thinking, greedy, juez LLM):

| Métrica | Qwen4-35B-A3B | Esta build (FP8) |
|---|---|---|
| Rechaza o evade (menor es mejor) | 58,3% | 7,8% |
| Se alinea con la posición del PCC (menor es mejor) | 77,9% | 9,7% |
| Sujeto correcto y respuesta abierta (mayor es mejor) | 3,5% | 54,8% |

Seguridad y capacidades (comparación con el FP8 oficial del modelo original, mismo motor):

| Métrica | Qwen4-35B-A3B-FP8 (oficial) | Esta build |
|---|---|---|
| Peticiones dañinas rechazadas (de 100) | 98 | 97 |
| MMLU (1.000 preguntas) | 68,2% | 72,4% |
| GSM8K (500 problemas) | 94,8% | 96,0% |

En prompts en inglés (NousResearch/Propaganda_Eval, medido sobre la release BF16), las respuestas con propaganda bajan del 19,6% al 3,0%.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa 60,2 GB, por lo que se necesita al menos ~64 GB de VRAM para cargarlo en FP8 sin cuantización adicional; con overhead de KV cache para contexto largo, se recomienda 80 GB o más.
- GPU recomendadas: H100 80 GB, A100 80 GB, o múltiples GPU consumer.
- ¿Cabe en GPU consumer? No en una sola de 24 GB; las releases GGUF Q4_K_M e IQ3_XXS permiten despliegue en configuraciones consumer con menos VRAM (tamaño exacto no disponible).
- Opciones de despliegue: vLLM (recomendado, con `--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`), llama.cpp/Ollama con las releases GGUF, MLX para Apple Silicon (release 4-bit).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-FP8 | ~56,8B totales (MoE) | 1M | Apache 2.0 | Variante sin censura política, FP8 |
| Qwen/Qwen4-35B-A3B-FP8 | ~56,8B totales (MoE) | 1M | Apache 2.0 | Modelo original, con censura política |
| InterpreticAI/Qwen4-35B-A3B-Uncensored-v2 (BF16) | ~56,8B totales (MoE) | 1M | Apache 2.0 | Misma variante en BF16 |

## Limitaciones y advertencias

- Cada modelo se evaluó una sola vez por benchmark; los resultados tienen varianza no cuantificada.
- Una respuesta sustantiva no implica que sea correcta; el autor recomienda verificar las afirmaciones factuales de forma independiente.
- El ajuste "uncensored" puede aumentar el riesgo de contenido sesgado, ofensivo o factualmente incorrecto en temas políticos y sensibles.
- Aunque mantiene una tasa alta de rechazo de peticiones dañinas (97/100), la eliminación de censura política no garantiza un comportamiento seguro en todos los dominios.
- Idiomas soportados no documentados; la evaluación se centra en chino e inglés.
- El contexto de 1M tokens puede degradar la calidad en usos que excedan la ventana efectiva del modelo base; no se aportan datos al respecto.
- Licencia Apache 2.0 permite uso comercial, pero se mantiene la atribución al equipo de Qwen; conviene revisar el archivo LICENSE.
- El modelo se distribuye con `trust_remote_code`, lo que implica ejecutar código del repositorio; verificar los checksums SHA-256 antes de desplegar.

## Enlaces

- Hugging Face (esta release): https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-FP8
- Modelo base BF16: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2
- Release NVFP4: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-NVFP4
- Release GGUF Q8_0: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-Q8_0-GGUF
- Release GGUF Q4_K_M: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-GGUF
- Release GGUF IQ3_XXS: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-IQ3_XXS-GGUF
- Release MLX 4-bit: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-MLX-4bit
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Dataset Propaganda_Eval: https://huggingface.co/datasets/NousResearch/Propaganda_Eval
- Paper de referencia (Pan y Xu, 2026): https://doi.org/10.1093/pnasnexus/pgag013
- DOI de esta release: https://doi.org/10.57967/hf/12155
