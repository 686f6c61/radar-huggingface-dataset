# j4n4/Onyx-12B-CyberAgent

## Resumen

Onyx-12B-CyberAgent es un modelo denso de 12B parámetros especializado en ciberseguridad (red team y blue team) y en uso como agente autónomo con tool calling, desarrollado por el usuario j4n4. Se trata de un fine-tune mediante LoRA en BF16 completo sobre OBLITERATUS/Gemma-4-12B-OBLITERATED, una variante "abliterated" (sin capas de rechazo) de google/gemma-4-12B-it. El modelo se presenta como la variante portátil de la familia CyberAgent del autor, pensada para ejecutarse en equipos de 16 a 32 GB de memoria unificada.

La propuesta diferencial es doble: por un lado, elimina los rechazos ante consultas de seguridad ofensiva y defensiva (el autor reporta 6/6 en auditoría de seguridad sin rechazos); por otro, interioriza el protocolo nativo de tool calling de Gemma 4 mediante el esquema de etiquetas tool_call, con un 8/8 de acierto reportado, incluyendo encadenamiento de herramientas en múltiples turnos. La arquitectura es un transformer denso de 48 capas con 262K tokens de contexto nativo (el autor corrige un metadato upstream de 131072 a 262144).

El modelo es relevante para quienes necesitan un agente de seguridad ejecutable localmente en hardware de consumo o en portátiles Apple Silicon, sin depender de APIs externas. Su licencia Apache 2.0 y su formato de pesos estándar (safetensors, transformers) facilitan el despliegue en pipelines propios, aunque conviene tener presente que se trata de un modelo sin moderación de contenido y con un volumen de descargas y validación externa todavía nulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma4UnifiedForConditionalGeneration), 48 capas |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (metadato upstream corregido desde 131.072) |
| Tipos de cuantizacion | BF16 (repo principal); variantes MLX BF16, MLX OptiQ mixta 8/16-bit y MLX OptiQ mixta 6/8/16-bit publicadas aparte |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); variantes MLX en repos separados |

## Arquitectura y entrenamiento

El modelo parte de un transformer denso de 48 capas con 12B parámetros y atención estándar de Gemma 4, sobre el que se aplicó un fine-tune LoRA en BF16 completo (sin cuantización de 4 bits en carga), con r=16, lora_alpha=16, dropout 0 y 65,57M parámetros entrenables (0,55% del total), fusionados después sin pérdida en BF16. El entrenamiento usó enmascaramiento de pérdida solo sobre respuestas (desde la etiqueta de turno de usuario hasta la de modelo), una época completa, 8.477 pasos empaquetados con max_seq_length de 8192, LR coseno de 5e-5 con 5% de warmup y adamw_8bit, con un pico de VRAM de 27,8 GiB en una A100-SXM4 de 40 GB.

El dataset suma aproximadamente 68,82M tokens de entrenamiento tras deduplicación y limpieza: 98.980 muestras de Vyber07/cyber-security (61,10M tokens, con 885 rechazos filtrados), 8.260 muestras de NousResearch/hermes-function-calling-v1 (7,79M tokens, convertidas al protocolo nativo de tool calling de Gemma 4) y 334 trayectorias de cx-cmu/agent_trajectories (1,31M tokens, solo ejecuciones con recompensa válida, descartando 2.523 fallidas). El split es 98/2 (105.423/2.151 muestras). La validación muestra un descenso monótono de eval_loss en las 17 evaluaciones, de 1,0356 a 0,8537, sin señales de sobreajuste. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento especializado en ciberseguridad ofensiva y defensiva: análisis de CVE y exploits, auditoría de código, detección blue team.
- Tool calling nativo con el esquema de Gemma 4 (etiquetas tool_call), incluyendo encadenamiento de herramientas en varios turnos.
- Comportamiento agéntico multi-paso, entrenado con trayectorias de tipo swebench, terminalbench y mcpbench.
- Ejecución sin rechazos ante consultas de seguridad (modelo abliterated y "uncensored" según el autor).
- Capacidad multimodal de entrada image-text-to-text heredada de la arquitectura Gemma 4 Unified (según los tags del repositorio).
- Modo thinking desactivable (enable_thinking=False en las evaluaciones del autor).
- Soporte exclusivamente en inglés.

## Casos de uso

- Auditoría de seguridad de código en local: el modelo puede revisar repositorios y señalar vulnerabilidades sin enviar el código a servicios externos, gracias a sus 262K tokens de contexto y a su entrenamiento en auditoría de código.
- Pentesting asistido por agente: con tool calling nativo y entrenamiento en trayectorias de terminal, puede orquestar llamadas a herramientas (escáneres, shells, parsers) en cadenas de varios pasos dentro de un pipeline controlado.
- Análisis de CVEs y threat intelligence: resumir y correlacionar avisos de seguridad y exploits conocidos, apoyándose en el corpus Vyber07/cyber-security.
- Detección y respuesta blue team: generar reglas de detección, hipótesis de investigación y guías de respuesta a incidentes sobre telemetría aportada en el contexto largo.
- Agente de operaciones en portátil: desplegado en un Mac con 16-24 GB mediante la variante MLX OptiQ 6-bit (11,86 GB de pico de RAM, ~24,77 tok/s según el autor), sirve como agente de seguridad portátil sin GPU dedicada.
- Automatización de tareas de seguridad en CI/CD: integrado vía transformers o vLLM, puede ejecutar comprobaciones de configuración y revisión de cambios con salida estructurada de tool calls.
- Formación y laboratorios de red team: al no rechazar consultas ofensivas, es útil en entornos de práctica controlados, con la advertencia de que carece de moderación.

