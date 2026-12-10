# dogukanvzr/Mergen-TR-Qwen3.5-9B

## Resumen

Mergen-TR-Qwen3.5-9B es un modelo de lenguaje de 9.409.813.744 parámetros (aproximadamente 9B) especializado en turco, desarrollado por el usuario dogukanvzr a partir del modelo base Qwen/Qwen3.5-9B mediante post-entrenamiento sobre un corpus turco curado. Su objetivo es reforzar el razonamiento matemático, la cadena de pensamiento y la generación en turco, preservando el conocimiento del modelo base. Incorpora un modo híbrido de razonamiento (thinking) que puede activarse o desactivarse en tiempo de inferencia.

El modelo resulta relevante porque, según la model card, alcanza 74,3 en el benchmark público Turkish-MMLU y 84,4 en el benchmark académico TurkishMMLU con cadena de pensamiento, situándose en la banda de precisión de modelos de 27B a 70B pese a tener solo 9B. Está publicado bajo licencia Apache-2.0, lo que facilita su uso comercial, y es compatible con transformers y vLLM.

La ficha se basa exclusivamente en la información de la model card y de los metadatos de Hugging Face. La model card advierte de que los pesos fueron resubidos el 2026-12-10 con nombres de tensores corregidos; la revisión anterior (7bfb8dd) tenía el modelo de lenguaje bajo un prefijo triplemente anidado y el vision tower bajo una ruta incorrecta, lo que hacía que transformers inicializara los pesos aleatoriamente y que vLLM rechazara la carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5-9B (arquitectura qwen3_5); incluye vision tower según los nombres de tensores corregidos |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servicio con vLLM usa --max-model-len 16384 y la evaluación usa hasta 16384 tokens de generación |
| Tipos de cuantizacion | no disponible (la model card solo menciona bf16 para evaluación y servicio) |
| Idiomas soportados | turco (tr); el modelo base Qwen3.5-9B probablemente soporta más idiomas, pero la model card solo declara turco |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-9B, un transformer de aproximadamente 9B parámetros. Los metadatos y los nombres de tensores corregidos indican la presencia de un vision tower (image-text-to-text), aunque la model card no detalla sus capacidades de visión. El modelo incorpora un modo de razonamiento híbrido (thinking) que se controla con el parámetro enable_thinking en la plantilla de chat, y utiliza etiquetas think para delimitar la cadena de razonamiento.

El post-entrenamiento se realizó sobre un corpus turco curado orientado a reforzar razonamiento matemático, cadena de pensamiento y generación en turco. La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La evaluación se realizó con thinking activado, decodificación greedy (do_sample=False, repetition_penalty=1.05) y presupuestos de generación de 8192 tokens para Turkish-MMLU y 16384 para TurkishMMLU y GSM8K-TR, con un parser de respuestas consciente de las etiquetas think en tres capas. Según la model card, aproximadamente el 17% de las generaciones en Turkish-MMLU y el 25% en el benchmark académico superan los 4096 tokens.

## Capacidades

- Generación de texto en turco con calidad reforzada respecto al modelo base.
- Razonamiento matemático y resolución de problemas de primaria (GSM8K-TR).
- Cadena de pensamiento (chain-of-thought) con modo thinking híbrido activable o desactivable.
- Razonamiento académico en materias de ciencias y humanidades (matemáticas, física, geografía, química).
- Conversación multi-turno mediante plantilla de chat.
- Capacidad de visión según los metadatos (image-text-to-text) y la presencia de vision tower, aunque no se detalla en la model card.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo se declara turco; no se detallan otros idiomas.

## Casos de uso

- Razonamiento matemático en turco: el modelo puede resolver problemas de matemáticas de primaria y secundaria con cadena de pensamiento activada, adecuado por su puntuación de 87,5 en GSM8K-TR y su entrenamiento específico en razonamiento matemático.
- Tutoría académica en turco: puede explicar conceptos de física, química, geografía y matemáticas con razonamiento paso a paso, gracias a su rendimiento en el currículo científico y humanístico del benchmark TurkishMMLU.
- Generación de contenido en turco: redacción de textos, resúmenes y respuestas conversacionales con calidad superior a la del modelo base, adecuado para aplicaciones de atención al cliente y asistentes en turco.
- Evaluación de conocimiento en turco: puede utilizarse como modelo de referencia para responder preguntas de opción múltiple en turco, con un protocolo de evaluación reproducible documentado en la model card.
- Investigación en modelos pequeños especializados: sirve como caso de estudio de post-entrenamiento eficiente, ya que un modelo de 9B alcanza la banda de precisión de modelos de 27B a 70B en benchmarks turcos.
- Despliegue en producción con vLLM: la model card proporciona un comando de servicio con vLLM y dtype bfloat16, adecuado para servir el modelo con contexto de hasta 16384 tokens.
- Procesamiento de imágenes y texto: si se confirma la funcionalidad del vision tower, podría emplearse en tareas de image-text-to-text, aunque la model card no detalla esta capacidad.

