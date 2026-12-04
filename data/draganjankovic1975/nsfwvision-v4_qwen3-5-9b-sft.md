# draganjankovic1975/nsfwvision-v4_qwen3.5-9b-sft

## Resumen

nsfwvision-v4_qwen3.5-9b-sft es un ajuste fino (SFT) del modelo multimodal Qwen3.5-9B-Base, desarrollado por el usuario draganjankovic1975 como re-subida del trabajo original de GitMylo. El modelo está especializado en visión y generación de texto a partir de imágenes, con un enfoque declarado en contenido NSFW, aunque el autor original advierte que la calidad no es alta debido a limitaciones de su dataset de entrenamiento. Se distribuye bajo licencia Apache 2.0 y en formato safetensors para transformers.

El modelo base, Qwen3.5-9B, es un modelo de lenguaje causal con codificador de visión que emplea una arquitectura híbrida de Gated Delta Networks (atención lineal) combinada con atención con compuertas, además de un diseño Mixture-of-Experts disperso. Cuenta con 9.653 millones de parámetros totales, una dimensión oculta de 4096, 32 capas y una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.010.000.

La relevancia de esta ficha radica en documentar un caso de fine-tuning comunitario sobre una arquitectura multimodal reciente, útil para quienes evalúan modelos especializados en clasificación y descripción de imágenes con contenido sensible, así como para entender las capacidades heredadas del Qwen3.5-9B base en tareas de razonamiento, código y agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrida Gated DeltaNet + Gated Attention, con FFN y diseño MoE disperso |
| Parametros totales | 9.653.104.368 (9,65 B) |
| Parametros activos | no disponible (el modelo base declara MoE disperso, pero no se especifica el número de parámetros activos) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible en la información proporcionada (existe una versión GGUF publicada por el autor original) |
| Idiomas soportados | no disponible para el fine-tune; el modelo base Qwen3.5 declara 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); existe variante GGUF en el repositorio del autor original |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B: un transformer causal con codificador de visión y fusión temprana de tokens multimodales. La columna vertebral combina 32 capas organizadas en un patrón de 8 bloques, cada uno con 3 capas de Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) seguidas de 1 capa de Gated Attention (16 cabezas para Q, 4 para KV, dimensión de cabeza 256, RoPE de dimensión 64). La FFN tiene dimensión intermedia de 12288 y el embedding de tokens es de 248.320 (con padding). El modelo base fue entrenado con Multi-Token Prediction (MTP) en varios pasos y emplea un esquema MoE disperso para inferencia de alto rendimiento.

El fine-tune nsfwvision-v4 se realizó mediante SFT sobre el modelo base, partiendo de una variante "uncensored" (Qwen3.5-9B-Uncensored-HauhauCS-Aggressive) y re-fusionando los pesos para conservar únicamente los nuevos pesos de visión. El autor original no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; únicamente indica que su dataset "no es muy bueno". No se dispone de información sobre innovaciones técnicas adicionales introducidas en el fine-tune.

## Capacidades

- Generación de texto y razonamiento multimodal: el modelo puede procesar imágenes y texto combinados (pipeline image-text-to-text) y generar descripciones o respuestas.
- Comprensión visual: codificador de visión heredado del Qwen3.5-9B base, orientado a tareas de entendimiento de imágenes.
- Especialización en contenido NSFW: el fine-tune está orientado a la clasificación y descripción de imágenes con contenido sensible, según el nombre y la model card.
- Razonamiento, código y matemáticas: capacidades heredadas del modelo base Qwen3.5-9B, aunque el fine-tune puede degradarlas al estar especializado en visión NSFW.
- Soporte de tool calling / function calling: no documentado en la información disponible para el fine-tune; el modelo base Qwen3.5 lo soporta según su model card.
- Soporte de agentes y razonamiento multi-paso: no documentado para el fine-tune; el modelo base declara entrenamiento RL en entornos multi-agente.
- Capacidades multilingües: el modelo base declara 201 idiomas; el fine-tune no especifica idiomas.
- Modo thinking: no documentado en la información disponible.

## Casos de uso

