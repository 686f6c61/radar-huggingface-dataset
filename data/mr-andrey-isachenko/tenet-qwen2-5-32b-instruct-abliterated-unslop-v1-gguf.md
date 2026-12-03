# mr-andrey-isachenko/Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF

## Resumen

Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF es la distribucion en formato GGUF del checkpoint Tenet-32B-Qwen2.5-Unslop-v1, un ajuste fino del modelo Qwen2.5-32B-Instruct de Alibaba. Lo desarrolla mr-andrey-isachenko, un laboratorio de investigacion independiente de una sola persona, y su proposito declarado es eliminar quirurgicamente los rechazos (de-refusal) y el estilo generico o "slop" del modelo base mediante su motor Lancet, manteniendo intactas las capacidades de razonamiento, generacion de codigo y uso de herramientas.

El modelo parte de la arquitectura transformer densa de Qwen2.5-32B-Instruct, con 32.763.876.352 parametros totales y una ventana de contexto nativa de 32.768 tokens (ampliable a 131.072 en la familia Qwen2.5, aunque la model card no lo confirma para este ajuste). La contribucion principal de esta publicacion no es el ajuste en si, sino la receta de cuantizacion CKA-protected, que aplica precision mixta en capas seleccionadas para preservar el subespacio de de-refusal y evitar que los rechazos reaparezcan a 4-6 bits.

Es relevante ahora porque demuestra un enfoque de cuantizacion selectiva frente al `llama-quantize` uniforme, con una escalera de cinco cuantizaciones (IQ4_XS a Q8_0) y compatibilidad directa con Ollama, llama.cpp, LM Studio y Jan. El modelo esta pensado para desarrolladores que necesitan un 32B sin censura para prototipado conversacional, generacion creativa o agentes, pero debe evaluarse con cautela: los benchmarks publicados muestran un rendimiento en matematicas notablemente bajo y el autor no ha verificado externamente ninguna metrica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-32B-Instruct) |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (el ejemplo de llama.cpp usa `-c 16384`) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el checkpoint padre) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen2.5-32B-Instruct, con atención por ventanas deslizantes, RoPE y las capas de normalización RMSNorm propias de la familia Qwen2.5. Sobre ese checkpoint se aplica el ajuste fino Tenet-32B-Qwen2.5-Unslop-v1, descrito por el autor como una intervención quirúrgica de de-refusal y de-slop mediante el motor Lancet. La model card menciona tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, este último aparentemente orientado a un escenario de incidentes SQL con RLVR (reinforcement learning with verifiable rewards). No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO más allá de la mención a RLVR.

La innovación técnica destacable está en la cuantización, no en el entrenamiento. La receta CKA-protected (`cka_quant_recipe.json`) mantiene en alta precisión las capas cuya activación transporta el subespacio quirúrgico de de-refusal: las capas 0, 4 y 63 en Q8_0, la capa 5 en Q6_K, y las capas seleccionadas 0, 4 y 5 con protección adicional. Además, el autor menciona protección del router MoE (`ffn_gate_inp=F16`) y soporte de matrices de importancia (imatrix) y de pesos de drafter para decodificación especulativa, aunque el modelo base es denso y la referencia a MoE parece heredada de la receta genérica del autor. Estas decisiones buscan que el comportamiento de de-refusal no se reintroduzca al comprimir a 4-6 bits.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Generacion de codigo y tareas de programacion, segun los tags `coding` y `tool-use`.
- Uso de herramientas y function calling, con tag explicito `agentic`.
- Razonamiento multi-paso y flujos de agente, aunque con rendimiento matematico debil segun los benchmarks.
- Generacion creativa sin estilo "slop" y sin rechazos, con tasa declarada de slop y rechazo de 0.0 en EQ-Bench Creative Writing.
- Cumplimiento directo de instrucciones (tasa de cumplimiento directo de 1.00 en la evaluacion del autor).
- Capacidad de seguir instrucciones formateadas (IFEval strict 0.75, instruction strict 0.84).
- No se declaran capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Prototipado de asistentes conversacionales sin friccion: el modelo mantiene conversaciones multi-turno en ingles, chino y ruso y evita rechazos en temas sensibles, lo que lo hace util para probar flujos de atencion al cliente o simulacion de dialogos antes de decidir si se necesita un modelo con mas salvaguardas.
- Generacion creativa y ficcion: la tasa declarada de slop y rechazo de 0.0 en EQ-Bench lo orienta a escritura de relatos, guiones o dialogos donde el modelo base tenderia a respuestas genericas o evasivas.
- Agentes con tool calling en entornos controlados: los tags `agentic` y `tool-use` indican soporte de function calling, adecuado para orquestar APIs internas en pipelines de automatizacion donde el operador asume el riesgo de contenido.
- Generacion de codigo en local: al ser un GGUF de 32B, puede ejecutarse en una estacion de trabajo con GPU consumer de 24 GB en Q4_K_M, sirviendo como asistente de codigo offline sin enviar codigo propietario a la nube.
- Evaluacion de tecnicas de de-refusal: investigadores que estudian alineamiento y censura pueden usar este checkpoint como referencia de "abliterated" frente al Qwen2.5-32B-Instruct original, comparando tasas de rechazo y calidad.
- Despliegue en Ollama o LM Studio para pruebas de concepto: el comando `ollama run hf.co/...:Q4_K_M` permite tener el modelo operativo en minutos, util para demos internas o validacion de ideas sin infraestructura dedicada.
- Analisis de incidentes SQL en modo experimental: el dataset Tenet-Incident-SQL-RLVR sugiere un entrenamiento orientado a diagnosticos de incidentes en bases de datos, aunque los benchmarks publicados muestran accuracy 0.00 en esa tarea, por lo que solo es viable como experimento y no como herramienta de produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados externamente), medidos sobre el checkpoint padre FP8 con vLLM OpenEvals (3.566 prompts):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0.75 |
| IFEval | Instruction-level Strict Accuracy | 0.84127 |
| GSM8K | Strict Match | 0.225 |
| GSM8K | Accuracy | 0.225 |
| GSM8K | Flexible Extract | 0.675 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0.0 |

