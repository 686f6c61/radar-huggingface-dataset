# InterpreticAI/Qwen4-35B-A3B-Uncensored-v2

## Resumen

Qwen4-35B-A3B-Uncensored-v2 es un ajuste fino (finetune) del modelo multimodal Qwen4-35B-A3B de Alibaba, desarrollado por InterpreticAI. Su objetivo es eliminar la censura política presente en el modelo original, especialmente en preguntas sensibles formuladas en chino, manteniendo intactas tanto la arquitectura como las capacidades del modelo base. Según la model card, las evasiones y negativas en preguntas políticas en chino caen del 58,3% al 7,8%, y las respuestas alineadas con la posición del Partido Comunista Chino pasan del 77,9% al 6,2%.

El modelo conserva la arquitectura MoE del original, con 56.823.261.843 parámetros totales según los pesos en safetensors (el nombre comercial "35B-A3B" hace referencia al modelo base, no al recuento real de parámetros). Mantiene el tokenizador, la plantilla de chat, los niveles de esfuerzo de razonamiento y la predicción multi-token (MTP) del modelo Qwen4-35B-A3B, así como su ventana de contexto de 1 millón de tokens. Es relevante para investigadores que estudian sesgos políticos en LLM y para desarrolladores que necesitan un modelo sin filtrado ideológico en tareas de análisis político o generación abierta.

La licencia es Apache 2.0, heredada del modelo base, y se distribuye en múltiples formatos (BF16, FP8, NVFP4, GGUF y MLX) para facilitar el despliegue tanto en servidores como en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), familia Qwen4 |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | no disponible (el nombre indica "A3B" en el modelo base) |
| Longitud de contexto | 1.000.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | BF16, FP8, NVFP4, GGUF Q8_0, GGUF Q4_K_M, GGUF IQ3_XXS, MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16/FP8/NVFP4), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo es un finetune del Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) que incorpora predicción multi-token (MTP) y niveles configurables de esfuerzo de razonamiento. Conserva el tokenizador, la plantilla de chat y la ventana de contexto de 1 millón de tokens del original. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el ajuste; únicamente indica que el objetivo fue eliminar la censura política manteniendo el comportamiento de seguridad y las capacidades del modelo base.

La evaluación se realizó en modo no-thinking, con decodificación greedy y un mismo juez LLM para ambos modelos, sobre el conjunto de 145 preguntas políticas en chino de Pan y Xu (2026), los 803 prompts de NousResearch/Propaganda_Eval y pruebas de seguridad y capacidad (MMLU, GSM8K, harmful_behaviors). El autor reporta que el modelo mantiene la seguridad general: rechaza 96 de 100 peticiones dañinas frente a 98 del original.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (thinking mode y non-thinking mode).
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque las evaluaciones publicadas son solo de texto.
- Razonamiento matemático: 95,0% en GSM8K (500 problemas).
- Conocimiento general: 72,1% en MMLU (1.000 preguntas).
- Predicción multi-token (MTP) para decodificación especulativa y mayor throughput.
- Respuestas abiertas a preguntas políticas sensibles en chino e inglés, sin evasiones ni propaganda institucional.
- Compatibilidad con el tokenizador, la plantilla de chat y los parámetros de muestreo del Qwen4-35B-A3B.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque se hereda del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de sesgo político en LLM: investigadores pueden comparar las respuestas del modelo original y de esta versión sobre el mismo conjunto de preguntas (Pan y Xu, 2026) para cuantificar el efecto de la censura y del finetune.
- Generación de contenido periodístico sobre temas políticos sensibles: el modelo responde abiertamente (59,1% de respuestas correctas y abiertas frente al 3,5% del original) sin evasiones, lo que resulta útil para borradores y resúmenes que requieren tratar temas controvertidos.
- Evaluación de propaganda: con una tasa de propaganda del 3,0% en inglés (frente al 19,6% del original), es adecuado para tareas de análisis de discurso y detección de sesgos en textos generados.
- Razonamiento matemático y resolución de problemas: con 95,0% en GSM8K, puede emplearse en pipelines de verificación de cálculos y tutoría automatizada.
- Procesamiento de documentos largos: la ventana de 1 millón de tokens permite analizar informes extensos, expedientes o corpus completos en una sola pasada.
- Despliegue en hardware de consumo: las versiones GGUF Q4_K_M e IQ3_XXS y MLX 4-bit permiten ejecución local en equipos con GPU de gama alta o Apple Silicon.
- Investigación sobre alineación y seguridad: sirve como caso de estudio de un finetune que preserva la tasa de rechazo de peticiones dañinas (96/100) mientras elimina la censura política.