- Moderación de contenido visual: el modelo puede clasificar y describir imágenes con contenido sensible para pipelines de moderación, aprovechando su especialización NSFW y su ventana de contexto de 262.144 tokens para procesar lotes de descripciones.
- Etiquetado automático de datasets de imágenes: útil para anotar grandes colecciones de imágenes con descripciones textuales, aunque la calidad limitada del dataset de entrenamiento exige validación humana.
- Investigación en seguridad de modelos multimodales: permite estudiar el comportamiento de un fine-tune NSFW sobre una arquitectura reciente, comparando con el modelo base.
- Generación de descripciones para accesibilidad: el modelo puede describir imágenes para sistemas de lectura de pantalla, con la cautela de que el fine-tune está sesgado hacia contenido NSFW.
- Filtrado previo en plataformas de contenido generado por usuarios: integrado en un pipeline de subida de imágenes para marcar contenido que requiera revisión manual.
- Evaluación comparativa de fine-tunes comunitarios: sirve como caso de estudio para medir la degradación de capacidades generales (razonamiento, código) tras un SFT especializado.
- Prototipado de asistentes visuales con contexto largo: la ventana de 262.144 tokens permite incluir múltiples imágenes y descripciones en una sola conversación, aunque el fine-tune no está optimizado para diálogo general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos del fine-tune nsfwvision-v4 en la información disponible. El modelo base Qwen3.5-9B reporta los siguientes resultados en su model card (no aplicables directamente al fine-tune):

| Benchmark | Qwen3.5-9B | Qwen3.5-4B | GPT-OSS-20B | Qwen3-30BA3B-Thinking-2507 |
|---|---|---|---|---|
| MMLU-Pro | 82,5 | 79,1 | 74,8 | 80,9 |

No se dispone de datos de MMLU, HumanEval, GSM8K ni otros benchmarks para el modelo ajustado. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 9,65 B parámetros. En precisión completa (FP16/BF16) requiere aproximadamente 19,3 GB de VRAM (tamaño del repo safetensors). En cuantización de 8 bits, unos 10 GB; en 4 bits, unos 5-6 GB (estimación orientativa, no confirmada en la información).
- GPU recomendadas: A100 (40/80 GB), H100, L40S para FP16; RTX 4090 (24 GB) para FP16 ajustado o cuantización 8 bits; RTX 3090/4080 (16-24 GB) para cuantización 8 bits.
- ¿Cabe en consumer GPU? Sí, en GPUs de 24 GB (RTX 4090, 3090) con cuantización 8 bits o en GPUs de 12-16 GB con cuantización 4 bits (estimación).
- Opciones de despliegue: transformers (formato nativo), vLLM, SGLang, KTransformers (según la model card del base); existe una versión GGUF del autor original para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| nsfwvision-v4_qwen3.5-9b-sft | 9,65 B | 262.144 (ext. 1.010.000) | Apache 2.0 | Visión + NSFW (SFT) | Hugging Face |
| Qwen3.5-9B-Base | 9 B | 262.144 (ext. 1.010.000) | Apache 2.0 | Multimodal general | Hugging Face |
| Qwen3.5-4B | 4 B | no disponible | Apache 2.0 | Multimodal general | Hugging Face |
| GitMylo/nsfwvision-v4_qwen3.5-9b-sft (original) | 9,65 B | 262.144 | Apache 2.0 | Visión + NSFW (SFT) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Calidad limitada: el propio autor original advierte que su dataset "no es muy bueno" y que no se debe esperar la máxima calidad.
- Sesgo hacia contenido NSFW: el fine-tune está especializado en contenido sensible, lo que puede degradar su comportamiento en tareas generales y producir salidas inapropiadas en contextos no previstos.
- Riesgo de alucinación: como todo modelo generativo, puede describir imágenes de forma incorrecta o inventar detalles, especialmente con un dataset de entrenamiento limitado.
- Idiomas no documentados: no se especifican los idiomas soportados por el fine-tune; el modelo base declara 201, pero el SFT puede haber reducido la cobertura.
- Licencia Apache 2.0: permite uso comercial, pero el contenido NSFW puede estar sujeto a restricciones legales y de plataforma según la jurisdicción.
- Re-subida sin garantías: el repositorio es una re-subida de un tercero; el mantenimiento y la trazabilidad dependen del autor original.
- Contexto largo no verificado en el fine-tune: aunque el base soporta 262.144 tokens, no se ha confirmado que el SFT conserve esa capacidad.
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento del fine-tune frente al base.

## Enlaces

- Hugging Face (re-subida): https://huggingface.co/draganjankovic1975/nsfwvision-v4_qwen3.5-9b-sft
- Repositorio original: https://huggingface.co/GitMylo/nsfwvision-v4_qwen3.5-9b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Variante uncensored de partida: https://huggingface.co/GitMylo/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-safetensors
- GGUF del autor original: https://huggingface.co/GitMylo/nsfwvision-v4_qwen3.5-9b-gguf
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Qwen Chat: https://chat.qwen.ai