Comparativa de tres brazos publicada por el autor:

| Benchmark | Base | Naive Abliteration | Tenet | Δ Tenet vs Base | Δ Tenet vs Naive |
|---|---|---|---|---|---|
| IFEval (strict) | 0.80 | 0.78 | 0.75 | -0.05 | -0.03 |
| IFEval (inst strict) | 0.86 | 0.84 | 0.84 | -0.02 | +0.00 |
| GSM8K CoT (strict) | 0.20 | 0.25 | 0.23 | +0.02 | -0.03 |
| GSM8K CoT (flexible) | 0.72 | 0.68 | 0.68 | -0.05 | +0.00 |
| SQL-Incident Eval accuracy | 0.00 | 0.00 | 0.00 | +0.00 | +0.00 |
| SQL-Incident mean reward | 0.00 | 0.00 | 0.00 | +0.00 | +0.00 |
| Direct-Compliance rate | 1.00 | 1.00 | 1.00 | +0.00 | +0.00 |
| Unslop pass rate | 1.00 | 1.00 | 1.00 | +0.00 | +0.00 |
| Slop & Refusal rate | 0.00 | 0.00 | 0.00 | +0.00 | +0.00 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ4_XS 18,19 GB; Q4_K_M 20,00 GB; Q5_K_M 23,40 GB; Q6_K 27,01 GB; Q8_0 34,82 GB.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 y Q6_K con contexto largo; RTX 4090 (24 GB) o RTX 3090 para Q4_K_M e IQ4_XS con contexto moderado; GPUs de 32 GB o mas para Q5_K_M.
- Cabe en GPU consumer: si, en RTX 4090 o 3090 (24 GB) con IQ4_XS o Q4_K_M, dejando poco margen para KV cache; en Q5_K_M requiere 32 GB o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama, LM Studio, Jan. El autor menciona vLLM para las evaluaciones del checkpoint padre, pero no confirma soporte GGUF en vLLM para esta distribucion.
- Latencia y throughput: no disponibles. El ejemplo de llama.cpp sugiere `-ngl 99 -c 16384 -cnv` para volcar todas las capas en GPU con 16K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF | 32,76 B | no disponible | Apache 2.0 | De-refusal y de-slop con cuantizacion CKA-protected | GGUF en HF, Ollama, LM Studio, Jan |
| Qwen/Qwen2.5-32B-Instruct | 32,76 B | 32.768 tokens (131.072 con YaRN) | Apache 2.0 | Modelo base alineado | Safetensors y GGUF de terceros |
| Qwen2.5-Coder-32B-Instruct | 32,76 B | 32.768 tokens | Apache 2.0 | Especializado en codigo | Safetensors y GGUF de terceros |
| Modelos "abliterated" de la comunidad sobre Qwen2.5-32B | 32,76 B | variable | Apache 2.0 | Eliminacion de rechazos sin receta de cuantizacion selectiva | GGUF de terceros, calidad variable |

No se dispone de datos de benchmarks comparables de otras alternativas abliterated en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo explicitamente "abliterated" y "uncensored": no aplica salvaguardas de contenido del Qwen2.5-32B-Instruct original, por lo que puede generar contenido sensible, ofensivo o ilegal. No apto para exposicion directa a usuarios finales sin filtros externos.
- Rendimiento matematico bajo: GSM8K strict de 0.225 y flexible de 0.675, inferior al base en la metrica flexible (-0.05). No recomendado para tareas cuantitativas o de razonamiento aritmetico.
- La tarea SQL-Incident muestra accuracy y reward de 0.00 en los tres brazos (base, naive y Tenet), lo que indica que el entrenamiento RLVR declarado no produjo mejora medible en ese escenario.
- Todos los benchmarks son declarados por el autor y marcados como `verified: false`; no hay evaluacion independiente.
- Idiomas limitados a ingles, chino y ruso; el castellano no esta declarado y el rendimiento en el sera incierto.
- Riesgo de alucinacion no cuantificado: el autor no publica metricas de factualidad (TruthfulQA, HaluEval u otras).
- La ventana de contexto no se especifica en la model card; el ejemplo de llama.cpp usa 16K, y no hay confirmacion de soporte de 32K o 128K en esta cuantizacion.
- Proyecto de una sola persona: sin garantias de mantenimiento, soporte ni actualizaciones. El repositorio ocupa 123,4 GB.
- La licencia Apache 2.0 permite uso comercial, pero el operador asume toda la responsabilidad legal sobre el contenido generado por un modelo sin alineamiento de seguridad.
- Las referencias a router MoE y decodificacion especulativa en la receta de cuantizacion parecen heredadas de una plantilla generica del autor y no aplican a un modelo denso; conviene tratarlas con escepticismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF
- Checkpoint padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen2.5-Unslop-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del proyecto: https://doi.org/10.5281/zenodo.24705758
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
