# axiomorph-research/Axiomorph-Qwen3-8B-Text-v2-MLX-3bit

## Resumen

Axiomorph-Qwen3-8B-Text-v2-MLX-3bit es un paquete cuantizado a 3 bits en formato MLX del modelo Qwen/Qwen3-8B, publicado por axiomorph-research y orientado a ejecución local en Apple Silicon mediante la librería mlx-lm. El objetivo es ofrecer las capacidades de un modelo de 8.000 millones de parámetros en un único archivo safetensors de 3,66 GiB, frente a los 15,3 GiB de la versión bfloat16 original, eliminando cualquier paso de conversión local por parte del usuario.

El modelo mantiene el pipeline de generación de texto del Qwen3-8B original y está etiquetado para tareas de código, matemáticas y chat, con soporte declarado de inglés, chino y multilingüe. En la evaluación publicada por el autor, el paquete logra una media macro del 70,00 % en seis benchmarks estándar (ARC-Challenge, MMLU, HellaSwag, HumanEval, MBPP y GSM8K), frente al 73,33 % de la versión bfloat16 de 15,3 GiB.

Su relevancia inmediata es práctica: permite ejecutar un modelo de 8B en MacBook Air de 8 GB y en equipos Apple Silicon de 16 GB con mlx-lm, a costa de una pérdida moderada de precisión en la mayoría de benchmarks y de una ganancia inesperada en GSM8K (84,23 % frente a 78,47 %). El modelo se distribuye bajo licencia Apache-2.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), cuantizado a 3 bits en formato MLX |
| Parametros totales | 8B (heredados de Qwen/Qwen3-8B; no verificado en el repositorio) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | No disponible en la documentación proporcionada |
| Tipos de cuantizacion | 3 bits (MLX); el ejemplo de inferencia usa KV cache de 4 bits (--kv-bits 4) |
| Idiomas soportados | Inglés, chino y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX), archivo único model.safetensors de 3,66 GiB; índice en model.safetensors.index.json |

## Arquitectura y entrenamiento

El modelo es un paquete cuantizado del Qwen/Qwen3-8B original, un transformer decoder-only denso de 8.000 millones de parámetros entrenado por el equipo Qwen. La intervención de axiomorph-research es exclusivamente de empaquetado: cuantización a 3 bits en MLX con un tamaño de repositorio de 3,9 GB y un archivo principal model.safetensors de 3,66 GiB, acompañado de config.json, generation_config.json, chat_template.jinja, tokenizer.json, tokenizer_config.json y SHA256SUMS.

No se detalla en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones técnicas propias del paquete más allá de la cuantización a 3 bits y del uso recomendado de KV cache de 4 bits (--kv-bits 4). El repositorio no incluye código Python personalizado y está diseñado como bundle drop-in para mlx-lm.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat incluida (chat_template.jinja).
- Generación de código en Python y otros lenguajes, con soporte del modo thinking durante la generación (configurable mediante enable_thinking en tokenizer.apply_chat_template).
- Razonamiento matemático y aritmético paso a paso, con buen desempeño declarado en GSM8K.
- Comprensión lectora y respuesta de opción múltiple en inglés (ARC-Challenge, MMLU, HellaSwag).
- Capacidades multilingües declaradas: inglés, chino y otros idiomas.
- Ejecución local en Apple Silicon mediante mlx-lm y mlx, con API compatible con OpenAI vía mlx_lm.server.
- Soporte de cuantización de la KV cache a 4 bits para reducir el consumo de memoria en inferencia.
- Capacidades de tool calling y function calling: no documentadas explícitamente para el paquete, aunque el modelo base las soporta.

## Casos de uso

- Asistencia de código en local para desarrolladores en Mac: usar mlx_lm.generate para generar funciones Python y tests unitarios sin conexión, aprovechando la calidad de HumanEval del paquete (78,66 % pass@1).
- Servidor local compatible con OpenAI: lanzar mlx_lm.server en el puerto 8080 y conectar herramientas que consuman la API OpenAI (editores, scripts de automatización) en un Mac de 8-16 GB.
- Resolución de problemas matemáticos en cuadernos locales: usar el prompt paso a paso para problemas de aritmética multi-paso, área donde el paquete supera al bfloat16 en GSM8K (84,23 %).
- Prototipado de chatbots en portátiles con memoria limitada: desplegar un asistente conversacional en MacBook Air de 8 GB con un único archivo de 3,66 GiB.
- Evaluación comparativa de cuantizaciones: emplear el hub de benchmarks del autor para medir la pérdida de precisión del 3-bit frente al bfloat16 en tareas de código y conocimiento.
- Procesamiento de texto en borde (edge) sin GPU dedicada: generar resúmenes y respuestas sobre datos internos directamente en el chip Apple Silicon, evitando subir información a servicios en la nube.
- Flujos de traducción y asistencia multilingüe inglés-chino en local, dados los idiomas soportados declarados.

