# GarvinBhati/s1-35b-pruned-fp8

## Resumen

s1-35b-pruned-fp8 es un checkpoint derivado de Qwen/Qwen3.5-35B-A3B, publicado por GarvinBhati, especializado en extraccion de informacion estructurada: recibe texto largo y devuelve un objeto JSON que sigue un esquema proporcionado por el usuario. El modelo se construyo para la System One Extraction Challenge (Bengaluru, 13 de diciembre de 2026) y es la primera entrega en FP8 de la serie S1 Pruned.

Aunque el nombre del repositorio conserva el "35B" del modelo original, tras la poda el checkpoint tiene 8.974.758.528 parametros distribuidos en 40 capas. La arquitectura es un mixture of experts podado: 8 de 52 expertos enrutados por token en cada capa, mas un experto compartido, con cuantizacion FP8 en bloques de 128 x 128 y algunos componentes en BF16. La ventana de contexto esta configurada para hasta 262.144 tokens incluyendo la respuesta, condicionada a la memoria del servidor.

Su relevancia practica radica en que combina contexto muy largo con salida JSON restringida por esquema y un coste de inferencia reducido gracias a la poda y al FP8. En la evaluacion publica de 130 ejemplos de practica obtuvo una precision de valor del 65,8% y una latencia media de 0,84 s por peticion sobre una NVIDIA RTX PRO 6000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts podado (8 de 52 expertos enrutados por token por capa, mas experto compartido), 40 capas, tipo qwen3_5_moe_text |
| Parametros totales | 8.974.758.528 |
| Parametros activos | no disponible (la model card no indica el numero exacto de parametros activos tras la poda) |
| Longitud de contexto | Hasta 262.144 tokens incluyendo la respuesta, sujeto a memoria del servidor |
| Tipos de cuantizacion | FP8 en bloques 128 x 128 con componentes seleccionados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repositorio: 10,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-35B-A3B y aplica una poda sobre la mezcla de expertos: de 52 expertos enrutados por capa se conservan 8 activos por token, junto con un experto compartido, en una red de 40 capas. El checkpoint resultante se cuantiza a FP8 con bloques de 128 x 128, manteniendo ciertos componentes en BF16. El decodificador opera con el modo de razonamiento desactivado por defecto (thinking off), y el modelo esta pensado para funcionar bajo vLLM con salidas estructuradas.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones de decodificacion especulativa o atencion lineal. La model card indica que la entrada es exclusivamente texto: para escaneos o grabaciones debe aportarse el texto de OCR o la transcripcion.

## Capacidades

- Extraccion de campos de documentos largos a JSON conforme a un esquema suministrado.
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Salidas estructuradas con restriccion de esquema JSON (json_schema en response_format).
- Procesamiento de contexto largo: hasta 262.144 tokens incluyendo la respuesta.
- Modo de razonamiento configurable mediante etiquetas think (desactivado por defecto; se controla con enable_thinking en chat_template_kwargs).
- Integracion con vLLM y su soporte de structured outputs.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de vision o audio: no disponibles; la entrada es solo texto.

## Casos de uso

- Extraccion de datos de facturas y recibos: el modelo recibe el texto de OCR de una factura y devuelve un JSON con identificador, importe corregido y fecha; el esquema JSON fuerza la estructura y el contexto largo permite procesar documentos con muchas lineas de detalle.
- Procesamiento de correos electronicos para CRM: a partir de hilos de correo largos se extraen remitente, asunto, intencion y datos de contacto en un objeto JSON, aprovechando la ventana de 262.144 tokens para no truncar conversaciones.
- Transcripcion de reuniones a actas estructuradas: dado el transcript de una reunion, el modelo produce un JSON con asistentes, decisiones y tareas; la model card advierte de revisar la atribucion de hablantes y los elementos omitidos.
- Automatizacion de back-office financiero: extraccion de importes, fechas e identificadores de contratos o extractos bancarios en un pipeline que valida el JSON contra el esquema antes de escribirlo en base de datos.
- Enriquecimiento de documentos legales: extraccion de clausulas, partes y fechas de vencimiento de contratos extensos, con salida restringida por esquema para alimentar un indice de busqueda.
- Pipelines de ingestion documental con vLLM: despliegue del servidor con `vllm serve ... --max-model-len 32768` y consumo desde el cliente OpenAI en Python, con temperatura 0 para extraccion determinista.
- Evaluacion comparativa de extraccion: uso del conjunto publico de 130 ejemplos de practica (30 correos, 70 documentos OCR y 30 transcripciones) como referencia para medir precision de valor y latencia en un entorno propio.

## Benchmarks y rendimiento

Resultados en la leaderboard privada del desafio (revision `d1be4249`). Las cifras de texto, imagen y audio son precisiones de valor; Overall mide la calidad de extraccion; la puntuacion final pondera Overall al 90% y la velocidad end-to-end al 10%.

