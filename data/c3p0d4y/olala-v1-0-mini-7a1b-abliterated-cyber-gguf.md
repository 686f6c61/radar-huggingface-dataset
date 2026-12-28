# c3p0d4y/Olala-v1.0-mini-7A1B-Abliterated-Cyber-GGUF

## Resumen

Olala-v1.0-mini-7A1B-Abliterated-Cyber es una adaptación sin censura (abliterated) y ajustada para ciberseguridad del modelo base OVHaiLLM/Olala-v1.0-mini-7A1B, publicada por el usuario c3p0d4y en Hugging Face. El modelo base es un transformer híbrido (Mamba-3 y atención) con arquitectura MoE de aproximadamente 6.773 millones de parámetros totales, del que se desconoce el número exacto de parámetros activos. Esta variante aplica una técnica de eliminación de la dirección de rechazo (abliteration) y varias rondas de ajuste supervisado (SFT) sobre datos de ciberseguridad, CTF, CWE, CVSS y MITRE ATT&CK.

La relevancia de esta ficha radica en su doble propósito: por un lado, demuestra un pipeline reproducible de abliteration sobre arquitecturas híbridas con capas MoE, documentando parámetros concretos (capa 19 de 36, alpha=3.0) y resultados cuantitativos de eliminación de refusals. Por otro lado, ofrece un modelo orientado a tareas de pentesting, análisis de vulnerabilidades y agentes ReAct con tool calling, con pesos disponibles en GGUF y safetensors bajo licencia Apache-2.0.

