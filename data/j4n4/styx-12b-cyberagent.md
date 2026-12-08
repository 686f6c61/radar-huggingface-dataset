# j4n4/Styx-12B-CyberAgent

## Resumen

Styx-12B-CyberAgent es un modelo de lenguaje denso de 12B parámetros especializado en ciberseguridad ofensiva y defensiva, con capacidades de agente autónomo y tool calling. Lo desarrolla el usuario j4n4 y se construye como un fine-tune LoRA en BF16 completo sobre `huihui-ai/Huihui-gemma-4-12B-agentic-fable5-abliterated`, que a su vez deriva de `google/gemma-4-12B-it`. El modelo emplea la arquitectura `Gemma4UnifiedForConditionalGeneration` de 48 capas y 262K tokens de contexto nativo, y se distribuye bajo licencia Apache 2.0.

El modelo resuelve el problema de disponer de un agente local capaz de ejecutar tareas de auditoría de seguridad, análisis de CVE y explotación controlada sin rechazos sistemáticos, manteniendo a la vez una precisión alta en el protocolo nativo de tool calling de Gemma 4. Según la model card, alcanza un 100% (6/6) en auditorías de seguridad sin rechazos y un 100% (8/8) en llamadas a herramientas nativas, incluyendo encadenamiento multi-turno.

Es relevante porque combina tres factores poco habituales en modelos de su tamaño: contexto de 262K tokens, formato de tool calling nativo y un proceso de entrenamiento documentado con métricas de validación monótonas. Forma parte de una familia de modelos del mismo autor (Onyx-12B, Lynx-E4B, Nyx-27B y Vex-35B-A3B) orientada a distintos perfiles de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (transformer denso, 48 capas) |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262K tokens nativo |
| Tipos de cuantizacion | BF16 (repo principal y MLX-bf16), MLX OptiQ 8-bit mixto, MLX OptiQ 6-bit mixto |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers 16-bit), MLX (bf16, OptiQ 8-bit y 6-bit) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 48 capas con 262K tokens de contexto nativo, heredado de la familia Gemma 4. El fine-tune se realizó mediante LoRA en BF16 completo (`load_in_4bit=False`, `r=16`, `lora_alpha=16`, `lora_dropout=0`), con 65,57M parámetros entrenables (0,55% del total) que posteriormente se fusionaron sin pérdida en 16 bits. El entrenamiento usó enmascaramiento de pérdida solo sobre respuestas (`train_on_responses_only`) y una longitud máxima de secuencia de 8192 tokens.

El dataset de entrenamiento consta de ~68,82M tokens tras deduplicación y limpieza: 98.980 muestras de `Vyber07/cyber-security` (61,10M tokens, con 885 rechazos filtrados), 8.260 muestras de `NousResearch/hermes-function-calling-v1` convertidas al protocolo nativo de Gemma 4 (7,79M tokens) y 334 trayectorias exitosas de `cx-cmu/agent_trajectories` (1,31M tokens, solo runs con recompensa suficiente). Se eliminaron 891 rechazos predefinidos y 2.523 ejecuciones fallidas de agente. El entrenamiento duró 1 época completa (6.589 pasos) con LR coseno de 5e-5, warmup del 5%, `adamw_8bit` y un pico de VRAM de 29,88 GiB en una A100-SXM4-40GB. La validación mostró una caída monótona de la pérdida en las 14 evaluaciones, de 1,0052 a 0,8600.

## Capacidades

- Generación de texto y razonamiento en el dominio de ciberseguridad (análisis de CVE, auditoría de código, detección blue-team).
- Tool calling nativo con el esquema `<|tool_call>` de Gemma 4, incluyendo encadenamiento multi-turno (8/8 en las pruebas del autor).
- Comportamiento agéntico multi-paso, validado con trayectorias de SWE-bench, Terminal-bench y MCP-bench.
- Capacidades multimodales de entrada imagen-texto (pipeline `image-text-to-text`), heredadas del modelo base.
- Funcionamiento sin rechazos en tareas de seguridad ofensiva y defensiva (6/6 en auditorías del autor).
- Modo thinking desactivable mediante `enable_thinking=False`; la model card menciona etiquetas think.
- Soporte exclusivamente en inglés.

## Casos de uso

- Auditoría de seguridad automatizada: el modelo analiza código y configuraciones en busca de vulnerabilidades y genera informes con contexto de hasta 262K tokens, lo que permite procesar repositorios completos en una sola pasada.
- Análisis de CVE y explotación controlada en laboratorio: puede razonar sobre vectores de ataque y redactar pruebas de concepto en entornos aislados, gracias al entrenamiento específico sobre datos de seguridad ofensiva.
- Agente de pentesting con tool calling: integrado en un orquestador que expone herramientas (escáneres, shells, APIs), el modelo encadena llamadas multi-turno de forma fiable según las pruebas del autor.
- Detección blue-team y triaje de alertas: clasifica eventos, correlaciona indicadores y propone reglas de detección, aprovechando el corpus de seguridad defensiva del dataset de entrenamiento.
- Automatización de pipelines de revisión de código en CI/CD: actúa como revisor de seguridad que invoca herramientas de análisis estático mediante function calling y comenta hallazgos en pull requests.
- Asistente local de seguridad en Apple Silicon: las variantes MLX OptiQ (6-bit y 8-bit) permiten ejecutar el modelo en 11,86-15,07 GB de memoria unificada a 19,76-24,96 tok/s, útil para analistas que trabajan con datos sensibles sin salir del equipo.
- Generación de trayectorias de agente para evaluación: sirve como modelo de referencia para probar frameworks agénticos con contexto largo y herramientas reales.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos localmente con `mlx-lm 0.32.2` en un Apple M1 Max de 64 GB, con `enable_thinking=False` y decodificación greedy (temperatura 0):

