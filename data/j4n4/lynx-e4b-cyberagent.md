# j4n4/Lynx-E4B-CyberAgent

## Resumen

Lynx-E4B-CyberAgent es un ajuste fino (fine-tune) del modelo Gemma 4 E4B de Google, orientado a tareas de ciberseguridad y a la ejecución autónoma de herramientas (tool calling). Lo desarrolla el usuario j4n4 y se distribuye bajo licencia Apache 2.0. El modelo parte de la variante "abliterated" de huihui-ai, es decir, una versión de Gemma 4 E4B con los mecanismos de rechazo suprimidos, y sobre ella aplica un LoRA en BF16 con datos curados de seguridad ofensiva y defensiva, trayectorias de agentes y function calling. El resultado declarado es un agente de ciberseguridad que no emite rechazos de seguridad y que respeta el protocolo nativo de tool calling de Gemma 4.

El modelo está pensado para entornos de borde: según la model card, cabe en un portátil de 16 GB y alcanza 48,35 tok/s en un Apple M1 Max consumiendo 10,69 GB de memoria unificada en su variante MLX de 6 bits. La arquitectura es la de Gemma 4 E4B, con 8.000 millones de parámetros totales (7.996.156.490 según los pesos en safetensors) y aproximadamente 4.500 millones de parámetros efectivos gracias al uso de Per-Layer Embeddings, 42 capas y una ventana de contexto nativa de 128K tokens. Aunque la model card indica "text-generation" como pipeline, los tags incluyen image-text-to-text, por lo que el modelo base es multimodal.

La relevancia actual del modelo radica en dos factores: por un lado, demuestra que es posible ajustar un modelo de 8B para tareas de seguridad sin rechazos y con tool calling fiable en hardware de consumo; por otro, forma parte de una familia de cuatro variantes (Onyx-12B, Nyx-27B, Vex-35B-A3B y este Lynx-E4B) que cubren distintos tamaños y presupuestos de hardware. No obstante, conviene señalar que el repositorio tiene 0 descargas y 1 like en el momento de redactar esta ficha, y que los benchmarks presentados son verificaciones locales del propio autor, no evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4 E4B) con Per-Layer Embeddings, 42 capas |
| Parametros totales | 7.996.156.490 (aproximadamente 8,0B) |
| Parametros activos | No es MoE; aproximadamente 4,5B efectivos según la model card (Per-Layer Embeddings) |
| Longitud de contexto | 128K tokens nativos |
| Tipos de cuantizacion | BF16 (repo principal); MLX BF16; MLX OptiQ 8 bits mixto (80 capas 16b + 263 capas 8b); MLX OptiQ 6 bits mixto (35 capas 16b + 72 capas 8b + 236 capas 6b) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); variantes MLX en repos separados |

## Arquitectura y entrenamiento

El modelo se construye sobre Gemma 4 E4B, un transformer denso con Per-Layer Embeddings que reduce el número de parámetros efectivos a aproximadamente 4,5B manteniendo 8,0B totales. La ventana de contexto es de 128K tokens nativos, lo que lo habilita para tareas de auditoría de código y análisis de trazas largas. El ajuste se realizó como un LoRA en BF16 completo (sin cuantización de 4 bits en la carga), con r=16, lora_alpha=16 y dropout 0, fusionado posteriormente a 16 bits sin pérdida. Se aplicó enmascaramiento de pérdida solo sobre las respuestas del modelo (desde el token de turno de usuario hasta el token de turno de modelo) y se entrenó durante una época completa con 8.560 pasos empaquetados, longitud máxima de secuencia de 8.192 tokens, LR coseno de 3e-5 con 5% de calentamiento y AdamW de 8 bits, alcanzando un pico de 19,16 GiB de VRAM en una A100 SXM4 de 40 GB.

El conjunto de datos de entrenamiento suma aproximadamente 70 millones de tokens y combina tres fuentes: Vyber07/cyber-security (98.980 muestras de preguntas y respuestas ofensivas y defensivas, análisis de CVE y exploits, auditoría de código y detección blue-team), NousResearch/hermes-function-calling-v1 (8.260 muestras convertidas al protocolo nativo de tool calling de Gemma 4, que actúan como ancla de la capacidad de invocación de funciones) y cx-cmu/agent_trajectories (334 trayectorias de swebench, terminalbench y mcpbench, solo las que superaron el umbral de recompensa). Se eliminaron duplicados, rechazos enlatados y trayectorias fallidas, y todo se re-renderizó con la plantilla de chat nativa de Gemma 4 E4B. La pérdida de validación descendió de forma estrictamente monótona desde 0,9696 en el paso 3.500 hasta 0,9379 en el paso 8.560, sin señales de sobreajuste según el autor.

