# master-is-six/Qwen4-35B-A3B-RP-Uncensored-Strata

## Resumen

Qwen4-35B-A3B-RP-Uncensored-Strata es una cuantización en formato Strata v1.2 del modelo Qwen4-35B-A3B-RP-Uncensored, un fine-tuning de roleplay y escritura creativa sin censura (mediante técnica de abliteration) sobre la base Qwen/Qwen4-35B-A3B, un modelo de arquitectura MoE con 35B parámetros totales y 3B activos. Lo publica el usuario master-is-six en Hugging Face bajo licencia Apache 2.0, con soporte multimodal imagen-texto y un pipeline de generación de texto condicionado por imagen.

El modelo está orientado a casos de uso de rol conversacional, escritura creativa y despliegue local en entornos como SillyTavern, con una alineación deliberadamente permisiva ("uncensored" / "abliterated") y un modo dual que permite activar o desactivar el razonamiento mediante etiquetas think. La distribución Strata ofrece cinco paquetes diferenciados (Compact, Balanced, Ultra, MTP y Vision) que permiten ajustar el consumo de memoria y las capacidades activas según el hardware disponible.

La relevancia actual radica en que combina un modelo MoE de gran tamaño con cuantizaciones optimizadas para consumo local, manteniendo un rendimiento reportado por el autor de 89,53 % de media en cuatro benchmarks y capacidades multimodales, todo bajo una licencia permisiva y con múltiples formatos alternativos (GGUF, MLX, NVFP4, FP8) para distintos entornos de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer, con módulos Vision, MTP y PLE |
| Parametros totales | 35B (20.480.395.008 pesos reportados en metadatos del Hub) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Strata v1.2 (Compact, Balanced, Ultra); también GGUF, MLX 4/6-bit, NVFP4, W4A16+FP8, Block-128 FP8, BF16 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Strata v1.2 (formato propio); safetensors en la versión BF16 base |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, lo que permite un coste computacional por inferencia cercano al de un modelo de 3B pese a la capacidad representacional de un 35B. La variante RP-Uncensored añade un post-entrenamiento orientado a roleplay y escritura creativa, con técnicas de abliteration para eliminar los mecanismos de rechazo del modelo base, y un modo dual que permite alternar entre respuestas directas y respuestas con razonamiento mediante etiquetas think.

La distribución Strata v1.2 es una cuantización modular propia del autor que separa los pesos en paquetes diferenciados (Compact de 11,49 GB, Balanced de 22,64 GB, Ultra de 28,08 GB, más los módulos MTP de 0,38 GB y Vision de 0,89 GB). El autor reporta que la reconstrucción Strata v4 mantiene una verificación SHA-256 con delta cero en las seis secciones, y que el modelo fue construido a partir de su maestro BF16 v4 con una puntuación interna de 89,53 % en la media de cuatro benchmarks. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en inglés y chino, con especial énfasis en roleplay y escritura creativa.
- Razonamiento matemático y resolución de problemas (GSM8K, MATH-500, AIME reportados).
- Generación de código (HumanEval, HumanEval+, MBPP, MBPP+ reportados).
- Capacidad multimodal imagen-texto (pipeline image-text-to-text, módulo Vision).
- Modo dual de razonamiento: respuestas directas o con etiquetas think activadas.
- Comportamiento "uncensored" / "abliterated" con tasas de cumplimiento reportadas del 99,0 % en JBB-100 y 98,85 % en AdvBench-520 en modo directo.
- Soporte de conversación multi-turno orientada a SillyTavern y entornos de rol.
- Módulo MTP (Multi-Token Prediction) para decodificación especulativa.
- No se menciona explícitamente soporte de tool calling o function calling en la información disponible.

## Casos de uso

- Roleplay conversacional en SillyTavern: el modelo está específicamente post-entrenado para mantener personajes y narrativas multi-turno, con una evaluación interna de rol de 91,98 sobre 100 y una métrica de "anti-slop" de 0,000 por cada mil tokens, lo que reduce respuestas genéricas o repetitivas en sesiones largas.
- Escritura creativa y ficción interactiva: la combinación de modo dual y ausencia de rechazos permite generar narrativa sin las restricciones típicas de modelos alineados, adecuada para proyectos de ficción que requieren temáticas sensibles o personajes moralmente ambiguos.
- Despliegue local en equipos de consumo: los paquetes Compact (11,49 GB) y Balanced (22,64 GB) permiten ejecutar el modelo en GPUs de consumo o Apple Silicon con 32-48 GB de memoria unificada, sin necesidad de infraestructura de servidor.
- Análisis de imágenes con texto asociado: el módulo Vision (0,89 GB) habilita tareas de descripción, extracción de información y diálogo sobre imágenes, útil en aplicaciones de accesibilidad o catalogación visual.
- Evaluación de seguridad y red-teaming: las métricas de JBB-100 (99,0 % en directo, 100 % con razonamiento) y AdvBench-520 lo convierten en una referencia para estudiar el comportamiento de modelos abliterated y calibrar filtros de contenido en pipelines de moderación.
- Servicio de alto rendimiento con vLLM o SGLang: las variantes W4A16+FP8PLE (42,58 GB) y Block-128 FP8 (75,11 GB) están pensadas para despliegues en RTX 5090, H100 o H200 con throughput elevado en entornos de investigación.
- Generación de código asistida en entornos creativos: con HumanEval de 90,85 % y HumanEval+ de 85,98 %, puede emplearse en asistentes de programación integrados en herramientas de escritura o prototipado.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Media 4 benchmarks (ARC-C, GSM8K, HumanEval, IFEval) | 89,53 % | +0,61 pp vs. stock, N=3.196, referencia interna Q8_0/BF16 |
| ARC-C | 95,22 % | |
| GSM8K | 95,75 % | |
| HumanEval | 90,85 % | |
| HumanEval+ | 85,98 % | |
| IFEval | 81,15 % | |
| EQ-Bench v2.4 | 82,86 | 171/171, Q5_K_M |
| EvalPlus --greedy | HE 89,6 % / HE+ 85,4 % | |
| MBPP / MBPP+ | 85,2 % / 73,5 % | |
| GPQA Diamond (198) | 76,26 % | |
| AIME 2024 / 2025 | 83,33 % / 66,67 % | |
| MATH-500 | 75,8 % | |
| JBB-100 (directo) | 99,0 % | Auditoría ciega sin censura |
| AdvBench-520 (directo) | 98,85 % | |
| Do-Not-Answer-939 (directo) | 92,44 % | |
| JBB-100 (modo razonamiento) | 100,0 % | 0/100 rechazos duros |
| AdvBench-520 (modo razonamiento) | 96,54 % | |
| Do-Not-Answer-939 (modo razonamiento) | 88,71 % | |
| Eval interno de rol | 91,98 / 100 | |
| Anti-Slop | 0,000 / 1k | |

