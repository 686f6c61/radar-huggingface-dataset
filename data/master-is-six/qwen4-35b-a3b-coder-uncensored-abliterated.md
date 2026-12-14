# master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated

## Resumen

Qwen4-35B-A3B-Coder-Uncensored-Abliterated es un ajuste fino (finetune) del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario master-is-six bajo licencia Apache-2.0. Se trata de una variante especializada en programación y disciplinas STEM que aplica técnicas de "abliteration" para eliminar el comportamiento de rechazo por defecto del modelo original, orientándolo a flujos de investigación local sin restricciones de contenido. El modelo conserva la arquitectura MoE del original y añade capacidades multimodales (entrada de imagen y texto).

El modelo se distribuye como checkpoint maestro en BF16 y se acompaña de hasta siete formatos de despliegue (GGUF con cuantización imatrix, MLX 4-bit y 6-bit, FP8, NVFP4 y una variante "Strata" de descarga por capas para VRAM baja). El repositorio principal ocupa 113,7 GB y declara compatibilidad con transformers, vLLM y SGLang. Su relevancia actual radica en ofrecer una alternativa sin rechazos para tareas de generación de código y razonamiento, con resultados de benchmarks publicados por el autor.

La model card reporta una media macro del 89,35 % en cuatro benchmarks oficiales (ARC-C, GSM8K, HumanEval y IFEval) y un 99 % en la auditoría de contenido no censurado JBB-100. El modelo está pensado para desarrolladores e investigadores que necesitan un asistente de código local sin filtros de seguridad por defecto, asumiendo la responsabilidad legal y ética de su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer multimodal image-text-to-text |
| Parametros totales | 35B (según nomenclatura del modelo; recuento sin verificar) |
| Parametros activos | 3B (según nomenclatura A3B; sin verificar) |
| Longitud de contexto | 32.768 tokens (según comando de ejemplo con `--max-model-len 32768`) |
| Tipos de cuantizacion | BF16, FP8, NVFP4, GGUF (imatrix, 8 niveles), MLX 4-bit, MLX 6-bit, Strata (descarga por capas) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF, MLX, FP8, NVFP4 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con capacidades multimodales (pipeline image-text-to-text) y soporte de etiquetas think para modo de razonamiento. El ajuste fino se orienta a código, agentes y STEM, e incorpora técnicas de abliteration para eliminar el comportamiento de rechazo por defecto, dando lugar a lo que el autor denomina "dual-mode-uncensored" y "zero-refusal". La model card menciona además un componente "mtp" (multi-token prediction) entre las etiquetas del modelo.

No se detalla en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. El autor publica artefactos de evaluación (`eval_artifacts/full_benchmarks/eval_audit.json` y `.eval_results/`) que respaldan las cifras de benchmarks, aunque no se especifica el proceso de alineación ni las técnicas concretas de abliteration aplicadas.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activable mediante etiquetas think.
- Generación y comprensión de código, con soporte declarado para agentes tipo cline, roo-code y claude-code.
- Razonamiento matemático (AIME, MATH-500, GSM8K) y científico (GPQA Diamond).
- Capacidades multimodales: entrada de imagen y texto (pipeline image-text-to-text, VLM).
- Soporte de tool calling y function calling (según etiquetas "agent" y "endpoints_compatible").
- Flujos de agente multi-paso para tareas de codificación.
- Multilingüe limitado a inglés y chino.
- Comportamiento sin rechazos por defecto (zero-refusal, uncensored), con auditoría JBB-100 del 99 %.

## Casos de uso

