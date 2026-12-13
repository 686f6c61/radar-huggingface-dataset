# leoleoleo66/mt_slm_doc_parse-4b-general

## Resumen

mt_slm_doc_parse-4b-general es un modelo de vision-lenguaje especializado en el parseo de documentos. Lo publica el usuario leoleoleo66 en Hugging Face y deriva de Qwen/Qwen3.5-4B mediante un fine-tune LoRA fusionado en los pesos base. Su tarea concreta es convertir una imagen de pagina en Markdown estructurado: tablas en HTML, ecuaciones en LaTeX, graficos como tablas de datos Markdown y cabeceras, pies y numeros de pagina como comentarios HTML.

El modelo se enmarca en la arena `doc_parse-4b-general` de Microtensor, un entorno de evaluacion orientado a tareas de document parsing. Con 4.659.865.088 parametros (aproximadamente 4,66 mil millones), se posiciona en el rango de modelos pequenos-medios, lo que facilita su despliegue en infraestructura modesta. Conserva la arquitectura, el tokenizador, el procesador y la plantilla de chat del modelo base sin modificaciones, y los pesos se distribuyen en safetensors bf16.

La relevancia actual del modelo reside en su enfoque vertical: en lugar de competir en capacidades generales, se optimiza para una tarea de alta demanda en pipelines de digitalizacion documental, donde la conversion fiel de estructura (tablas, formulas, layout) es critica. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen/Qwen3.5-4B (image-text-to-text) |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (commit 851bf6e806ef), un modelo multimodal de tipo image-text-to-text. Segun la model card, la arquitectura, el tokenizador, el procesador y la plantilla de chat son identicos a los del modelo base; el unico cambio son los pesos, resultado de un fine-tune con LoRA que se ha fusionado en los pesos base. El repositorio incluye un registro de entrenamiento en `training/recipe.json`, aunque no se detalla en la informacion disponible el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal no es arquitectonica sino de especializacion: el ajuste se orienta a una tarea de parsing documental con un formato de salida muy definido (Markdown con tablas HTML, ecuaciones LaTeX y metadatos de pagina como comentarios HTML). La model card indica que las puntuaciones de la arena se rellenan "desde el ledger tras la primera epoca", lo que sugiere un proceso de evaluacion continuo dentro del entorno Microtensor.

## Capacidades

- Conversion de imagenes de pagina a Markdown estructurado.
- Extraccion de tablas con salida en HTML.
- Transcripcion de ecuaciones matematicas en LaTeX.
- Representacion de graficos como tablas de datos en Markdown.
- Deteccion y marcado de cabeceras, pies de pagina y numeros de pagina como comentarios HTML.
- Conversacion multi-turno (etiqueta `conversational` en los metadatos).
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision, audio u otras capacidades especiales: no disponible en la informacion proporcionada (mas alla del procesamiento de imagen inherente al pipeline).

## Casos de uso

- Digitalizacion de facturas y albaranes: el modelo recibe la imagen de cada pagina y devuelve Markdown con las tablas de lineas de detalle en HTML, lo que permite extraer importes y conceptos de forma estructurada y posteriormente parsearlos con herramientas convencionales.
- Conversion de articulos cientificos a Markdown: transcripcion de formulas en LaTeX y tablas de resultados en HTML, adecuado para alimentar bases de conocimiento o repositorios de documentacion tecnica.
- Extraccion de tablas financieras de informes anuales: la salida en HTML preserva la estructura de filas y columnas, lo que reduce errores frente a la extraccion de texto plano.
- Procesamiento de documentos escaneados con layout complejo: el marcado de cabeceras, pies y numeros de pagina como comentarios HTML facilita la limpieza posterior y la reconstruccion del orden de lectura.
- Generacion de datasets de entrenamiento para OCR o document IA: el modelo puede usarse para producir pares imagen-Markdown de alta calidad que sirvan como datos de supervision.
- Pipelines de ingestion documental en entornos con recursos limitados: con ~4,66 B de parametros en bf16, es viable en GPUs de gama alta consumer o en instancias cloud modestas, lo que lo hace adecuado para procesamiento por lotes a escala media.
- Conversion de graficos y figuras a tablas de datos: util en informes de analitica donde las visualizaciones contienen series numericas que deben reutilizarse en hojas de calculo o bases de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las puntuaciones de la arena `doc_parse-4b-general` se rellenan desde el ledger tras la primera epoca, pero no se incluyen valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 12-16 GB de VRAM para contextos moderados.
- Cuantizacion: no se documentan tipos de cuantizacion oficiales; al ser un modelo transformers con safetensors, es posible aplicar cuantizacion de terceros (por ejemplo, 8 bits o 4 bits mediante herramientas de la comunidad), aunque no esta validada por el autor.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para inferencia en bf16 sin cuantizar. En GPUs consumer de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) podria caber con cuantizacion o contextos reducidos.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o mas con cuantizacion, y en tarjetas de 24 GB (RTX 3090, RTX 4090) en bf16 con margen limitado.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText`; compatible con endpoints segun los metadatos. No se documenta soporte explicito para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| mt_slm_doc_parse-4b-general | ~4,66 B | no disponible | Apache 2.0 | Parsing documental especializado |
| Qwen/Qwen3.5-4B (base) | ~4 B (no confirmado) | no disponible | Apache 2.0 | Multimodal general |
| Otros modelos de document parsing de ~4 B | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no permite comparar rendimiento numerico con alternativas de la misma categoria. El unico comparable directo documentado es el modelo base Qwen/Qwen3.5-4B, del que hereda arquitectura y tokenizador, diferenciandose por el fine-tune LoRA orientado a parsing documental.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de Qwen3.5-4B, podria heredar los sesgos del modelo base, pero no se documentan.
- Riesgo de alucinacion: no cuantificado; en tareas de parsing documental, la generacion de contenido no presente en la imagen (tablas o formulas inventadas) es un riesgo inherente que debe validarse en produccion.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto; la model card no detalla el rendimiento en idiomas distintos del ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: el modelo tiene 2 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validacion comunitaria. Las puntuaciones de la arena no estan publicadas en la informacion disponible. El repositorio incluye un directorio `training/` con el registro de entrenamiento que, segun la model card, nunca se puntua.
- El modelo esta especializado en una unica tarea; su uso como modelo generalista no esta validado.

## Enlaces

- Hugging Face: https://huggingface.co/leoleoleo66/mt_slm_doc_parse-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Commit del modelo base: 851bf6e806ef (referenciado en la model card)
- Registro de entrenamiento: `training/recipe.json` dentro del repositorio
- Arena Microtensor `doc_parse-4b-general`: no disponible como enlace publico en la informacion proporcionada.