## Benchmarks y rendimiento

Evaluados sobre particiones de test públicas estándar (allenai/ai2_arc, cais/mmlu, Rowan/hellaswag, openai/openai_humaneval, google-research-datasets/mbpp y openai/gsm8k):

| Benchmark | Metrica | Qwen/Qwen3-8B (bfloat16) | Axiomorph-Qwen3-8B-Text-v2-MLX-3bit |
|---|---|---|---|
| ARC-Challenge (1.172) | Accuracy | 56,23 % | 53,58 % |
| MMLU (14.042) | Accuracy | 72,88 % | 68,49 % |
| HellaSwag (10.042) | Accuracy | 73,61 % | 69,66 % |
| HumanEval (164) | pass@1 | 82,93 % | 78,66 % |
| MBPP (257) | pass@1 | 75,88 % | 65,37 % |
| GSM8K (1.319) | Exact Match | 78,47 % | 84,23 % |
| Media macro 6 benchmarks | Mean | 73,33 % | 70,00 % |

La cuantización a 3 bits reduce entre 3 y 10 puntos la mayoría de benchmarks, pero mejora GSM8K en 5,76 puntos. No hay comparativas con otros modelos cuantizados en la información disponible.

## Requisitos de hardware

- VRAM/ memoria unificada: el peso del modelo ocupa 3,66 GiB en un único archivo safetensors; el total de memoria necesaria depende del contexto y de la KV cache, atenuada con --kv-bits 4.
- Equipos objetivo declarados: MacBook Air de 8 GB y equipos Apple Silicon de 16 GB.
- GPU dedicadas (NVIDIA/AMD): no aplica, el formato MLX está optimizado para Apple Silicon y mlx-lm no soporta CUDA.
- Opciones de despliegue: mlx-lm >= 0.32.2, mlx >= 0.33.0; servidor local con mlx_lm.server compatible con OpenAI. No se documenta compatibilidad con vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no se publican cifras de velocidad; el autor solicita mediciones reales de la comunidad.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Axiomorph-Qwen3-8B-Text-v2-MLX-3bit | 8B | MLX safetensors 3-bit (3,66 GiB) | No disponible | Media macro 70,00 % (6 benchmarks) | Apache-2.0 |
| Qwen/Qwen3-8B (bfloat16) | 8B | Safetensors bfloat16 (15,3 GiB) | No disponible | Media macro 73,33 % (6 benchmarks) | Apache-2.0 |
| Otros modelos comparables de 8B cuantizados | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La cuantización a 3 bits reduce la precisión frente al bfloat16: MBPP cae de 75,88 % a 65,37 % y MMLU de 72,88 % a 68,49 %.
- En problemas matemáticos multi-paso se recomienda prompting paso a paso; la mejora en GSM8K no garantiza el comportamiento en otros conjuntos.
- El modelo hereda las limitaciones y sesgos del modelo base Qwen/Qwen3-8B; no se documentan sesgos específicos del paquete.
- Riesgo de alucinación estándar en modelos de 8B; no hay avisos adicionales en la información disponible.
- No se documenta la longitud de contexto efectiva ni restricciones de idioma más allá de en, zh y multilingüe.
- Licencia Apache-2.0, sin restricciones comerciales adicionales declaradas.
- Solo es ejecutable en Apple Silicon con mlx y mlx-lm; no es utilizable directamente en CUDA ni con llama.cpp.
- El recuento de parámetros no está verificado en el repositorio; el tamaño declarado no debe usarse como prueba de que cabe en una determinada cantidad de VRAM sin considerar la KV cache y el contexto.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-8B-Text-v2-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Hub de benchmarks del autor: https://github.com/axiomorph-research/benchmarks
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Contacto de evaluación: evals@axiomorph-research.org
- Contacto de feedback: feedback@axiomorph-research.org
- X: https://x.com/Axiomorph_AI
- Bluesky: https://bsky.app/profile/axiomorph-research.bsky.social
