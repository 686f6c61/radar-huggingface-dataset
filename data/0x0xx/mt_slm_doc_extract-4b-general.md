# 0x0xx/mt_slm_doc_extract-4b-general

## Resumen

`mt_slm_doc_extract-4b-general` es un modelo especializado de extracción documental desarrollado por el usuario 0x0xx sobre el modelo base Qwen/Qwen3.5-4B. Su tarea principal es convertir una imagen de página junto con un JSON Schema en una salida JSON estructurada con citas, orientada a la arena "doc_extract-4b-general" del ecosistema Microtensor.

El modelo se ha obtenido mediante LoRA SFT fusionado (merged) sobre el base Qwen3.5-4B, con licencia Apache 2.0 heredada del base. Con 4.659.865.088 parámetros según metadatos del Hub y un repositorio de 9,3 GB, está pensado para pipelines de extracción de información estructurada a partir de documentos escaneados o fotografías de páginas.

Es relevante porque combina capacidad multimodal (imagen + texto) con salida estrictamente estructurada y trazabilidad mediante citas, un patrón cada vez más demandado en flujos de automatización documental donde se necesita no solo el dato extraído sino también la evidencia de su origen en la página.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen/Qwen3.5-4B, familia qwen3_5); detalles internos no disponibles |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carga con `AutoModelForImageTextToText`) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base Qwen/Qwen3.5-4B, un transformer multimodal de la familia qwen3_5 que acepta entrada de imagen y texto y produce salida de texto. El ajuste se realizó mediante LoRA SFT y posteriormente se fusionó (merged) en los pesos finales, según la model card del autor. La receta completa se encuentra en `training/recipe.json` dentro del repositorio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo etapas de RLHF o DPO, ni innovaciones técnicas específicas más allá del propio ajuste especializado. La tarea de entrenamiento está orientada a la arena `doc_extract-4b-general`, cuyo objetivo es mapear imagen de página + JSON Schema a JSON con citas. El directorio `training/` contiene los validadores exigidos por el registro de la arena y no se puntúa.

## Capacidades

- Extracción de información estructurada a partir de imágenes de documentos, guiada por un JSON Schema.
- Generación de salida JSON conforme al esquema proporcionado.
- Producción de citas que referencian la evidencia en la página de origen.
- Comprensión multimodal imagen + texto (hereda la capacidad del base Qwen3.5-4B).
- Generación de texto y razonamiento generales, limitados por el ajuste especializado.
- Soporte de tool calling / function calling: no disponible explícitamente en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Modo thinking (etiquetas think): no disponible en la información.

## Casos de uso

- Digitalización de facturas y recibos: el modelo recibe la imagen de la factura junto con un JSON Schema con campos como número, fecha, emisor e importes, y devuelve el JSON relleno con citas que apuntan a la región de la página donde aparece cada dato, lo que facilita la auditoría.
- Extracción de datos de contratos: se define un esquema con partes, fechas, cláusulas y montos, y el modelo produce la estructura con referencias a la página y fragmento de origen para revisión humana.
- Procesamiento de formularios escaneados: a partir de un esquema de campos, el modelo rellena el JSON y cita la casilla o celda correspondiente, integrándose en pipelines de captura documental.
- Enriquecimiento de archivos históricos: digitalización de actas, certificados o registros con esquemas heterogéneos, aprovechando la salida con citas para validar manualmente solo los casos de baja confianza.
- Ingesta documental para RAG: conversión de páginas de PDF o imágenes en JSON estructurado con evidencia, que después se indexa en bases vectoriales o relacionales.
- Validación de cumplimiento documental: comparación de campos extraídos contra reglas de negocio, usando las citas para justificar decisiones ante auditorías.
- Automatización de back-office financiero: extracción de estados de cuenta y comprobantes con esquemas predefinidos, reduciendo la transcripción manual en procesos de conciliación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 9,3 GB solo de pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 12-16 GB de VRAM para contexto moderado.
- VRAM estimada con cuantización de 8 bits: en torno a 5-6 GB de pesos; con 4 bits: en torno a 3 GB de pesos. No se publican cuantizaciones oficiales, por lo que estos valores son estimaciones basadas en el tamaño de parámetros.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con mayor throughput; RTX 4090 o RTX 3090 para inferencia en fp16 con contexto moderado.
- Compatibilidad con GPU de consumo: sí, en GPUs con 12 GB o más en fp16, o en GPUs de 8 GB usando cuantización de 8/4 bits.
- Opciones de despliegue: carga directa con `AutoModelForImageTextToText` de la librería transformers; despliegue con vLLM o TGI si la arquitectura qwen3_5 multimodal está soportada por esas herramientas; conversión a GGUF/llama.cpp no disponible en la información.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_doc_extract-4b-general | 4,66 B | no disponible | Extracción documental imagen + JSON Schema -> JSON con citas | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | Modelo multimodal generalista | Apache 2.0 | Hugging Face |
| Modelos de extracción documental tipo Donut o Florence-2 | no disponible | no disponible | Extracción documental / visión general | variable | Hugging Face |

La comparativa directa con alternativas especializadas no está disponible en la información proporcionada. Frente al base Qwen3.5-4B, este modelo incorpora un ajuste LoRA fusionado específico para la tarea de extracción con esquema y citas, manteniendo el mismo tamaño de parámetros y licencia.

## Limitaciones y advertencias

- El modelo está especializado en una tarea concreta (imagen + JSON Schema -> JSON con citas); su rendimiento en tareas generales de texto o visión puede degradarse respecto al base.
- No se declaran idiomas soportados, por lo que la cobertura multilingüe es incierta.
- No se publican benchmarks ni métricas de evaluación, lo que impide verificar empíricamente la calidad de la extracción.
- Riesgo de alucinación inherente a modelos generativos: las citas generadas deben validarse contra la página para evitar referencias incorrectas o inventadas.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos correspondientes; se debe conservar la licencia del base Qwen/Qwen3.5-4B.
- El repositorio no muestra descargas ni likes en el momento de la ficha, lo que sugiere un modelo recién publicado y sin validación comunitaria.
- No se especifica la longitud de contexto; documentos muy largos o páginas densas pueden exceder la ventana efectiva.
- La carga requiere `AutoModelForImageTextToText`; herramientas de despliegue que no soporten la arquitectura qwen3_5 multimodal pueden no funcionar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0x0xx/mt_slm_doc_extract-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