| Variante | Tamano disco | Tiempo de carga | Velocidad de prompt | Generacion | RAM pico | Auditoria de seguridad | Tool calling nativo |
|---|---|---|---|---|---|---|---|
| MLX-bf16 (sin perdida) | 22,21 GiB | 5,19 s | 134,42 tok/s | 12,66 tok/s | 24,03 GB | 6/6 (100%) | 8/8 (100%) |
| MLX-OptiQ-8bit (104x16b + 224x8b) | 13,94 GiB | 3,15 s | 192,58 tok/s | 19,76 tok/s | 15,07 GB | 6/6 (100%) | 8/8 (100%) |
| MLX-OptiQ-6bit (11x16b + 101x8b + 216x6b) | 10,93 GiB | no disponible | no disponible | 24,96 tok/s | 11,86 GB | 6/6 (100%) | 8/8 (100%) |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras de auditoría y tool calling son pruebas internas del autor sobre un conjunto reducido (6 y 8 casos respectivamente).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~24 GB (pesos de 22,28 GiB más overhead de activaciones y caché KV).
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S, RTX 6000 Ada; en consumer, RTX 4090 (24 GB) al límite, mejor con cuantización.
- Apple Silicon: variante MLX-bf16 requiere 32-64 GB de memoria unificada; OptiQ-8bit funciona desde 24-32 GB; OptiQ-6bit cabe en 16-24 GB.
- Despliegue: Transformers, vLLM, SGLang, MLX-LM, llama.cpp y Ollama no están confirmados explícitamente en la model card; el autor menciona vLLM y SGLang como opciones para el repo principal y MLX-LM para las variantes cuantizadas.
- Throughput medido: 12,66 tok/s (bf16), 19,76 tok/s (8-bit) y 24,96 tok/s (6-bit) en M1 Max; velocidad de prompt de 134-192 tok/s.
- Entrenamiento: el autor reporta un pico de 29,88 GiB en A100 40 GB con LoRA en BF16 y secuencia de 8192 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Styx-12B-CyberAgent | ~12B denso | 262K | Ciberseguridad agéntica, tool calling nativo | Apache 2.0 | Hugging Face (Transformers + MLX) |
| j4n4/Onyx-12B-CyberAgent | ~12B denso | no disponible | Ciberseguridad, abliterated puro | no disponible | Hugging Face |
| j4n4/Nyx-27B-CyberAgent | 27,4B denso | no disponible | Ciberseguridad de mayor capacidad | no disponible | Hugging Face |
| j4n4/Vex-35B-A3B-CyberAgent | 35,1B MoE | no disponible | Ciberseguridad con arquitectura MoE | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada; la comparación se limita a tamaño, arquitectura y enfoque.

## Limitaciones y advertencias

- El modelo está entrenado y etiquetado únicamente en inglés; el rendimiento en castellano u otros idiomas no está validado.
- Es un modelo abliterated y sin censura: puede generar contenido ofensivo, código de explotación real o instrucciones peligrosas. Su uso debe restringirse a entornos controlados, auditorías autorizadas y laboratorios.
- Riesgo de alucinación en detalles técnicos (números de CVE, versiones, rutas de explotación) no verificado por el autor; requiere validación humana en producción.
- Las métricas de 6/6 y 8/8 provienen de conjuntos de prueba muy reducidos y de un único entorno (Apple M1 Max con MLX), por lo que no son extrapolables a otros despliegues.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 y el modelo intermedio abliterated pueden arrastrar condiciones adicionales; conviene revisar los términos de `google/gemma-4-12B-it`.
- El contexto de 262K tokens es nativo del modelo base, pero el fine-tune se entrenó con secuencias de 8192 tokens; el rendimiento más allá de esa longitud no está verificado.
- No hay datos publicados de benchmarks estándar ni de evaluación de sesgos; la evaluación de seguridad del propio modelo es limitada.
- El repositorio tiene muy poca tracción (804 descargas, 1 like) y fue creado en diciembre de 2026, por lo que la comunidad y el soporte son mínimos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j4n4/Styx-12B-CyberAgent
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Modelo intermedio abliterated: https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-agentic-fable5-abliterated
- Variante MLX BF16: https://huggingface.co/j4n4/Styx-12B-CyberAgent-MLX-bf16
- Variante MLX OptiQ 8-bit: https://huggingface.co/j4n4/Styx-12B-CyberAgent-MLX-OptiQ-8bit
- Variante MLX OptiQ 6-bit: https://huggingface.co/j4n4/Styx-12B-CyberAgent-MLX-OptiQ-6bit
- Modelo hermano Onyx-12B: https://huggingface.co/j4n4/Onyx-12B-CyberAgent
- Modelo hermano Lynx-E4B: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent
- Modelo hermano Nyx-27B: https://huggingface.co/j4n4/Nyx-27B-CyberAgent
- Modelo hermano Vex-35B-A3B: https://huggingface.co/j4n4/Vex-35B-A3B-CyberAgent
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
