# blazkepa/Qwen4-35B-A3B-norev-oQ4e-MTP

## Resumen

Qwen4-35B-A3B-norev-oQ4e-MTP es una modificación de los pesos del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) de la familia Qwen que el autor, blazkepa, distribuye en formato MLX cuantizado a 4 bits (oQ4e) con cabecera MTP (multi-token prediction) para Apple Silicon. El propósito de esta variante no es mejorar la calidad del modelo base, sino reducir la verbosidad de su modo de razonamiento eliminando parcialmente la dirección del flujo residual que dispara las frases de revisión ("Hmm", "Wait", "Actually"): la edición se aplica a 122 módulos con una escala de 0,5.

El modelo resuelve un problema concreto de coste en producción: el exceso de auto-revisión en modelos con modo thinking consume presupuesto de tokens y tiempo de respuesta. Según el autor, la variante reduce las frases de revisión de unas 9 a 2,5 por cada 1.000 tokens y el total de tokens generados en torno a un 25-28 %, manteniendo una puntuación prácticamente idéntica en LiveCodeBench a presupuesto de 64k tokens. La arquitectura subyacente combina atención y capas Gated DeltaNet, con expertos enrutados y compartidos, e incluye un codificador de visión.

Es relevante ahora porque demuestra una técnica de edición de pesos (ortogonalización de una dirección de activación) aplicada a un MoE cuantizado, y porque ofrece una alternativa práctica para Macs con memoria limitada: el autor recomienda sus modelos Flash-Next para equipos de 64 GB o más, y sitúa esta variante como opción para Macs más pequeños o para quienes ya ejecutan Qwen4-35B-A3B. El repo pesa 40,6 GB y el recuento real de parámetros en safetensors es de 56.823.261.843, superior al nominal de 35B por la inclusión de expertos y cabeceras auxiliares.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención y Gated DeltaNet, cabecera MTP y codificador de visión (qwen4_moe) |
| Parámetros totales | 56.823.261.843 (según safetensors); denominación comercial 35B-A3B |
| Parámetros activos | 3B (según la denominación A3B del modelo base) |
| Longitud de contexto | no disponible en la información proporcionada (los benchmarks usan presupuestos de hasta 65.536 tokens) |
| Tipos de cuantización | 4 bits (oQ4e) en la mayor parte de módulos; `down_proj` de expertos enrutados en 8 bits |
| Idiomas soportados | inglés (declarado); el autor reporta pruebas en polaco |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, librería MLX (Apple Silicon) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con capas de atención y Gated DeltaNet, expertos compartidos y enrutados, un codificador de visión y una cabecera MTP para decodificación multi-token. Esta variante no reentrena el modelo: parte de `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` y aplica una edición de pesos. El autor muestreó el razonamiento del modelo base sobre problemas de entrenamiento (no las tareas del benchmark), localizó los puntos donde inicia una revisión ("Hmm", "Wait", "Actually", "Let me double-check") y tomó el estado oculto un token antes, donde se decide la revisión, usando como control inicios de frase sin revisión que siguen el mismo token. La diferencia de medias en la capa 32, promediada sobre los cuatro flujos residuales, define la dirección.

La edición es una ortogonalización de pesos aplicada a media intensidad: W ← W − 0,5 · u uᵀ W en cada módulo que escribe en el flujo residual (proyecciones de salida de atención y Gated DeltaNet, `down_proj` de expertos compartidos y enrutados, proyecciones de valor de n-gramas y embeddings de tokens), y E ← E − 0,5 · E u uᵀ para los embeddings, en total 122 módulos. El `down_proj` de los expertos enrutados se almacena en 8 bits para que la edición no se pierda por redondeo; el resto, incluidos `lm_head`, el codificador de visión y la cabecera MTP, es idéntico byte a byte al modelo base. El autor probó también escala 1,0 (elimina la dirección por completo, con peor resultado: 46 de 100 tareas) y la dirección invertida (55 de 100), concluyendo que 0,5 es el punto útil porque buena parte de la auto-revisión del base es comprobación real.

