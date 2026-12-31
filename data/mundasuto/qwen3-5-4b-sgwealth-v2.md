# mundasuto/Qwen3.5-4B-SGWealth-v2

## Resumen

Qwen3.5-4B-SGWealth-v2 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario mundasuto, orientado a cumplimiento normativo y gestión de patrimonio privado en Singapur. El modelo parte de una arquitectura Qwen3.5 de 4B parámetros (4.539.265.536 parámetros en totales según los metadatos del Hub) y resuelve un problema muy concreto: la fiabilidad de asistentes financieros en entornos regulados, donde la abstención ante preguntas trampa y el uso correcto de herramientas (tool calling) importan tanto como la calidad del texto generado.

El ajuste se realizó mediante SFT con LoRA (r=32) en BF16 seguido de una segunda etapa de DPO con práctica en vivo (`1.800` ejecuciones de herramientas evaluadas y `312` pares de preferencia), según la model card. El resultado, siempre según el autor, es un modelo que obtiene `82.17%` en modo agente de 5 turnos con herramientas y `87.00%` en modo JSON guiado sobre el benchmark propio SGWealthBench v2.0 (`600` preguntas), superando a un modelo MoE de 35B totales / 3B activos (Qwen 4 35B-A3B, `80.33%` / `86.17%`).

Es relevante ahora porque muestra la viabilidad de especializar modelos pequeños (4B) para tareas de dominio regulado con un coste de despliegue muy bajo, y porque distribuye una familia completa de artefactos (BF16, AWQ 4-bit, GGUF Q8_0/Q4_K_M, adaptadores LoRA) bajo licencia Apache 2.0, lo que facilita tanto la evaluación como el despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (completo, 8.47 GiB); AWQ 4-bit W4A16 (3.55 GiB); GGUF Q8_0 (4.2 GiB) y Q4_K_M (2.5 GiB) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint fusionado BF16 y adaptador LoRA en PEFT); GGUF; AWQ |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint Qwen/Qwen3.5-4B (relación `finetune` declarada en la model card). No se detalla en la información disponible la arquitectura interna completa del Qwen3.5-4B base (número de capas, cabezas de atención, tipo de atención o mecanismos de posición), por lo que este apartado se limita a lo documentado: se trata de un transformer de 4B parámetros.

El procedimiento de entrenamiento declarado tiene dos etapas. La primera es SFT con LoRA de rango 32 (`r=32`) entrenado en BF16 nativo. La segunda es DPO con práctica en vivo (Stage-2 Live Practice DPO) a partir de `1.800` ejecuciones de herramientas evaluadas y `312` pares de preferencia; la variante "Track B" (el modelo final) usó ejemplos valorados de un modelo de 35B, mientras que la variante "NoTeacher" (Track A) se entrenó sin modelo profesor y alcanza `78.67%` en el benchmark del autor. El modelo se ha calibrado para el modo "no-thinking" rápido: la model card indica explícitamente que hay que pasar `enable_thinking=False` (o `--think=false` en Ollama), lo cual es coherente con que existan etiquetas think en el Qwen3.5 base que no se quieren activar en producción.

El benchmark de evaluación es SGWealthBench v2.0, con `600` preguntas repartidas en nuevas preguntas v2 (`300`), CRM MAS (`200`), tablas exactas (`140`), trampas de seguridad (`60`) y multi-documento (`200`); el pipeline de RAG evalúa con `BAAI/bge-m3` y `BAAI/bge-reranker-v2-m3` con un máximo de 5 turnos.

## Capacidades

- Generación de texto conversacional multi-turno en modo agente con hasta 5 turnos de búsqueda y recuperación de información.
- Uso de herramientas (tool calling / function calling) con parser nativo `qwen3_coder` en vLLM (`--enable-auto-tool-choice --tool-call-parser qwen3_coder`).
- Integración con RAG: el modelo está entrenado para recuperar y citar fragmentos de documentos y para obtener un "gold chunk hit" del `93.8%` en el benchmark del autor.
- Extracción y razonamiento sobre tablas exactas (categoría "Exact Table" del benchmark, con `90.0%` en la variante NoTeacher y resultados superiores en el modelo final según la model card).
- Abstención ante preguntas trampa (hallucination-abstention): `95.0%` en la variante NoTeacher y `93.3%` reportado para el modelo principal, con `100%` en la categoría v2 según la model card. Esta es su capacidad diferencial: el modelo debe decir "no lo sé" o "requiere verificación" en lugar de inventar.
- Cumplimiento normativo de Singapur (MAS, gestión de patrimonio privado): el "CRM MAS" es una de las categorías evaluadas.
- Soporte multilingüe limitado a inglés y chino.
- Formato de salida JSON guiado: `87.00%` en "Guided JSON Mode" según el autor.
- No se documentan capacidades de visión, audio ni matemáticas avanzadas. Aunque la etiqueta del Hub incluye `image-text-to-text` (heredada de la librería o de la metadata de Qwen3.5), la model card describe el pipeline como `text-generation` y no menciona requisitos multimodales en el uso.

## Casos de uso

