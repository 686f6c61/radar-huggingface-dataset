# arcolife/qwen35-9b-structured-extract-v1

## Resumen

El modelo `arcolife/qwen35-9b-structured-extract-v1` es un ajuste fino (fine-tune) del modelo base multimodal `Qwen/Qwen3.5-9B` de Alibaba Qwen, publicado por el usuario arcolife bajo licencia Apache-2.0. Se trata de un modelo de extracción estructurada que conserva la arquitectura completa de visión-lenguaje del original y está especializado en generar JSON estricto a partir de transcripciones de texto largas e imágenes de documentos.

El problema que aborda es concreto: convertir contenido no estructurado (texto de transcripciones, documentos escaneados o fotografías de documentos) en salidas JSON con un esquema definido y predecible, una tarea crítica en pipelines de automatización documental y extracción de datos. El modelo mantiene la ventana de contexto larga del base, que según la configuración de servicio recomendada por el autor alcanza los 262.144 tokens.

Con 9.409.813.744 parámetros reales (según los pesos en safetensors) y un repositorio de 18,8 GB, es un modelo de tamaño medio que puede servirse en infraestructura de una o varias GPU. Es relevante ahora porque combina tres capacidades demandadas en producción: multimodalidad (entrada de imagen y texto), contexto largo y salida estructurada fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (familia Qwen3.5); detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (según la configuración de servicio recomendada por el autor) |
| Tipos de cuantizacion | no disponible (el autor recomienda bfloat16 para servicio) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del base `Qwen/Qwen3.5-9B`, del que hereda la arquitectura transformer multimodal de la familia Qwen3.5, capaz de procesar entradas de imagen y texto (pipeline `image-text-to-text`). El ajuste fino está orientado a la extracción estructurada en JSON, según declara el autor, preservando la arquitectura de visión-lenguaje completa del modelo original en lugar de recortarla.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset de ajuste, ni si se emplearon técnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones técnicas específicas del fine-tune más allá del objetivo de salida estructurada. El autor recomienda servir el modelo con `--default-chat-template-kwargs '{"enable_thinking": false}'`, lo que sugiere que el base incorpora un modo de razonamiento (etiquetas think) que el autor aconseja desactivar para esta tarea de extracción.

## Capacidades

- Extracción de JSON estricto a partir de texto no estructurado y de imágenes de documentos.
- Procesamiento multimodal: entrada de imagen y texto (pipeline image-text-to-text).
- Manejo de contexto largo, hasta 262.144 tokens según la configuración recomendada, adecuado para transcripciones extensas.
- Conversación multi-turno (tag `conversational`).
- Modo de razonamiento del base (etiquetas think), desactivable mediante el chat template.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Extracción de datos de facturas y recibos: el modelo recibe la imagen del documento y devuelve un JSON con campos como emisor, fecha, importes e impuestos, gracias a su entrada de imagen y su salida estructurada.
- Digitalización de contratos escaneados: a partir de la imagen o del texto OCR, genera un JSON con cláusulas, partes y fechas, aprovechando el contexto largo para documentos extensos.
- Procesamiento de transcripciones de reuniones: convierte transcripciones largas en JSON con acuerdos, asistentes y tareas, usando la ventana de 262.144 tokens para no truncar el contenido.
- Enriquecimiento de registros en pipelines ETL: el modelo actúa como paso de normalización que transforma texto libre en esquemas JSON validables antes de insertarlos en una base de datos.
- Extracción de entidades de informes técnicos o financieros: identifica y estructura métricas, entidades y referencias en un formato consumible por sistemas posteriores.
- Automatización de formularios a partir de documentos fotografiados: el modelo lee la imagen y rellena un JSON con los campos del formulario, útil en aplicaciones móviles de captura documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 19 GB solo para pesos (9,4 mil millones de parámetros a 2 bytes), más memoria para caché KV y activaciones; con contexto de 262.144 tokens el consumo de caché KV puede ser muy elevado.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs con al menos 24 GB para contextos moderados en bfloat16.
- Cabe en GPU de consumo: sí, en modelos como RTX 3090 o RTX 4090 (24 GB) para contextos cortos y en bfloat16 ajustado; para contexto largo se requiere cuantización o mayor VRAM.
- Opciones de despliegue: el autor documenta vLLM con la API OpenAI Chat Completions; otras opciones (llama.cpp, Ollama, TGI) no están confirmadas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arcolife/qwen35-9b-structured-extract-v1 | 9,4 B | 262.144 | Sí | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9 B (aprox.) | no disponible | Sí | no disponible | Hugging Face |
| Alternativas de extracción estructurada de 7-9 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.
- No se documentan sesgos conocidos, pero al derivar de un base no auditado en esta ficha, deben evaluarse antes de desplegar.
- Riesgo de alucinación inherente a los modelos generativos: en extracción JSON puede inventar campos o valores si el esquema no se valida externamente.
- Idiomas soportados no declarados: el rendimiento multilingüe es incierto.
- El contexto de 262.144 tokens exige mucha memoria para caché KV; en la práctica puede requerir hardware de gama alta.
- El autor recomienda desactivar el modo de razonamiento (etiquetas think) para esta tarea; su activación puede alterar el formato de salida.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en extracción estructurada.

## Enlaces

- Hugging Face: https://huggingface.co/arcolife/qwen35-9b-structured-extract-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
