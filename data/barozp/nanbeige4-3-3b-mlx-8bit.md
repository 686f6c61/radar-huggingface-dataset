# barozp/Nanbeige4.3-3B-MLX-8bit

## Resumen

Nanbeige4.3-3B-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo Nanbeige4.3-3B, desarrollado originalmente por Nanbeige. El autor de esta conversión es el usuario barozp, que parte directamente del checkpoint oficial QAD (quantization-aware distillation) + Online RL-QAT de Nanbeige en INT8, en lugar de recuantizar desde BF16. El resultado es un checkpoint de 4,204 GiB que preserva los pesos entrenados con QAT, con una perplejidad en WikiText-2 de 43,73 frente a los 45,01 del modelo BF16 de referencia.

El modelo base es un transformer con arquitectura "looped" (num_loops=2), es decir, con capas reutilizadas en dos pasadas, lo que explica que tenga 4.169.800.704 parámetros totales pese a denominarse "3B". Está orientado a generación de texto y conversación en inglés y chino, con licencia Apache 2.0.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de conversión (repack sin pérdida de pesos INT8 a affine de MLX) que evita la degradación típica de la cuantización post-entrenamiento; por otro, ofrece un punto de entrada práctico para ejecutar el modelo en hardware Apple Silicon mediante mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer, num_loops=2), capas lineales cuantizadas en formato MLX affine |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine mixta: 143 capas lineales a group_size=128; embed_tokens y lm_head a group_size=64; 12 proyecciones sensibles en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), tamano del repo 4,5 GB |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con bucles: las capas se recorren dos veces (num_loops=2), lo que incrementa la profundidad efectiva sin duplicar parámetros. Sobre esa base, Nanbeige aplicó QAD (quantization-aware distillation) y Online RL-QAT (quantization-aware training con refuerzo en línea) para producir el checkpoint INT8 oficial, del que deriva esta conversión.

La conversión de barozp no recuantiza desde BF16, sino que reempaqueta los pesos INT8 por canal del checkpoint oficial en el formato affine de MLX de forma matemáticamente equivalente (q_u8 = q_int8 + 128, bias = -128 * scale). Doce proyecciones consideradas sensibles (q, k, v, o, down de las capas 0 y 1, y o, down de la capa 5) se mantienen en BF16 para preservar calidad. Además, embed_tokens y lm_head se cuantizan a group_size=64, lo que reduce el checkpoint en 0,89 GiB y, según el autor, mejora ligeramente la perplejidad en WikiText-2 (de 43,87 a 43,73). No se dispone de información sobre el volumen de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Razonamiento aritmético básico y comparación numérica (el ejemplo de la model card usa la pregunta "¿qué número es mayor, 9.11 o 9.8?").
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Ejecución nativa en MLX sobre Apple Silicon mediante mlx-lm.

## Casos de uso

- Prototipado local en Mac: gracias a sus 4,2 GiB en 8 bits, el modelo se puede cargar en un Mac con 16 GB de memoria unificada usando mlx-lm, lo que permite iterar en desarrollo de prompts y evaluación cualitativa sin GPU dedicada.
- Asistentes conversacionales en inglés y chino: el modelo está entrenado para diálogo y cubre ambos idiomas, adecuado para chatbots de soporte en entornos bilingües.
- Generación de texto en aplicaciones de escritorio: al integrarse con mlx-lm, puede embeberse en herramientas macOS nativas que requieran inferencia local sin conexión.
- Evaluación de técnicas de cuantización: este checkpoint sirve como referencia para comparar QAT frente a PTQ (los resultados de WikiText-2 y KLD de la model card lo demuestran), útil en investigación sobre compresión de modelos.
- Razonamiento numérico y tareas de sentido común simples: el ejemplo de comparación de números sugiere uso en tareas de QA básicas donde no se requiera contexto largo.
- Despliegue en entornos con restricciones de memoria: los 4,2 GiB permiten ejecutar el modelo en dispositivos con 8 GB de RAM unificada, algo inviable con el BF16 de 7,8 GiB.
- Base para fine-tuning ligero en MLX: al estar en formato MLX y con licencia Apache 2.0, puede adaptarse con LoRA en hardware Apple.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas de calidad de cuantización medidas en WikiText-2 (32 × 512 = 16.352 tokens evaluados) con mlx 0.32.5 + mlx-lm sobre Colab A100 CUDA:

| Modelo | Tamano (GiB) | KLD vs BF16 (↓) | WikiText-2 PPL (↓) | ΔPPL vs BF16 |
|---|---:|---:|---:|---:|
| Nanbeige4.3-3B (BF16 ref) | 7,767 | 0,000000 | 45,0083 | 0,0000 |
| barozp/Nanbeige4.3-3B-MLX-8bit | 4,204 | 0,024389 | 43,7290 | -1,2793 |
| niteg/Nanbeige4.3-3B-oQ8e (PTQ 8,50 bpw) | 4,126 | 0,008921 | 45,0984 | +0,0901 |
| Kagandi/Nanbeige4.3-3B-oQ8 (PTQ 8,50 bpw) | 4,126 | 0,013985 | 44,7958 | -0,2125 |
| barozp/Nanbeige4.3-3B-MLX-4bit | 2,965 | 0,086482 | 43,1866 | -1,8217 |
| Kagandi/Nanbeige4.3-3B-oQ4 (PTQ 4,80 bpw) | 2,330 | 0,299643 | 51,8823 | +6,8740 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte que no se midieron velocidad ni memoria en un Mac real; las métricas se obtuvieron en CUDA.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,2 GiB de pesos en 8 bits; se recomienda al menos 8 GB de memoria total para margen de activaciones y KV cache.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con al menos 16 GB de memoria unificada para uso cómodo; en CUDA, una A100 fue suficiente para la evaluación del autor.
- ¿Cabe en GPU de consumo? Sí, en GPUs con 8 GB o más de VRAM si se usa una implementación compatible; el formato MLX está pensado para Apple Silicon, no para CUDA.
- Opciones de despliegue: mlx-lm (requiere soporte nativo de la arquitectura nanbeige con num_loops=2, instalable desde el repositorio git de ml-explore); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible; el autor indica explícitamente que no se midieron velocidad ni memoria en Mac.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| barozp/Nanbeige4.3-3B-MLX-8bit | 4,17 B | no disponible | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| Nanbeige/Nanbeige4.3-3B (BF16) | 4,17 B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Nanbeige/Nanbeige4.3-3B-INT8 | 4,17 B | no disponible | INT8 w8a8 | Apache 2.0 | Hugging Face |
| niteg/Nanbeige4.3-3B-oQ8e | 4,17 B | no disponible | 8,50 bpw PTQ | no disponible | Hugging Face |
| Kagandi/Nanbeige4.3-3B-oQ8 | 4,17 B | no disponible | 8,50 bpw PTQ | no disponible | Hugging Face |

No se dispone de información sobre modelos de otros fabricantes comparables en la misma categoría para esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al estar entrenado principalmente en inglés y chino, puede tener un sesgo cultural y lingüístico hacia esos idiomas.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones específicas de factualidad.
- Limitaciones de contexto: la longitud de contexto no está documentada en la información disponible, lo que impide planificar usos con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del checkpoint INT8 original.
- Caveat de producción: el formato MLX solo es ejecutable en Apple Silicon mediante mlx-lm; no hay soporte documentado para CUDA, vLLM o llama.cpp, lo que limita el despliegue en servidores tradicionales.
- El autor no midió rendimiento real en Mac (velocidad, memoria); las cifras de calidad se obtuvieron en CUDA, por lo que el comportamiento en Apple Silicon puede diferir.
- La arquitectura requiere una versión de mlx-lm con soporte nativo de nanbeige (num_loops=2); versiones estándar pueden no cargar el modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/barozp/Nanbeige4.3-3B-MLX-8bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Checkpoint INT8 oficial: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT8
- Conversión PTQ 8-bit de niteg: https://huggingface.co/niteg/Nanbeige4.3-3B-oQ8e
- Conversión PTQ 8-bit de Kagandi: https://huggingface.co/Kagandi/Nanbeige4.3-3B-oQ8
- Conversión PTQ 4-bit de Kagandi: https://huggingface.co/Kagandi/Nanbeige4.3-3B-oQ4
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