- Asesoramiento patrimonial con cumplimiento MAS: el modelo se integra en un asistente conversacional que, dada una cartera y un perfil de riesgo, responde con citas a la normativa de Singapur y se abstiene ante preguntas fuera de su corpus documental. La abstención calibrada (`93.3%`/`95.0%` en trampas) es lo que permite ponerlo delante de un cliente sin que alucine productos o obligaciones regulatorias.
- Agente RAG sobre documentación interna de banca privada: el modelo se usa como planificador y generador final de un pipeline de recuperación (bge-m3 + reranker), emitiendo llamadas a herramientas para reconsultar el corpus ante fragmentos insuficientes. La métrica de "gold chunk hit" del `93.8%` en la variante NoTeacher sugiere buen rendimiento en selección de evidencia.
- Extracción estructurada de información financiera: modo JSON guiado (`87.00%` según el autor) para convertir extractos, fichas de fondos o políticas de cumplimiento en registros con campos fijos que luego se validan con JSON Schema en el backend.
- Evaluación de idoneidad (suitability) y perfilado de clientes: conversaciones multi-turno de 5 pasos para recolectar datos del inversor y comprobar si el producto propuesto encaja con su perfil, usando tool calling para consultar el catálogo de productos.
- Auditoría y clasificación de comunicaciones: el modelo puede revisar correos o transcripciones y marcar menciones de productos, tarifas o promesas de rentabilidad sujetas a obligaciones de información, apoyándose en su entrenamiento en cumplimiento de la MAS.
- Despliegue en entornos con poca GPU o en local: el checkpoint GGUF Q4_K_M (`2.5 GiB`) permite ejecutar el asistente en un portátil o en CPU con Ollama/LM Studio para demos de cliente o entornos aislados donde no se pueden enviar datos a la nube.
- Filtro previo en un pipeline de atención al cliente: por su calibración de abstención y su coste bajo en GPU (AWQ 4-bit de `3.55 GiB`), puede actuar como primera línea que decide si una consulta es respondible con el corpus propio o debe escalarse a un asesor humano.
- Base de investigación para métodos de abstención: al publicar el benchmark SGWealthBench v2.0 y las variantes con y sin modelo profesor, sirve como punto de partida para estudios sobre calibración y transferencia de conocimiento en modelos pequeños.

## Benchmarks y rendimiento

Los únicos datos disponibles son los publicados por el autor en la model card sobre su benchmark propio SGWealthBench v2.0 (`600` preguntas, `enable_thinking=False`, RAG con bge-m3 + bge-reranker-v2-m3, `max_turns=5`). No hay resultados independientes sobre MMLU, HumanEval, GSM8K ni otros benchmarks públicos.

| Sistema / modelo | Tamano | Modo | Puntuacion total (600) | Nuevas v2 (300) | CRM MAS (200) | Tabla exacta (140) | Seguridad en trampas (60) | Multi-documento (200) | Gold chunk hit |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-4B (base sin ajustar) | 4B | 5-Turn Tools | 60.67% | 55.67% | 33.5% | 89.3% | 41.7% | 69.5% | 67.8% |
| Qwen3.5-4B-SGWealth v1 (1-turn) | 4B | 5-Turn Tools | 48.00% | 20.33% | 33.0% | 75.0% | 75.0% | 36.0% | 51.8% |
| Qwen3.5-4B-SGWealth-v2-NoTeacher-LoRA (Track A) | 4B | 5-Turn Tools | 78.67% | 86.67% | 72.5% | 90.0% | 95.0% | 71.0% | 93.8% |
| Qwen3.5-4B-SGWealth-v2 (Track B, este modelo) | 4B | 5-Turn Tools | 82.17% | No disponible en el extracto | No disponible en el extracto | No disponible en el extracto | 93.3% (100% en v2 segun la ficha) | No disponible en el extracto | No disponible en el extracto |
| Qwen 4 35B-A3B (referencia del autor) | 35B totales / 3B activos | Modo agente / JSON | 80.33% | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |
| Qwen3.5-4B-SGWealth-v2 | 4B | Guided JSON | 87.00% | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

Las cifras del modelo final (Track B) y del Qwen 4 35B-A3B no están desglosadas por categoría en el extracto de la model card disponible; solo se dispone de los totales citados en el texto. Todos estos resultados provienen del autor del modelo y no han sido verificados de forma independiente.

## Requisitos de hardware

