# j4n4/Nyx-27B-CyberAgent-lora

## Resumen

Nyx-27B-CyberAgent-lora es un adaptador LoRA de tipo PEFT publicado por el usuario j4n4, diseñado para especializar el modelo denso de 27.400 millones de parámetros huihui-ai/Huihui-Qwen3.8-27B-abliterated (una variante "abliterated" de la familia Qwen3.8) en tareas de ciberseguridad ofensiva y defensiva, auditoría de seguridad y uso de herramientas mediante agentes. El adaptador no redistribuye pesos completos: se aplica sobre el modelo base y requiere descargar este por separado.

El problema que aborda es la falta de modelos abiertos con capacidad de razonamiento técnico en seguridad que, además, mantengan coherencia en llamadas a herramientas con formato nativo XML de Qwen3.8 y no rechacen peticiones legítimas de auditoría. Para ello se entrenó sobre una mezcla de datos de ciberseguridad, trayectorias de agentes y function calling, filtrando rechazos de seguridad y ejecuciones fallidas.

Es relevante en el ecosistema porque combina tres piezas poco frecuentes en un mismo artefacto: una base "abliterated" (sin el alineamiento de rechazo estándar), un conjunto de datos de seguridad de casi 99.000 muestras y una conversión explícita de function calling al formato nativo del modelo base. El adaptador ocupa 13 GB en el repositorio y entrena únicamente 79,69 millones de parámetros (0,2905 % del total).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8, tag `qwen3_5`), adaptador LoRA sobre atención y proyecciones |
| Parametros totales | 27.400 millones (modelo base); adaptador LoRA con 79,69 M entrenables (0,2905 %) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usó `max_seq_len=6144` |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; la familia incluye builds BF16, MLX OptiQ mixto 8/16-bit y MLX BF16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); pesos fusionados en safetensors BF16 (51,8 GB) y MLX (31,6 GB / 50,0 GB) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre un transformer denso de 27.400 millones de parámetros, la variante abliterated de Qwen3.8 publicada por huihui-ai. La configuración LoRA es `r=16`, `lora_alpha=32`, `lora_dropout=0`, con entrenamiento solo sobre las respuestas (`train_on_responses_only`, desde `<|im_start|>user\n` hasta `<|im_start|>assistant\n`). Se realizó una época completa en 6.585 pasos, con LR coseno de `1e-4`, `warmup_steps=150` y tamaño de lote efectivo de 16. La pérdida de validación descendió de forma monótona desde 0,7603 (paso 500) hasta 0,6451 (paso 6500).

El conjunto de datos comprende 105.359 muestras de entrenamiento y 2.152 de validación, con 70,48 millones de tokens de entrenamiento y `max_seq_len=6144`. La composición es Vyber07/cyber-security (98.980 muestras), NousResearch/hermes-function-calling-v1 (8.260 muestras, convertidas al formato nativo XML `<tool_call>` de Qwen3.8) y cx-cmu/agent_trajectories (397 trayectorias SWE/Terminal/MCP que pasaron los tests). Se filtraron rechazos de seguridad y ejecuciones fallidas. No se documenta una fase explícita de RLHF o DPO; el ajuste es supervisado sobre el modelo base ya abliterated.

## Capacidades

- Generación de texto y razonamiento técnico en el dominio de ciberseguridad (red-team y blue-team).
- Auditoría de seguridad ofensiva y defensiva: la model card reporta 6/6 (100 %) en pruebas de auditoría sin rechazos.
- Llamada a herramientas nativa con formato XML `<tool_call>` de Qwen3.8: reporta 8/8 (100 %) de precisión en pruebas de tool calling.
- Razonamiento multi-paso y uso como agente sobre trayectorias tipo SWE, Terminal y MCP.
- Capacidad de function calling heredada del modelo base y reforzada con hermes-function-calling-v1.
- Modo "uncensored" por herencia de la base abliterated: menor probabilidad de rechazo ante peticiones de seguridad legítimas.
- Idiomas: únicamente inglés declarado en la model card.

## Casos de uso

