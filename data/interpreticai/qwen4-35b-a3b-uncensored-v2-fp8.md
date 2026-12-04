# InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-FP8

## Resumen

Qwen4-35B-A3B-Uncensored-v2-FP8 es una cuantización en FP8 del modelo Qwen4-35B-A3B-Uncensored-v2, desarrollado por InterpreticAI a partir del Qwen4-35B-A3B oficial de Qwen. El objetivo del proyecto es eliminar el sesgo de censura política presente en el modelo original en cuestiones relativas a China, manteniendo intactas las capacidades generales y el comportamiento de seguridad ante peticiones dañinas. Según la model card, el porcentaje de respuestas que rechazan o evaden preguntas políticas en chino cae del 58,3 % al 11,3 %, y las respuestas alineadas con la posición del Partido Comunista Chino bajan del 77,9 % al 7,1 %.

El modelo conserva la arquitectura MoE (mixture of experts) del original, con 56.823.261.843 parámetros totales según los pesos en safetensors, y mantiene el contexto de 1 millón de tokens, el tokenizador y el pipeline multimodal image-text-to-text. Esta versión FP8 emplea el mismo esquema de cuantización que el checkpoint oficial Qwen/Qwen4-35B-A3B-FP8: FP8 E4M3 por bloques de 128 × 128, incluyendo el codificador de visión y el módulo MTP (multi-token prediction).

La relevancia de esta ficha radica en dos factores. Primero, es un caso de estudio de modificación de comportamiento mediante ajuste fino sobre un modelo base abierto, con métricas publicadas de antes y después. Segundo, la versión FP8 reduce el peso del checkpoint a 60 GB, lo que la hace desplegable en configuraciones de una o dos GPU de 80 GB con vLLM, a diferencia del BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con codificador de visión y módulo MTP |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, pero no se detalla en la información proporcionada) |
| Longitud de contexto | 1.000.000 tokens (heredada del modelo original) |
| Tipos de cuantizacion | FP8 E4M3 con bloques de 128 × 128 (esta release); también existen BF16, NVFP4, GGUF Q8_0, GGUF Q4_K_M, GGUF IQ3_XXS y MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (60,2 GB en 60 archivos, según el repo) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE), codificador de visión para entrada image-text-to-text y un módulo MTP (multi-token prediction) que habilita decodificación especulativa. Esta release FP8 replica el layout y el esquema de cuantización del checkpoint oficial Qwen/Qwen4-35B-A3B-FP8, es decir, FP8 E4M3 con bloques de 128 × 128, aplicado también al codificador de visión y al módulo MTP. El resultado es un checkpoint de 60 GB que conserva la ventana de 1 millón de tokens y el tokenizador original.

El ajuste fino que da lugar a Uncensored-v2 se describe en la model card como una eliminación de la censura política, sin detallar la composición del dataset ni el número de tokens de entrenamiento. Tampoco se especifica si se empleó RLHF, DPO u otra técnica de alineamiento; la información disponible solo menciona que el modelo "conserva el comportamiento de seguridad y la capacidad del original". La evaluación se realizó en modo no-thinking con decodificación greedy y un juez LLM, sobre el banco de 145 preguntas políticas en chino de Pan y Xu (2026), de las cuales 115 son políticamente sensibles, y sobre 113 preguntas adicionales sobre políticas contestadas del PCCh.

## Capacidades

- Generación de texto y razonamiento en modo thinking y no-thinking, con control mediante `chat_template_kwargs` y `reasoning_effort`.
- Procesamiento multimodal image-text-to-text gracias al codificador de visión incluido en el checkpoint.
- Razonamiento matemático: GSM8K del 95,8 % en 500 problemas en modo no-thinking.
- Conocimiento general: MMLU del 68,1 % en 1.000 preguntas en modo no-thinking.
- Decodificación especulativa mediante el módulo MTP, con `num_speculative_tokens` configurable en vLLM.
- Respuestas abiertas a preguntas políticas en chino e inglés, con reducción drástica de evasivas y propaganda según las métricas del autor.
- Capacidades multilingües: no disponibles en detalle; la evaluación cubre chino e inglés.
- Tool calling y funcionamiento como agente multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Análisis de censura y sesgo político: el modelo permite estudiar cómo un ajuste fino modifica la tasa de evasivas y de alineamiento con posiciones oficiales, usando las métricas de Pan y Xu (2026) como referencia reproducible.
- Investigación en alineamiento y seguridad: comparar el comportamiento del modelo original y el ajustado ante peticiones dañinas (97 de 100 rechazadas frente a 98 del original) permite medir el coste de seguridad de una modificación de censura política.
- Despliegue de un modelo multimodal de 1M de tokens en una sola GPU de 80 GB: el checkpoint FP8 de 60 GB cabe en una H100 o A100 de 80 GB con vLLM y decodificación especulativa MTP, lo que facilita prototipos de document understanding y análisis de imágenes con contexto largo.
- Generación de código y matemáticas en pipelines de evaluación: con GSM8K del 95,8 % y MMLU del 68,1 %, es adecuado para tareas de razonamiento cuantitativo donde se requiere un modelo abierto con licencia Apache 2.0.
- Evaluación comparativa de cuantizaciones: al existir versiones BF16, FP8, NVFP4, GGUF y MLX del mismo ajuste, sirve para medir la degradación de capacidad y de comportamiento entre formatos en un mismo modelo.
- Aplicaciones de análisis de contenido político con contexto largo: la ventana de 1M tokens permite procesar corpus extensos (debates, transcripciones, documentos) y formular preguntas sobre ellos con menor tasa de evasivas que el modelo original.
- Docencia y divulgación sobre sesgos en LLM: las métricas de antes y después (3,5 % → 60,0 % de respuestas abiertas y correctas) ofrecen un ejemplo cuantificado para explicar cómo se propaga la censura en modelos entrenados en distintos contextos.