| Modelo | Commit | Overall | Text | Image | Audio | Mean E2E | Score |
|---|---|---:|---:|---:|---:|---:|---:|
| s1-35b-pruned-fp8 | d1be4249 | 73,90% | 86,8% | 68,4% | 30,6% | 10,2 s | 73,12% |

Evaluacion publica de practica sobre 130 ejemplos (30 correos, 70 documentos OCR, 30 transcripciones), con una NVIDIA RTX PRO 6000, una peticion a la vez, restricciones de esquema JSON, temperatura 0 y limite de respuesta de 2.048 tokens:

| Overall estimado | Precision de valor | Texto | OCR | Transcripciones | Latencia media | Respuestas en el limite de tokens |
|---:|---:|---:|---:|---:|---:|---:|
| 75,71% | 65,8% | 84,7% | 67,0% | 46,1% | 0,84 s | 1/130 |

La model card advierte de que el conjunto publico se uso para seleccion de modelo, que su distribucion de longitudes difiere de la evaluacion privada y que los tiempos de practica no deben extrapolarse a la longitud de contexto completa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio de pesos ocupa 10,0 GB en safetensors (FP8 en bloques con componentes en BF16), por lo que el peso del modelo ronda esa cifra y la memoria adicional depende de la ventana de contexto configurada.
- GPU recomendadas: la model card cita una NVIDIA RTX PRO 6000 para la evaluacion de practica; se requiere una GPU con soporte de FP8 y un build de vLLM compatible con Qwen3.5 MoE y el formato FP8 del modelo.
- Cabe en GPU de consumo: no disponible; no se documenta compatibilidad con GPUs consumer en la informacion proporcionada.
- Opciones de despliegue: vLLM (documentado en la model card, con `vllm serve` y `--max-model-len`). No se mencionan llama.cpp, Ollama, TGI ni otras alternativas.
- Latencia y throughput estimados: latencia media de 0,84 s por peticion en la evaluacion de practica (una peticion concurrente, RTX PRO 6000, respuesta limitada a 2.048 tokens); 10,2 s de media end-to-end en la leaderboard privada. No se publica throughput agregado.

## Comparativa con modelos similares

La model card enlaza una comparacion de las cuatro entregas al desafio, pero solo se dispone de los datos de este checkpoint en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| s1-35b-pruned-fp8 | 8.974.758.528 (MoE podado) | Hasta 262.144 tokens | Overall 73,90% en leaderboard privada; 75,71% estimado en practica | Apache 2.0 | Hugging Face (42 descargas, 0 likes) |
| Qwen/Qwen3.5-35B-A3B (modelo base) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| Otras entregas del desafio | no disponible | no disponible | no disponible | no disponible | Enlazadas desde el repositorio s1-35b-pruned-fp8-v3 |

## Limitaciones y advertencias

- Un esquema JSON puede garantizar la estructura de la salida mientras los valores extraidos siguen siendo incorrectos; la model card recomienda verificar importes, fechas e identificadores contra la fuente.
- En transcripciones largas hay riesgo de errores de atribucion de hablante y de elementos omitidos.
- Si una respuesta termina en el limite de tokens debe tratarse como incompleta.
- La entrada es solo texto: escaneos y grabaciones requieren OCR o transcripcion previos.
- El conjunto publico de practica se uso para seleccion de modelo y su distribucion de longitudes no coincide con la evaluacion privada.
- La precision en audio (30,6% en la leaderboard privada) es notablemente inferior a la de texto (86,8%) e imagen (68,4%).
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingue.
- El checkpoint tiene un uso muy limitado en el Hub (42 descargas, 0 likes) y una unica revision evaluada, por lo que la validacion en produccion es escasa.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-35B-A3B, no detalladas en la informacion disponible.
- Requiere un build de vLLM que soporte Qwen3.5 MoE y el formato FP8 del modelo; no se documentan alternativas de despliegue.
- El modelo opera con el modo de razonamiento desactivado por defecto; activarlo cambia el comportamiento y el consumo de tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GarvinBhati/s1-35b-pruned-fp8
- Revision evaluada (commit d1be4249): https://huggingface.co/GarvinBhati/s1-35b-pruned-fp8/tree/d1be42499fe96ec90468f177fd2c85d8c75e0a2f
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Comparativa de las cuatro entregas: https://huggingface.co/GarvinBhati/s1-35b-pruned-fp8-v3#challenge-results
- Conjunto de practica: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
- Desafio: https://interfaze.ai/challenges/system-1-extraction-challenge-blr-2026
- Documentacion de structured outputs de vLLM: https://docs.vllm.ai/en/latest/features/structured_outputs/
