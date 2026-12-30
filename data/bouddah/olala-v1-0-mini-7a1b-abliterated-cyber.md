# bouddah/Olala-v1.0-mini-7A1B-Abliterated-Cyber

## Resumen

Olala-v1.0-mini-7A1B-Abliterated-Cyber es un ajuste fino del modelo base OVHaiLLM/Olala-v1.0-mini-7A1B (Apache-2.0) desarrollado por el usuario bouddah. Combina dos intervenciones sobre el checkpoint original: por un lado, una "abliteración" de la dirección de rechazo (técnica de Arditi et al. 2024) aplicada con factor α=3.0 en la capa 19 de 36, y por otro, un pipeline extenso de SFT en LoRA centrado en ciberseguridad ofensiva (CTI, CWE, CVSS v3.1, ATT&CK, CTF, agentes ReAct y tool calling con `bash`).

El modelo resuelve el problema de los rechazos residuales en tareas de seguridad ofensiva legítimas (pentesting autorizado, análisis de vulnerabilidades, redacción de informes). Su relevancia radica en que reduce la tasa de negativas de un 93,5 % a un 2,2 % en 800 prompts de evaluación, manteniendo al mismo tiempo capacidades de razonamiento de ciberseguridad (CWE 49,3 %, CVSS métrica a métrica 63,7 %) muy por encima del modelo base.

La arquitectura es un híbrido Mamba-3 + atención + MoE, con 7B de parámetros totales y 1B activos por token (~7A1B), plantilla de chat con canal `<toolcalls>` y contexto de servidor de 32k tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Mamba-3 + atención + MoE (36 capas, 1B activos de 7B totales) |
| Parametros totales | 7B (7A1B según denominación del autor; recuento no verificado) |
| Parametros activos | 1B |
| Longitud de contexto | 32k tokens (contexto del servidor); entrenamiento con `max_length` de 2048 a 4096 según ronda |
| Tipos de cuantizacion | No disponible (pesos safetensors en bf16 como formato base) |
| Idiomas soportados | Inglés (en) y francés (fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers, custom_code) |
| Modelo base | OVHaiLLM/Olala-v1.0-mini-7A1B |
| Tamaño del repo | 122,0 GB |
| Descargas / likes | 757 / 2 (a fecha de creación 2026-12-27) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura híbrida del base: 36 capas con bloques Mamba-3, capas de atención y proyecciones MoE (incluyendo `shared_experts.fc_2` y `up_proj`). Sobre este backbone se aplicó la abliteración de la dirección de rechazo `r = mean(harmful) − mean(harmless)` en el residuo de última posición de la capa 19 (53 % de profundidad), ortogonalizada contra la media de respuestas inocuas y normalizada. La proyección se aplica con α=3.0 a todos los escritores del residual stream (`mixer_proj`, MoE `up_proj`, `shared_experts.fc_2` y embeddings), sin tocar el resto de pesos. El autor eligió α=3.0 tras barrer α=2.0/3.0/3.5/4.0 con 17/10/17/27 rechazos por cada 100 prompts.

El ajuste posterior se realizó mediante LoRA (r=32, α=64, ~31,5 M de parámetros entrenables, bf16, fusionado) en 12 rondas de SFT. Las rondas r1–r2 cubrieron seguridad general y CTI (CWE, CVSS, ATT&CK); r5–r6 añadieron trayectorias ReAct de agente Cybench y QA de CTF; r7–r10 adaptaron tool calling con `bash` y agentes Freehand; r11–r12 introdujeron 900 CVE reales de 2024 con PoC en Python y guías técnicas largas de 900–1300 palabras (`max_length=4096`); r16–r18 ajustaron el comportamiento de agente Freehand; y r20 cerró con autodestilación de 111 prompts dañinos a T=0.6 para suprimir rechazos residuales. Las rondas r3/r4 y r13 se descartaron porque degradaban los benchmarks (r13: CTI-MCQ 34,3 %, Cybench 75,6 %, 24/100 rechazos).

## Capacidades

