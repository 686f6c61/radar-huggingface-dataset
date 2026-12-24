# hf-index-slots/vlm-doc-extract-claims-r29ff654f

## Resumen

`vlm-doc-extract-claims-r29ff654f` es un ajuste fino de peso completo (full-weight fine-tune) del modelo multimodal Qwen3-VL-2B-Instruct, publicado por el usuario `hf-index-slots` en Hugging Face. Su propósito es extraer de forma estructurada los nueve campos de un formulario de reclamación de seguros a partir de una imagen del documento: número de reclamación, número de póliza, titular, fecha del siniestro, tipo de reclamación, importe reclamado, código postal, parte policial y adjuntos.

El modelo no es un adaptador LoRA, sino un checkpoint completo con todos los pesos del modelo de lenguaje y del codificador de visión incluidos en un único `model.safetensors` de 2.127.532.032 parámetros (4,3 GB en el repositorio). Emite como salida un único objeto JSON plano con los nueve campos, lo que simplifica su integración en pipelines de procesamiento documental.

Su relevancia práctica radica en que resuelve una tarea muy concreta y repetitiva (digitalización de formularios de siniestros) con un modelo de solo 2B parámetros, ejecutable en GPUs de consumo, y con la etiqueta `endpoints_compatible` del Hub, que indica compatibilidad con los endpoints de inferencia gestionados de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (vision-language model, transformer multimodal con codificador de vision) |
| Parametros totales | 2.127.532.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en safetensors de precision completa/bfloat16 asumida por tamano; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`, pesos completos, sin adaptador) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-VL-2B-Instruct: un transformer multimodal que combina un codificador de visión con un modelo de lenguaje de 2B parámetros para tareas de image-text-to-text. La model card indica que es un fine-tune de peso completo fusionado (merged) sobre el checkpoint instructivo, y que tanto los pesos del modelo como los del codificador de visión están almacenados en el repositorio, lo que permite cargarlo con `AutoProcessor` y `AutoModelForImageTextToText` de Transformers 5.27.0 con `trust_remote_code=False`.

No se han publicado en la información disponible detalles sobre los datos de entrenamiento: no se indica el número de tokens, la composición del dataset, la existencia de fases de RLHF, DPO o post-entrenamiento por preferencias, ni técnicas de regularización o aumentación. El procesador asociado conserva la resolución de página original para los tamaños de escaneo y fotografía documentados en el dataset card referido, lo cual es relevante para no degradar el reconocimiento de caracteres en formularios.

## Capacidades

- Extracción estructurada de campos desde imágenes de formularios de reclamación de seguros, emitiendo un JSON plano con nueve claves: `claim_number`, `policy_number`, `policyholder`, `date_of_loss`, `claim_type`, `amount_claimed`, `postcode`, `police_report` y `attachments`.
- Comprensión de imagen y texto combinados (pipeline `image-text-to-text`).
- Salida conversacional (etiqueta `conversational`, apto para carga con chat templates de Qwen3-VL).
- Procesamiento de documentos escaneados y fotografías de formularios, preservando la resolución original de la página.
- Capacidades generales heredadas de Qwen3-VL-2B-Instruct (comprensión visual, OCR general, razonamiento multimodal), aunque el ajuste está especializado en la tarea de extracción declarada.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de siniestros en aseguradoras: el modelo recibe el escaneo del parte de reclamación y devuelve directamente un JSON con los nueve campos necesarios para dar de alta el expediente en el sistema, evitando transcripción manual.
- Enrutamiento automático de reclamaciones: el campo `claim_type` permite clasificar el siniestro y dirigirlo al flux de tramitación correspondiente; el `postcode` puede usarse para asignar delegación o peritaje geográfico.
- Validación de completitud documental: gracias a los campos `attachments` y `police_report` se puede comprobar de forma automática si el reclamante adjuntó los documentos obligatorios (parte policial en siniestros con intervención). 
- Procesamiento por lotes en back-office: al caber en una GPU de consumo, se puede desplegar una cola de digitalización masiva nocturna de formularios fotografiados por peritos o clientes en formato móvil.
- Punto de captura en el portal del cliente: integrado con el endpoint compatible del Hub o un servicio propio con Transformers, el modelo puede devolver una previsualización inmediata de los datos interpretados para que el usuario corrija antes de enviar la reclamación.
- Auditoría y extracción para reaseguro: el mismo esquema JSON permite poblar bases de datos analíticas de siniestros para análisis de riesgo, siempre que se valide la tasa de error del modelo en los campos críticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso total en bfloat16: aproximadamente 4,3 GB en disco (2.127.532.032 parámetros), por lo que la VRAM mínima para inferencia en precisión nativa ronda los 5–6 GB contando el codificador de visión y el almacenamiento intermedio; no se documenta un valor oficial.
- Cabe en GPUs de consumo: NVIDIA RTX 3060 12 GB, RTX 4070 Ti / 4080, RTX 4090; en tarjetas de 8 GB podría requerir cuantización o carga en `device_map` parcial, extremo no verificado en la información disponible.
- GPUs de centro de datos: NVIDIA A100, H100, L40S o L4 son sobredimensionadas para este modelo, pero permitirían mayor throughput por lote.
- Opciones de despliegue: Transformers 5.27.0 con `AutoProcessor` y `AutoModelForImageTextToText` (`trust_remote_code=False`), endpoints de Hugging Face (etiqueta `endpoints_compatible`) y, como opción adicional compatible con pesos safetensors y llama.cpp, conversión propia no documentada por el autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hf-index-slots/vlm-doc-extract-claims-r29ff654f | 2,13 B (~2B) | no disponible | Extraccion de campos de reclamaciones | no disponible | Hugging Face (repo recien publicado, 0 descargas) |
| Qwen3-VL-2B-Instruct | ~2 B | no disponible | Vision-lenguaje general | no disponible | Hugging Face, modelo base del fine-tune |
| Donut / OCR-free document parsers | ~0,2–1 B | limitado | Parsing documental general | MIT / otras segun variante | Hugging Face, ampliamente desplegados |
| Florence-2-base | 0,23 B | 4 K (segun version) | Vision-lenguaje general | MIT | Hugging Face |

El modelo base Qwen3-VL-2B-Instruct es el punto de comparación natural: el fine-tune sacrifica generalidad para especializarse en un esquema JSON de nueve campos, por lo que su salida es más determinista y directamente consumible por un sistema de seguros. Los parsers OCR-free (Donut y similares) son más pequeños pero genéricos; no se dispone de comparaciones cuantitativas de precisión en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor en la información disponible, aunque hereda los sesgos del modelo base Qwen3-VL en reconocimiento de nombres y direcciones según tipografía o idioma.
- Riesgo de alucinación: al emitir un objeto JSON cerrado, el modelo puede completar campos ausentes con valores plausibles en lugar de dejarlos vacíos; se recomienda validación posterior sobre `claim_number`, `policy_number` e `amount_claimed`.
- Limitaciones de contexto o idioma: los idiomas soportados no están declarados; la precisión en formularios manuscritos o en idiomas distintos del inglés no está verificada.
- Restricciones de licencia: la licencia no está publicada, por lo que no puede asumirse permiso para uso comercial sin consultar previamente al autor y a la licencia del modelo base.
- El repositorio muestra 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad; no hay benchmarks ni informe de evaluación publicado.
- No se documenta transcripción del dataset card referido en la model card, por lo que el esquema de nueve campos no está acompañado de formatos de fecha, reglas de normalización (por ejemplo, `date_of_loss` en DD/MM/YYYY o ISO 8601) ni de política de valores nulos.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/vlm-doc-extract-claims-r29ff654f
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Librería Transformers: https://github.com/huggingface/transformers