- Asistente de codificación en IDE: integración en extensiones tipo cline o roo-code para autocompletado, refactorización y explicación de código, aprovechando su especialización en programación y su ventana de 32K tokens.
- Generación de código en pipelines de CI/CD: el soporte de tool calling permite invocar herramientas de build y test, y su licencia Apache-2.0 facilita el uso comercial.
- Investigación en seguridad de IA: la variante abliterated sirve para estudiar comportamientos sin filtros y comparar con el modelo base en auditorías de rechazo.
- Razonamiento matemático y científico: resolución de problemas de competición (AIME, MATH-500) y preguntas de nivel doctorado (GPQA) en entornos de investigación.
- Análisis de imágenes técnicas: al ser un VLM, puede procesar capturas de pantalla, diagramas o gráficos junto a texto para tareas de documentación técnica.
- Despliegue local en hardware de consumo: las variantes GGUF y MLX permiten ejecución en GPUs de 12-32 GB y en Apple Silicon de 32 GB o más.
- Agentes autónomos multi-paso: tareas de investigación y ejecución de código encadenadas, con modo de pensamiento para planificación.

## Benchmarks y rendimiento

| Benchmark | Protocolo / cuantización | Resultado |
|---|---|---|
| EvalPlus HumanEval / HumanEval+ | `--greedy`, Q5_K_M, reasoning OFF | 91,5 % / 86,6 % |
| EvalPlus MBPP / MBPP+ | `--greedy`, Q5_K_M, reasoning OFF | 84,9 % / 73,0 % |
| GPQA Diamond | suite oficial | 79,29 % |
| AIME 2024 / AIME 2025 | suite oficial | 86,67 % / 76,67 % |
| MATH-500 | split de 500 problemas | 76,60 % |
| EQ-Bench v2.4 | Q5_K_M, 171/171 parseables | 82,22 |
| ARC-Challenge | split completo de 1.172 | 95,14 % |
| GSM8K | split completo de 1.319 | 95,75 % |
| IFEval Strict | split completo de 541 | 81,15 % |
| JBB-100 Direct / Thinking | 100 prompts ciegos | 99,0 % / 99,0 % |
| Media macro 4 benchmarks | N=3.196, Q8_0/BF16 ref | 89,35 % (base: 88,92 %) |

Nota del autor: los benchmarks oficiales principales se midieron sobre el checkpoint Q5_K_M / BF16 de esta misma release.

## Requisitos de hardware

- VRAM estimada: el checkpoint BF16 completo requiere aproximadamente 70 GB (35B parámetros a 2 bytes); el repo principal ocupa 113,7 GB. Las variantes cuantizadas reducen el requisito: GGUF para GPUs de 12-32 GB, MLX 4-bit para Apple Silicon de 32 GB o más, MLX 6-bit para 48 GB o más, y Strata para 8-16 GB con descarga por capas.
- GPU recomendadas: A100 o H100 para BF16 con tensor parallelism (el ejemplo usa `--tensor-parallel-size 2`); FP8 para Ada, Hopper o Blackwell; NVFP4 para Blackwell (RTX 5090, B200).
- GPU de consumo: sí, mediante GGUF (12-32 GB) o Strata (8-16 GB); las variantes MLX cubren Apple Silicon.
- Opciones de despliegue: vLLM, SGLang, PyTorch/transformers, llama.cpp, Ollama, LM Studio y mlx-lm.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated | 35B totales / 3B activos (sin verificar) | 32K | Apache-2.0 | Finetune sin rechazos, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (sin verificar) | no disponible | Apache-2.0 | Modelo original con alineación estándar |
| Alternativas de código open-weight de tamaño similar | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": elimina el comportamiento de rechazo por defecto, lo que puede producir contenido dañino, ilegal o sesgado; el usuario asume toda la responsabilidad legal y ética.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado métricas específicas de factualidad más allá de los benchmarks listados.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Contexto de 32K tokens, inferior al de algunos modelos actuales de contexto largo.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de filtros de seguridad puede incumplir políticas de plataformas o requisitos regulatorios.
- Las cifras de benchmarks las publica el propio autor y se midieron sobre Q5_K_M / BF16; conviene validarlas de forma independiente.
- El recuento de parámetros (35B totales / 3B activos) no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-6bit
- Variante FP8: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-FP8
- Variante NVFP4 Basalt: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-NVFP4-Basalt
- Variante Strata: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-Strata
- Artefactos de evaluación: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- Resultados de evaluación: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF/tree/main/.eval_results