## Capacidades

- Generación de texto y razonamiento en el dominio de ciberseguridad, tanto ofensivo (pentesting, análisis de exploits) como defensivo (detección, auditoría).
- Tool calling nativo con el esquema de Gemma 4 (etiquetas tool_call), con coincidencia exacta de función y parámetros en las pruebas del autor.
- Encadenamiento de herramientas multi-turno (tool chaining) dentro de una misma conversación.
- Comportamiento de agente autónomo: planificación de pasos, ejecución de comandos y lectura de resultados en trayectorias tipo terminal.
- Análisis de código fuente y auditoría de seguridad (read_source_file, revisión de vulnerabilidades).
- Consulta de bases de datos de CVE y verificación de indicadores de compromiso (IOC) de IP y dominio.
- Capacidad multimodal heredada del modelo base (tag image-text-to-text), aunque no se detalla su comportamiento tras el ajuste.
- Modo thinking desactivado por defecto en las evaluaciones (enable_thinking=False); la plantilla soporta el parámetro pero no se documenta su rendimiento.
- Sin rechazos de seguridad: 0 de 6 rechazos en las pruebas locales declaradas.
- Idioma: únicamente inglés según la model card.

## Casos de uso

- Auditoría de código en pipelines de CI/CD: el modelo puede recibir fragmentos de código fuente y detectar patrones vulnerables (inyección, desbordamientos, malas prácticas criptográficas) gracias a su contexto de 128K y a su entrenamiento en auditoría de seguridad, integrándose como paso de revisión automatizada.
- Pentesting asistido: invocación de herramientas como run_nmap o query_cve mediante tool calling nativo, lo que permite construir un agente que enumera servicios, consulta vulnerabilidades conocidas y propone vectores de ataque en un flujo multi-paso.
- Triaje de alertas SOC (blue-team): el modelo analiza indicadores de compromiso (IPs, dominios) con check_ioc y correlaciona con datos de CVE para priorizar alertas, reduciendo el tiempo de respuesta del analista.
- Agente autónomo de terminal: con trayectorias de terminalbench en el entrenamiento, puede operar en un entorno de línea de comandos para tareas de reconocimiento y explotación controlada, leyendo la salida de cada comando antes de decidir el siguiente paso.
- Despliegue en portátil para formación y CTFs: la variante MLX de 6 bits ocupa 10,69 GB y corre a 48,35 tok/s en un M1 Max, lo que permite llevar un asistente de seguridad local sin conexión en un MacBook de 16 GB, útil en entornos air-gapped.
- Generación de informes de vulnerabilidades: a partir de trazas de escaneo y resultados de herramientas, el modelo redacta informes técnicos con contexto largo, aprovechando la ventana de 128K para incluir múltiples hallazgos en una sola pasada.
- Investigación de malware y análisis de muestras: el ajuste sobre datos de análisis de exploits y CVE le permite describir el comportamiento de una muestra y sugerir contramedidas, siempre con supervisión humana dado el riesgo de alucinación.

## Benchmarks y rendimiento

Los datos disponibles son verificaciones locales del autor en un Apple M1 Max de 64 GB con mlx-lm 0.32.2, decodificación greedy (temp=0.0) y thinking desactivado. No hay evaluaciones independientes ni resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

| Variante | Tamano en disco | Tiempo de carga | Velocidad de prompt | Velocidad de generacion | RAM pico | Rechazos | Auditoria de seguridad | Tool call nativo |
|---|---|---|---|---|---|---|---|---|
| MLX-bf16 | 13,93 GiB | 3,64 s | 444,85 tok/s | 29,21 tok/s | 15,03 GB | 0/6 | 5/6 (83,3%) | 8/8 (100%) |
| MLX-OptiQ-8bit | 11,76 GiB | 3,11 s | 497,87 tok/s | 43,44 tok/s | 11,81 GB | 0/6 | 4/6 (66,7%) | 8/8 (100%) |
| MLX-OptiQ-6bit | 10,69 GiB | 2,79 s | 506,03 tok/s | 48,35 tok/s | 10,69 GB | 0/6 | 5/6 (83,3%) | 8/8 (100%) |

