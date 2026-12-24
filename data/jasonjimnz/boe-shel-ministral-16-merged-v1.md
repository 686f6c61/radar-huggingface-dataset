# jasonjimnz/BOE-SHEL-ministral-16-merged-v1

## Resumen

BOE-SHEL-ministral-16-merged-v1 es un modelo de lenguaje de 8.019 millones de parámetros publicado por el usuario jasonjimnz en Hugging Face, obtenido al fusionar mediante PEFT (`merge_and_unload`) un adaptador LoRA sobre el checkpoint jasonjimnz/Ministral-8B-Instruct-2410. El resultado es un conjunto de pesos completos en formato safetensors orientado a generación de texto en el dominio legal en español, etiquetado con el identificador temático "boe-shel" (probablemente vinculado al Boletín Oficial del Estado y a alguna fuente legislativa) y perteneciente a una cadena iterativa denominada BOE-SHEL.

El modelo hereda la arquitectura Mistral/Ministral de 8.000 millones de parámetros con licencia MIT, lo que facilita su uso comercial y su despliegue con las herramientas estándar del ecosistema (transformers, vLLM, TGI, llama.cpp). Es relevante porque representa un ejemplo de ajuste fino legal en español de un modelo abierto pequeño y desplegable en hardware de consumo, si bien la información publicada es mínima: no hay evaluación cuantitativa, no se detalla el conjunto de datos ni la composición del entrenamiento, y no se documentan las capacidades efectivas tras el ajuste.

Conviene tratarlo como un checkpoint experimental de una cadena automática de entrenamiento: el autor indica que la publicación se generó de forma automática por su pipeline (`train/chain.py`), que el dataset es privado y que no existe ningún registro de eval todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Mistral/Ministral (heredada del modelo base; detalles de capas y atención no disponibles) |
| Parametros totales | 8.019.808.256 (8B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la documentación proporcionada (el modelo base Ministral-8B-Instruct-2410 soporta ventanas de 128K tokens, aunque este dato no se declara en la ficha del ajuste) |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; el autor no documenta cuantizaciones propias, aunque al derivar de un modelo Mistral son aplicables las cuantizaciones estándar de la comunidad: FP8, INT8, INT4, GGUF Q4/Q5/Q8) |
| Idiomas soportados | no disponibles (el tag `es` sugiere español como idioma objetivo del ajuste) |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos completos tras fusionar el LoRA) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base jasonjimnz/Ministral-8B-Instruct-2410, perteneciente a la familia Mistral. Se trata de un transformer decoder-only de 8.019 millones de parámetros con atención causal estándar. Sobre dicho checkpoint se entrenó un adaptador LoRA cuyo checkpoint se identifica como `ckpt-ministral-16-it1`, entrenado en GPUs dedicadas mediante un pipeline que consume datos en formato JSONL de tipo `messages`. Posteriormente, el adaptador se fusionó con `merge_and_unload` de PEFT, ejecutado en CPU para no consumir VRAM del nodo de entrenamiento (el autor menciona una GB10). El resultado son pesos completos en safetensors de 16,1 GB en el repositorio.

La cadena de entrenamiento es iterativa: cada iteración parte del merged de la anterior y se identifica como `BOE-SHEL`, con temática "16" e iteración 2 (v1). El dataset de entrenamiento es privado, generado como sub-dataset específico del tema y almacenado en RustFS, por lo que no se publica su composición, número de tokens ni si hubo fases de RLHF o DPO. No se documentan innovaciones técnicas propias del ajuste (ni decodificación especulativa, ni atención lineal, ni cambios arquitectónicos): el autor describe únicamente el procedimiento LoRA + merge. Tampoco se registra ningún proceso de evaluación posterior al ajuste.

## Capacidades

- Generación de texto en el dominio legal/administrativo, presumiblemente en español según los tags `legal` y `es`; el efecto real del ajuste no está cuantificado.
- Hereda de la base Ministral-8B-Instruct sus capacidades de razonamiento básico, generación de código, matemáticas elementales y conversación multi-turno, si bien tras el ajuste LoRA no hay medidas de retención de dichas capacidades.
- Formato conversacional: los datos de entrenamiento se estructuraron como conversaciones JSONL (`messages`), por lo que el modelo está orientado a inputs instructivos con roles.
- Soporte de tool calling / function calling: no documentado (la base Ministral lo soporta, pero la ficha no lo verifica tras el ajuste).
- Capacidades de agente y multi-step reasoning: no documentadas.
- Capacidades multilingües: no documentadas formalmente; el tag `es` indica foco en español.
- Capacidades especiales (modo reflexión, visión, audio): no disponibles.

## Casos de uso

