# ApexVictor/mt_slm_doc_extract-4b-general

## Resumen

`mt_slm_doc_extract-4b-general` es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.5-4B publicado por el usuario ApexVictor en Hugging Face. Su propósito es la extracción estructurada de información a partir de una única pagina de documento: el modelo recibe la imagen de la pagina y rellena un JSON Schema con los valores detectados, devolviendo ademas una caja (bounding box) por cada valor.

El modelo se distribuye en formato safetensors, con licencia Apache 2.0 y un total de 4.659.865.088 parametros segun los metadatos del Hub (9,3 GB de repositorio). El pipeline declarado es image-text-to-text, por lo que hereda del modelo base la capacidad de procesar imagen y texto conjuntamente.

Es relevante como ejemplo de especializacion ligera de un modelo multimodal de ~4B para tareas de document understanding con salida estrictamente estructurada y trazabilidad visual, un patron muy demandado en pipelines de automatizacion documental. El repositorio es de reciente creacion (29 de diciembre de 2026) y cuenta con 2 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen/Qwen3.5-4B (transformer multimodal image-text-to-text); detalles internos no disponibles |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision completa) |
| Idiomas soportados | no disponible (el campo de idiomas del Hub no esta informado) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo multimodal de aproximadamente 4,66 mil millones de parametros que combina un codificador visual con un backbone de lenguaje. El ajuste fino se ha orientado a una tarea concreta: dada la imagen de una pagina de documento y un JSON Schema, generar el JSON relleno con los valores extraidos y una caja delimitadora (bounding box) para cada valor.

La model card indica que los datos de entrenamiento y los hiperparametros se encuentran en la carpeta `training/` del repositorio, pero no se detallan en la informacion proporcionada el numero de tokens, la composicion del dataset, ni si se aplicaron etapas de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.). La etiqueta `conversational` del Hub sugiere que el checkpoint conserva el formato de chat del modelo base.

## Capacidades

- Extraccion estructurada de campos a partir de la imagen de una pagina de documento, guiada por un JSON Schema.
- Localizacion visual: devuelve una bounding box asociada a cada valor extraido, lo que permite verificacion y resaltado sobre la pagina original.
- Entrada multimodal imagen-texto, heredada del modelo base Qwen/Qwen3.5-4B.
- Generacion de texto y modo conversacional (tag `conversational`).
- Razonamiento y generacion de codigo o matematicas: no confirmados para el ajuste fino; dependen de lo que conserve del base model.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponible.
- Modo "thinking" / etiquetas think: no documentado en la model card.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo recibe la imagen de la pagina y un JSON Schema con campos como numero de factura, fecha, base imponible y total; devuelve el JSON relleno con las coordenadas de cada valor, lo que permite alimentar un ERP y auditar visualmente cada campo.
- Extraccion de datos de formularios escaneados: al devolver bounding boxes por campo, se puede superponer el resultado sobre el PDF original en una interfaz de revision humana, reduciendo el tiempo de validacion.
- Procesamiento de documentos de identidad y KYC: con un schema fijo (nombre, numero de documento, fecha de caducidad), el modelo extrae los campos y sus posiciones en una sola pasada sobre la imagen de la pagina.
- Pipelines de ingestion documental en archivos: cada pagina se procesa de forma independiente, lo que facilita el paralelismo por pagina y la reintentabilidad cuando un documento falla.
- Revision de contratos y polizas: esquemas que recogen partes, fechas, clausulas y cuantias, con la ventaja de que cada valor extraido queda referenciado a su posicion en la pagina para trazabilidad legal.
- Generacion de datasets etiquetados: el modelo puede usarse para preanotar paginas y producir pares (imagen, JSON, cajas) que alimenten un corpus de document understanding o un ajuste posterior.
- Limpieza de tablas y comprobantes digitalizados: al fijar un JSON Schema, la salida es valida contra el esquema, lo que simplifica la validacion automatica en un servicio backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): alrededor de 9-10 GB solo para pesos, mas memoria para el codificador visual, el contexto y las caches; en la practica se recomienda 16 GB o mas.
- Cuantizacion a 8 bits: aproximadamente 5-6 GB de pesos, con overhead adicional.
- Cuantizacion a 4 bits (si se genera GGUF/AWQ/GPTQ, no publicado): aproximadamente 3-4 GB de pesos, con overhead adicional.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100, L40S, A10G o RTX 4090 (24 GB), que cubren con holgura el modelo en bf16.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en bf16; en tarjetas de 12-16 GB exigiria cuantizacion. El codificador visual y la longitud de contexto efectiva influyen en la memoria final.
- Opciones de despliegue: al ser pesos safetensors de un modelo multimodal, los servidores multimodales como vLLM (con soporte de imagen) y TGI son los candidatos naturales; llama.cpp/Ollama requeririan una conversion a GGUF con soporte multimodal, no publicada por el autor. No hay conversions cuantizadas en el repositorio.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_doc_extract-4b-general | 4.659.865.088 | no disponible | Extraccion de documentos a JSON con bounding boxes | Apache 2.0 | Hugging Face (2 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4B (segun base model declarado) | no disponible | Modelo multimodal generalista | Apache 2.0 (segun base model) | Hugging Face |
| Otros extractores documento-a-JSON de tamano ~4B | no disponible | no disponible | Extraccion estructurada | no disponible | no disponible |

La comparativa relevante es frente a su propio modelo base: `mt_slm_doc_extract-4b-general` restringe el comportamiento a la tarea documento-a-JSON con cajas, perdiendo generalidad a cambio de una salida estructurada, pero no se han publicado metricas que cuantifiquen la mejora.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen3.5-4B, hereda los sesgos del modelo base y los del dataset de ajuste, que no se detalla.
- Riesgo de alucinacion: no se reporta ninguna evaluacion de fiabilidad; en extraccion estructurada existe riesgo de inventar valores cuando el campo del schema no aparece en la pagina.
- Alcance: la model card limita la tarea a "una pagina de documento"; el comportamiento con documentos multipagina, tablas complejas o imagenes de baja calidad no esta documentado.
- Contexto e idiomas: las longitudes de contexto y los idiomas soportados no estan informados, lo que impide garantizar un rendimiento multilingue.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-4B.
- Madurez del repositorio: creado el 29 de diciembre de 2026, con 2 descargas y 0 likes; no hay evidencias externas de validacion ni de uso en produccion.
- Soporte de despliegue: no se publican cuantizaciones ni conversiones GGUF, por lo que el despliegue en entornos ligeros exige trabajo adicional.
- Trazabilidad del ajuste: los datos de entrenamiento se remiten a la carpeta `training/`, pero no se detallan en la informacion disponible; no consta evaluacion de calidad ni de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ApexVictor/mt_slm_doc_extract-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Carpeta de entrenamiento referenciada: https://huggingface.co/ApexVictor/mt_slm_doc_extract-4b-general/tree/main/training
- Paper, blog o demo adicionales: no disponibles.