## Capacidades

- Generación de texto y razonamiento con modo thinking, heredado del modelo base.
- Generación de código y resolución de problemas de programación (evaluado en LiveCodeBench).
- Razonamiento matemático y de conocimiento general (MMLU en inglés y en traducción al polaco).
- Capacidades de visión por la presencia del codificador de visión del modelo base, aunque no se documentan evaluaciones multimodales.
- Decodificación multi-token mediante la cabecera MTP, activada en las pruebas de velocidad.
- Razonamiento multi-paso con presupuestos de tokens configurables (16k, 32k, 64k en las pruebas).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente: el autor advierte que en bucles de agente debe devolverse el thinking previo como `reasoning_content`, porque con historial vacío el modelo tiende a dejar de pensar.
- Multilingüismo limitado: declarado solo inglés; hay pruebas puntuales en polaco.

## Casos de uso

- Generación de código en producción con presupuesto de tokens ajustado: en LiveCodeBench a 16k tokens la variante resuelve 53 de 100 tareas frente a 47 y 44 del base, por lo que encaja en pipelines donde el coste por respuesta está acotado.
- Asistentes de programación en Macs de memoria modesta: al ocupar 40,6 GB en disco y ejecutarse con MLX, es viable en equipos Apple Silicon que no pueden alojar los modelos Flash-Next del mismo autor.
- Reducción de latencia percibida en chat: al escribir un 25-28 % menos de tokens, el tiempo por respuesta baja aunque el throughput en tokens por segundo sea ligeramente inferior (131 frente a 136 tok/s).
- Sustitución directa del modelo base en despliegues existentes: la edición mantiene `lm_head`, visión y MTP idénticos, de modo que puede intercambiarse en instalaciones que ya usan Qwen4-35B-A3B oQ4e.
- Tareas de conocimiento general en inglés: MMLU con 399 preguntas da 324 frente a 330 del base, una diferencia no significativa (p = 0,33), adecuada para clasificación y respuesta factual.
- Procesamiento de texto en polaco: 135 frente a 133 del base en 171 preguntas traducidas, útil para prototipos multilingües aunque el idioma declarado sea solo inglés.
- Investigación sobre control de razonamiento: sirve como caso reproducible de edición de una dirección de activación en un MoE cuantizado, con métricas de divergencia KL frente al modelo BF16.

## Benchmarks y rendimiento

LiveCodeBench, subconjunto fijo de 100 tareas de release_v6 (23 fáciles, 31 medias, 46 difíciles), todas las pruebas deben pasar, thinking activado con temperatura 1,0, top_p 0,95 y top_k 20, dos ejecuciones por modelo. Los números del autor solo son comparables entre sí, no con la tabla oficial.

| Métrica | Base, ejec. 1 / 2 | norev, ejec. 1 / 2 |
|---|---|---|
| LiveCodeBench a 16k | 47 / 44 | 53 / 53 |
| LiveCodeBench a 32k | 54 / 52 | 58 / 57 |
| LiveCodeBench a 64k | 62 / 62 | 60 / 61 |
| Respuestas en el límite de 64k | 16 / 19 | 13 / 12 |
| Tokens generados | 2,06 M / 2,25 M | 1,59 M / 1,52 M |
| Revisiones por 1.000 tokens | 8,8 / 9,1 | 2,5 / 2,5 |

Otras comprobaciones frente al base:

| Métrica | Base | norev |
|---|---|---|
| LiveCodeBench sin thinking (8.192 tokens, temp 0,7) | 37 | 36 (tokens −34 %) |
| MMLU, 399 preguntas en inglés | 330 | 324 (p = 0,33) |
| MMLU traducido al polaco, 171 preguntas | 133 | 135 |
| KL frente al modelo BF16, texto inglés / polaco | 0,049 / 0,065 | 0,050 / 0,068 |
| KL frente al BF16, sus propios razonamientos de código | 0,036 | 0,048 |