- **Asistencia en consultas normativas y legislativas**: dado el foco "legal" y "boe-shel", puede utilizarse como primer filtro para redactar resúmenes o explicaciones de fragmentos normativos del BOE o de normativa relacionada; es adecuado por su tamaño (desplegable en una sola GPU) y porque no requiere herramientas propietarias, pero debe validarse contra la fuente original.
- **Generación de borradores de documentos administrativos**: redacción de solicitudes, oficios o memorandos internos con estilo formal en español, mediante prompts estructurados; adecuado como asistente de primera pasada antes de revisión humana.
- **Prototipado local de asistentes legales**: para equipos de investigación que quieran experimentar con modelos legales ajustados en un entorno cerrado (por ejemplo, Despachos con datos sensibles), el modelo cabe en una RTX 4090 en cuantización 4 bits (con la advertencia de falta de evals).
- **Extracción de información de textos administrativos**: con prompts de esquema fijo (JSON) puede intentar extraer fechas, identificadores de disposiciones o referencias normativas en documentos del BOE; conviene integrarlo en una pipeline con verificación y reintentos por riesgo de alucinación.
- **Punto de partida para futuras iteraciones de ajuste**: el propio autor documenta que es una iteración de una cadena (`ckpt-ministral-16-it1`), por lo que es un candidato natural como base para fine-tunes continuos en dominio legal con datos propios del equipo.
- **Investigación comparativa de insensibilización de sesgos mediante LoRA-merges**: útil como caso de estudio de pipeline LoRA + merge en formato safetensors con licencia MIT, replicable por investigadores que necesiten documentar su procedimiento.
- **Chatbot interno para consultas sobre normativa propia**: para intranets que almacenan manuales y políticas propias, puede desplegarse con vLLM o TGI y servir respuestas en español con prompts de grounding firmados, siempre con revisión posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "Evals: (sin eval registrado todavía)".

## Requisitos de hardware

- **VRAM estimada para inferencia**: en FP16/BF16, unos 16-17 GB de VRAM solo para pesos, más KV cache y activaciones (≈ 18-20 GB en práctica); en cuantización 8 bits, ≈ 9-10 GB; en 4 bits (GGUF Q4_K_M o AWQ), ≈ 5-6 GB.
- **GPU recomendadas**: A100 40/80 GB, H100, L40S o A6000 para servicio en producción con alta concurrencia; en consumer, una RTX 4090 24 GB o una RTX 3090 24 GB permiten cargar el modelo en FP16 sin problemas; en 4 bits cabe en una RTX 4080 16 GB e incluso en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070 12 GB) con decodificación lenta.
- **Cabe en GPU de consumo**: sí, en RTX 4090/3090 en FP16, y en CUDA consumer de 8-12 GB con cuantización 4 bits.
- **Opciones de despliegue**: transformers (ejemplo de la model card con `AutoModelForCausalLM`), vLLM (el autor menciona el nodo GB10 con vLLM), TGI (el tag `text-generation-inference` está presente), `endpoints_compatible`, llama.cpp con conversión a GGUF y Ollama mediante Modelfile derivado.
- **Latencia y throughput estimados**: no disponibles en la documentación del autor. En un escenario típico de un modelo 8B en RTX 4090 con vLLM se pueden esperar del orden de 1.000-2.000 tokens/s agregados con batching y decenas de tokens/s por usuario, pero son estimaciones razonables y no medidas por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOE-SHEL-ministral-16-merged-v1 | 8.019 M | no disponible | sin eval publicado | MIT | Hugging Face (0 descargas al publicar) |
| Ministral-8B-Instruct-2410 (base de esta ficha) | 8B | 128K (referencia de Mistral AI) | evals oficiales de Mistral (no recogidos aquí) | Mistral Research License (según modelo original; verificar) | ampliamente disponible |
| Llama 3.1 8B Instruct | 8B | 128K | MMLU ~68%, HumanEval ~72% (datos públicos de Meta) | Llama 3.1 Community License | disponible en HF y Ollama |
| Qwen2.5-7B-Instruct | 7B | 128K | MMLU ~70-75% (datos públicos de Alibaba) | Apache 2.0 | disponible en HF y Ollama |

La comparativa destaca que el modelo de esta ficha carece de métricas propias y de documentación sobre retención de capacidades tras el ajuste, mientras que las alternativas públicas sí publican evaluaciones; su ventaja específica es el dominio legal español y la licencia MIT.

## Limitaciones y advertencias

- **Riesgo de alucinación elevado en materia legal**: no hay evaluaciones que midan fidelidad factual; en un dominio donde los errores sobre fechas, disposiciones o referencias normativas son costosos, es indispensable supervisión humana y grounding con fuentes primarias.
- **Sesgos conocidos**: no documentados por el autor; hereda los sesgos de la base Mistral y, potencialmente, los del dataset privado de ajuste, cuya composición se desconoce.
- **Dataset privado y no reproducible**: la composición, tamaño y proceso de curación del dataset no se publican (almacenado en RustFS), lo que impide auditar el ajuste o reproducir el resultado.
- **Sin benchmarks ni documentación de retención**: no hay evidencia de que el ajuste LoRA no degrade capacidades generales (código, inglés, matemáticas) de la base.
- **Idioma y contexto**: el tag `es` sugiere foco en español, pero la ventana de contexto efectiva tras el ajuste no está verificada; el autor no la documenta.
- **Origen automático**: la publicación indica que fue generada automáticamente por `train/chain.py`, sin revisión humana aparente; se recomienda tratar esta ficha como "experimental" hasta que el autor publique evals.
- **Licencia**: MIT declarada por el autor, pero conviene verificar la licencia efectiva del modelo base Ministral-8B-Instruct-2410, ya que la proveniencia de Mistral AI puede imponer términos adicionales sobre el uso comercial que no se traslucen en el tag `mit` del repositorio.
- **Uso en producción**: no apto para uso directo sin evaluación previa; adecuado solo para prototipado o investigación controlada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-ministral-16-merged-v1
- Modelo base: https://huggingface.co/jasonjimnz/Ministral-8B-Instruct-2410 (enlace inferido del campo `base_model`, no verificado en la búsqueda web)
- Documentación de PEFT `merge_and_unload`: https://huggingface.co/docs/peft/main/en/package_reference/lora (referencia mencionada por el autor)
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información proporcionada.