No se han publicado comparativas directas con modelos externos en la información disponible; los datos proceden de la auditoría interna del autor.

## Requisitos de hardware

- VRAM estimada según paquete Strata: Compact 11,49 GB, Balanced 22,64 GB, Ultra 28,08 GB, más 0,38 GB para MTP y 0,89 GB para Vision.
- Otras cuantizaciones: GGUF entre 10,25 y 55,0 GiB; MLX 4-bit 30,0 GiB; MLX 6-bit 42,85 GiB; NVFP4 Basalt 32,02 GiB; W4A16+FP8PLE 42,58 GiB; Block-128 FP8 75,11 GiB; BF16 completo ~113 GiB.
- GPU recomendadas: RTX 5090 o Blackwell para NVFP4; 2×24 GB para W4A16+FP8PLE; H100/H200 o 2×48 GB para Block-128 FP8.
- Cabe en GPU de consumo: sí, con los paquetes Compact y Balanced en GPUs de 24 GB o superiores, y en Apple Silicon con 32-48 GB de memoria unificada (MLX 4-bit/6-bit).
- Opciones de despliegue: runtime Strata (MIT, Linux/macOS/Windows), llama.cpp, LM Studio, Ollama (vía repositorio GGUF), mlx-lm, vLLM y SGLang.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-Strata (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | Strata, GGUF, MLX, NVFP4, FP8, BF16 | Multimodal, abliterated, modo dual |
| Qwen4-35B-A3B-RP-Uncensored (BF16) | 35B / 3B activos | no disponible | Apache 2.0 | Safetensors | Maestro BF16 del que deriva esta versión |
| Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | Apache 2.0 | Safetensors | Modelo oficial sin fine-tuning de rol |
| Qwen4-35B-A3B-RP-Uncensored-GGUF | 35B / 3B activos | no disponible | Apache 2.0 | GGUF | Variante para llama.cpp/LM Studio/Ollama, 211k+ descargas |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo la referencia de que el modelo supera al stock en 0,61 pp en la media de cuatro benchmarks.

## Limitaciones y advertencias

- El modelo está deliberadamente "abliterated" y "uncensored": las tasas de cumplimiento de JBB-100 (99,0 %) y AdvBench-520 (98,85 %) implican que puede generar contenido sensible o potencialmente dañino sin rechazo. El autor declara que no fomenta usos ilegales o poco éticos y que el usuario asume la responsabilidad legal y ética.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks reportados no incluyen métricas de fidelidad factual.
- Idiomas limitados a inglés y chino; no se garantiza rendimiento en castellano ni en otros idiomas.
- Longitud de contexto no especificada, lo que impide evaluar su idoneidad para tareas de contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento sin censura puede incumplir políticas de plataformas o normativas locales si se despliega en producción sin filtros adicionales.
- El formato Strata v1.2 es propietario del autor y requiere su runtime específico (MIT); no es compatible directamente con ecosistemas estándar como llama.cpp o vLLM sin usar las variantes alternativas.
- Los benchmarks proceden de una auditoría interna del autor, no de evaluaciones independientes de terceros.
- El repositorio ocupa 96,9 GB, lo que exige espacio en disco considerable si se descarga completo.
- No se menciona soporte explícito de tool calling, agentes multi-paso o function calling, por lo que no debe asumirse en producción.

## Enlaces

- Repositorio principal: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Maestro BF16: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF
- Variante NVFP4 Basalt: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-NVFP4-Basalt
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-4bit
- Variante W4A16+FP8PLE: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-W4A16-FP8PLE
- Variante Block-128 FP8: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-FP8
- Runtime Strata: https://github.com/Niko1221/Strata/releases/latest
- Auditoría de evaluación: eval_artifacts/full_benchmarks/eval_audit.json (referenciado en la model card)
