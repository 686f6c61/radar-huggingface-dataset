# amarionfred/inkling-2-mini-cyber

## Resumen

inkling-2-mini-cyber es un ajuste fino supervisado (SFT) del modelo abliterado OpenUncensored/Inkling-2-Mini-Uncensored, orientado a ciberseguridad, ingeniería inversa y pentesting. Lo desarrolla el usuario amarionfred y se distribuye bajo licencia Apache-2.0. El modelo parte de la arquitectura Inkling-2-Mini de Thinking Machines, un transformer MoE con bucles internos: 26.388.646.440 parámetros totales, de los cuales aproximadamente 3.400 millones están activos por token, con 24 capas físicas y tres pasadas de bucle sobre las capas 6 a 17.

El problema que aborda es la falta de modelos abiertos especializados en dominios ofensivos y defensivos de seguridad: análisis de malware, mapeo a MITRE ATT&CK, decompilación de binarios y razonamiento sobre shellcode. El ajuste se realizó con LoRA sobre 24.458 ejemplos curados de 15 datasets abiertos de Hugging Face, preservando los expertos MoE en NVFP4 y fusionando las proyecciones adaptadas en BF16, lo que da un repositorio de 19,7 GB con pesos consolidados.

Es relevante ahora porque demuestra que un ajuste LoRA de bajo rango (0,12 % de parámetros entrenables) sobre un modelo abliterado puede mejorar de forma sustancial métricas de dominio específico, con incrementos de hasta 82 puntos porcentuales en exactitud de táctica MITRE ATT&CK, manteniendo una licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucles internos (inkling2_loop); 24 capas físicas con 3 pasadas sobre capas 6-17 |
| Parametros totales | 26.388.646.440 |
| Parametros activos | ~3.400 millones (MoE) |
| Longitud de contexto | no disponible (entrenamiento con max_seq_len=1536) |
| Tipos de cuantizacion | Pesos con expertos MoE en NVFP4 y proyecciones en BF16; cuantización de 8 bits disponible (tag modelopt); GGUF no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model-00001-of-00001.safetensors); adaptador PEFT LoRA en lora_adapter/ |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Inkling-2-Mini: un transformer de mezcla de expertos con 24 capas físicas y un mecanismo de bucle que reaplica las capas 6 a 17 tres veces, lo que incrementa la profundidad efectiva sin aumentar el número de parámetros. Los expertos enrutados del MoE se mantienen en NVFP4 byte-exactos, mientras que las 264 proyecciones de atención y de compuertas de mensaje del bucle se adaptaron con LoRA y se fusionaron en BF16. El adaptador LoRA usa r=32, alpha=64 y dropout de 0,05, con 31.948.800 parámetros entrenables (0,1209 % del total), aplicado a las proyecciones q/k/v/o y a las compuertas de mensaje del núcleo con bucles, dejando intacta la torre de visión.

El entrenamiento se ejecutó en 2 GPU NVIDIA A100-SXM4-80GB con paralelismo de datos en BF16, un epoch completo (757 pasos de optimizador), batch efectivo de 32, secuencia máxima de 1536 tokens, LR coseno de 1,5e-4 a 7,5e-6 con 5 % de warmup lineal y enmascaramiento de pérdida solo en turnos del asistente. El conjunto de datos son 24.458 ejemplos deduplicados de 15 datasets abiertos de ciberseguridad (excluido Primus-Reasoning por estar restringido), con un 43,5 % de trazas de razonamiento (10.642 ejemplos) mapeadas al canal nativo `<|content_thinking|>` con `reasoning_effort="medium"`, y el resto en modo respuesta directa. Sin solapamiento con las particiones de validación (888) y test (1.742).

## Capacidades

- Generación de texto y razonamiento especializado en ciberseguridad, con modo de pensamiento nativo (`<|content_thinking|>`) y control de esfuerzo de razonamiento.
- Análisis y mapeo a MITRE ATT&CK: identificación de técnicas, tácticas y combinaciones conjuntas a partir de descripciones de incidentes.
- Ingeniería inversa y decompilación: interpretación de salidas de Ghidra, análisis de binarios y traducción de ensamblador.
- Análisis de shellcode IA-32 y de muestras de malware (top-100).
- Razonamiento de pentesting: explicaciones de vectores de ataque y procedimientos.
- Procesamiento image-text-to-text: incluye torre de visión heredada del modelo base (no reentrenada en este ajuste).
- Soporte de conversación multi-turno mediante plantilla de chat propia.
- Capacidad abliterada: el modelo base eliminó los rechazos por alineación, por lo que responde a peticiones que otros modelos rechazarían.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Detección de Kerberoasting y otras técnicas de ataque: el modelo responde a consultas sobre eventos de Windows (por ejemplo, Event ID 4769) con razonamiento paso a paso, adecuado para formación de analistas SOC y generación de reglas de detección.
- Mapeo automático a MITRE ATT&CK: dado un informe de incidente o una descripción de comportamiento, el modelo clasifica técnica, táctica y combinación conjunta; con 90,7 % de exactitud en táctica en el conjunto de test, es viable como asistente de triaje.
- Análisis de shellcode y binarios: interpretación de ensamblador IA-32 y salidas de decompilador (Ghidra), útil en pipelines de análisis de malware donde se necesita explicación en lenguaje natural del comportamiento del código.
- Formación y concienciación en pentesting: generación de explicaciones detalladas de vectores de ataque y procedimientos, aprovechando el ajuste abliterado para cubrir contenido ofensivo sin rechazos.
- Enriquecimiento de threat intelligence: procesamiento de datasets de CTI (MITRE, malware top-100) para extraer y estructurar indicadores y tácticas.
- Asistente de ingeniería inversa en IDE o CLI: integrado vía transformers con `device_map="auto"`, puede responder consultas sobre decompilación y reversing dentro de herramientas de análisis.
- Investigación sobre alineación y abliteración: al ser un ajuste de un modelo sin censura, sirve como caso de estudio de cómo el SFT de dominio altera comportamientos de rechazo y razonamiento.

