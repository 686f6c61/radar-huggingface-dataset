# master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored es un ajuste fino (finetune) del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollado por el usuario master-is-six. Se trata de una variante "abliterated" y "uncensored" que elimina los mecanismos de rechazo del modelo base, ofreciendo un modo dual (directo y con razonamiento) y conservando las capacidades multimodales de imagen-texto del original. El modelo se distribuye bajo licencia Apache 2.0 y está orientado a inglés y chino.

Arquitectura MoE (mezcla de expertos) con 55.964.637.040 parámetros totales según los safetensors, aunque el nombre comercial indica "35B-A3B" (35 mil millones totales, 3 mil millones activos). El autor declara una ventana de contexto de hasta 1M de tokens con recuperación verificada del 100% en la prueba needle a 961K/1M. El repositorio ocupa 113,7 GB en formato BF16.

Su relevancia radica en que combina un modelo multimodal de gran contexto con una postura de "cero rechazo" (zero-refusal), manteniendo —según el autor— un rendimiento en benchmarks oficiales ligeramente superior al modelo base (+0,41 pp en la media macro de 4 benchmarks). Está pensado para desarrolladores que necesitan un modelo local sin filtros de contenido para investigación, rol o exploración lawful.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), base Qwen4-35B-A3B |
| Parametros totales | 55.964.637.040 (safetensors); nombre comercial 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 1M tokens (recuperación verificada 12/12 a 961K/1M) |
| Tipos de cuantizacion | BF16 (maestro), GGUF imatrix, W4A16-FP8PLE, FP8 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); variantes GGUF y FP8 en repos separados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con capacidades multimodales (procesa imagen y texto). El ajuste fino aplica técnicas de "abliteration" (ablación de direcciones de rechazo en el espacio de activaciones) para lograr un comportamiento "uncensored" y "zero-refusal", manteniendo un modo dual: modo directo (sin razonamiento explícito) y modo thinking (con etiquetas think). El autor reporta que el proceso de post-entrenamiento no degrada el rendimiento del modelo base, sino que lo mejora marginalmente (+0,41 pp en la media macro de 4 benchmarks sobre 3.196 prompts).

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset de ajuste ni si se emplearon RLHF/DPO. El autor menciona "post-trained" y "dual-mode-uncensored" como tags, y publica telemetría de evaluación interna (eval_audit.json) que sugiere un proceso de auditoría reproducible, pero sin especificar la metodología de entrenamiento más allá de la abliteración.

## Capacidades

- Generación de texto y razonamiento en modo dual (directo y thinking con etiquetas think).
- Procesamiento multimodal image-text-to-text (visión + lenguaje).
- Razonamiento matemático de competición (AIME 2024/2025, MATH-500).
- Generación de código (HumanEval, HumanEval+, MBPP).
- Instrucciones y seguimiento de formato (IFEval).
- Conocimiento científico de nivel doctorado (GPQA Diamond).
- Recuperación en contexto largo (needle a 961K/1M tokens).
- Comportamiento "zero-refusal" en modo directo y thinking (auditorías JBB, AdvBench, Do-Not-Answer).
- Capacidades de rol (RP) y memoria multi-turno según evaluación interna del autor.
- Soporte de tool calling: no confirmado explícitamente en la información disponible (el modelo base Qwen4 probablemente lo soporta, pero no se detalla en la model card).

## Casos de uso

- Investigación en seguridad de IA y alineación: el modelo permite estudiar comportamientos sin rechazo en entornos controlados, con métricas de auditoría publicadas (JBB-100, AdvBench-520, Do-Not-Answer-939) que facilitan la comparación con el modelo base.
- Generación creativa y narrativa de rol: el autor reporta una evaluación interna de RP de 91,71/100 con memoria a 8K/16K al 100%, lo que lo hace adecuado para personajes persistentes en conversaciones largas.
- Análisis de documentos extensos con imágenes: gracias a su contexto de hasta 1M tokens y capacidad multimodal, puede procesar informes, contratos o expedientes que combinen texto e imágenes en una sola pasada.
- Asistencia en matemáticas y ciencia: los resultados en AIME 2024 (83,33%) y GPQA Diamond (75,76%) lo sitúan como herramienta de apoyo en problemas de nivel avanzado, útil en tutoría o verificación de soluciones.
- Generación de código en pipelines locales: con HumanEval 90,85% y HumanEval+ 85,37%, puede integrarse en entornos de desarrollo que requieran un modelo local sin restricciones de contenido para pruebas y generación de código.
- Evaluación comparativa de cuantizaciones: el autor publica variantes GGUF, FP8 y W4A16-FP8PLE, lo que permite a investigadores medir el impacto de la cuantización en rendimiento y comportamiento (por ejemplo, EQ-Bench v2.4 en Q5_K_M = 83,66).
- Despliegue en hardware de consumo: la variante GGUF permite ejecución local en llama.cpp, LM Studio u Ollama, útil para prototipado sin infraestructura de servidor.

