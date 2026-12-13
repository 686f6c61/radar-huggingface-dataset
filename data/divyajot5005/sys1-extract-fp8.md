# divyajot5005/sys1-extract-fp8

## Resumen

System One FP8 (identificador `divyajot5005/sys1-extract-fp8`) es una conversión a FP8 de un checkpoint ajustado de Qwen3.5-9B, orientada exclusivamente a la extracción estructurada de documentos a partir de texto. El autor, divyajot5005, publica el modelo bajo licencia Apache 2.0 con la librería transformers y el pipeline de generación de texto. La propuesta es concreta: recibir texto y un esquema JSON a través de la API de chat completions y devolver una respuesta directa conforme a ese esquema.

El modelo parte de una arquitectura Qwen3.5 de tipo texto (etiqueta `qwen3_5_text`) con 8.953.803.264 parámetros de lenguaje antes de las escalas de cuantización. Esta versión elimina los pesos de visión del checkpoint original y convierte determinadas proyecciones del modelo de lenguaje a FP8 con bloques de 128 × 128 y escalado dinámico de activaciones, lo que reduce el tamaño del repositorio hasta unos 11 GB.

La relevancia es doble: por un lado, demuestra un patrón de empaquetado de modelos para inferencia solo texto a partir de checkpoints multimodales; por otro, apunta a un caso de uso muy específico, la extracción de datos estructurados en JSON, que interesa a pipelines de procesamiento documental. No obstante, el modelo tiene cero descargas y cero likes en el momento de redactar esta ficha, y la información publicada es muy escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5, variante solo texto (`qwen3_5_text`) |
| Parametros totales | 8.953.803.264 (antes de escalas de cuantizacion) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 con bloques de 128 × 128 y escalado dinamico de activaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La model card describe el modelo como un Qwen3.5 de 9B solo texto. Se trata, por tanto, de una arquitectura transformer derivada de la familia Qwen3.5, aunque la información proporcionada no detalla el número de capas, la dimensión oculta ni el mecanismo de atención. El checkpoint original era presumiblemente multimodal, y esta exportación omite explícitamente los pesos de visión para quedarse con el componente de lenguaje.

El proceso de modificación incluye la conversión de determinadas proyecciones del modelo de lenguaje a FP8 con bloques de 128 × 128 y escalado dinámico de activaciones, además del reempaquetado de pesos, índice, configuración, tokenizer, valores por defecto de generación y plantilla de chat. No se aportan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el ajuste original. La plantilla de chat por defecto solicita una respuesta directa, lo que sugiere un ajuste orientado a la extracción sin cadenas de razonamiento largas. Tampoco se documenta ninguna innovación técnica adicional más allá de la cuantización FP8 por bloques.

## Capacidades

- Generación de texto orientada a extracción estructurada: acepta texto y un esquema JSON y devuelve una respuesta conforme a ese esquema.
- Integración con chat completions: la plantilla de chat está adaptada para peticiones de extracción con respuesta directa.
- Salida en JSON estructurado, útil para pipelines que necesitan datos parseables.
- Capacidad multilingüe: no disponible (no se documentan idiomas).
- Tool calling / function calling: no disponible en la información publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la plantilla prioriza respuestas directas.
- Capacidades de visión: eliminadas en esta exportación (se omiten los pesos de visión).
- Modo de razonamiento explícito (etiquetas think): no disponible en la información publicada.

## Casos de uso

