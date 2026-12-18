# bartowski/DamiaPoquet_Nanbeige4.3-3B-SecOps-GGUF

## Resumen

DamiaPoquet/Nanbeige4.3-3B-SecOps es un ajuste fino (fine-tuning) del modelo base Nanbeige4.3-3B, desarrollado por DamiaPoquet y cuantizado a GGUF por bartowski. El modelo está especializado en operaciones de seguridad (SecOps): triaje de alertas SOC, redacción de consultas de detección y respuesta a preguntas de ciberseguridad. Se entrenó mediante la fusión de un adaptador LoRA sobre los pesos del modelo base, e incorpora un modo de razonamiento opcional (etiquetas think).

La relevancia de este modelo radica en su tamaño compacto (aproximadamente 3B-4B parámetros) combinado con una especialización vertical en ciberseguridad, lo que permite desplegarlo en entornos con recursos limitados manteniendo capacidades específicas del dominio. La cuantización GGUF facilita su ejecución en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con bucles (looped-transformer), una variante que reutiliza capas para aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. La información disponible no detalla la longitud de contexto ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformer con bucles) |
| Parametros totales | 4.169.800.704 (metadatos Hub); ~4B según model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con llama.cpp b13436), bfloat16 en el checkpoint original |

## Arquitectura y entrenamiento

El modelo se basa en Nanbeige4.3-3B, un transformer con arquitectura de bucles (looped-transformer), que aplica iterativamente un bloque de capas para incrementar la profundidad efectiva del modelo sin escalar linealmente el número de parámetros. El ajuste fino se realizó fusionando un adaptador LoRA en los pesos del modelo base, dando lugar a un checkpoint en bfloat16.

Los datos de entrenamiento provienen de múltiples datasets de ciberseguridad y razonamiento: tegridydev/opensec-triage, trendmicro-ailab/Primus-Reasoning, trendmicro-ailab/Primus-Instruct, jason-oneal/mitre-stix-cve-exploitdb-dataset-alpaca-chatml-harmony, AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1, Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset y darkknight25/Advanced_SIEM_Dataset, complementados con datasets generales de razonamiento y código como cais/mmlu, TIGER-Lab/MMLU-Pro, bespokelabs/Bespoke-Stratos-17k y m-a-p/CodeFeedback-Filtered-Instruction. Los tags indican uso de RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO (Group Relative Policy Optimization), técnicas de aprendizaje por refuerzo para mejorar el razonamiento. No se dispone de información sobre el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto orientada a ciberseguridad y operaciones de seguridad.
- Triaje de alertas SOC (Security Operations Center): clasificación y priorización de alertas.
- Redacción de consultas de detección (detection queries) para herramientas SIEM.
- Respuesta a preguntas técnicas de ciberseguridad.
- Modo de razonamiento opcional mediante etiquetas think.
- Soporte de tool calling / function calling con formato XML específico (etiquetas tools, tool_call, function, parameter).
- Capacidades de razonamiento general y matemáticas (entrenado con datasets MMLU, MMLU-Pro, Bespoke-Stratos).
- Generación de código (entrenado con CodeFeedback-Filtered-Instruction).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Triaje automatizado de alertas SOC: el modelo puede recibir una alerta de seguridad y clasificarla por severidad, tipo de amenaza y acción recomendada, aprovechando su entrenamiento específico en datasets de triaje SOC como opensec-triage y Advanced_SIEM_Dataset.
- Redacción de reglas y consultas de detección: genera consultas para SIEM (por ejemplo, sintaxis de búsqueda o reglas de correlación) a partir de descripciones en lenguaje natural, útil para analistas que necesitan crear detecciones rápidamente.
- Asistente de respuesta a incidentes: integrado mediante tool calling, puede consultar APIs de threat intelligence (MITRE STIX, CVE, ExploitDB) y sintetizar la información para guiar la respuesta.
- Formación y concienciación en ciberseguridad: responde preguntas técnicas sobre vulnerabilidades, vectores de ataque y buenas prácticas, sirviendo como base para chatbots educativos.
- Análisis de informes de vulnerabilidades: dado su entrenamiento con MITRE STIX y CVE, puede resumir y priorizar vulnerabilidades en función del contexto de una organización.
- Despliegue en entornos con recursos limitados: al ser un modelo de ~3B-4B parámetros cuantizado a GGUF (Q4_K_M de 2,68 GB), puede ejecutarse en estaciones de trabajo de analistas sin GPU dedicada o con GPU de consumo, permitiendo inferencia local sin enviar datos sensibles a la nube.
- Automatización de pipelines de seguridad con agentes: el soporte de tool calling y el modo de razonamiento permiten construir agentes multi-paso que consulten fuentes externas y tomen decisiones secuenciales en flujos de SecOps.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB para Q4_K_M, 3,2 GB para Q5_K_M, 4,4 GB para Q8_0 y 8,3 GB para bf16 (tamaños de archivo GGUF; la VRAM real incluye overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en GPUs con 4 GB o más de VRAM usando cuantizaciones Q4_K_M o inferiores; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (cuantización generada con release b13436), Ollama, vLLM (tag vllm en los metadatos), y cualquier runtime compatible con GGUF. El modelo base también puede servirse en bfloat16 con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo comparte categoría (modelos pequeños especializados en ciberseguridad, ~3B-4B parámetros, licencia Apache 2.0, formato GGUF) con otros ajustes finos de modelos base de tamaño similar, pero no se han encontrado comparativas publicadas en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado con datasets de ciberseguridad, puede presentar sesgos hacia terminología y escenarios de ese dominio.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje; en ciberseguridad, las alucinaciones sobre vulnerabilidades, CVE o procedimientos pueden tener consecuencias graves, por lo que se recomienda verificación humana.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados; no se garantiza un rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con las obligaciones de atribución correspondientes.
- Caveats para producción: el modelo es un ajuste fino fusionado (merged) de un modelo base de ~3B-4B parámetros; su capacidad de razonamiento complejo es limitada en comparación con modelos de mayor tamaño. El formato de tool calling es específico (XML con etiquetas tools/tool_call/function/parameter) y requiere adaptación en el cliente. El repositorio GGUF tiene un tamaño de 64 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario. No se han publicado evaluaciones formales de rendimiento en tareas de SecOps.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/DamiaPoquet_Nanbeige4.3-3B-SecOps-GGUF
- Modelo base (checkpoint original): https://huggingface.co/DamiaPoquet/Nanbeige4.3-3B-SecOps
- llama.cpp (release b13436): https://github.com/ggml-org/llama.cpp/releases/tag/b13436
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp/