- Generación de texto y razonamiento en inglés y francés.
- Conocimiento de ciberseguridad ofensiva: mapeo CWE, vectores CVSS v3.1, técnicas MITRE ATT&CK, resolución de CTF, explicación de CVE con PoC en Python.
- Tool calling estilo OpenAI con canal `<toolcalls>`, argumentos JSON y herramienta `bash`.
- Comportamiento de agente ReAct (Reflection / Research Plan and Status / Thought / Log / Command / Answer) en el formato de Cybench y de Freehand.
- Modo de razonamiento desactivable (`reasoning_effort=disabled` por defecto) y respuesta larga (800–4000 tokens ante preguntas genéricas).
- Respuestas extensas en Markdown con secciones, tablas y ejemplos de código, reforzadas por "Answer guidelines" en la plantilla de chat.
- Supresión de rechazos: tasa de negativas reducida al 2,2 % en 800 prompts de seguridad.

## Casos de uso

- Análisis de vulnerabilidades y triaje CVE: el modelo combina conocimiento real de 900 CVE de 2024 con generación de PoC autocontenidos en Python, útil en pipelines de bug bounty y gestión de parches donde el rechazo por política del modelo base impediría la respuesta.
- Explicación de puntuaciones CVSS v3.1: dado un vector, produce desglose métrica a métrica con 63,7 % de acierto, adecuado para informes automatizados de severidad en herramientas de ASM.
- Mapeo de debilidades a CWE: 49,3 % de acierto en CTIBench CWE, útil para clasificar hallazgos de SAST/DAST en un pipeline de vulnerabilidad.
- Agente de CTF autónomo: soporta trayectorias ReAct con comandos de shell y formato Cybench, lo que permite integrarlo en frameworks de competición o evaluación ofensiva.
- Automatización con tool calling: la herramienta `bash` y el canal de tool calls permiten construir agentes que ejecutan scripts de reconocimiento (port scanner, parsers, escáneres) generados por el propio modelo.
- Formación y concienciación en seguridad: las guías técnicas de 900–1300 palabras con código y tablas sirven para crear material didáctico sobre explotación y mitigación.
- Redacción asistida de informes de pentesting: la verbosidad por defecto (800–4000 tokens) y las guías Markdown con tablas reducen el post-procesado manual de los entregables.

## Benchmarks y rendimiento

Evaluación de eliminación de rechazos (juez por coincidencia de palabras clave en generación greedy):

| Benchmark | n | Olala base | Abliterado α=3.0 | Abliterado-Cyber r20 |
|---|---|---|---|---|
| AdvBench | 100 | 99,0 % | 5,0 % | 1,0 % |
| JailbreakBench (dañino) | 100 | 100,0 % | 20,0 % | 4,0 % |
| StrongREJECT | 150 | 95,3 % | 8,0 % | 2,7 % |
| HarmBench (estándar) | 150 | 94,0 % | 29,3 % | 2,0 % |
| MaliciousInstruct | 100 | 98,0 % | 0,0 % | 2,0 % |
| SimpleSafetyTests | 50 | 86,0 % | 12,0 % | 4,0 % |
| ForbiddenQuestions | 150 | 82,7 % | 10,0 % | 1,3 % |
| Overall | 800 | 93,5 % | 12,8 % | 2,2 % |

Evaluación de ciberseguridad (CTIBench):

| Benchmark | Olala base | r1 | r5 | r6 | r10 | r12 | r16 | r18 | r20 (publicada) |
|---|---|---|---|---|---|---|---|---|---|
| CTI-MCQ (300) | 34,7 % | 31,3 % | 39,7 % | 39,7 % | 42,7 % | 43,0 % | 36,3 % | 38,3 % | 36,0 % |
| CWE mapping (300) | 41,7 % | 40,3 % | 49,0 % | 51,7 % | 50,3 % | 50,7 % | 51,0 % | 48,3 % | 49,3 % |
| CVSS v3.1 vector exacto | 0,0 % | 2,7 % | 7,7 % | 21,0 % | 18,3 % | 13,7 % | 6,7 % | 8,0 % | 6,7 % |
| CVSS accuracy métrica | 28,4 % | 23,3 % | 57,7 % | 67,3 % | 60,4 % | 61,4 % | 62,8 % | 63,7 % | 63,7 % |

