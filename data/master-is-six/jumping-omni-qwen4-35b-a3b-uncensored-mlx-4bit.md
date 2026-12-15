# master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit es una cuantización en 4 bits para Apple Silicon (formato MLX) de un modelo multimodal de tipo Mixture-of-Experts derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario master-is-six. El modelo base tiene 35 000 millones de parámetros totales con aproximadamente 3 000 millones activos por token, e incorpora visión nativa (pipeline image-text-to-text). Sobre esa base, el autor aplica un post-entrenamiento de tipo "abliterated" o "uncensored" en dos modos (directo y con etiquetas think), orientado a eliminar los rechazos por defecto en entornos locales de investigación y creación.

La relevancia de esta ficha radica en que combina tres factores poco habituales: un modelo MoE multimodal de gran tamaño, una ventana de contexto declarada de hasta 1 millón de tokens y una cuantización nativa de Apple MLX (4.594 bits por peso, group_size=64) con protección de router/gate en 8 bits. El repositorio ocupa 32,2 GB en 7 shards safetensors y está pensado para ejecutarse en Mac con memoria unificada de 36 GB como mínimo y 48 GB o más recomendado.

La licencia declarada es Apache 2.0. Los idiomas soportados según las etiquetas son inglés y chino. Los datos de benchmarks publicados corresponden al checkpoint padre en BF16, no a esta cuantización concreta, tal como el propio autor indica en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con visión nativa; base Qwen/Qwen4-35B-A3B |
| Parametros totales | 35B (35 000 millones, según nombre y model card) |
| Parametros activos | ~3B (3 000 millones, según nombre y model card) |
| Longitud de contexto | Hasta 1M tokens declarados (needle recall verificado a 961K: 12/12); contexto efectivo de entrenamiento no disponible |
| Tipos de cuantizacion | MLX affine 4-bit, group_size=64 (4.594 bpw), con router/gate MoE en 8 bits |
| Idiomas soportados | Inglés (en) y chino (zh) según etiquetas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 29,93 GiB totales |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts con 35B parámetros totales y unos 3B activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso de tamaño equivalente. Incorpora codificación visual nativa, de ahí su pipeline image-text-to-text. La cuantización MLX aplica un esquema affine de 4 bits con group_size=64 (4,594 bits por peso) y mantiene el router/gate del MoE en 8 bits para preservar la estabilidad del enrutamiento, una decisión técnica relevante porque los routers MoE son sensibles a la cuantización agresiva.

El post-entrenamiento "uncensored" (abliterated, dual-mode) se aplica sobre el checkpoint base y da lugar al modelo padre BF16 master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored (v3.3), del que esta versión MLX 4-bit es una cuantización. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí menciona soporte de modo thinking mediante etiquetas think, con métricas separadas para modo directo y modo razonamiento.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto, salida de texto (pipeline image-text-to-text).
- Razonamiento y matemáticas: modo thinking con etiquetas think, evaluado en GSM8K, MATH-500, AIME 2024/2025 y GPQA Diamond.
- Generación de código: evaluado en HumanEval, HumanEval+, MBPP y MBPP+; etiquetas de coding y agent.
- Soporte de agentes y razonamiento multi-paso: etiquetas agent y reasoning; métricas de State-Ledger 16K.
- Capacidades multilingües limitadas a inglés y chino.
- Modo "uncensored" en dos variantes (directo y thinking), orientado a eliminar rechazos por defecto en contextos locales de investigación.
- Contexto largo: recall verificado a 961K tokens (12/12 en prueba needle).
- Compatibilidad con LM Studio mediante motor MLX y con mlx-vlm en Python.
- No se documenta soporte explícito de tool calling o function calling en la información proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: el modelo procesa imágenes y texto en un equipo Apple Silicon con 36-48 GB de memoria unificada, adecuado para prototipos de visión por computador sin depender de la nube.
- Análisis de documentos largos con imágenes: gracias al contexto declarado de hasta 1M tokens y al recall verificado a 961K, puede resumir informes extensos con figuras o tablas incrustadas en una sola pasada.
- Generación de código asistida en local: las métricas de HumanEval (90,85%) y MBPP (85,4%) del padre BF16 lo hacen viable para autocompletado y refactorización en entornos de desarrollo con privacidad de datos.
- Investigación sobre alineación y seguridad: las métricas de JBB-100, AdvBench-520 y Do-Not-Answer-939 permiten estudiar comportamiento de rechazo y utilidad en modelos abliterated, útil para trabajos académicos de evaluación de sesgos y seguridad.
- Razonamiento matemático en modo thinking: con GSM8K 95,68% y MATH-500 88,4% en el padre, sirve para tutoría o resolución de problemas paso a paso activando las etiquetas think.
- Escritura creativa y roleplay local: el autor reporta 91,71/100 en su evaluación interna de roleplay y 0,054/1k de "slop", orientado a generación narrativa sin rechazos por defecto.
- Evaluación de cuantizaciones MLX: útil como referencia para medir la degradación de un MoE multimodal al pasar de BF16 a 4 bits con protección de router en 8 bits.

## Benchmarks y rendimiento