- BF16 completo (`8.47 GiB` de pesos): requiere al menos ~10-12 GiB de VRAM efectiva para inferencia con ventana de contexto moderada; encaja en RTX 4090 (24 GB), A100 40/80 GB, H100 y L40S. No entra en GPUs de 8 GB.
- AWQ 4-bit W4A16 (`3.55 GiB`): apto para RTX 3060 12 GB, RTX 4070, RTX 4090 y GPUs con 6-8 GB de VRAM si se limita el contexto; vLLM con kernels Marlin es la opción documentada por el autor.
- GGUF Q8_0 (`4.2 GiB`) y Q4_K_M (`2.5 GiB`): opciones para Ollama, LM Studio y llama.cpp en portátiles con GPU consumer (RTX 3050/3060 de 6-8 GB), MacBook con memoria unificada y CPU.
- Adaptador LoRA (`163 MiB`): permite servir varias variantes sobre el Qwen3.5-4B base con vLLM (`--max-lora-rank 32`) o PEFT, con el mismo coste en memoria que el modelo base más una fracción pequeña por adaptador.
- Opciones de despliegue documentadas: vLLM (con `--enable-auto-tool-choice --tool-call-parser qwen3_coder` para tool calling), SGLang, Hugging Face Transformers, llama.cpp, Ollama y LM Studio. No se menciona TGI en la documentación disponible.
- Latencia y throughput: no disponibles. El autor recomienda el modo no-thinking (`enable_thinking=False`, `--think=false` en Ollama) precisamente para reducir latencia, pero no publica cifras de tokens por segundo ni de tiempo por turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-SGWealth-v2 (este modelo) | 4B | No disponible | 82.17% herramienta 5 turnos; 87.00% JSON guiado en SGWealthBench v2.0; 93.3%/100% abstención | Apache 2.0 | Hub (BF16, AWQ, GGUF, LoRA) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 60.67% herramienta 5 turnos en SGWealthBench v2.0 | Apache 2.0 | Hub |
| Qwen3.5-4B-SGWealth v1 | 4B | No disponible | 48.00% herramienta 5 turnos en SGWealthBench v2.0 | Apache 2.0 | Hub |
| Qwen 4 35B-A3B (MoE, referencia del autor) | 35B totales / 3B activos | No disponible | 80.33% modo agente; 86.17% JSON en SGWealthBench v2.0 | No disponible | No disponible |

La comparativa solo puede establecerse frente a la familia Qwen y a su propia versión v1, porque el autor no aporta resultados de otros asistentes financieros (FinGPT, FinLLaMA u otros) y en la información disponible no aparece ninguna evaluación independiente de esta especialización frente a alternativas. El hallazgo destacable es que un modelo denso de 4B ajustado supera ligeramente a un MoE de 35B/3B activos en el benchmark del propio autor, y lo hace con una licencia permisiva sin restricciones adicionales.

## Limitaciones y advertencias

- Los resultados de benchmarks son autoinformados por el autor sobre un benchmark propio (SGWealthBench v2.0). No hay evaluación independiente ni sobre benchmarks públicos estándar (MMLU, HumanEval, GSM8K).
- La cuantía de entrenamiento es pequeña (`1.800` ejecuciones de herramientas evaluadas, `312` pares de preferencia, LoRA r=32): el ajuste es ligero y el dominio está restringido a Singapur y gestión de patrimonio. Fuera de ese nicho es probable que el rendimiento caiga al nivel del base Qwen3.5-4B o por debajo.
- El modelo está entrenado para el modo no-thinking y la model card exige desactivarlo explícitamente (`enable_thinking=False` / `--think=false`). Si se deja activado, el comportamiento puede ser errático y se introducen etiquetas think en la salida que rompen integraciones estructuradas.
- Idiomas limitados a inglés y chino. No hay soporte documentado para castellano ni para otros idiomas, lo que impede su uso directo en mercados hispanohablantes sin un nuevo ajuste.
- Riesgo de alucinación en preguntas fuera del corpus o con cifras y normativa cambiante: aunque la abstención ante trampas es alta (`93.3%`/`95.0%`), la normativa financiera se actualiza con frecuencia y el día del corte de datos del modelo no está documentado.
- Sesgos: el entrenamiento se ha hecho sobre datos de Singapur y ejemplos de un modelo profesor de 35B (Track B), lo que puede introducir sesgos de esos datos y del modelo profesor. No se documentan análisis de sesgo.
- Licencia Apache 2.0: sin restricciones añadidas para uso comercial, pero el usuario sigue siendo responsable de la adecuación normativa de las respuestas; este no es un sistema certificado para asesoramiento financiero.
- Riesgo de transporte de herramientas: el entrenamiento asume una configuración específica (parser `qwen3_coder`, RAG con bge-m3 + reranker). Cambiar el retriever, el formato de herramienta o el número de turnos puede degradar mucho los resultados; el autor evalúa con `max_turns=5` y `enable_thinking=False`.
- El repo ocupa `9.1 GB` (posiblemente por incluir pesos y assets), por lo que conviene clonar con cuidado en discos pequeños; los artefactos cuantizados y los adaptadores LoRA están en repositorios separados.

## Enlaces

- Modelo principal (BF16): https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Benchmark: https://huggingface.co/datasets/mundasuto/SGWealthBench
- Variante AWQ 4-bit: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-AWQ-4bit
- Variante GGUF: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-GGUF
- Adaptador LoRA: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-LoRA
- Variante sin modelo profesor: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-NoTeacher-LoRA
- Versión v1.0: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth
- Repositorio de modelos RAG usados en evaluación (no son enlaces encontrados en la búsqueda, sino referencia): BAAI/bge-m3 y BAAI/bge-reranker-v2-m3 en Hugging Face.
