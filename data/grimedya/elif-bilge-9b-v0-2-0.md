# GriMedya/Elif-Bilge-9B-v0.2.0

## Resumen

Elif-Bilge-9B-v0.2.0 es un modelo de lenguaje de 9.031 millones de parámetros especializado en conversación en turco, desarrollado por GriMedya sobre el modelo base BILGEM-AI/Bilge-9B-base. Está diseñado para mantener diálogos multi-turno en turco estándar de Estambul, con un foco explícito en la naturalidad del registro, la disciplina de parada mediante la etiqueta think y la coherencia de identidad conversacional.

El modelo se presenta como una iteración centrada en la calidad lingüística más que en el razonamiento complejo: la versión v0.2.0 prioriza la limpieza del turco, la ausencia de fugas de palabras o marcas extranjeras y la estabilidad en conversaciones de varias rondas. Las capacidades de conocimiento enciclopédico, razonamiento lógico y resolución de problemas numéricos se posponen a versiones posteriores según la hoja de ruta publicada.

Es relevante ahora porque cubre un nicho poco atendido en el ecosistema open source: asistentes conversacionales nativos en turco con licencia comunitaria específica, pesos safetensors y cuantizaciones GGUF listas para despliegue local. Su tamaño de 9B lo sitúa en el rango de ejecución en GPU de consumo con cuantización Q4_K_M.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, según tags) |
| Parámetros totales | 9.031.693.312 |
| Parámetros activos | no disponible (no es MoE según los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q8_0 (~9.5 GB) y Q4_K_M (~5.6 GB); además bfloat16 en safetensors |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (other) |
| Formato de pesos | safetensors, GGUF |
| Tokenizer | BOS=0, EOS=1, PAD=2; plantilla de chat con etiquetas im_start e im_end |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen3, con 9.031 millones de parámetros en bfloat16 y pesos publicados en safetensors (18,1 GB de repositorio). El tokenizer incorpora una plantilla de chat basada en las etiquetas im_start e im_end, con una asignación explícita de tokens especiales BOS=0, EOS=1 y PAD=2, y utiliza la etiqueta im_end como token de parada.

El entrenamiento parte del modelo base BILGEM-AI/Bilge-9B-base y aplica un ajuste fino orientado a diálogo en turco. La model card documenta una hoja de ruta por versiones: v0.1.0 estableció el esqueleto de diálogo y la consistencia de identidad; v0.2.0 añadió turco de Estambul depurado, disciplina de parada con im_end y una verificación ciega sobre 5.000 preguntas; v0.3.0 y v0.4.0 (planificadas) abordarán conocimiento, lógica, contexto multi-turno y resolución de problemas numéricos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en turco con registro natural y explicaciones claras.
- Diálogo multi-turno con uso del contexto previo y respuesta a preguntas de seguimiento.
- Ajuste del nivel de detalle: respuestas breves o explicaciones extendidas según la petición.
- Expresión de incertidumbre y solicitud de aclaración cuando la información no está verificada.
- Directrices de seguridad, privacidad personal y comunicación respetuosa.
- Identidad de personaje ("Elif Bilge") sin reclamar conciencia real ni recuerdos personales vividos.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo mantiene conversaciones multi-turno con contexto previo y un registro educado, adecuado para gestionar consultas frecuentes en centros de soporte turcos.
- Chatbot educativo de acompañamiento: puede responder preguntas cotidianas y de conocimiento general en turco, pidiendo aclaración cuando la consulta es ambigua, lo que encaja en tutores virtuales para estudiantes turcoparlantes.
- Despliegue local en estaciones de trabajo: con la cuantización Q4_K_M (~5.6 GB) se puede ejecutar en GPU de consumo para prototipos de asistentes personales sin conexión.
- Generación de contenido conversacional para medios y marketing: redacción de respuestas y guiones en turco estándar de Estambul con control del nivel de detalle.
- Moderación y reescritura de textos en turco: normalización de registro y detección de fugas de términos extranjeros, apoyándose en la verificación de higiene lingüística reportada por el autor.
- Investigación en PLN turco: modelo de referencia de 9B con licencia comunitaria para experimentos de ajuste fino, evaluación de diálogo y comparación con modelos multilingües en tareas turcas.

## Benchmarks y rendimiento

Resultados 0-shot medidos con EleutherAI lm-evaluation-harness según la model card:

| Benchmark | Puntuación 0-shot | Nota |
|---|---:|---|
| TurBLiMP | 95,51 % | Formas irregulares, marcadores y sufijos colgantes al 100 % |
| Belebele-TR | 70,56 % | Comprensión lectora en turco |
| XCOPA-TR | 68,00 % | Sentido común y causalidad |
| INCLUDE-TR | 53,28 % | Contexto cultural; Empresa 58,43 %, Ciencias Sociales 54,05 %, Ciencias 54,00 % |
| TurkishMMLU — Filosofía | 62,00 % | Muestra por asignatura |
| TurkishMMLU — Religión y Ética | 54,00 % | Muestra por asignatura |
| TurkishMMLU — Geografía | 49,00 % | Muestra por asignatura |
| TurkishMMLU — Historia | 42,00 % | Muestra por asignatura |
| TurkishMMLU — Lengua y Literatura Turca | 39,00 % | acc_norm |
| TurkishMMLU — Física/Biología/Matemáticas/Química | 33,00–37,00 % | Línea base de v0.2.0 |
| XNLI-TR | 42,41 % | Inferencia en lenguaje natural |
| GSM8K | 0,68 % | Matemáticas verbales en inglés, flexible-extract |
| IFEval | Instrucción: 36,09 % laxo / 33,24 % estricto; prompt: 25,59 % laxo / 21,48 % estricto | Seguimiento de instrucciones formativas |

No se dispone de comparaciones directas con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: ~18 GB en bfloat16 para los pesos completos; ~9,5 GB con GGUF Q8_0; ~5,6 GB con GGUF Q4_K_M.
- GPU recomendadas: A100 o H100 para bfloat16 con contexto largo; RTX 4090 (24 GB) para bfloat16 ajustado o Q8_0; RTX 3090/4080 para Q8_0; RTX 3060 12 GB o superiores para Q4_K_M.
- Cabe en GPU de consumo: sí, con Q4_K_M en tarjetas de 8 GB o más y con Q8_0 en tarjetas de 12 GB o más.
- Opciones de despliegue: transformers (>=5) con torch y accelerate, llama.cpp, Ollama (con Modelfile publicado), y text-generation-inference según los tags del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Elif-Bilge-9B-v0.2.0 | 9,03B | no disponible | tr | bilge-community-1.0 | Diálogo en turco |
| BILGEM-AI/Bilge-9B-base | 9B (según nombre) | no disponible | tr | no disponible | Modelo base del que deriva |
| Modelos Qwen3 de tamaño similar | ~8-9B | no disponible | multilingüe | Apache 2.0 (habitual en Qwen) | Propósito general multilingüe |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; los datos de los modelos de referencia deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- El rendimiento en turco varía según la tarea y el tipo de instrucción; las métricas publicadas corresponden a los conjuntos de evaluación indicados.
- No debe usarse como sustituto de evaluación experta en salud, derecho, seguridad u otras decisiones de alto impacto; las salidas importantes deben verificarse con fuentes independientes.
- El resultado de GSM8K (0,68 %) evidencia una capacidad muy limitada de razonamiento matemático multietapa; el autor lo atribuye a que v0.2.0 se centra en diálogo y pospone esa capa a v0.4.0+.
- IFEval bajo (21–36 %) indica seguimiento de instrucciones formativas todavía débil.
- Modelo monolingüe en turco: no se documenta soporte de otros idiomas.
- La longitud de contexto, la composición del dataset y los detalles de entrenamiento no están disponibles; deben confirmarse en la configuración del modelo.
- Licencia bilge-community-1.0: es una licencia comunitaria específica, no una licencia open source estándar; es imprescindible revisar los términos en https://bilge.gov.tr/license antes de uso comercial.
- Riesgo de alucinación inherente a modelos de 9B sin capa de razonamiento; la model card recomienda expresar incertidumbre, pero no garantiza corrección factual.
- Sesgos: no se documentan sesgos específicos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GriMedya/Elif-Bilge-9B-v0.2.0
- Repositorio GGUF: https://huggingface.co/GriMedya/Elif-Bilge-9B-v0.2.0-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia bilge-community-1.0: https://bilge.gov.tr/license
- Proyecto Bilge: https://bilge.gov.tr/license
