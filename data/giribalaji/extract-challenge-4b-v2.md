# giribalaji/extract-challenge-4b-v2

## Resumen

extract-challenge-4b-v2 es un ajuste fino supervisado del modelo Qwen/Qwen3.5-4B desarrollado por el usuario giribalaji, orientado a la extraccion guiada por esquema de datos estructurados a partir de documentos en texto (correos electronicos, facturas, extractos bancarios y transcripciones de llamadas). El modelo recibe un contexto, una pregunta y un esquema JSON, y devuelve un objeto JSON que cumple dicho esquema, opcionalmente precedido de un bloque de razonamiento interno.

El modelo parte de la familia Qwen3.5, con arquitectura transformer multimodal (image-text-to-text), 4.539 millones de parametros totales (4.21 mil millones del modelo de lenguaje y 0.33 mil millones de la parte de vision, heredada sin cambios del modelo base) y pesos en bf16 de aproximadamente 9 GB. La licencia es Apache-2.0, la misma que el modelo base.

Su relevancia radica en que aborda una tarea concreta de produccion (extraccion estructurada con validacion de esquema) mediante un ajuste fino con LoRA ya fusionado en los pesos, sin necesidad de cargar adaptadores ni codigo personalizado. Incluye dos estilos de respuesta entrenados en un mismo modelo: con razonamiento previo (working) y sin el, controlable mediante el parametro `enable_thinking` del template de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5 |
| Parametros totales | 4.539.265.536 (4.21 mil millones de lenguaje + 0.33 mil millones de vision) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint Qwen3.5-4B, que combina un modelo de lenguaje de 4.21 mil millones de parametros con un componente de vision de 0.33 mil millones de parametros sin modificar. Los adaptadores LoRA (rango 16) se fusionaron directamente en los pesos, por lo que el checkpoint resultante es un Qwen3.5 estandar que se carga con la libreria transformers sin codigo adicional. El entrenamiento uso perdida unicamente sobre la respuesta, una pasada sobre los datos y una tasa de aprendizaje de 1e-4 en la primera fase.

Los datos de entrenamiento son 8.000 registros sinteticos generados por codigo (26% hilos de pedidos por correo, 29% facturas con GST, 20% extractos bancarios, 13% llamadas de pedido, 12% llamadas de soporte), cada uno con su propio esquema JSON, mas 600 ejemplos del fichero de entrenamiento de SOB. No se utilizaron documentos reales ni registros del conjunto de practica. La mitad de los ejemplos se entreno con razonamiento activado (working seguido de JSON) y la otra mitad con razonamiento desactivado (solo JSON). La segunda pasada (este modelo) parte del primer ajuste (giribalaji/extract-challenge-4b) y anade 5.000 registros sinteticos nuevos de un generador corregido mas 300 ejemplos de texto de SOB, con tasa de aprendizaje 5e-5.

## Capacidades

- Generacion de texto y extraccion estructurada guiada por esquema JSON a partir de contexto en texto.
- Razonamiento interno opcional (working) con operaciones aritmeticas, conteos y diferencias de fechas antes de emitir el JSON.
- Control del modo de razonamiento mediante `chat_template_kwargs: {"enable_thinking": false}`, que devuelve solo el objeto JSON.
- Soporte de tool calling y function calling a traves de la API estandar de chat completions (compatible con vLLM y endpoints compatibles).
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque el ajuste fino se centro en texto.
- Soporte de agentes y razonamiento multi-paso limitado al flujo de extraccion (contexto, pregunta, esquema, respuesta).
- Multilingue limitado al ingles segun la model card.
- Formato de salida controlado: objeto JSON unico que cumple el esquema proporcionado.

## Casos de uso

- Extraccion de datos de facturas: el modelo recibe el texto de una factura y un esquema con campos como importe, fecha, IVA y emisor, y devuelve un JSON validado. Es adecuado porque fue entrenado especificamente con facturas con GST (29% del dataset sintetico) y alcanza un 91,7% de precision por tipo de documento.
- Procesamiento de extractos bancarios: extraccion de totales, conteos de filas y movimientos a partir de texto de extractos, con la advertencia de que las sumas sobre muchas filas presentan errores frecuentes (41% de valores calculados correctos).
- Clasificacion y extraccion en hilos de correo: el modelo gestiona hilos de pedidos por correo (26% del entrenamiento) y logra un 98,7% de precision en el conjunto de practica, lo que lo hace apto para automatizar la captura de pedidos.
- Analisis de transcripciones de llamadas de pedido y soporte: extraccion de datos estructurados de llamadas (88,8% en llamadas telefonicas), util para CRM y sistemas de ticketing.
- Pipelines de ingesta documental con validacion de esquema: al devolver JSON conforme a un esquema, se puede integrar en flujos ETL donde la validacion con JSON Schema rechace respuestas malformadas.
- Automatizacion con vLLM en produccion: el modelo se sirve con `vllm serve` y se invoca mediante la API de chat completions, lo que facilita el despliegue detras de un endpoint compatible con OpenAI.
- Extraccion con y sin razonamiento segun latencia: para casos donde la latencia importa se desactiva el razonamiento y se obtiene solo el JSON; para casos donde la precision aritmetica importa se activa el working.

