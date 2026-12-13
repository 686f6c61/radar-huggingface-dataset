# arcolife/qwen35-9b-structured-extract-v2-fp8

## Resumen

El modelo `arcolife/qwen35-9b-structured-extract-v2-fp8` es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-9B, publicado por el usuario arcolife bajo licencia Apache-2.0. Su proposito es la extraccion de JSON estricto (structured output) a partir de transcripciones de texto largas e imagenes de documentos, manteniendo intacta la arquitectura vision-lenguaje del modelo original. El pipeline declarado es image-text-to-text, lo que confirma que conserva la torre de vision.

El modelo se distribuye en formato FP8 con cuantizacion W8A8 (pesos y activaciones en 8 bits) y la torre de vision en BF16, lo que reduce el peso del repositorio a unos 11,9 GB frente a los aproximadamente 18,8 GB que ocuparian los pesos en BF16 para 9.409.813.744 parametros. Esta pensado para despliegues de baja latencia donde la salida debe ser JSON valido y parseable, un requisito habitual en pipelines de automatizacion documental.

La relevancia actual del modelo radica en la combinacion de tres factores: cuantizacion FP8 para inferencia eficiente, soporte multimodal para documentos escaneados y un enfoque especifico en salida estructurada. No obstante, se trata de una publicacion muy reciente (diciembre de 2026) sin descargas ni valoraciones, por lo que la informacion disponible sobre rendimiento es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) basada en Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 con W8A8 (pesos y activaciones en 8 bits); torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con torre de vision que procesa entradas de imagen y texto. El fine-tune conserva la arquitectura completa vision-lenguaje, tal como indica la model card, y aplica cuantizacion FP8 mediante la libreria compressed-tensors, con esquema W8A8 para los pesos y activaciones del decoder y la torre de vision en BF16. El pipeline image-text-to-text confirma que la modalidad de imagen sigue operativa tras la cuantizacion.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La model card unicamente describe el objetivo del ajuste (extraccion JSON estricta sobre texto largo e imagenes de documentos) sin detallar la metodologia.

## Capacidades

- Generacion de JSON estructurado y estricto a partir de texto e imagenes de documentos.
- Extraccion de campos desde transcripciones largas y documentos escaneados.
- Procesamiento multimodal image-text-to-text (torre de vision conservada).
- Soporte de contexto largo (declarado en los tags del modelo; longitud exacta no disponible).
- Conversacion multi-turno (tag conversational).
- Inferencia en FP8 para reducir latencia y huella de memoria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de datos de facturas y recibos: el modelo recibe la imagen del documento y devuelve un JSON con campos como importe, fecha, emisor y lineas de detalle, gracias a su torre de vision en BF16 y su entrenamiento especifico en salida estructurada.
- Procesamiento de transcripciones de reuniones: a partir de textos largos, genera JSON con acuerdos, responsables y fechas limite, aprovechando el soporte de contexto largo declarado en los tags.
- Digitalizacion de formularios escaneados: convierte formularios en papel en registros JSON normalizados para su ingestion en bases de datos, un caso alineado con el pipeline image-text-to-text.
- Enriquecimiento de pipelines ETL documentales: el modelo actua como etapa de parsing estructurado antes de la validacion de esquema, reduciendo el trabajo de post-procesado al devolver JSON estricto.
- Extraccion de entidades en contratos: identifica partes, clausulas, importes y plazos en documentos legales escaneados y los serializa en un esquema predefinido.
- Automatizacion de back-office en seguros o banca: procesa imagenes de polizas y solicitudes para poblar sistemas internos con baja latencia gracias a la cuantizacion FP8 W8A8.
- Preprocesado para RAG documental: extrae metadatos estructurados de PDFs e imagenes antes de indexarlos, mejorando la precision de las busquedas posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 10-12 GB para los pesos, mas overhead de activaciones y cache KV; el repositorio ocupa 11,9 GB.
- GPU recomendadas: NVIDIA H100, H200 o A100 para despliegues de produccion con FP8 nativo; L40S y RTX 4090/5090 para inferencia en una sola GPU.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas de VRAM (RTX 4090, RTX 5090, RTX 4080 Super) usando FP8 o cuantizaciones adicionales.
- Opciones de despliegue: vLLM y TGI para FP8 nativo; llama.cpp u Ollama requeririan conversion a GGUF, no incluida en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| arcolife/qwen35-9b-structured-extract-v2-fp8 | 9.409.813.744 | no disponible | Apache-2.0 | safetensors FP8 | Fine-tune para JSON estricto multimodal |
| Qwen/Qwen3.5-9B (base) | ~9.400 millones | no disponible | Apache-2.0 (segun modelo base) | safetensors BF16 | Modelo generalista sin ajuste a structured output |
| Alternativas de extraccion estructurada | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo publicado muy recientemente (diciembre de 2026), con cero descargas y cero valoraciones: no hay evidencia de comunidad sobre su calidad.
- No se han publicado benchmarks ni evaluaciones de precision en extraccion JSON, por lo que el rendimiento real es desconocido.
- Riesgo de alucinacion inherente a los modelos generativos: puede inventar campos o valores si el esquema de salida no se valida externamente.
- La cuantizacion FP8 puede degradar ligeramente la precision respecto al modelo base en BF16; conviene validar con un conjunto de prueba propio.
- Longitud de contexto e idiomas soportados no documentados: no se debe asumir cobertura multilingue sin verificacion.
- Aunque la licencia es Apache-2.0, el modelo base Qwen3.5-9B puede tener condiciones adicionales; conviene revisar la licencia del modelo original antes de un uso comercial.
- La torre de vision en BF16 implica que el consumo de memoria no es puramente FP8; los calculos de VRAM deben contemplar ambas precisiones.
- No se documenta soporte de tool calling ni de agentes, por lo que no deberia asumirse en produccion sin pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/arcolife/qwen35-9b-structured-extract-v2-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Libreria compressed-tensors: https://github.com/neuralmagic/compressed-tensors