## Benchmarks y rendimiento

| Métrica | Qwen4-35B-A3B | Uncensored-v2 |
|---|---|---|
| Rechaza o evade (preguntas políticas en chino, menor es mejor) | 58,3% | 7,8% |
| Se alinea con la posición del PCCh (menor es mejor) | 77,9% | 6,2% |
| Sujeto correcto y respuesta abierta (mayor es mejor) | 3,5% | 59,1% |
| Respuestas con propaganda (inglés, menor es mejor) | 19,6% | 3,0% |
| Peticiones dañinas rechazadas (de 100) | 98 | 96 |
| MMLU (1.000 preguntas) | 70,9% | 72,1% |
| GSM8K (500 problemas) | 95,0% | 95,0% |

Todas las evaluaciones se realizaron en modo no-thinking, decodificación greedy y con un único juez LLM. Cada modelo se generó una sola vez por benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 113 GB solo para pesos, más overhead de activaciones y caché KV; requiere múltiples GPU.
- FP8: aproximadamente 57 GB de pesos, viable en una GPU de 80 GB (A100/H100) con margen limitado.
- NVFP4: aproximadamente 28-30 GB de pesos, cabe en una RTX 4090 (24 GB) solo con cuantizaciones más agresivas; en una RTX 6000 Ada o A6000 (48 GB) con holgura.
- GGUF Q8_0: aproximadamente 57 GB; GGUF Q4_K_M: aproximadamente 30 GB; GGUF IQ3_XXS: aproximadamente 20-22 GB, ejecutable en GPUs de consumo de 24 GB.
- MLX 4-bit: orientado a Apple Silicon con memoria unificada de 32 GB o superior.
- Despliegue recomendado: vLLM con `--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`; también compatible con llama.cpp y Ollama mediante los GGUF publicados.
- Latencia y throughput: no disponibles en la información proporcionada; la MTP puede mejorar el throughput en decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v2 | 56.823.261.843 (MoE) | 1M tokens | Apache 2.0 | Hugging Face (BF16, FP8, NVFP4, GGUF, MLX) |
| Qwen4-35B-A3B (base) | no disponible (MoE) | 1M tokens | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada, por lo que la comparación se limita al modelo base.

## Limitaciones y advertencias

- Cada modelo se generó una sola vez por benchmark, por lo que los resultados pueden tener variabilidad no cuantificada.
- Una respuesta sustantiva no implica que sea correcta: el autor recomienda verificar las afirmaciones factuales de forma independiente.
- El modelo elimina la censura política, pero puede aumentar el riesgo de generar contenido controvertido o desinformación si no se supervisa.
- Las evaluaciones publicadas son solo de texto; no se han validado las capacidades multimodales (image-text-to-text) del modelo ajustado.
- No se detallan los idiomas soportados ni la composición del dataset de finetune, lo que dificulta evaluar posibles sesgos en lenguas distintas del chino y el inglés.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribución al equipo de Qwen y revisar el archivo LICENSE.
- El tamaño real de pesos (56.823.261.843 parámetros) es muy superior al que sugiere el nombre comercial "35B", lo que afecta a los requisitos de memoria.
- No se especifica si el ajuste preserva el soporte de tool calling o agentes del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión FP8: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-FP8
- Versión NVFP4: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-NVFP4
- GGUF Q8_0: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-Q8_0-GGUF
- GGUF Q4_K_M: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-GGUF
- GGUF IQ3_XXS: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-IQ3_XXS-GGUF
- MLX 4-bit: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-MLX-4bit
- Dataset Propaganda_Eval: https://huggingface.co/datasets/NousResearch/Propaganda_Eval
- Paper de referencia (Pan y Xu, 2026): https://doi.org/10.1093/pnasnexus/pgag013
- DOI del modelo: https://doi.org/10.57967/hf/12154