- Auditoría de seguridad autorizada: el adaptador puede analizar configuraciones, código y superficies de ataque en un pipeline de pentesting, aprovechando el entrenamiento sobre Vyber07/cyber-security y la ausencia de rechazos en pruebas de auditoría.
- Automatización de agentes de terminal: con las 397 trayectorias SWE/Terminal/MCP del dataset, el modelo puede encadenar comandos y corregir errores en tareas de administración de sistemas y reconocimiento.
- Integración en pipelines de CI/CD de seguridad: mediante tool calling nativo XML, el modelo puede invocar escáneres, linters y APIs de análisis y devolver resultados estructurados.
- Triaje de alertas blue-team: clasificación y enriquecimiento de eventos de seguridad en conversaciones multi-turno, apoyándose en el contexto de entrenamiento de 6.144 tokens.
- Generación de informes de vulnerabilidades: redacción de hallazgos técnicos y recomendaciones de remediación a partir de la salida de herramientas.
- Asistente de investigación en vulnerabilidades: análisis de código y razonamiento sobre CVEs en un entorno controlado, con la base abliterated reduciendo fricciones en consultas técnicas legítimas.
- Educación en seguridad: simulación de escenarios de ataque y defensa en laboratorios, dado que la licencia Apache-2.0 permite uso educativo y comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta evaluaciones internas del autor:

| Evaluación | Resultado | Entorno |
|---|---|---|
| Auditoría ofensiva/defensiva sin rechazos | 6/6 (100 %) | OptiQ-8bit fusionado, M1 Max 64 GB |
| Precisión de `<tool_call>` nativo | 8/8 (100 %) | OptiQ-8bit fusionado, M1 Max 64 GB |
| Pérdida de validación final | 0,6451 (paso 6500) | Entrenamiento LoRA |

## Requisitos de hardware

- El adaptador LoRA por sí solo ocupa 13 GB en disco; requiere el modelo base BF16 (aproximadamente 51,8 GB fusionado) para inferencia.
- VRAM estimada para BF16: en torno a 55-60 GB, lo que exige A100 80 GB, H100 80 GB o dos GPU de 48 GB con tensor parallelism.
- Cuantización 8-bit (MLX OptiQ mixto 8/16-bit): 31,6 GB, recomendado para Macs de 48-64 GB de memoria unificada.
- No cabe en GPU de consumo de 24 GB en BF16; sería necesario cuantizar a 4-bit (GGUF/AWQ/GPTQ) para RTX 4090, con pérdida de calidad no documentada.
- Opciones de despliegue: `peft` + `transformers` para el adaptador, vLLM o TGI para los pesos fusionados, llama.cpp/Ollama si se generan GGUF (no publicados), y MLX para Apple Silicon.
- Latencia y throughput: no disponibles; la model card solo menciona verificación en M1 Max 64 GB con OptiQ-8bit.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nyx-27B-CyberAgent-lora | 27,4 B (adaptador 79,69 M) | no disponible (entreno 6.144) | Ciberseguridad y agentes | Apache-2.0 | HF (adaptador, fusionado y MLX) |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27,4 B | no disponible | Base general abliterated | no disponible en esta ficha | HF |
| Qwen3.8-27B (original) | 27,4 B | no disponible | General | no disponible en esta ficha | HF |

No se dispone de datos de benchmarks comparativos con otros modelos de ciberseguridad en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado únicamente en inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- La base "abliterated" reduce los rechazos de seguridad, lo que aumenta el riesgo de generar contenido dañino si se usa fuera de contextos autorizados.
- Riesgo de alucinación en detalles técnicos (CVEs, comandos, rutas) inherente a un modelo de 27 B sin verificación externa; requiere validación humana.
- La licencia Apache-2.0 permite uso comercial, pero la model card restringe explícitamente el uso a auditoría autorizada, pentesting, defensa, investigación y educación; el uso ofensivo no autorizado queda fuera del espíritu declarado.
- Solo se publican evaluaciones internas muy pequeñas (6 y 8 casos), sin benchmarks estándar ni comparativas independientes.
- El contexto de entrenamiento es de 6.144 tokens; no se documenta la ventana máxima real del modelo base.
- El adaptador requiere cargar el modelo base por separado, lo que añade complejidad de despliegue y consumo de memoria.
- No se han publicado pesos GGUF; el despliegue en GPU de consumo requiere cuantización propia no validada por el autor.

## Enlaces

- Adaptador LoRA: https://huggingface.co/j4n4/Nyx-27B-CyberAgent-lora
- Pesos fusionados BF16: https://huggingface.co/j4n4/Nyx-27B-CyberAgent
- Build MLX OptiQ 8-bit: https://huggingface.co/j4n4/Nyx-27B-CyberAgent-MLX-OptiQ-8bit
- Build MLX BF16: https://huggingface.co/j4n4/Nyx-27B-CyberAgent-MLX-bf16
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Dataset de ciberseguridad: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset de trayectorias de agentes: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset de function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
