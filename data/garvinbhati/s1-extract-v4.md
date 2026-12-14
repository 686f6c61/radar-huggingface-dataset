# GarvinBhati/s1-extract-v4

## Resumen

s1-extract-v4 es un modelo especializado en extracción estructurada de información, desarrollado por GarvinBhati a partir de Qwen3.5-35B-A3B. Se trata de una versión podada a nivel de expertos (52 de los 256 expertos enrutados por capa) y afinada en tres etapas para responder directamente con un objeto JSON que cumpla un esquema proporcionado por el usuario. El modelo conserva el tokenizador y la arquitectura transformer con mezcla de expertos (MoE) del modelo base, pero elimina el codificador de visión y la cabeza de predicción multi-token, quedando en 8.974.758.528 parámetros.

El modelo fue construido en un solo día para el Interfaze System One Extraction Challenge (Lossfunk, Bengaluru, 13 de diciembre de 2026) y no está pensado como asistente de propósito general. Su relevancia radica en que demuestra una técnica de poda de expertos guiada por calibración "consciente del formato" (se puntúan por igual los expertos que leen el documento y los que escriben la respuesta JSON), lo que permite reducir un MoE de 35B a menos de 9B parámetros manteniendo un rendimiento razonable en tareas de extracción.

La ventana de contexto configurada es de 262.144 tokens, aunque el autor solo ha probado entradas de hasta aproximadamente 127K tokens. Los pesos se distribuyen en formato FP8 con bloque de 128 (formato Qwen), con router, proyecciones pequeñas de atención lineal, embeddings y `lm_head` en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3_5MoeForCausalLM), con atención lineal y capas de atención estándar |
| Parametros totales | 8.974.758.528 |
| Parametros activos | 8 expertos enrutados por token (de 52 por capa) más un experto compartido; 40 capas |
| Longitud de contexto | 262.144 tokens configurados; probado hasta ~127K tokens |
| Tipos de cuantizacion | FP8 con bloque de 128 (weight_block_size [128, 128]), activaciones dinámicas; router, proyecciones pequeñas de atención lineal, embeddings y lm_head en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-35B-A3B, un MoE con 256 expertos enrutados por capa, 8 activos por token y un experto compartido. La poda se realizó con 160 ejemplos sintéticos de extracción, cada uno con prompt y respuesta JSON de referencia de hasta 4.096 tokens. En cada capa MoE se registró, para cada experto, el peso del router multiplicado por el tamaño de la salida del experto, separando tokens de prompt y tokens de respuesta. Las puntuaciones de prompt y respuesta se normalizaron por capa y se sumaron, de modo que los expertos que escriben el JSON pesan tanto como los que leen el documento. Se conservaron los 52 expertos con mayor puntuación en cada capa (el máximo que cabe por debajo de 9B parámetros) y se eliminaron el codificador de visión y la cabeza de predicción multi-token.

El afinado se hizo con LoRA de rango 32 sobre las proyecciones de atención, atención lineal y experto compartido, manteniendo congelados los expertos enrutados y el router. Se entrenó un ejemplo a la vez, solo sobre tokens de respuesta, con tasa de aprendizaje 1e-4 y lote efectivo 16. La etapa 1 consistió en 67 pasos (unas 1.070 muestras) de ejemplos sintéticos revisados con respuestas calculadas por código; la etapa 2 añadió 22 pasos (352 muestras) sobre ejemplos difíciles no vistos, con peso hacia reuniones, extractos bancarios y llamadas de pedidos y soporte; la etapa 3 hizo una pasada sobre 114 registros de audio (transcripciones de reuniones) del split de entrenamiento de SOB, con lote efectivo 8 y tasa 8e-5. La conversión a FP8 usa el formato de bloque 128 de Qwen: los expertos conservados (nunca entrenados) provienen directamente del checkpoint oficial Qwen3.5-35B-A3B-FP8, y las capas lineales afinadas se recuantizaron desde los pesos fusionados.

## Capacidades

- Generación de un único objeto JSON que cumple un esquema proporcionado por el usuario, a partir de un contexto documental y una pregunta de extracción.
- Extracción de información sobre texto (correos), imagen (facturas, nóminas, extractos) y audio (llamadas, reuniones), según la evaluación del autor.
- Modo de razonamiento desactivable: la plantilla de chat desactiva el pensamiento salvo que la petición incluya `enable_thinking: true`.
- Decodificación greedy recomendada (temperatura 0) y tope de salida de 1.024 tokens por defecto.
- Compatible con endpoints estilo OpenAI a través de vLLM.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo está diseñado para responder directamente con JSON.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio nativas: el codificador de visión fue eliminado; el audio se aborda a través de transcripciones, no de entrada de audio directa.

## Casos de uso