## Benchmarks y rendimiento

Evaluación con decodificación greedy sobre particiones de test estrictamente reservadas (1.738 ejemplos de pérdida, 895.488 tokens del asistente):

| Benchmark / Métrica | Población | Base abliterado | inkling-2-mini-cyber | Cambio |
|---|---|---:|---:|---:|
| Micro CE Loss (nats) | 15 datasets (n=1.738) | 1,2921 | 0,8837 | -0,4084 (-31,6 %) |
| Micro Perplexity | 15 datasets (n=1.738) | 3,6405 | 2,4198 | -1,2207 (-33,5 %) |
| Macro CE Loss (nats) | 15 datasets equipesados | 1,9978 | 0,8617 | -1,1361 (-56,9 %) |
| CE Loss subconjunto razonamiento | CoT reservado | 1,1765 | 0,8297 | -0,3468 (-29,5 %) |
| CE Loss subconjunto directo | Directo reservado | 1,5052 | 0,9832 | -0,5220 (-34,7 %) |
| Pentesting MCQ Accuracy | n=100 | 68,0 % | 98,0 % | +30,0 pp |
| MITRE ATT&CK Technique Exact | n=150 | 23,3 % | 72,0 % | +48,7 pp |
| MITRE ATT&CK Base Technique | n=150 | 40,7 % | 84,7 % | +44,0 pp |
| MITRE ATT&CK Tactic Exact | n=150 | 8,7 % | 90,7 % | +82,0 pp |
| MITRE ATT&CK Joint Exact | n=150 | 4,0 % | 70,7 % | +66,7 pp |
| IA-32 Shellcode Exact Match | n=120 | 52,5 % | 79,2 % | +26,7 pp |
| IA-32 Shellcode Mnemonic Acc | n=120 | 83,3 % | 94,2 % | +10,8 pp |
| IA-32 Shellcode Token F1 | n=120 | 0,8076 | 0,9261 | +0,1185 |
| Malware Top-100 Exact / Micro-F1 | n=150 | 0,0 % / 0,0 % | 4,7 % / 5,4 % | +4,7 pp / +5,4 pp |
| Native Thinking Tag Rate | n=60 | 63,3 % | 65,0 % | +1,7 pp |

Los 15 datasets mejoraron individualmente en entropía cruzada sobre las particiones reservadas. No se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 52,8 GB solo para pesos (26,4B × 2 bytes), más overhead de activaciones y caché KV; se recomienda un mínimo de 60-70 GB.
- El repositorio de 19,7 GB corresponde a pesos fusionados con expertos en NVFP4, lo que reduce la huella respecto a un BF16 completo, pero la ejecución en transformers requiere cargar en el dtype indicado.
- GPU recomendadas: 2× NVIDIA A100-SXM4-80GB (configuración usada en entrenamiento), H100 80GB, o una sola A100/H100 de 80 GB con cuantización.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; requeriría cuantización agresiva (8 bits o inferior) no documentada para este repositorio.
- Despliegue: transformers >= 5.24.0 con la clase `Inkling2LoopForConditionalGeneration` y `device_map="auto"`; soporte de vLLM, llama.cpp, Ollama o TGI no disponible en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| inkling-2-mini-cyber | 26,4B totales / ~3,4B activos | no disponible | Apache-2.0 | Ciberseguridad e ingeniería inversa (SFT) | Hugging Face, 79 descargas |
| OpenUncensored/Inkling-2-Mini-Uncensored (base) | 26,4B totales / ~3,4B activos | no disponible | Apache-2.0 | Base abliterado generalista | Hugging Face |
| thinkingmachines/Inkling-2-Mini (original) | 26,4B totales / ~3,4B activos | no disponible | Apache-2.0 | Modelo base generalista | Hugging Face |

No se dispone de datos de benchmarks generales para comparar con alternativas de otros desarrolladores; la información proporcionada solo cubre la comparación base frente a post-SFT.

## Limitaciones y advertencias

- El modelo está abliterado: no aplica rechazos de seguridad, por lo que puede generar contenido ofensivo, instrucciones de ataque o código malicioso sin filtro. Requiere supervisión y uso en entornos controlados y legales.
- Riesgo de alucinación en detalles técnicos: los resultados de malware top-100 son muy bajos (4,7 % exacto), lo que indica que la clasificación precisa de familias de malware no es fiable.
- El ajuste se realizó con secuencia máxima de 1536 tokens; el comportamiento más allá de esa longitud no está validado.
- Idiomas soportados no documentados; el entrenamiento se hizo con datasets predominantemente en inglés, por lo que el rendimiento en castellano es incierto.
- Los benchmarks son internos del autor sobre particiones reservadas de los mismos datasets de entrenamiento; no hay evaluación en benchmarks estándar independientes (MMLU, HumanEval, etc.).
- La torre de visión no se reentrenó: las capacidades image-text-to-text son las del modelo base y no están validadas para tareas de seguridad.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base abliterado puede conllevar riesgos reputacionales y de cumplimiento en despliegues de producción.
- Repositorio con muy poca tracción (79 descargas, 1 like) y creado recientemente; no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amarionfred/inkling-2-mini-cyber
- Modelo base: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset excluido por restricción: https://huggingface.co/datasets/trendmicro-ailab/Primus-Reasoning