## Benchmarks y rendimiento

| Benchmark | Puntuación publicada | Puntuación re-medida (revisión corregida) | Comparación |
|---|---:|---:|---|
| Turkish-MMLU (6.200 preguntas) | 74,3 | 75,5 | Por encima de Llama 3.1 70B (70,4), Qwen3 14B (71,7) y Gemma 2 27B (72,1); a la altura de Gemma 3 27B (75,1) |
| TurkishMMLU (Yüksel et al. 2024), CoT | 84,4 | 85,1 | Por encima de Claude 3 Opus (81,8) y GPT-4 Turbo (79,2) según el paper original |
| GSM8K-TR | 87,5 | 86,3 | +1,2 sobre el modelo base (según la model card) |

La model card advierte de que las filas de comparación no comparten el mismo harness: las puntuaciones de competidores en Turkish-MMLU proceden del leaderboard oficial (mayoritariamente Q4 GGUF) y las de modelos cerrados en TurkishMMLU proceden de la tabla CoT del paper original. Los datos de evaluación usan thinking activado, decodificación greedy y presupuestos de generación de 8192 a 16384 tokens. La muestra de Turkish-MMLU es estratificada por sección con n=1.895; TurkishMMLU usa el conjunto completo de 900 preguntas; GSM8K-TR usa n=256. Precisión bf16.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18,8 GB solo para pesos (9.409.813.744 parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomienda al menos 24 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: aproximadamente 9,4 GB para pesos; en 4 bits, aproximadamente 4,7 GB para pesos, aunque la model card no documenta cuantizaciones oficiales.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) para servicio en bf16 con contexto largo; RTX 4090 (24 GB) para inferencia en bf16 con contexto limitado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con contexto moderado; en GPUs de 16 GB requeriría cuantización, no documentada por el autor.
- Opciones de despliegue: transformers (AutoModelForCausalLM y AutoModelForImageTextToText) y vLLM (vllm serve con --dtype bfloat16 --max-model-len 16384). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Turkish-MMLU | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Mergen-TR-Qwen3.5-9B | 9,4B | no disponible | 74,3 (75,5 re-medido) | Apache-2.0 | Hugging Face |
| Llama 3.1 70B | 70B | no disponible | 70,4 | Llama 3.1 Community License | Hugging Face |
| Qwen3 14B | 14B | no disponible | 71,7 | Apache-2.0 | Hugging Face |
| Gemma 2 27B | 27B | no disponible | 72,1 | Gemma Terms of Use | Hugging Face |
| Gemma 3 27B | 27B | no disponible | 75,1 | Gemma Terms of Use | Hugging Face |

Los datos de comparación proceden del leaderboard oficial de Turkish-MMLU citado en la model card y no comparten el mismo harness de evaluación. No se dispone de datos de contexto para los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- La evaluación se realizó con un protocolo específico (thinking activado, greedy, presupuestos de 8192 a 16384 tokens); otros harnesses pueden arrojar puntuaciones inferiores, especialmente si no manejan las etiquetas think.
- Las comparaciones con otros modelos no comparten harness: los competidores en Turkish-MMLU usan mayoritariamente Q4 GGUF y el protocolo del leaderboard, y los modelos cerrados en TurkishMMLU usan la tabla CoT del paper original.
- La revisión anterior de los pesos (7bfb8dd) tenía nombres de tensores incorrectos que provocaban inicialización aleatoria en transformers y rechazo de carga en vLLM; debe usarse la revisión corregida.
- El punto más débil según la model card es lengua y literatura turcas, identificado como objetivo de trabajo futuro.
- Solo se declara soporte de turco; el rendimiento en otros idiomas no está documentado.
- No se documentan sesgos conocidos, riesgo de alucinación ni restricciones adicionales de licencia más allá de Apache-2.0.
- No se especifican datos de entrenamiento (tokens, composición, RLHF/DPO), lo que limita la reproducibilidad del post-entrenamiento.
- La capacidad de visión no está detallada en la model card pese a la presencia de vision tower en los tensores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dogukanvzr/Mergen-TR-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper de TurkishMMLU (Yüksel et al. 2024): https://arxiv.org/abs/2407.12402
- Revisión anterior de los pesos: revisión 7bfb8dd del repositorio en Hugging Face