- Extracción de campos de facturas y nóminas: se envía el texto o la representación del documento junto con un esquema JSON de los campos deseados (importe, fecha, emisor, líneas de detalle) y el modelo devuelve un objeto JSON validable. Es adecuado porque el afinado se orientó explícitamente a este tipo de documentos y la decodificación greedy garantiza respuestas deterministas.
- Procesamiento de extractos bancarios: el modelo puede extraer movimientos, saldos y totales de extractos largos aprovechando la ventana de contexto configurada de 262.144 tokens, aunque el autor advierte que conviene verificar totales y recuentos calculados.
- Enriquecimiento de correos en pipelines de datos: dado un correo y un esquema de metadatos (remitente, intención, entidades, fechas), el modelo produce JSON listo para ingesta en un almacén o cola de mensajes.
- Extracción de datos de llamadas de soporte y pedidos: a partir de transcripciones, se pueden extraer identificadores de pedido, motivos de contacto y resoluciones. Es el escenario más débil según el autor, por lo que requiere validación posterior.
- Resumen estructurado de reuniones: con transcripciones de reuniones (el modelo se afinó en la etapa 3 con registros de SOB), se pueden extraer asistentes, acuerdos y acciones en formato JSON.
- Generación de JSON conforme a esquema en pipelines de integración: al responder exclusivamente con un objeto JSON, el modelo encaja en flujos que validan la salida contra un JSON Schema antes de persistirla, reduciendo la necesidad de postprocesado.
- Evaluación comparativa de técnicas de poda de expertos: sirve como referencia reproducible para investigar el impacto de la calibración consciente del formato en modelos MoE.

## Benchmarks y rendimiento

| Conjunto | Precisión de valores | Texto / Imagen / Audio | Overall | Tiempo por petición |
|---|---:|---|---:|---:|
| Practice (130 casos, harness propio) | 64,6 | 83,8 / 66,3 / 43,0 | 74,48 | 1,06 s |
| Modelo etapa 2 en FP8 (comparación) | 65,4 | no disponible | 74,98 | ~5,7 s por petición de ~105K tokens |

Los datos de la tabla proceden de 130 casos públicos de práctica de interfaze-ai/system-one-extraction, puntuados con el evaluador SOB. Las columnas se ponderan como en la clasificación del reto: texto (correos) 0,148; imagen (facturas, nóminas, extractos) 0,668; audio (llamadas, reuniones) 0,184. "Overall" es una estimación local de la métrica agregada de siete componentes del leaderboard. Las mediciones se hicieron con vLLM 0.35, temperatura 0, `max_tokens` 2048, pensamiento desactivado y una petición a la vez en una RTX PRO 6000. El autor advierte que diferencias de aproximadamente un punto están dentro del ruido y que el conjunto de práctica es más fácil que el conjunto oculto del reto.

## Requisitos de hardware

- El repositorio ocupa 10,0 GB, lo que da una idea del espacio en disco necesario para los pesos en FP8.
- VRAM estimada para inferencia: no disponible de forma explícita; con pesos FP8 de ~9B parámetros, el peso ronda los 9 GB, a lo que hay que sumar caché KV para contextos largos (el autor probó hasta ~127K tokens en una RTX PRO 6000).
- GPU recomendadas: RTX PRO 6000 (usada por el autor para las mediciones); para contextos largos se recomienda una GPU profesional con suficiente memoria.
- Cabe en GPU de consumo: no disponible con certeza; depende de la cuantización y de la longitud de contexto, ya que la caché KV para 127K tokens puede exceder la memoria de tarjetas de consumo.
- Opciones de despliegue: vLLM (`vllm serve GarvinBhati/s1-extract-v4 --max-model-len 131072`), con API compatible con OpenAI. Otras opciones (llama.cpp, Ollama, TGI) no están documentadas para este checkpoint FP8.
- Latencia y throughput: 1,06 s por petición en el conjunto de práctica con 130 casos en RTX PRO 6000; el modelo de etapa 2 tardó ~5,7 s por petición de ~105K tokens. El modelo final no reporta tiempos para contextos largos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| s1-extract-v4 | 8.974.758.528 (MoE, 8 activos) | 262.144 configurados, probado ~127K | Overall 74,48 en Practice (130 casos) | Apache 2.0 | Hugging Face |
| Qwen3.5-35B-A3B (base) | 35B (MoE, 8 activos) | no disponible | no disponible en esta ficha | Apache 2.0 (según modelo base) | Hugging Face |
| Qwen3.5-35B-A3B-FP8 | 35B (MoE, 8 activos) | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos base ni de otras alternativas especializadas en extracción estructurada en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Modelo construido en un día para un reto concreto; no es un asistente de propósito general.
- Rendimiento más débil en transcripciones largas de llamadas y reuniones; conviene verificar valores calculados (totales, recuentos, diferencias de fechas) y la completitud de arrays antes de confiar en la salida.
- Contextos probados solo hasta ~127K tokens; entradas más largas no están validadas.
- El conjunto de práctica es más fácil que el conjunto oculto del reto, especialmente en llamadas y reuniones, por lo que los números reportados pueden sobreestimar el rendimiento real.
- Diferencias de aproximadamente un punto en las métricas están dentro del ruido estadístico (una sola ejecución sobre 130 casos).
- Riesgo de alucinación en campos no presentes en el documento; el autor recomienda validar la salida contra el esquema y comprobar valores computados.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0 para el modelo, pero los datos de SOB usados en la etapa 3 tienen licencia MIT AND CC-BY-SA-4.0 AND CC-BY-4.0 AND ODC-BY-1.0; conviene revisar sus términos para uso comercial.
- El codificador de visión fue eliminado, por lo que no procesa imágenes de forma nativa; la columna "imagen" de los resultados se refiere a la evaluación sobre documentos, no a entrada visual directa del modelo.
- Se recomienda temperatura 0 y un tope de salida moderado para evitar respuestas largas en bucle.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GarvinBhati/s1-extract-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Checkpoint FP8 oficial del modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B-FP8
- Dataset SOB: https://huggingface.co/datasets/interfaze-ai/sob
- Dataset de práctica del reto: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
- Evaluador SOB: https://github.com/InterfazeAI/sob