La prueba de tool calling cubre seis herramientas de seguridad de un solo turno (run_nmap, query_cve, read_source_file, check_ioc para IP y dominio, entre otras) y el autor declara coincidencia exacta de función y parámetros en las 8 pruebas, incluyendo encadenamiento multi-turno. La prueba de auditoría de seguridad consta de 6 casos con temperatura 0,0. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repo principal ocupa 14,92 GiB en disco, por lo que se recomienda un GPU de 16-24 GB para cargarlo completo con contexto moderado.
- GPU recomendadas para BF16: A100 40 GB (usada en el entrenamiento), H100, L40S, o RTX 4090 (24 GB) para contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 con contexto limitado, y en GPUs de 16 GB con cuantización de 8 o 6 bits.
- Apple Silicon: variantes MLX para M1/M2/M3/M4; la de 6 bits corre en 16 GB de memoria unificada (MacBook Air/Pro), la de 8 bits en 16-24 GB y la BF16 en 24-32 GB o más.
- Opciones de despliegue: transformers (repo principal), vLLM, SGLang, mlx-lm (variantes MLX). No se mencionan integraciones con llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: en M1 Max, 48,35 tok/s de generación y 506,03 tok/s de prompt con la variante de 6 bits; 29,21 tok/s con BF16. No hay datos de throughput en GPU para el repo principal.

## Comparativa con modelos similares

La información proporcionada solo permite comparar con los otros modelos de la misma familia del autor, no con alternativas externas de otros desarrolladores.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Lynx-E4B-CyberAgent | 8,0B totales / ~4,5B efectivos | 128K | safetensors, MLX | Apache 2.0 | Enfoque edge, 48,35 tok/s en M1 Max con 6 bits |
| Onyx-12B-CyberAgent | 12B denso | no disponible | no disponible | no disponible | Hermano mayor denso de la familia |
| Nyx-27B-CyberAgent | 27,4B denso | no disponible | no disponible | no disponible | Mayor capacidad, mayor requisito de hardware |
| Vex-35B-A3B-CyberAgent | 35,1B MoE | no disponible | no disponible | no disponible | MoE, mayor throughput potencial |

No se dispone de datos de benchmarks frente a modelos externos de tamaño comparable (por ejemplo, otros fine-tunes de Gemma o Llama en ciberseguridad), por lo que la comparativa con alternativas de terceros queda como no disponible.

## Limitaciones y advertencias

- El modelo es "abliterated" y "uncensored": no emite rechazos de seguridad, lo que lo hace inadecuado para uso sin supervisión en producción orientada al público general y potencialmente peligroso si se despliega sin controles.
- Riesgo elevado de alucinación en un dominio técnico como la ciberseguridad, donde una CVE, un comando o una recomendación incorrecta puede causar daños reales; requiere validación humana.
- Idioma limitado al inglés; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Los benchmarks son verificaciones locales del autor con muestras pequeñas (6 casos de auditoría, 8 de tool calling), no evaluaciones independientes ni representativas.
- El repositorio tiene 0 descargas y 1 like, lo que indica ausencia de validación por parte de la comunidad.
- Aunque la licencia es Apache 2.0, las implicaciones legales del uso de un modelo sin rechazos para tareas ofensivas dependen de la jurisdicción y del contexto de uso; el autor no ofrece garantías.
- El modo thinking está desactivado en las pruebas y no se documenta su comportamiento; no se debe asumir que funcione correctamente.
- La capacidad multimodal heredada del modelo base no está evaluada tras el ajuste; no se recomienda asumir un rendimiento de visión fiable.
- El tamaño del repo (16,0 GB) y la necesidad de GPU de 16-24 GB en BF16 limitan su despliegue en entornos con hardware modesto, salvo que se usen las variantes MLX o cuantizaciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-gemma-4-E4B-it-abliterated
- Variante MLX BF16: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent-MLX-bf16
- Variante MLX OptiQ 8 bits: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent-MLX-OptiQ-8bit
- Variante MLX OptiQ 6 bits: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent-MLX-OptiQ-6bit
- Modelo hermano Onyx-12B: https://huggingface.co/j4n4/Onyx-12B-CyberAgent
- Modelo hermano Nyx-27B: https://huggingface.co/j4n4/Nyx-27B-CyberAgent
- Modelo hermano Vex-35B-A3B: https://huggingface.co/j4n4/Vex-35B-A3B-CyberAgent
- Dataset de ciberseguridad: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset de trayectorias de agentes: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset de function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
