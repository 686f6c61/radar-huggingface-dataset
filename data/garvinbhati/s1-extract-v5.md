# GarvinBhati/s1-extract-v5

## Resumen

s1-extract-v5 es un modelo de extraccion de informacion estructurada derivado de Qwen3.5-35B-A3B mediante poda de expertos y ajuste fino en tres etapas. El autor, GarvinBhati, reduce los 256 expertos enrutados por capa del modelo base a solo 52, manteniendo 8 activos por token mas el experto compartido, lo que deja el modelo por debajo de los 9.000 millones de parametros (8.974.758.528 exactamente) y lo almacena en FP8 con formato de bloque 128 propio de Qwen. El resultado es un extractor especializado que recibe un contexto, una pregunta y un esquema JSON, y devuelve un unico objeto JSON conforme a ese esquema.

El modelo resuelve el problema de convertir documentos, imagenes (facturas, nominas, extractos) y audio (llamadas, reuniones) en datos estructurados verificables. Para ello se ajusto con LoRA de rango 32 sobre las proyecciones de atencion, atencion lineal y experto compartido, dejando congelados los expertos enrutados y el router. La etapa final incorpora transcripciones de reuniones y documentos OCR del split de entrenamiento del dataset SOB (interfaze-ai/sob).

Es relevante porque demuestra una via practica para especializar un MoE grande en una tarea concreta reduciendo drasticamente el coste de inferencia, y porque publica resultados honestos tanto en su conjunto de practica como en el conjunto oculto del reto oficial. El contexto configurado es de 262.144 tokens, aunque el autor solo lo ha probado hasta unos 110K. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3_5MoeForCausalLM), 40 capas, 52 expertos enrutados por capa (de 256), 8 activos por token mas experto compartido |
| Parametros totales | 8.974.758.528 |
| Parametros activos | 8 expertos enrutados por token mas el experto compartido (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 262.144 tokens configurados; probado hasta aproximadamente 110K |
| Tipos de cuantizacion | FP8 con bloque 128 (formato Qwen, `weight_block_size` [128, 128]), activaciones dinamicas; router, proyecciones pequenas de atencion lineal, embeddings y `lm_head` en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-35B-A3B, un MoE de 40 capas con 256 expertos enrutados por capa, 8 activos por token y un experto compartido. La poda de expertos se calibro con 160 ejemplos sinteticos de extraccion, cada uno ejecutado como prompt mas respuesta JSON de referencia de hasta 4.096 tokens. En cada capa MoE se registro, para cada experto, el peso del router multiplicado por el tamano de la salida del experto, por separado para tokens de prompt y tokens de respuesta. Las puntuaciones de prompt y respuesta se normalizaron por capa y se sumaron, de modo que los expertos que escriben el JSON pesan tanto como los que leen el documento (calibracion "format-aware"), lo que segun el autor aporto aproximadamente un punto de Overall frente a la calibracion solo con prompt. Se conservaron los 52 mejores expertos de cada capa, el maximo que cabe bajo 9.000 millones de parametros, y se eliminaron el codificador de vision y la cabeza de prediccion multi-token.

El ajuste fino uso LoRA de rango 32 sobre las proyecciones de atencion, atencion lineal y experto compartido, con los expertos enrutados y el router congelados. Se entreno un ejemplo a la vez, solo sobre tokens de respuesta, con tasa de aprendizaje 1e-4 y tamano de lote efectivo 16, sobre ejemplos sinteticos revisados con respuestas calculadas por codigo y respuesta directa en JSON. La etapa 1 duro 67 pasos (unos 1.070 ejemplos); la etapa 2, 22 pasos mas (352 ejemplos) sobre ejemplos dificiles no vistos centrados en reuniones, extractos bancarios y llamadas de pedidos y soporte (audio paso de 42,8 a 46,5 y Overall de 74,42 a 75,34 en bf16); la etapa 3, 26 pasos (unos 210 registros, limitados en tiempo) sobre una mezcla barajada de 115 registros de audio y 209 de imagen (documentos OCR) del split de entrenamiento de SOB, con lote efectivo 8 y tasa 8e-5. La conversion a FP8 tomo los expertos enrutados conservados (nunca entrenados) directamente del checkpoint oficial Qwen3.5-35B-A3B-FP8 y recuantizo desde los pesos fusionados las capas lineales ajustadas. Los valores por defecto de generacion son decodificacion greedy y un tope de 1.024 tokens de salida, muy por encima de la respuesta de entrenamiento mas larga (659 tokens).

## Capacidades

- Extraccion de informacion estructurada: recibe contexto, pregunta y esquema JSON, y devuelve un unico objeto JSON conforme al esquema.
- Procesamiento de texto: correos y documentos textuales.
- Procesamiento de imagen: facturas, nominas y extractos bancarios mediante OCR.
- Procesamiento de audio: llamadas y reuniones transcritas.
- Salida JSON con control de tipos y estructura, orientada a validacion automatica.
- Modo de razonamiento opcional: la plantilla de chat desactiva el pensamiento salvo que la peticion pase `enable_thinking: true` (etiquetas think).
- Compatibilidad con vLLM y con la API compatible de OpenAI.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de datos de facturas: el modelo recibe el texto OCR de una factura y un esquema con campos como proveedor, CIF, base imponible, IVA y total, y devuelve el JSON rellenado. Es adecuado porque se entreno especificamente sobre documentos de este tipo del dataset SOB y prioriza la exactitud de valores.
- Procesamiento de nominas y extractos bancarios: dado el texto de una nomina o un extracto, extrae conceptos salariales o movimientos segun un esquema definido. Encaja por la calibracion orientada a documentos financieros y por el contexto largo, que permite incluir documentos completos.
- Analisis de llamadas de soporte: a partir de la transcripcion de una llamada, extrae motivo de contacto, producto, resultado y datos del cliente. La etapa 2 de entrenamiento se centro en llamadas de pedidos y soporte, y el contexto de hasta 110K tokens probados cubre transcripciones largas.
- Resumen estructurado de reuniones: convierte la transcripcion de una reunion en un JSON con asistentes, decisiones y tareas. El modelo se ajusto con transcripciones de reuniones en la etapa 3.
- Enriquecimiento de correos en un CRM: recibe el cuerpo de un correo y un esquema de campos (remitente, intencion, entidad, fecha) y devuelve el objeto JSON para insertar en el CRM. Es adecuado por la salida estricta en JSON y la decodificacion greedy con temperatura 0.
- Pipelines de validacion documental: integrado via vLLM con la API de OpenAI, se puede encadenar tras un OCR para validar que los campos extraidos cumplen el esquema y los tipos esperados, usando las metricas de seguridad de tipos y cobertura de estructura que reporta el autor.
- Procesamiento por lotes de documentos con contexto largo: con 262.144 tokens configurados, se pueden agrupar varios documentos en una sola peticion para amortizar coste, aunque el autor solo lo ha probado hasta unos 110K.

## Benchmarks y rendimiento

| Conjunto | Exactitud de valores | Texto / Imagen / Audio | Overall | Tiempo por peticion |
|---|---:|---|---:|---:|
| Practica (130 casos, arnes propio) | 64,6 | 81,5 / 66,2 / 45,1 | 74,24 | 1,03 s |
| Conjunto oculto del reto (leaderboard oficial) | — | 84,4 / 67,8 / 29,2 | 72,07 | 17,0 s |

Puntuacion oficial del reto (90% Overall + 10% velocidad): 69,18. Comparativas citadas por el autor: el modelo relacionado s1-35b-pruned-fp8 obtuvo 73,12 a 10,2 s, y el ajuste de Qwen3.5-9B s1-extract alcanzo el mejor Overall oculto de sus entradas (74,33). El modelo de etapa 2 en FP8 obtuvo, en practica, exactitud de valores 65,4 y Overall 74,98, con unos 5,7 s por peticion de aproximadamente 105K tokens. Las metricas de practica se midieron con 130 casos publicos de interfaze-ai/system-one-extraction y el evaluador SOB, con pesos por columna de texto 0,148, imagen 0,668 y audio 0,184, en vLLM 0.35, temperatura 0, `max_tokens` 2048, pensamiento desactivado y una peticion a la vez en una RTX PRO 6000. El autor advierte que diferencias de aproximadamente un punto estan dentro del ruido y que el conjunto de practica es mas facil que el oculto, especialmente en llamadas y reuniones.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar en FP8 (aproximadamente 1 byte por parametro) y con 8.974.758.528 parametros, los pesos ocupan en torno a 9 GB; con cache KV para contexto largo la huella crece de forma significativa, por lo que para ventanas de 110K o mas se recomienda reservar bastante mas memoria (cifra exacta no disponible).
- GPU recomendadas: el autor midio en una RTX PRO 6000; por tamano de pesos, cabria en GPUs de 24 GB o mas para contextos moderados, y en A100/H100 para contextos muy largos o mayor throughput (estimacion no confirmada por el autor).
- Cabe en GPU de consumo: probablemente si en RTX 4090 (24 GB) para contextos moderados, aunque no hay confirmacion oficial.
- Opciones de despliegue: vLLM (comando `vllm serve GarvinBhati/s1-extract-v5 --max-model-len 131072`), API compatible con OpenAI; compatibilidad con llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: 1,03 s por peticion en practica y 17,0 s por peticion en el conjunto oculto, con una peticion a la vez en RTX PRO 6000; throughput agregado no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall oculto | Tiempo por peticion | Licencia |
|---|---|---:|---:|---:|---|
| s1-extract-v5 | 8.974.758.528 (MoE podado, FP8) | 262.144 configurados, ~110K probados | 72,07 | 17,0 s | Apache 2.0 |
| s1-35b-pruned-fp8 | no disponible (52 expertos podados, FP8) | no disponible | 73,12 | 10,2 s | no disponible |
| s1-extract | no disponible (ajuste de Qwen3.5-9B) | no disponible | 74,33 | no disponible | no disponible |

Los tres modelos pertenecen al mismo autor y comparten el enfoque de extraccion estructurada sobre el reto SOB. s1-extract-v5 es el mas reciente pero no el de mejor Overall oculto: s1-extract, un ajuste del modelo denso de 9B, supera su Overall (74,33 frente a 72,07), y s1-35b-pruned-fp8 lo supera tanto en Overall como en velocidad. No se dispone de datos de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento en el conjunto oculto fue inferior al de practica, sobre todo en audio (29,2 frente a 45,1), lo que indica escasa generalizacion a llamadas y reuniones reales.
- Tiempo medio de 17,0 s por peticion en el conjunto oculto, muy superior a los 1,03 s de practica, lo que puede ser problematico en produccion con latencia estricta.
- El modelo base es de solo texto; aunque se entreno con documentos OCR y audio, el codificador de vision se elimino en la poda, por lo que la imagen y el audio deben llegar como texto transcrito u OCR.
- La poda de expertos descarta el 80% de los expertos enrutados, lo que puede degradar capacidades generales del modelo base fuera de la extraccion estructurada.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; el autor limita la salida a 1.024 tokens para evitar respuestas en bucle.
- Se recomienda temperatura 0 y decodificacion greedy; otros ajustes no estan validados.
- El contexto esta configurado a 262.144 tokens pero solo se ha probado hasta aproximadamente 110K.
- Idiomas soportados: no disponible.
- Restricciones de licencia: el modelo es Apache 2.0, pero los datos SOB usados en la etapa 3 estan bajo MIT AND CC-BY-SA-4.0 AND CC-BY-4.0 AND ODC-BY-1.0, con sus propios terminos que conviene revisar para uso comercial.
- El recuento de parametros figura como no verificado en la informacion de Hugging Face; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GarvinBhati/s1-extract-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Checkpoint FP8 oficial del base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B-FP8
- Dataset SOB: https://huggingface.co/datasets/interfaze-ai/sob
- Dataset del reto de extraccion: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
- Evaluador SOB: https://github.com/InterfazeAI/sob
- Modelo relacionado s1-35b-pruned-fp8: https://huggingface.co/GarvinBhati/s1-35b-pruned-fp8
- Modelo relacionado s1-extract: https://huggingface.co/GarvinBhati/s1-extract