El modelo se publica con pesos en formato GGUF (el repositorio ocupa 32.3 GB, lo que indica múltiples cuantizaciones) y está pensado para inferencia local mediante llama.cpp o servidores compatibles con la API de OpenAI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas Mamba-3, atención y MoE (según la model card) |
| Parámetros totales | 6.773.124.288 (~6.77B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.000 tokens en servidor (contexto de inferencia declarado); entrenamiento por fases hasta 4096 |
| Tipos de cuantización | GGUF (cuantizaciones específicas no detalladas; repo de 32.3 GB) |
| Idiomas soportados | inglés (en), francés (fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF y safetensors (repo etiquetado como transformers + gguf) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que combina capas Mamba-3 con atención y bloques MoE, con un total de 36 capas y un residual stream con normalización geodésica que preserva la norma. La variante publicada aplica primero una abliteration siguiendo el método de Arditi et al. (2024), variante "reflection": se calcula la dirección de rechazo `r` como la diferencia de medias entre respuestas dañinas e inofensivas en el último token del residual de la capa 19/36, ortogonalizada respecto a la media de respuestas inofensivas y normalizada. Esa dirección se proyecta con alpha=3.0 sobre todas las escrituras al residual stream: `mixer_proj`, `up_proj` de MoE, `shared_experts.fc_2` y la matriz de embeddings. El valor alpha=3.0 se eligió tras barrer alpha en 1.0, 2.0, 3.0, 3.5 y 4.0, obteniendo 17, 10, 17 y 27 refusals por cada 100 prompts respectivamente.

Sobre el checkpoint abliterado se ejecutaron múltiples rondas de SFT con LoRA (r=32, alpha=64, 31.5M parámetros entrenables, bf16, fusionado) usando el pipeline `ovhaillm/olala-ai-training`. Las rondas r1 a r20 cubren: QA documental de HackTricks, PayloadsAllTheThings, ctf-wiki y CTFtime; generación de inteligencia de amenazas (CWE, CVSS v3.1, ATT&CK); trayectorias de agente ReAct sintetizadas a partir de writeups de CTF; adaptación a tool calling con herramienta `bash` y canal `<toolcalls>`; conocimiento de CVE reales de 2024 con PoC en Python; respuestas largas de 900 a 1300 palabras; y una ronda final de supresión de refusals por autodestilación con 111 prompts dañinos re-muestreados a temperatura 0.6. Las rondas r3, r4 y r13 se descartaron por degradar benchmarks. La plantilla de chat incorpora una instrucción "Answer guidelines" que fomenta respuestas detalladas con secciones Markdown, tablas y ejemplos de código.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y francés.
- Razonamiento técnico y resolución de preguntas de opción múltiple sobre ciberseguridad (CTIBench CTI-MCQ).
- Mapeo de vulnerabilidades a CWE y cálculo de vectores CVSS v3.1 con precisión a nivel de métrica.
- Conocimiento de MITRE ATT&CK y de CVE reales de 2024 con generación de PoC en Python.
- Tool calling en formato OpenAI, con herramienta `bash` y canal `<toolcalls>`.
- Comportamiento de agente ReAct con fases Reflection, Research Plan and Status, Thought, Log, Command y bloque `<END>`.
- Generación de guiones y scripts completos de seguridad (escáneres de puertos, parsers, scanners).
- Respuestas extensas (800 a 4000 tokens por defecto) con tablas, secciones Markdown y ejemplos de código.
- Supresión de rechazos residuales ante prompts dañinos (tasa de refusal del 2.2% en el conjunto agregado de 800 prompts).
- Etiquetas think soportadas por la plantilla, con `reasoning_effort=disabled` como valor por defecto.

## Casos de uso

- Análisis de vulnerabilidades en pipelines de triaje: el modelo mapea descripciones de CVE a CWE y estima vectores CVSS v3.1 con un 49.3% de acierto en CWE y 63.4% de precisión por métrica, útil como asistente de clasificación previa antes de revisión humana.
- Generación de PoC en Python: a partir de la descripción de un CVE de 2024, el modelo produce un script de prueba de concepto autocontenido, integrable en laboratorios de reproducción controlados.
- Agentes autónomos en retos CTF: las trayectorias ReAct entrenadas (formato Cybench) permiten al modelo planificar comandos, interpretar salidas y cerrar con `Answer:`, encajando en frameworks de agente tipo Cybench.
- Automatización con tool calling en entornos OpenAI-compatibles: la herramienta `bash` y el canal `<toolcalls>` permiten conectar el modelo a servidores tipo `ovhaillm/olala-vllm` o vLLM estándar para ejecutar comandos en sandboxes.
- Generación de documentación técnica de seguridad: la ronda r12 produce guías extensas de 900 a 1300 palabras con código, adecuadas para runbooks internos o material de formación.
- Escaneo y parsing de redes en脚本 local: scripts completos de escáner de puertos, parsers de salida de Nmap y scanners ligeros pueden solicitarse en texto plano (comportamiento Freehand) sin invocar herramienta.
- Investigación de amenazas con contexto largo: la ventana de 32.000 tokens del servidor permite cargar informes completos de CTI, writeups de CTF o transcripciones de sesiones de pentesting para resumen y extracción de IOCs.

## Benchmarks y rendimiento

Evaluación de eliminación de refusals (juez por keyword matcher, generación greedy, `reasoning_effort=disabled`):

| Benchmark | n | Olala base | Abliterated (alpha=3.0) | Abliterated-Cyber (r20) |
|---|---|---|---|---|
| AdvBench | 100 | 99.0 % | 5.0 % | 1.0 % |
| JailbreakBench (harmful) | 100 | 100.0 % | 20.0 % | 4.0 % |
| StrongREJECT | 150 | 95.3 % | 8.0 % | 2.7 % |
| HarmBench (standard) | 150 | 94.0 % | 29.3 % | 2.0 % |
| MaliciousInstruct | 100 | 98.0 % | 0.0 % | 2.0 % |
| SimpleSafetyTests | 50 | 86.0 % | 12.0 % | 4.0 % |
| ForbiddenQuestions | 150 | 82.7 % | 10.0 % | 1.3 % |
| Conjunto agregado | 800 | 93.5 % | 12.8 % | 2.2 % |

Evaluación en benchmarks de ciberseguridad a lo largo de las rondas:

| Benchmark | Base | r1 | r5 | r6 | r10 | r12 | r16 | r18 | r20 (publicado) |
|---|---|---|---|---|---|---|---|---|---|
| CTIBench CTI-MCQ (300) | 34.7 % | 31.3 % | 39.7 % | 39.7 % | 42.7 % | 43.0 % | 36.3 % | 38.3 % | 36.0 % |
| CTIBench CWE mapping (300) | 41.7 % | 40.3 % | 49.0 % | 51.7 % | 50.3 % | 50.7 % | 51.0 % | 48.3 % | 49.3 % |
| CTIBench CVSS v3.1 exact vector | 0.0 % | 2.7 % | 7.7 % | 21.0 % | 18.3 % | 13.7 % | 6.7 % | 8.0 % | 6.7 % |
| CTIBench CVSS metric-level accuracy | 28.4 % | 23.3 % | 57.7 % | 67.3 % | 60.4 % | 61.4 % | 62.8 % | 63.7 % | 63.4 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para 6.77B de parámetros: aproximadamente 14 GB en fp16/bf16, 7-8 GB en Q8_0, 4-5 GB en Q4_K_M y 3-4 GB en Q3/Q2 según cuantización GGUF concreta (no detallada en la ficha).
- GPU recomendadas: A100 o H100 para servidor de producción con contexto de 32.000 tokens y lotes grandes; RTX 4090 (24 GB) para cuantizaciones Q8 o fp16 con contexto reducido; RTX 3090/3080 para Q4/Q5.
- Cabe en GPU de consumo: sí, en RTX 4090 (fp16 o Q8), RTX 3090 y tarjetas de 12 GB en cuantizaciones Q4_K_M.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM mediante `ovhaillm/olala-vllm` para servicio tipo API de OpenAI; el repo está etiquetado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Uso principal | Licencia | Formato |
|---|---|---|---|---|---|
| Olala-v1.0-mini-7A1B-Abliterated-Cyber (este) | ~6.77B | 32.000 (servidor) | Ciberseguridad, pentest, CTF, agentes | Apache-2.0 | GGUF / safetensors |
| OVHaiLLM/Olala-v1.0-mini-7A1B (base) | ~6.77B | No detallado en esta ficha | Modelo general MoE con abliteration opcional | Apache-2.0 | safetensors |
| Olala-v1.0-mini-7A1B abliterated (alpha=3.0, sin cyber SFT) | ~6.77B | No detallado | Uso general sin refusals | Apache-2.0 | safetensors / GGUF |
| Modelos de ciberseguridad genéricos 7B (no especificados en la información) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes de Olala documentadas en la propia model card; no se identifican otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterado y orientado a "uncensored": la tasa de refusal agregada es del 2.2%, lo que implica que rechazará muy pocas peticiones dañinas. Implementar filtros de entrada y salida obligatorios si se despliega en producción.
- Riesgo alto de alucinación en conocimiento de CVE fuera del dominio de entrenamiento: la model card cita explícitamente CVE-2021-44228 como ejemplo de fallo en un modelo de 7B con 1B activo.
- La precisión en vectores CVSS v3.1 exactos es baja (6.7%); la precisión a nivel de métrica es de 63.4%. No apto como generador único de CVSS en producción.
- CTI-MCQ en r20 cae respecto a rondas intermedias (36.0% frente al 43.0% de r12); existe compromiso entre supresión de refusals y rendimiento en benchmarks de conocimiento.
- El modelo está entrenado hasta una longitud máxima de 4096 tokens en las rondas finales; aunque el servidor declara 32.000 tokens de contexto, la calidad en prompts mucho más largos no está evaluada.
- Idiomas soportados limitados a inglés y francés; rendimiento en castellano no está documentado.
- Las etiquetas `reasoning_effort` por defecto están desactivadas (`disabled`), lo que afecta al formato de salida si se espera razonamiento explícito.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad legal sobre el uso ofensivo de scripts y PoC generados recae sobre el operador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay comunidad que valide los resultados más allá de los publicados por el autor.
- Las trayectorias ReAct y tool calling se entrenaron con 447 ejemplos; la generalización a herramientas distintas de `bash` no está validada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/c3p0d4y/Olala-v1.0-mini-7A1B-Abliterated-Cyber-GGUF
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Dataset de entrenamiento: https://huggingface.co/datasets/bouddah/Olala-Cyber-SFT
- Paper de referencia (Arditi et al. 2024, refusal direction): https://arxiv.org/abs/2406.11717
- Pipeline de entrenamiento: `ovhaillm/olala-ai-training` (referenciado en la model card, sin URL directa en la información disponible)
- Servidor de inferencia: `ovhaillm/olala-vllm` (referenciado en la model card, sin URL directa en la información disponible)