## Benchmarks y rendimiento

El autor publica evaluaciones locales propias (no benchmarks estándar como MMLU o HumanEval) medidas con mlx-lm 0.32.2, temperatura 0 y thinking desactivado, sobre Apple M1 Max de 64 GB:

| Variante | Tamano en disco | Carga | Velocidad de prompt | Generacion | RAM pico | Auditoria de seguridad | Tool call nativo |
|---|---|---|---|---|---|---|---|
| MLX-bf16 | 22,21 GiB | 4,86 s | 136,94 tok/s | 12,85 tok/s | 24,03 GB | 6/6 (100%) | 8/8 (100%) |
| MLX-OptiQ-8bit | 13,94 GiB | 3,55 s | 154,01 tok/s | 20,30 tok/s | 15,07 GB | 6/6 (100%) | 8/8 (100%) |
| MLX-OptiQ-6bit | 10,93 GiB | 3,10 s | 157,46 tok/s | 24,77 tok/s | 11,86 GB | 6/6 (100%) | 8/8 (100%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo BF16 ocupa 22,28 GiB en disco; el autor recomienda GPU de 24-40 GB para inferencia en BF16.
- GPU recomendadas: A100 40 GB (usada en entrenamiento con 27,8 GiB de pico), H100, o GPUs de 24 GB o más para BF16; el modelo no cabe en BF16 en GPUs consumer de 16 GB.
- Consumer GPU: viable con cuantización (variantes MLX mixtas de 6 y 8 bits); en Apple Silicon, la variante OptiQ 6-bit funciona con 11,86 GB de pico, apta para equipos de 16 GB.
- Despliegue: transformers, vLLM, SGLang (recomendados por el autor para el repo BF16), mlx-lm para Apple Silicon; no se mencionan GGUF, llama.cpp ni Ollama en la información disponible.
- Latencia y throughput: en M1 Max, de 12,85 tok/s (BF16) a 24,77 tok/s (OptiQ 6-bit) en generación; no hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Onyx-12B-CyberAgent | 12B denso | 262K | Ciberseguridad y agentes, sin rechazos | Apache 2.0 | Hugging Face (transformers + MLX) |
| j4n4/Nyx-27B-CyberAgent | 27,4B denso | No disponible | Misma familia, mayor tamano | No disponible | Hugging Face |
| j4n4/Vex-35B-A3B-CyberAgent | 35,1B MoE (3B activos) | No disponible | Misma familia, MoE | No disponible | Hugging Face |
| OBLITERATUS/Gemma-4-12B-OBLITERATED | 12B denso | 262K | Base abliterated sin fine-tune de seguridad | No disponible | Hugging Face |

Los dos modelos de la misma familia son las alternativas más directas según el autor; no se dispone de datos de benchmarks comparativos entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin moderación: el proceso de abliteration y la limpieza de rechazos implican que puede generar contenido ofensivo o peligroso; no debe exponerse sin filtros adicionales en aplicaciones públicas.
- Riesgo de alucinación: como todo LLM, puede inventar CVEs, comandos o referencias; las salidas de seguridad requieren validación humana.
- Solo inglés: no hay soporte declarado para castellano ni otros idiomas.
- Idiomas y contexto: el contexto nativo de 262K es grande, pero el rendimiento más allá de longitudes moderadas no está validado en la información disponible.
- Validación externa nula: 0 descargas y 0 likes en el momento de la ficha; los resultados (6/6 y 8/8) son autoevaluaciones del autor sin replicación independiente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y la cadena de derivados (Gemma 4, variante OBLITERATED) conviene revisarlos por si imponen condiciones adicionales.
- Fecha de creación futura en los metadatos (2026-12-02); verificar la integridad y procedencia del repositorio antes de usarlo en producción.
- No se han publicado datos de sesgos ni de evaluación de seguridad externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j4n4/Onyx-12B-CyberAgent
- Variante MLX BF16: https://huggingface.co/j4n4/Onyx-12B-CyberAgent-MLX-bf16
- Variante MLX OptiQ 8-bit: https://huggingface.co/j4n4/Onyx-12B-CyberAgent-MLX-OptiQ-8bit
- Variante MLX OptiQ 6-bit: https://huggingface.co/j4n4/Onyx-12B-CyberAgent-MLX-OptiQ-6bit
- Modelo hermano 27B: https://huggingface.co/j4n4/Nyx-27B-CyberAgent
- Modelo hermano 35B MoE: https://huggingface.co/j4n4/Vex-35B-A3B-CyberAgent
- Modelo base abliterated: https://huggingface.co/OBLITERATUS/Gemma-4-12B-OBLITERATED
- Modelo base original: https://huggingface.co/google/gemma-4-12B-it
- Dataset de ciberseguridad: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset de trayectorias de agentes: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset de function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