## Benchmarks y rendimiento

Resultados medidos con `evaluate.py` de SOB sobre los 130 registros del conjunto publico de practica interfaze-ai/system-one-extraction, con limite de salida de 2.048 tokens:

| Precision de valores | Correos (30) | Facturas y extractos (70) | Llamadas y reuniones (30) |
|---|---|---|---|
| Este modelo, invocacion directa (working + JSON) | 98,7% | 77,3% | 51,4% |
| Este modelo, thinking off (solo JSON) | 88,4% | 71,1% | 40,6% |
| Primera pasada (extract-challenge-4b), invocacion directa | 98,0% | 76,6% | 49,2% |
| Qwen3.5-4B sin ajuste, thinking off | 70,6% | 50,9% | 38,8% |

Desglose por tipo de documento con invocacion directa: facturas 91,7%, extractos bancarios 62,9%, llamadas telefonicas 88,8%, reuniones 14,1%. Otras metricas con invocacion directa (correos, documentos, llamadas y reuniones): tasa de JSON valido 100%, 100% y 90,0%; respuestas perfectas 90,0%, 20,0% y 20,0%. Los intervalos de confianza al 95% son amplios: 97,0-100,0 en correos, 72,8-81,4 en documentos y 37,2-65,2 en llamadas y reuniones. La velocidad no se midio de forma limpia porque el servidor de evaluacion compartia GPU con un entrenamiento; la salida mediana es de 522 tokens en correos, 558 en documentos y 266 en llamadas y reuniones.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9 GB de pesos mas overhead de KV cache y activaciones; en la practica se recomienda al menos 16-24 GB.
- Cuantizaciones GGUF/AWQ no publicadas oficialmente; para reducir VRAM seria necesario generarlas a partir de los pesos safetensors.
- GPU recomendadas: A100, H100 o L40S para despliegue con vLLM en produccion; RTX 4090 (24 GB) suficiente para bf16 en una sola GPU.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 o superiores con 24 GB; en GPUs de 16 GB requeriria cuantizacion.
- Opciones de despliegue: vLLM (`vllm serve giribalaji/extract-challenge-4b-v2`), transformers; llama.cpp y Ollama solo si se generan pesos GGUF.
- Latencia y throughput: no medidos de forma fiable segun la model card; la salida tipica es de 250-500 tokens por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en extraccion (practica SOB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| giribalaji/extract-challenge-4b-v2 | 4,54 mil millones | no disponible | 98,7% correos / 77,3% documentos / 51,4% llamadas | Apache-2.0 | Hugging Face |
| giribalaji/extract-challenge-4b (primera pasada) | 4,54 mil millones | no disponible | 98,0% / 76,6% / 49,2% | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base sin ajuste) | 4,54 mil millones | no disponible | 70,6% / 50,9% / 38,8% | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La puntuacion del conjunto de practica representa el mejor caso: los datos sinteticos se modelaron sobre el formato de ese conjunto y no se midieron disenos ni tipos de documento fuera de el.
- La respuesta no es JSON puro salvo que se desactive el razonamiento en la peticion; un cliente que parsee toda la respuesta como JSON fallara en todos los registros. Hay que tomar el texto tras la etiqueta de cierre think o el par de llaves mas externo.
- Las reuniones no estan cubiertas: no hubo transcripciones de reuniones en el entrenamiento y la precision en las 15 reuniones del conjunto de practica es del 14,1%.
- Los totales sobre muchas filas de extractos bancarios suelen ser erroneos (por ejemplo, la suma de todos los debitos UPI o el conteo de filas por encima de un umbral): solo el 41% de los valores calculados de extractos son correctos.
- Conjunto de prueba pequeno (130 registros), con intervalos de confianza amplios.
- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no esta medido.
- Riesgo de alucinacion en campos no presentes en el contexto, especialmente en documentos con disenos distintos a los del entrenamiento.
- No se publicaron cuantizaciones oficiales; el uso en GPUs de menos de 16 GB requiere conversion manual.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3.5-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/giribalaji/extract-challenge-4b-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Primera pasada: https://huggingface.co/giribalaji/extract-challenge-4b
- Ajuste previo de referencia: https://huggingface.co/giribalaji/qwen3.5-4b-sob-json
- Conjunto de datos de practica: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
- Dataset de entrenamiento (SOB): https://huggingface.co/datasets/interfaze-ai/sob