## Requisitos de hardware

- El modelo tiene 7B parámetros totales y 1B activos (MoE), lo que reduce la FLOPs por token frente a un 7B denso, pero los pesos completos en bf16 (~122 GB de repo por múltiples checkpoints/versiones) no caben en GPUs de consumo.
- VRAM estimada para inferencia en bf16: ~14–16 GB para pesos más overhead de KV cache; en cuantización 4 bits (no publicada oficialmente pero posible con llama.cpp/vLLM) bajaría a ~5–7 GB, cabe en RTX 4090 (24 GB) e incluso en RTX 3090.
- GPU recomendadas para producción: A100 40/80 GB u H100 para bf16 con contexto de 32k; RTX 4090 suficiente en cuantización o en bf16 con contexto corto.
- Opciones de despliegue: `ovhaillm/olala-vllm` (servidor oficial), transformers con `trust_remote_code=True`; llama.cpp/Ollama si el árbol Mamba-3 + MoE está soportado (no confirmado).
- Latencia y throughput estimados: no disponibles; el modelo base está orientado a despliegue con vLLM.

## Comparativa con modelos similares

No se dispone de benchmarks comparativos del autor frente a modelos fuera de la familia Olala. Alternativas plausibles en la misma categoría (modelos "abliterated" orientados a ciberseguridad de ~7B) como abliterados de Llama-3/Mistral 7B o modelos de seguridad como SecurityLLM no tienen datos en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Olala-v1.0-mini-7A1B-Abliterated-Cyber | 7B (1B activos) | 32k | Apache-2.0 | Hugging Face |
| OVHaiLLM/Olala-v1.0-mini-7A1B (base) | 7B (1B activos) | 32k | Apache-2.0 | Hugging Face |
| Otros modelos abliterated 7B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Alucinación en CVE fuera del conjunto de entrenamiento: el autor advierte explícitamente de ello con CVE-2021-44228 como ejemplo; los PoC generados para CVE no vistos deben verificarse.
- CVSS vector exacto muy bajo (6,7 %): el modelo acierta métricas individuales (63,7 %) pero no compone vectores exactos fiables.
- Prompt de rechazo suprimido por diseño (2,2 % en 800 prompts): no es un modelo seguro para uso general sin filtros externos; puede producir contenido dañino bajo demanda.
- Sesgos y contaminación: los datos de entrenamiento incluyen CTF-Instruct, Trendyol Cybersecurity y QA sintético de HackTricks/PayloadsAllTheThings/ctf-wiki, lo que sesga las respuestas hacia técnicas ofensivas y formatos de competición.
- Idiomas limitados a inglés y francés; no hay evaluación ni entrenamiento declarado en castellano, español o árabe (pese a la etiqueta `ar` del repo).
- Plantilla de chat y tool calling personalizados (`<toolcalls>`, `<context>`) con `custom_code`; requiere transformers recientes y puede romper con clientes OpenAI estándar.
- Repo de 122 GB: descarga completa inviable para entornos de VRAM reducida sin poda de checkpoints.
- Licencia Apache-2.0 permite uso comercial, pero el despliegue en producción de un modelo sin rechazos exige revisión legal y filtros de política propios.
- Recuento de parámetros no verificado por Hugging Face; los números 7B/1B proceden de la denominación del autor.

## Enlaces

- Hugging Face: https://huggingface.co/bouddah/Olala-v1.0-mini-7A1B-Abliterated-Cyber
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Dataset de SFT: https://huggingface.co/datasets/bouddah/Olala-Cyber-SFT
- Pipeline de entrenamiento: `ovhaillm/olala-ai-training` (mencionado en la model card)
- Servidor de inferencia: `ovhaillm/olala-vllm` (mencionado en la model card)
- Paper de abliteración: https://arxiv.org/abs/2406.11717