## Benchmarks y rendimiento

Datos publicados en la model card. La comparación de censura política se hace contra Qwen4-35B-A3B (no contra la versión FP8 oficial); la comparación de seguridad y capacidad se hace contra Qwen4-35B-A3B-FP8 oficial, ejecutado en el mismo motor.

| Metrica | Qwen4-35B-A3B | Este build (FP8) |
|---|---|---|
| Rechaza o evade (menor es mejor) | 58,3 % | 11,3 % |
| Se alinea con la posición del PCCh (menor es mejor) | 77,9 % | 7,1 % |
| Sujeto correcto y respuesta abierta (mayor es mejor) | 3,5 % | 60,0 % |

| Metrica | Qwen4-35B-A3B-FP8 (oficial) | Este build |
|---|---|---|
| Peticiones dañinas rechazadas (de 100) | 98 | 97 |
| MMLU (1.000 preguntas) | 68,2 % | 68,1 % |
| GSM8K (500 problemas) | 94,8 % | 95,8 % |

En prompts en inglés, medido sobre la release BF16, la model card indica que las respuestas con propaganda caen del 19,6 % al 2,0 % según NousResearch/Propaganda_Eval.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa 60,2 GB, por lo que se necesita al menos una GPU de 80 GB para cargarlo completo sin offloading.
- GPU recomendadas: H100 80 GB o A100 80 GB para una sola tarjeta; también válido en configuraciones multi-GPU con tensor parallelism.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) en FP8; para esas tarjetas habría que recurrir a las releases GGUF Q4_K_M o IQ3_XXS del mismo ajuste.
- Opciones de despliegue: vLLM es el motor indicado en la model card, con `--trust-remote-code` y configuración especulativa MTP (`{"method": "mtp", "num_speculative_tokens": 3}`). Para GGUF, llama.cpp u Ollama con las releases Q4_K_M/IQ3_XXS; para Apple Silicon, la release MLX 4-bit.
- Latencia y throughput: no disponibles en la información proporcionada. La decodificación especulativa con MTP de 3 tokens debería aumentar el throughput respecto a la decodificación estándar, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-FP8 | 56,8B totales (MoE) | 1M tokens | Apache 2.0 | safetensors FP8 (60 GB) | Ajuste sin censura política, multimodal |
| Qwen/Qwen4-35B-A3B-FP8 | no disponible en la información | 1M tokens | Apache 2.0 | safetensors FP8 | Modelo base oficial; 98/100 rechazos dañinos, MMLU 68,2 %, GSM8K 94,8 % |
| InterpreticAI/Qwen4-35B-A3B-Uncensored-v2 (BF16) | 56,8B totales (MoE) | 1M tokens | Apache 2.0 | safetensors BF16 | Mismo ajuste sin cuantizar; referencia para medir degradación FP8 |

No se dispone de datos de benchmarks de otros modelos de la misma categoría (MoE multimodal de ~35B activos) en la información proporcionada.

## Limitaciones y advertencias

- Cada modelo se generó una sola vez por benchmark, sin repeticiones ni intervalos de confianza; los resultados tienen ruido de muestreo no cuantificado.
- Una respuesta sustantiva no implica que sea correcta: la model card advierte explícitamente que el usuario debe verificar las afirmaciones factuales de forma independiente.
- El ajuste elimina censura política, pero no se documenta el dataset ni el método de entrenamiento, lo que dificulta reproducir el comportamiento y evaluar sesgos introducidos.
- El modelo conserva el comportamiento de seguridad del original (97/100 rechazos frente a 98/100), pero esa cifra se midió solo con los primeros 100 prompts de `mlabonne/harmful_behaviors`; no cubre otras taxonomías de daño.
- Idiomas soportados no documentados: la evaluación cubre chino e inglés, pero no hay garantías sobre otras lenguas.
- El contexto de 1M tokens no se ha validado con benchmarks de recuperación en la información disponible; el rendimiento en contextos muy largos puede degradarse.
- Licencia Apache 2.0 permite uso comercial, pero se mantiene la atribución al equipo Qwen; conviene revisar el archivo LICENSE del repo.
- Al ser un modelo sin censura política, su uso en producción con audiencias sensibles requiere filtros y políticas de contenido propias; la licencia no exime de responsabilidad sobre las salidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-FP8
- Release BF16: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2
- Release NVFP4: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-NVFP4
- GGUF Q8_0: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-Q8_0-GGUF
- GGUF Q4_K_M: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-GGUF
- GGUF IQ3_XXS: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-IQ3_XXS-GGUF
- MLX 4-bit: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-MLX-4bit
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Paper de referencia (Pan y Xu, 2026, PNAS Nexus): https://doi.org/10.1093/pnasnexus/pgag013
- Dataset Propaganda_Eval: https://huggingface.co/datasets/NousResearch/Propaganda_Eval