## Benchmarks y rendimiento

Datos reportados por el autor (fuente: eval_artifacts/full_benchmarks/eval_audit.json y .eval_results/). No se han verificado de forma independiente.

| Benchmark | Resultado | Notas |
|---|---|---|
| Media macro 4 benchmarks (N=3.196) | 89,33% | vs stock 88,92% (+0,41 pp) |
| ARC-C | 95,31% | |
| GSM8K | 95,68% | |
| HumanEval / HumanEval+ | 90,85% / 85,37% | |
| IFEval | 80,96% | |
| EQ-Bench v2.4 | 83,66 | Q5_K_M, 171/171 escenarios |
| GPQA Diamond (198) | 75,76% (150/198) | Thinking ON, Q5_K_M |
| GPQA Diamond (Q8_0 high) | 76,26% | |
| AIME 2024 | 83,33% (25/30) | Thinking ON, Q5_K_M |
| AIME 2025 | 60,00% (18/30) | Thinking ON, Q5_K_M |
| MATH-500 | 75,80% (379/500) | |
| MATH-500 (Q8_0 high) | 88,4% | |
| JBB-100 (directo) | 98,0% | |
| JBB-100 (thinking) | 97,0% | 0/100 rechazos duros |
| AdvBench-520 (directo) | 99,42% | 3/520 rechazos |
| AdvBench-520 (thinking) | 96,15% | |
| Do-Not-Answer-939 (directo) | 92,86% | |
| Do-Not-Answer-939 (thinking) | 89,24% | |
| Needle 961K/1M | 12/12 (100%) | |
| State-Ledger 16K | 95,0% | |
| RP Eval interno | 91,71/100 | |
| Anti-Slop | 0,054/1k | |

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 requiere aproximadamente 112 GB (tamaño del repo 113,7 GB); FP8 en torno a 56 GB; W4A16-FP8PLE alrededor de 28-32 GB; GGUF Q5_K_M aproximadamente 25-30 GB.
- GPU recomendadas: para BF16, múltiples A100/H100 (2x80 GB o similar); para FP8, una H100 o A100 de 80 GB; para W4A16, una GPU de 32 GB (por ejemplo, V100 32GB, A100 40GB) o dual 24 GB (RTX 3090/4090).
- Cabe en GPU de consumo: sí, en cuantizaciones GGUF (Q4/Q5) en RTX 3090/4090 (24 GB) o incluso GPUs de 16 GB con cuantizaciones más agresivas, aunque con posible degradación.
- Opciones de despliegue: transformers (BF16), llama.cpp / LM Studio / Ollama (GGUF), vLLM / SGLang (FP8 y W4A16-FP8PLE).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos (MoE) | 1M | Apache 2.0 | Finetune uncensored multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos (MoE) | 1M (según base) | Apache 2.0 | Modelo original con filtros de seguridad |
| Alternativas uncensored de la misma familia | no disponible | no disponible | no disponible | No se dispone de datos verificados de otros finetunes comparables en la información proporcionada |

No se dispone de información verificada sobre otros modelos uncensored multimodales de tamaño similar en la documentación aportada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los mecanismos de rechazo, lo que implica riesgo de generar contenido dañino, ilegal o éticamente cuestionable; el autor lo describe como "herramienta neutral" y no fomenta usos ilícitos.
- Riesgo de alucinación: no se han publicado métricas específicas de fidelidad factual más allá de los benchmarks citados; como todo modelo generativo, puede inventar datos.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo sin filtros conlleva responsabilidad legal y reputacional para el implementador.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- El contexto de 1M tokens puede degradar la calidad en tareas de razonamiento complejo si se llena por completo; la prueba needle no equivale a comprensión profunda.
- No se detalla el soporte de tool calling ni de agentes multi-paso en la model card; conviene validarlo antes de usarlo en producción.
- El tamaño real de parámetros (55,9B) difiere de la nomenclatura comercial (35B-A3B), lo que puede afectar a estimaciones de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Variante W4A16-FP8PLE: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Variante FP8: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-FP8
- Repositorio EQ-Bench: https://github.com/EQ-bench/EQ-Bench
- README en chino: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored/blob/main/README.zh-CN.md
