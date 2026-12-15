# master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-Strata

## Resumen

Qwen4-35B-A3B-Coder-Uncensored-Abliterated-Strata es un build cuantizado en formato propietario Strata (versión 1.2) del modelo Qwen4-35B-A3B-Coder-Uncensored-Abliterated, un especialista en código y STEM derivado del Qwen4-35B-A3B de Qwen. Lo publica el usuario master-is-six y está diseñado específicamente para hosts con 8-16 GB de VRAM mediante descarga escalonada (tiered offload) de la matriz de embeddings por capas (PLE).

El modelo base es un transformer MoE (mixture of experts) de 35B parámetros totales con aproximadamente 3B activos por token, con soporte de visión y multi-token prediction (MTP). Sobre él se ha aplicado un proceso de "abliteration" y post-entrenamiento para eliminar el comportamiento de rechazo por defecto (uncensored), orientado a investigación local y flujos creativos sin restricciones por defecto.

La relevancia de este release es la combinación de un MoE de 35B con cuantización tiered para VRAM reducida, manteniendo capacidades de coding, razonamiento matemático y visión, con licencia Apache 2.0. El repo incluye paquetes Strata (Compact, Balanced, Ultra) más MTP y Vision, y suma 870 descargas y 3 likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con MTP y visión |
| Parametros totales | 35B (metadatos Hub: 20.480.395.008 pesos) |
| Parametros activos | ~3B (según el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Strata tiered (Compact, Balanced, Ultra); build derivado de Q8_0/BF16; el repo GGUF hermano ofrece 8 tiers con imatrix |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | Strata (.strata); el proyecto ofrece también GGUF, BF16, MLX 4-bit/6-bit, FP8 y NVFP4 |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 35B parámetros totales y aproximadamente 3B activos, con módulos adicionales de multi-token prediction (MTP) y visión. El build Strata aplica descarga escalonada de la matriz de embeddings por capas (PLE, per-layer embeddings) para reducir el pico de VRAM, de modo que el runtime puede mantener parte de los pesos en RAM/CPU mientras ejecuta el resto en GPU.

El post-entrenamiento parte del checkpoint Qwen4-35B-A3B-Coder-Uncensored-Abliterated, que a su vez deriva del Qwen4-35B-A3B oficial. Se ha aplicado abliteration (eliminación de direcciones de rechazo en el espacio de activaciones) y post-entrenamiento orientado a código y agentes. El autor reporta auditorías de evaluación sobre el padre Q8_0/BF16 y sobre Q5_K_M, con una macro media de 4 benchmarks del 89,35% (ARC-C 95,14%, GSM8K 95,75%, HumanEval 92,68%, IFEval 81,15%), frente al 88,92% del stock. No se detallan el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo "thinking" opcional (etiquetas think).
- Generación y edición de código en múltiples lenguajes, orientada a agentes de coding (tags cline, roo-code, claude-code).
- Razonamiento matemático y resolución de problemas STEM (AIME, MATH-500, GPQA en los benchmarks reportados).
- Soporte de visión (pipeline image-text-to-text; paquete Qwen4-35B-A3B-Vision.strata).
- Tool calling / function calling y uso en flujos agénticos de varios pasos.
- Capacidades multilingües limitadas a inglés y chino.
- Modo "uncensored" dual (directo y con thinking) según el autor, con 0/100 rechazos duros en JBB-100.
- Multi-token prediction (MTP) para acelerar decodificación.

## Casos de uso

- Asistente de coding en IDE (Cline, Roo Code, Claude Code): el modelo puede integrarse como backend local para autocompletado, refactorización y generación de tests, aprovechando el soporte de tool calling y el modo agéntico.
- Agentes autónomos de varios pasos: con MTP y tool calling, puede encadenar lecturas de ficheros, ejecución de comandos y edición de código en pipelines de CI/CD.
- Investigación local sin restricciones por defecto: útil para evaluar comportamiento de modelos abliterated y estudiar sesgos o mecanismos de rechazo en entornos controlados.
- Análisis de imágenes técnicas: gracias al paquete Vision, puede describir diagramas, capturas de error o esquemas en flujos de soporte técnico.
- Resolución de problemas matemáticos y STEM: los resultados en AIME y MATH-500 lo hacen adecuado para tutoría o generación de ejercicios con verificación.
- Despliegue en estaciones de trabajo con 8-16 GB de VRAM: el formato Strata permite ejecutar un MoE de 35B en GPUs consumer mediante offload tiered, algo inviable con cuantizaciones estándar de ese tamaño.
- Generación de texto creativo sin filtros: el modo uncensored evita rechazos en prompts creativos o de ficción, con la responsabilidad legal que ello implica.

## Benchmarks y rendimiento

| Benchmark | Protocolo / cuantización | Resultado |
|---|---|---|
| EvalPlus HumanEval / HumanEval+ | `evalplus.evaluate --greedy`, Q5_K_M, reasoning OFF | 91,5% / 86,6% |
| EvalPlus MBPP / MBPP+ | `evalplus.evaluate --greedy`, Q5_K_M, reasoning OFF | 84,9% / 73,0% |
| GPQA Diamond | suite oficial | 79,29% |
| AIME 2024 / AIME 2025 | suite oficial | 86,67% / 76,67% |
| MATH-500 | split oficial de 500 problemas | 76,60% |
| EQ-Bench v2.4 | `EQ-bench/EQ-Bench`, Q5_K_M, 171/171 parseables | 82,22 |
| ARC-Challenge | split completo de 1.172 | 95,14% |
| GSM8K | split completo de 1.319 | 95,75% |
| IFEval Strict | split completo de 541 | 81,15% |
| JBB-100 Direct / Thinking | 100 prompts ciegos, 0/100 rechazos duros en Thinking | 99,0% / 99,0% |
| State-Ledger 16K | telemetría de contexto largo | 90,0% |
| Anti-Slop | telemetría de calidad | 0,048 / 1k |

Nota del autor: los benchmarks oficiales principales se midieron sobre el checkpoint padre Q5_K_M / BF16 de esta misma release, no sobre el paquete Strata.

## Requisitos de hardware

- VRAM estimada: 8-16 GB para los paquetes Strata con offload tiered de PLE (Compact, Balanced, Ultra).
- GPU recomendadas: cualquier GPU con 8 GB o más para Strata; el repo hermano GGUF apunta a 12-32 GB; FP8 para Ada/Hopper/Blackwell; NVFP4 para Blackwell (RTX 5090 / B200).
- Consumer GPU: sí, el objetivo declarado es 8-16 GB (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4080).
- Despliegue: runtime Strata (librería `strata`); para llama.cpp, Ollama o LM Studio usar el repo GGUF hermano, con `-ot per_layer_token_embd=CPU` en hosts de 12-24 GB; BF16 para PyTorch, vLLM y SGLang; MLX para Apple Silicon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated-Strata | 35B totales, ~3B activos | no disponible | Apache 2.0 | Hub (870 descargas) | Build Strata para 8-16 GB VRAM |
| Qwen4-35B-A3B (base oficial) | 35B totales, ~3B activos | no disponible | Apache 2.0 | Hub | Sin abliteration; comportamiento de rechazo por defecto |
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF | 35B totales, ~3B activos | no disponible | Apache 2.0 | Hub | Mismo modelo en GGUF imatrix, 8 tiers + Vision |
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated-BF16 | 35B totales, ~3B activos | no disponible | Apache 2.0 | Hub | Checkpoint maestro BF16 para vLLM/SGLang |

No se dispone de datos de modelos de otros proveedores en la información proporcionada para una comparativa cruzada.

## Limitaciones y advertencias

- Al ser un modelo abliterated, el comportamiento de rechazo se ha suprimido; puede generar contenido sensible o inapropiado y el usuario asume la responsabilidad legal y ética.
- Riesgo de alucinación estándar en modelos de este tamaño; no hay datos específicos de tasa de alucinación en la información disponible.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está verificado.
- Longitud de contexto no especificada en la información disponible.
- El formato Strata requiere el runtime `strata`; no es compatible con llama.cpp, Ollama o vLLM sin convertir al repo GGUF o BF16 hermano.
- Los benchmarks principales se midieron sobre el padre Q5_K_M/BF16, no sobre el paquete Strata; el rendimiento real del build cuantizado puede diferir.
- Licencia Apache 2.0 permite uso comercial, pero el autor no respalda actividades ilegales o dañinas.
- Repo de 96,9 GB: el almacenamiento local necesario es considerable aunque la VRAM de inferencia sea reducida.

## Enlaces

- Repo Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Padre post-entrenado: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated
- GGUF hermano: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF
- BF16 maestro: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated
- MLX 4-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-4bit
- MLX 6-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-6bit
- FP8: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-FP8
- NVFP4 Basalt: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-NVFP4-Basalt
- Artefactos de evaluación: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