Velocidad: 131 tok/s frente a 136 tok/s del base (oMLX 0.8.5, un solo flujo, MTP activado, 768 tokens de código). Por respuesta es más rápido porque genera menos tokens.

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 40,6 GB en disco (35,2 GB el base), por lo que se necesita un Mac con memoria unificada holgada; el autor lo prueba en un MacBook Pro M5 Max de 128 GB.
- GPU recomendadas: Apple Silicon con MLX; el autor lo sitúa para Macs más pequeños que los requeridos por sus modelos Flash-Next (64 GB o más para Brisk-Coder, 128 GB para Brisk).
- GPU consumer: no está pensado para GPUs NVIDIA; el formato es safetensors para MLX, no GGUF.
- Opciones de despliegue: librería MLX y oMLX 0.8.5 (único entorno probado); requiere Trust Remote Code porque el tokenizador y el renderizado de chat ejecutan código Python del repositorio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 131 tok/s en un solo flujo con MTP activado; el tiempo por respuesta baja aproximadamente un 25 % por la menor generación de tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LiveCodeBench 64k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-norev (este) | 56,8B totales, 3B activos | no disponible | 60-61 / 100 | Apache 2.0 | MLX, Apple Silicon |
| Qwen4-35B-A3B oQ4e (base) | 56,8B totales, 3B activos | no disponible | 62 / 100 | Apache 2.0 | MLX, Apple Silicon |
| Qwen3.8-Flash-Next-Brisk-Coder-oQ4e-MTP | no disponible | no disponible | no disponible (el autor lo califica de claramente superior en código) | no disponible | MLX, Macs de 64 GB o más |
| Qwen3.8-Flash-Next-Brisk-oQ4e-MTP | no disponible | no disponible | no disponible (el autor lo califica de aún mejor) | no disponible | MLX, Macs de 128 GB |

## Limitaciones y advertencias

- Un solo benchmark, una sola máquina y dos ejecuciones: la mejora es en tokens y tiempo total, no en tokens por segundo.
- A 64k tokens la variante pierde 1,5 tareas de media frente al base, dentro del ruido (p = 0,81); a 16k gana 7,5 tareas, pero ese presupuesto se eligió después de ver los resultados.
- Ocupa 5,4 GB más que el base por el `down_proj` en 8 bits; tres versiones en 4 bits probadas perdieron unas 6 tareas a 64k con thinking, por lo que no se publicaron.
- El modelo responde sin thinking en tareas fáciles con algo más de frecuencia que el base (16-18 de 100 frente a 11), siempre correctamente.
- En bucles de agente debe reenviarse el thinking previo como `reasoning_content`; con historial vacío tiende a dejar de pensar.
- Solo probado con oMLX; requiere Trust Remote Code, lo que implica ejecutar código Python del repositorio.
- Idioma declarado únicamente inglés; las capacidades multilingües no están garantizadas.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada; la reducción de auto-revisión puede aumentar la confianza en respuestas erróneas, como muestra el experimento con escala 1,0.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo base y sus dependencias deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blazkepa/Qwen4-35B-A3B-norev-oQ4e-MTP
- Modelo base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Flash-Next Brisk-Coder: https://huggingface.co/blazkepa/Qwen3.8-Flash-Next-Brisk-Coder-oQ4e-MTP
- Flash-Next Brisk: https://huggingface.co/blazkepa/Qwen3.8-Flash-Next-Brisk-oQ4e-MTP
- SEAL: Steerable Reasoning Calibration of Large Language Models for Free: https://arxiv.org/abs/2504.07986
- Referencia arXiv citada en los tags: https://arxiv.org/abs/2503.22048
- Referencia arXiv citada en los tags: https://arxiv.org/abs/2406.11717