- Extracción de datos de facturas y recibos: el modelo recibe el texto OCR de una factura junto con un esquema JSON con campos como importe, fecha, emisor y líneas de detalle, y devuelve el JSON rellenado. Es adecuado porque su ajuste está orientado precisamente a ese patrón de entrada y salida.
- Procesamiento de contratos y documentos legales: con un esquema que defina partes, fechas, cláusulas y obligaciones, el modelo puede poblar estructuras de datos a partir del texto del contrato para su posterior indexación en un sistema de gestión documental.
- Normalización de currículos: a partir del texto de un CV y un esquema con experiencia, formación y habilidades, el modelo genera un registro estructurado que alimenta una base de datos de candidatos.
- Enriquecimiento de tickets de soporte: se extrae la categoría, el producto afectado, la severidad y los datos de contacto de un ticket en texto libre, con un esquema fijo, para clasificación y enrutamiento automático.
- Extracción de metadatos de artículos científicos: con un esquema de título, autores, afiliaciones, resumen y palabras clave, el modelo convierte el texto del artículo en un registro bibliográfico estructurado.
- Preprocesado para analítica de datos: en pipelines ETL donde los documentos llegan como texto no estructurado, el modelo actúa como paso de conversión a JSON antes de la carga en un almacén de datos, gracias a su formato de salida parseable.
- Extracción de entidades en correos electrónicos: con un esquema de remitente, destinatarios, asunto y fechas mencionadas, se estructura el contenido para tareas de archivo y búsqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar cuantizado en FP8, los pesos ocupan aproximadamente 9 GB (8.953.803.264 parámetros a 1 byte por parámetro), más escalas y overhead; el repositorio completo son 11 GB. Se puede estimar un consumo de VRAM en torno a 10-12 GB para los pesos, más el espacio para la caché KV, que depende de la longitud de contexto (no documentada).
- GPU recomendadas: para FP8 nativo, GPU con soporte de FP8 como H100, H200, L40S o A100 (este último con conversión o kernels compatibles). Para GPUs sin FP8 nativo, sería necesario de-cuantizar o usar kernels de emulación, con la penalización de rendimiento correspondiente.
- GPU de consumo: el tamaño de pesos permitiría en principio ejecutarlo en GPUs de consumo con 16 GB o más (RTX 4080, RTX 4090, RTX 5080), siempre que el runtime soporte FP8 o se convierta a otro formato. No se dispone de datos de latencia ni throughput.
- Opciones de despliegue: al publicarse en formato transformers con safetensors, es desplegable con transformers, vLLM (si soporta la arquitectura Qwen3.5 y FP8 por bloques) y TGI. No se menciona compatibilidad con llama.cpp, GGUF u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| System One FP8 (este modelo) | 8.953.803.264 | No disponible | FP8 (bloques 128×128) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3.5-9B (base) | ~9B | No disponible | BF16/FP16 original | Segun el modelo base | Hugging Face (Qwen) |
| Alternativas de extraccion estructurada de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación con el checkpoint base Qwen3.5-9B es la más directa: este modelo es una conversión solo texto y cuantizada del mismo, orientada a extracción estructurada. No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo sin tracción: cero descargas y cero likes en el momento de la ficha; no hay evidencia de uso en producción ni validación por la comunidad.
- Documentación mínima: no se detallan datos de entrenamiento, idiomas, longitud de contexto ni benchmarks, lo que dificulta evaluar su calidad real.
- Riesgo de alucinación: como todo modelo generativo, puede inventar valores en los campos del esquema JSON si el texto de entrada no contiene la información solicitada; conviene validar la salida contra el esquema y aplicar comprobaciones de integridad.
- Dependencia de la cuantización FP8: la conversión a FP8 puede introducir degradación en la precisión respecto al checkpoint original en BF16, especialmente en tareas de extracción fina; no se publican métricas comparativas.
- Eliminación de visión: si el flujo de trabajo original requería procesar imágenes o PDF escaneados directamente, esta versión no lo soporta; es necesario aplicar OCR previo.
- Idiomas: al no documentarse, no se puede garantizar un rendimiento adecuado fuera del inglés o de los idiomas cubiertos por el checkpoint base.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías; conviene revisar las condiciones del checkpoint base Qwen3.5-9B del que deriva.
- Fecha de creación futura (2026): el repositorio parece reciente o de publicación programada; la ausencia de actividad refuerza la cautela antes de adoptarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divyajot5005/sys1-extract-fp8
- Checkpoint base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
