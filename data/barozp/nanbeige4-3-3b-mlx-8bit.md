# barozp/Nanbeige4.3-3B-MLX-8bit

## Resumen

Nanbeige4.3-3B-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo Nanbeige4.3-3B, desarrollado originalmente por Nanbeige. El autor de esta conversión es barozp, que la publica como un repack sin pérdida ("lossless repack") del checkpoint oficial INT8 de Nanbeige, preservando los pesos resultantes de QAD (quantization-aware distillation) y Online RL-QAT (quantization-aware training con refuerzo). El resultado es un modelo de aproximadamente 4,17 mil millones de parámetros en safetensors, con un tamaño de repositorio de 4,5 GB.

El modelo base Nanbeige4.3-3B emplea una arquitectura transformer con "looped transformer" (num_loops=2), según indica la model card al referirse al soporte nativo en mlx-lm. Esta conversión está pensada para ejecutarse en hardware Apple Silicon mediante MLX, y su relevancia radica en que ofrece una alternativa de 8 bits que mantiene la calidad del checkpoint QAT original (con perplejidad en WikiText-2 incluso inferior a la referencia BF16) a un tamaño aproximadamente la mitad del modelo en BF16.

La licencia es Apache 2.0, los idiomas soportados son inglés y chino, y el pipeline es text-generation con orientación conversacional. No se dispone de información sobre el proceso de entrenamiento original, datos de entrenamiento ni benchmarks de tareas en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con looped transformer (num_loops=2), según referencia de la model card al soporte en mlx-lm |
| Parametros totales | 4.169.800.704 (dato real de safetensors) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit affine mixta: 143 capas lineales a 8-bit (group_size=128), 12 proyecciones sensibles en BF16, embed_tokens y lm_head a 8-bit (group_size=64) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX affine) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B utiliza una arquitectura transformer con mecanismo de "looped transformer" con num_loops=2, lo que implica que ciertas capas se reutilizan dos veces en el cómputo. Esta conversión concreta no entrena el modelo desde cero: parte del checkpoint oficial Nanbeige/Nanbeige4.3-3B-INT8, que incorpora QAD (quantization-aware distillation) y Online RL-QAT, y lo reempaqueta sin pérdida en formato MLX affine. Las 143 capas lineales se convierten desde INT8 por canal a 8-bit affine con group_size=128 mediante la transformación q_u8 = q_int8 + 128 y bias = -128 * scale, mientras que 12 proyecciones sensibles (layers.0.{q,k,v,o,down}, layers.1.{q,k,v,down}, layers.5.{o,down}) se mantienen en BF16.

Además, embed_tokens y lm_head se cuantizan a 8-bit affine con group_size=64, lo que reduce el tamaño del checkpoint en 0,89 GiB (de 5,095 a 4,204 GiB) y, según la model card, mejora la perplejidad en WikiText-2 de 43,87 a 43,73. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo original.

## Capacidades

- Generación de texto conversacional en inglés y chino, según los idiomas declarados en la model card.
- Razonamiento y respuesta a preguntas, ejemplificado en la model card con la consulta "Which number is bigger, 9.11 or 9.8?".
- Ejecución local en Apple Silicon mediante MLX y mlx-lm.
- Soporte de cuantización mixta que preserva la calidad del checkpoint QAT original.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo puede ejecutarse con mlx-lm en equipos Apple, aprovechando el formato MLX affine y el tamaño de 4,204 GiB para caber en memoria unificada de 8 GB o superior.
- Asistente conversacional en inglés y chino: adecuado para aplicaciones de chat multi-turno en estos dos idiomas, dado el pipeline text-generation y la orientación conversacional declarada.
- Prototipado rápido en investigación: permite comparar el comportamiento de un modelo QAT de 8 bits frente a la referencia BF16 con una diferencia de perplejidad medida de -1,2793 en WikiText-2.
- Evaluación de técnicas de cuantización: sirve como caso de estudio de repack sin pérdida de INT8 por canal a affine 8-bit en MLX, con métricas de KLD y PPL publicadas.
- Despliegue con requisitos de memoria reducidos: al ocupar aproximadamente la mitad que el modelo BF16 (4,204 GiB frente a 7,767 GiB), encaja en entornos con VRAM o memoria unificada limitada.
- Generación de texto en pipelines de CI o scripts de línea de comandos mediante `mlx_lm.generate`, útil para pruebas automatizadas de calidad de cuantización.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos sobre WikiText-2 test (32 × 512 = 16.352 tokens evaluados) con mlx 0.32.5 y mlx-lm en Colab A100 CUDA:

| Modelo | Tamano (GiB) | KLD vs BF16 (↓) | WikiText-2 PPL (↓) | ΔPPL vs BF16 |
|---|---:|---:|---:|---:|
| Nanbeige/Nanbeige4.3-3B (BF16 ref) | 7,767 | 0,000000 | 45,0083 | 0,0000 |
| barozp/Nanbeige4.3-3B-MLX-8bit (este QAT repack) | 4,204 | 0,024389 | 43,7290 | -1,2793 |
| niteg/Nanbeige4.3-3B-oQ8e (8,50 bpw PTQ) | 4,126 | 0,008921 | 45,0984 | +0,0901 |
| Kagandi/Nanbeige4.3-3B-oQ8 (8,50 bpw PTQ) | 4,126 | 0,013985 | 44,7958 | -0,2125 |
| barozp/Nanbeige4.3-3B-MLX-4bit (este QAT repack) | 2,965 | 0,086482 | 43,1866 | -1,8217 |
| Kagandi/Nanbeige4.3-3B-oQ4 (4,80 bpw PTQ) | 2,330 | 0,299643 | 51,8823 | +6,8740 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,2 GiB para los pesos en 8 bits; se recomienda al menos 6-8 GB de memoria unificada o VRAM para margen de contexto y activaciones.
- GPU recomendadas: la model card menciona ejecución en Colab A100 CUDA para la evaluación de calidad, pero el formato MLX está orientado a Apple Silicon (M1, M2, M3, M4 y superiores).
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada de 8 GB o más; no está pensado para GPU NVIDIA de consumo por el formato MLX.
- Opciones de despliegue: mlx-lm con soporte nativo de looped transformer `nanbeige` (num_loops=2), instalable desde el repositorio git de ml-explore/mlx-lm.
- Latencia y throughput: no disponibles; la model card indica explícitamente que no se midieron velocidad ni memoria en un Mac.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano (GiB) | WikiText-2 PPL | KLD vs BF16 | Licencia | Formato |
|---|---:|---:|---:|---:|---|---|
| barozp/Nanbeige4.3-3B-MLX-8bit | 4,17 B | 4,204 | 43,7290 | 0,024389 | Apache 2.0 | MLX safetensors 8-bit |
| niteg/Nanbeige4.3-3B-oQ8e | no disponible | 4,126 | 45,0984 | 0,008921 | no disponible | PTQ 8,50 bpw |
| Kagandi/Nanbeige4.3-3B-oQ8 | no disponible | 4,126 | 44,7958 | 0,013985 | no disponible | PTQ 8,50 bpw |
| Nanbeige/Nanbeige4.3-3B (BF16 ref) | no disponible | 7,767 | 45,0083 | 0,000000 | Apache 2.0 | BF16 |

La ventaja de esta conversión frente a las alternativas PTQ es una perplejidad inferior en WikiText-2 (43,73 frente a 45,10 y 44,80) a un tamaño similar, aunque con mayor divergencia KL respecto a BF16 (0,0244 frente a 0,0089 y 0,0140).

## Limitaciones y advertencias

- Solo soporta inglés y chino; no se declaran otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad.
- No se dispone de información sobre sesgos conocidos del modelo base.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en GPU NVIDIA o TPU sin conversión adicional.
- Requiere una versión de mlx-lm con soporte nativo de looped transformer `nanbeige` (num_loops=2); versiones sin ese soporte no cargarán el modelo correctamente.
- La model card no reporta mediciones de velocidad ni memoria en Mac, por lo que el rendimiento real en hardware Apple no está documentado.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y del checkpoint INT8 original antes de uso comercial.
- El modelo tiene 4,17 mil millones de parámetros, por lo que su capacidad de razonamiento y conocimiento es limitada en comparación con modelos de mayor tamaño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/barozp/Nanbeige4.3-3B-MLX-8bit
- Colección del autor: https://huggingface.co/collections/barozp/nanbeige43-3b
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Checkpoint INT8 original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT8
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
