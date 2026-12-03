# bharatgenai/Patram1.5-7B

## Resumen

Patram1.5-7B es un modelo multimodal de tipo image-text-to-text desarrollado por BharatGen AI, orientado a la comprensión de documentos visuales, en particular documentos indios (formularios, facturas, tablas, gráficos y textos escaneados). El modelo combina un codificador visual con un modelo de lenguaje de aproximadamente 7.760 millones de parámetros (7,76 B), según los pesos publicados en safetensors, y está diseñado para tareas de extracción de pares clave-valor, respuesta a preguntas visuales (VQA), OCR, comprensión de tablas y gráficos, y conversación multi-turno con razonamiento en cadena de pensamiento.

El modelo se distribuye bajo licencia Apache 2.0 y se publica en Hugging Face con acceso restringido (gated), lo que obliga a aceptar las condiciones del autor antes de la descarga. Su relevancia actual radica en la escasez de modelos abiertos especializados en documentación administrativa india, un dominio con gran diversidad de idiomas, alfabetos y formatos, y en el creciente interés por pipelines de automatización documental que combinan OCR con razonamiento multimodal.

La información pública disponible no detalla la longitud de contexto, la composición exacta del dataset de entrenamiento ni los resultados de benchmarks, por lo que varios apartados de esta ficha se marcan explícitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text (codificador visual + modelo de lenguaje transformer); detalles internos no disponibles |
| Parametros totales | 7.760.786.896 (7,76 B, segun safetensors) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (segun la etiqueta de idioma del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers, requiere `trust_remote_code` por `custom_code`) |

## Arquitectura y entrenamiento

Patram1.5-7B es un modelo multimodal que procesa simultaneamente imagenes y texto (pipeline `image-text-to-text`), con un codificador visual acoplado a un modelo de lenguaje de 7,76 B de parametros. El repositorio incluye codigo personalizado (`custom_code`), por lo que la carga requiere `trust_remote_code=True` en `transformers`. Las etiquetas del modelo indican capacidades especificas de comprension de documentos visuales, extraccion de pares clave-valor, OCR, comprension de tablas y graficos, conversacion multi-turno y razonamiento en cadena de pensamiento.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, las tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. Cualquier afirmacion al respecto seria especulativa y, por tanto, se omite.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes de documentos.
- Comprension de documentos visuales (visual document understanding): formularios, facturas, recibos y documentos administrativos.
- Respuesta a preguntas visuales (visual question answering) sobre imagenes de documentos.
- Extraccion de pares clave-valor (key-value extraction) de documentos estructurados y semiestructurados.
- OCR integrado en el pipeline multimodal (lectura de texto en imagenes).
- Comprension de tablas y graficos (table understanding, chart understanding).
- Conversacion multi-turno con contexto visual persistente.
- Razonamiento en cadena de pensamiento (chain-of-thought reasoning) segun las etiquetas del modelo.
- Especializacion declarada en documentos indios (indian-documents).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning mas alla del CoT: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma; cobertura de idiomas indios no confirmada.

## Casos de uso

- Digitalizacion de formularios administrativos indios: el modelo puede recibir la imagen de un formulario escaneado y devolver los campos clave en formato estructurado, aprovechando su capacidad de extraccion clave-valor y OCR. Adecuado por su especializacion declarada en documentos indios.
- Procesamiento de facturas y recibos: extraccion de importes, fechas, emisores y lineas de detalle a partir de imagenes, integrable en pipelines contables automatizados.
- Atencion al cliente con soporte documental: el modelo puede mantener conversaciones multi-turno en las que el usuario adjunta documentos (por ejemplo, extractos o justificantes) y consulta sobre ellos, gracias a su soporte de chat multi-turno con entrada visual.
- Analisis de tablas y graficos en informes: interpretacion de tablas y graficos embebidos en PDFs o imagenes para responder preguntas analiticas sin transcripcion manual.
- Automatizacion de back-office en banca y seguros: lectura de solicitudes, polizas y comprobantes para prellenar sistemas internos, reduciendo la intervencion manual en la captura de datos.
- Asistentes de investigacion documental: consulta interactiva sobre colecciones de documentos escaneados, con razonamiento en cadena de pensamiento para justificar respuestas a partir de la evidencia visual.
- Verificacion KYC (know your customer): extraccion y validacion de datos de documentos de identidad y comprobantes de domicilio, con salida estructurada para sistemas de cumplimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 15,5 GB solo para pesos, mas overhead de activaciones y del codificador visual; en la practica se recomienda al menos 24 GB de VRAM.
- VRAM estimada con cuantizacion de 8 bits: en torno a 8-10 GB para pesos, mas overhead; no se publican variantes oficiales cuantizadas.
- VRAM estimada con cuantizacion de 4 bits: en torno a 4-6 GB para pesos, mas overhead; requiere convertir los pesos dado que el repo solo distribuye safetensors.
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegue en produccion con precision completa y lotes; L40S o A10G para inferencia con cuantizacion.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con margen limitado; en RTX 3090 (24 GB) de forma similar; en GPUs de 16 GB solo con cuantizacion.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via soportada de forma nativa; soporte de vLLM, TGI, llama.cpp u Ollama no confirmado en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Patram1.5-7B | 7,76 B | No disponible | Documentos visuales, especializado en documentos indios | Apache 2.0 | Hugging Face (gated) |
| Qwen2.5-VL-7B | ~7 B | No disponible en esta ficha | Vision-lenguaje generalista | Apache 2.0 | Hugging Face |
| InternVL2.5-8B | ~8 B | No disponible en esta ficha | Vision-lenguaje generalista | MIT (segun version) | Hugging Face |

La comparacion cuantitativa de rendimiento no es posible porque no se han publicado benchmarks de Patram1.5-7B en la informacion disponible. Frente a los modelos generalistas, Patram1.5-7B se diferencia por su especializacion declarada en documentacion india y por tareas concretas de extraccion clave-valor y comprension de tablas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado para documentos indios, puede presentar sesgos hacia formatos y tipografias de ese dominio.
- Riesgo de alucinacion: como todo modelo generativo multimodal, puede inventar valores en tareas de extraccion; se recomienda validacion posterior en produccion.
- Limitaciones de contexto e idioma: la etiqueta de idioma solo declara ingles; la cobertura real de idiomas indios no esta confirmada. La longitud de contexto no se publica.
- Licencia: Apache 2.0 permite uso comercial, pero el acceso es restringido (gated) y requiere aceptar las condiciones del autor en Hugging Face.
- Codigo personalizado: la carga requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar el codigo antes de desplegarlo.
- Ausencia de benchmarks publicos: dificulta la comparacion objetiva con alternativas y la estimacion de calidad en dominios concretos.
- Formato unico: solo se distribuyen pesos safetensors; no hay variantes GGUF ni cuantizadas oficiales, lo que complica el despliegue en entornos de bajos recursos.

## Enlaces

- Hugging Face: https://huggingface.co/bharatgenai/Patram1.5-7B
- Repositorio del autor en Hugging Face: https://huggingface.co/bharatgenai
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
