# litert-community/OvisOCR3

## Resumen

OvisOCR3 es un modelo de visión-lenguaje especializado en OCR y comprensión de documentos, desarrollado originalmente por ATH-MaaS y empaquetado por la comunidad litert-community para su ejecución en dispositivos Android mediante Google LiteRT-LM. Está construido sobre Qwen3.5-0.8B y resuelve tareas de extracción de texto, reconocimiento de tablas, fórmulas y extracción de información clave (KIE) directamente en el dispositivo, sin necesidad de conexión a la nube.

La relevancia de esta ficha radica en su formato de despliegue: dos ficheros `.litertlm` cuantizados a int8 (1,31 GB para CPU y 1,34 GB para GPU Snapdragon) que permiten ejecutar el modelo en teléfonos de gama alta como Galaxy S26 o Pixel 11 Pro con latencias de 10-13 segundos por página en CPU. Es un caso paradigmático de modelo de visión-lenguaje de menos de mil millones de parámetros optimizado para edge computing.

El modelo soporta únicamente inglés y chino, tiene licencia Apache 2.0 y está pensado para tareas de digitalización de documentos, no como asistente conversacional general. Su contexto está limitado a 4096 tokens, suficiente para una página de documento pero no para conversaciones multi-turno largas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje basado en Qwen3.5-0.8B (no se detalla la variante exacta) |
| Parámetros totales | Aproximadamente 0,8 mil millones (heredados de Qwen3.5-0.8B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantización | int8 (única variante publicada) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base original está en safetensors |
| Tamaño de los ficheros | 1,31 GB (CPU) y 1,34 GB (GPU Snapdragon) |
| Backends soportados | CPU y GPU (Snapdragon SM8850) |
| Versión mínima del runtime | LiteRT-LM 0.19.0 |
| Capacidad de visión | Sí |
| Capacidad de audio | No |
| Modo thinking | No declarado (control por switch) |
| Estado (stateful) | Sí |

## Arquitectura y entrenamiento

El modelo es una adaptación multimodal de Qwen3.5-0.8B, un transformer denso de aproximadamente 800 millones de parámetros. La componente de visión procesa imágenes y las proyecta al espacio de embeddings del modelo de lenguaje para generar texto. El pipeline declarado es `image-text-to-text`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card original de ATH-MaaS no está incluida en los datos disponibles. La innovación técnica principal de esta ficha no reside en el entrenamiento sino en el empaquetado: la conversión a formato LiteRT-LM con cuantización int8 y la validación en hardware Android concreto (Snapdragon SM8850 y Tensor G6), incluyendo dos variantes separadas para CPU y GPU.

El proceso de conversión y validación está documentado en el fichero DETAILS.md del repositorio, que describe cómo se generaron los ficheros y cómo se midieron los tiempos de inferencia.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos, con salida de texto plano.
- Reconocimiento de tablas y conversión a Markdown de documento (`document_markdown`).
- Reconocimiento de fórmulas matemáticas en imágenes.
- Extracción de información clave (KIE) con campos configurables, por ejemplo `store_name`, `date`, `total` y `currency` en un recibo.
- Procesamiento de imágenes de páginas densas, párrafos y documentos estructurados.
- Capacidad de visión integrada (image-text-to-text).
- Soporte de modo stateful en el runtime LiteRT-LM.
- No soporta tool calling ni function calling de forma nativa según la información disponible.
- No soporta audio.
- No dispone de modo thinking declarado.
- Capacidades multilingües limitadas a inglés y chino.

## Casos de uso

- Digitalización de recibos y tickets en aplicaciones móviles: el modelo extrae campos estructurados (`store_name`, `date`, `total`, `currency`) de una foto de un recibo. Se ha validado en un recibo de supermercado polaco mediante la API Kotlin de LiteRT-LM en un Galaxy S26.
- Conversión de tablas a Markdown: dado que soporta la tarea `document_markdown`, puede integrarse en flujos de digitalización de informes financieros o técnicos donde las tablas deban preservarse como estructura de texto.
- Reconocimiento de fórmulas matemáticas: útil en aplicaciones educativas o de investigación que necesiten transcribir ecuaciones desde fotografías de apuntes o libros.
- Procesamiento offline de documentos confidenciales: al ejecutarse íntegramente en el dispositivo, evita enviar imágenes a servidores externos, lo que lo hace adecuado para documentos con datos personales o empresariales sensibles.
- Digitalización de páginas de texto en campo: aplicaciones de inventario, auditoría o inspección donde no hay conectividad y se requiere transcribir páginas completas (latencia de 13,2-13,4 s por página en CPU de Galaxy S26).
- Extracción de campos en formularios escaneados: la tarea KIE con lista de claves permite definir los campos a extraer de facturas, albaranes o formularios administrativos.
- Asistencia a la accesibilidad: lectura de documentos impresos para usuarios con discapacidad visual, ejecutándose localmente en el teléfono sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card proporciona métricas de validación específicas de la conversión:

| Métrica | Resultado |
|---|---|
| Casos de prueba superados (CPU, 18 casos) | 14 de 18 |
| Casos fallados (CPU) | Recibo pequeño, muestra de caligrafía, página de ecuaciones densas, derivación manuscrita |
| Latencia CPU Galaxy S26 (párrafo) | 10,1-11,3 s |
| Latencia CPU Galaxy S26 (página) | 13,2-13,4 s |
| Latencia CPU Pixel 11 Pro (párrafo) | 19,4-21,0 s |
| Latencia CPU Pixel 11 Pro (página) | 23,2-24,5 s |
| Casos fallados en GPU (ambos teléfonos) | 5 de 18 |
| Penalización GPU vs CPU en Galaxy S26 | 3,5-5,4 veces más lento |
| CER del fichero GPU vs CPU (12 casos puntuados) | Diferencia máxima de 0,0031 |
| Latencia GPU Snapdragon S26 con caché (párrafo) | 9 s |
| Latencia GPU Snapdragon S26 con caché (página) | 11 s |
| Latencia GPU Snapdragon S26 sin caché (párrafo) | 14 s |
| Latencia GPU Snapdragon S26 sin caché (página) | 16 s |
| Memoria residente pico GPU (fichero GPU) | 1.225-1.295 MiB |
| Memoria residente pico GPU (fichero CPU en GPU) | 2.890-3.798 MiB |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,3 GB para el fichero int8; el pico de memoria residente medido en GPU es de 1.225-1.295 MiB con el fichero GPU y de 2.890-3.798 MiB con el fichero CPU ejecutado en GPU.
- Dispositivos validados: Galaxy S26 (Snapdragon SM8850) y Pixel 11 Pro (Tensor G6 con Imagination PowerVR), ambos en Android.
- No cabe en GPUs de consumo convencionales en el sentido habitual, ya que el formato `.litertlm` está diseñado para LiteRT-LM en Android; para ejecución en PC se usa el script `ocr_ovisocr3.py` con Python 3.10 o superior y litert-lm 0.20.0.
- Opciones de despliegue: LiteRT-LM (runtime principal), API Python (`litert-lm-api` en PyPI, wheel de Android), API Kotlin para Android, script `ocr_ovisocr3.py` para escritorio.
- Latencia: 9-16 s por petición en GPU Snapdragon S26 según caché; 10-13 s en CPU Snapdragon S26; 19-24 s en CPU Pixel 11 Pro.
- Throughput: no disponible (las mediciones son por petición individual, no por lote).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato edge | Disponibilidad |
|---|---|---|---|---|---|---|
| OvisOCR3 (LiteRT-LM) | ~0,8 B | 4096 | en, zh | Apache 2.0 | `.litertlm` int8 | Hugging Face (litert-community) |
| Qwen3.5-0.8B (base) | ~0,8 B | no disponible | multilingüe | no disponible | safetensors | Hugging Face |
| Alternativas OCR edge de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos OCR especializados empaquetados para LiteRT-LM en la información proporcionada. La comparativa directa más relevante es con el modelo base Qwen3.5-0.8B, del que OvisOCR3 hereda la arquitectura y el tamaño.

## Limitaciones y advertencias

- El modelo solo soporta inglés y chino; no está entrenado para español ni otros idiomas.
- El contexto de 4096 tokens limita el procesamiento a una página o documento corto por petición; no admite conversaciones multi-turno largas.
- Tasa de fallo del 22% en los casos de prueba en CPU (4 de 18): falla en recibos pequeños, caligrafía, páginas de ecuaciones densas y derivaciones manuscritas.
- El fichero `OvisOCR3_int8.litertlm` no debe usarse en GPU: falla en 5 de 18 casos y es 3,5-5,4 veces más lento que en CPU en el Galaxy S26.
- El fichero GPU está validado únicamente para el Snapdragon SM8850 del Galaxy S26; no hay validación en otras GPUs móviles.
- Riesgo de alucinación inherente a los modelos de lenguaje: puede generar texto plausible pero incorrecto en documentos degradados o con tipografías no vistas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B puede tener condiciones adicionales que no se detallan en la información disponible.
- El rendimiento medido corresponde a versiones concretas del runtime (0.19.0 y 0.20.0) y puede variar con actualizaciones.
- No hay información sobre sesgos demográficos o culturales del modelo base.
- El script de ejemplo requiere Python 3.10 o superior en escritorio; en Android se necesita la wheel `litert-lm-api`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/OvisOCR3
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR3
- Detalles de conversión y validación: https://huggingface.co/litert-community/OvisOCR3/blob/main/DETAILS.md
- Script de ejemplo: https://github.com/john-rocky/hf-to-litertlm/blob/main/ovisocr3_work/ocr_ovisocr3.py
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