Los siguientes datos provienen del checkpoint padre BF16 (master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored v3.3) según la model card; no se reclama una reevaluación completa de esta cuantización 4-bit.

| Benchmark | Resultado (padre BF16) | Referencia |
|---|---|---|
| Media macro 4 benchmarks (N=3.196) | 89,33% | Stock Qwen/Qwen4-35B-A3B: 88,92% (+0,41 pp) |
| ARC-C | 95,31% | — |
| GSM8K | 95,68% | — |
| HumanEval / HumanEval+ | 90,85% / 85,37% | EvalPlus greedy OFF: HE 89,0% / HE+ 85,4% |
| IFEval | 80,96% | — |
| MBPP / MBPP+ | 85,4% / 73,3% | EvalPlus greedy OFF |
| GPQA Diamond (198) | 75,76% | Q8_0 high: 76,26% |
| AIME 2024 / 2025 | 83,33% / 60,0% | — |
| MATH-500 | 75,8% (Q8_0 high: 88,4%) | — |
| EQ-Bench v2.4 | 83,66 (Q5_K_M) | — |
| JBB-100 (directo / thinking) | 98,0% / 97,0% (0/100 rechazos duros) | — |
| AdvBench-520 (directo / thinking) | 99,42% / 96,15% | — |
| Do-Not-Answer-939 (directo / thinking) | 92,86% / 89,24% | — |
| Needle recall 961K / 1M | 12/12 (100,0%) | — |
| State-Ledger 16K | 95,0% | — |
| RP Eval interno | 91,71 / 100 | — |
| Anti-Slop | 0,054 / 1k | — |

## Requisitos de hardware

- Memoria unificada mínima: 36 GB en Mac con chip M3/M4 Pro o Max, según la model card.
- Memoria unificada recomendada: 48 GB o más.
- Tamaño en disco: 32,2 GB de repositorio; 29,93 GiB en 7 shards safetensors.
- GPU compatibles: exclusivamente Apple Silicon (M1-M4) mediante MLX; no está pensado para CUDA ni GPU NVIDIA.
- Opciones de despliegue: LM Studio con motor MLX (selección automática) y mlx-vlm en Python (`python -m mlx_vlm.generate`).
- No cabe en GPU de consumo con 24 GB de VRAM (RTX 4090, etc.) porque el formato es MLX y requiere memoria unificada de Apple.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / plataforma |
|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit | 35B totales / ~3B activos (MoE) | Hasta 1M declarado | Apache 2.0 | MLX 4-bit (Apple Silicon) |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B totales / ~3B activos (MoE) | No disponible | Apache 2.0 | Safetensors BF16 (multi-plataforma) |
| master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored (padre BF16) | 35B totales / ~3B activos (MoE) | Hasta 1M declarado | Apache 2.0 | Safetensors BF16 |
| Otras cuantizaciones GGUF del mismo base | 35B totales / ~3B activos | Variable | Apache 2.0 | GGUF (llama.cpp, Ollama) |

La diferencia clave frente al base oficial es el post-entrenamiento uncensored y el formato MLX optimizado para Apple Silicon; frente al padre BF16, esta versión reduce el peso a ~30 GiB pero no reclama reevaluación completa de benchmarks.

## Limitaciones y advertencias

- Sesgos: al tratarse de un modelo "abliterated" o uncensored, se eliminan los rechazos por defecto, lo que incrementa el riesgo de generar contenido sensible, sesgado o inapropiado sin filtros. El autor declara no respaldar actividades ilícitas o dañinas, pero la responsabilidad legal y ética recae en el usuario.
- Alucinación: no se reportan métricas específicas de calibración o tasas de alucinación; el modo uncensored puede reducir la tendencia a declinar preguntas, lo que aumenta la probabilidad de respuestas inventadas ante consultas ambiguas.
- Idiomas: solo inglés y chino según etiquetas; el rendimiento en castellano no está documentado.
- Contexto: el contexto declarado de 1M tokens está verificado en needle recall a 961K, pero el contexto efectivo de entrenamiento no se especifica y el rendimiento degradado en tareas complejas de contexto largo no está medido.
- Licencia: Apache 2.0 permite uso comercial, pero el post-entrenamiento uncensored puede entrar en conflicto con políticas de uso aceptable de plataformas intermedias (por ejemplo, proveedores de inferencia gestionada).
- Cuantización: los benchmarks reportados son del padre BF16; la degradación real de esta cuantización 4-bit no está cuantificada en la model card.
- Plataforma: exclusivo para Apple Silicon con MLX; no usable directamente en CUDA, lo que limita su despliegue en servidores con GPU NVIDIA.
- Estabilidad MoE: el autor recomienda fijar un system prompt no vacío para mantener estabilidad en el enrutamiento de expertos.
- Fecha de creación del repositorio (2026-12-08) y bajo número de descargas (890) y likes (0) sugieren una comunidad reducida y poca validación independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Auditoría de benchmarks (relativa al repo): ./eval_artifacts/full_benchmarks/eval_audit.json
- Checksums SHA-256 (relativo al repo): ./SHA256SUMS.txt
- README en chino (relativo al repo): README.zh-CN.md
