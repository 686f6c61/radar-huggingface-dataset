# litert-community/OvisOCR3

## Resumen

OvisOCR3 es un modelo de visión-lenguaje especializado en OCR y comprensión de documentos, desarrollado originalmente por ATH-MaaS sobre la base de Qwen3.5-0.8B. Esta ficha concreta, publicada por litert-community, es una conversión quantizada del modelo original al formato LiteRT-LM de Google, pensada para ejecución en dispositivo (on-device) en teléfonos Android. El modelo resuelve tareas de extracción de texto, reconocimiento de tablas, reconocimiento de fórmulas y extracción de información clave (KIE) a partir de imágenes de documentos.

La relevancia de esta variante radica en su empaquetado para edge computing: se distribuye en dos ficheros `.litertlm` de aproximadamente 1,3 GB, uno optimizado para CPU y otro para la GPU del Snapdragon de un Galaxy S26. Con una ventana de contexto de 4096 tokens y pesos en int8, el modelo permite procesar documentos localmente sin conexión ni servidores externos, lo que resulta útil para aplicaciones de digitalización de recibos, formularios o páginas escaneadas en movilidad.

El modelo base es Qwen3.5-0.8B, por lo que su tamaño es reducido (del orden de 0,8 mil millones de parámetros) y su licencia es Apache 2.0, lo que facilita su uso comercial. Soporta únicamente inglés y chino según la model card, y no declara modo de razonamiento (thinking) ni capacidades de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language sobre Qwen3.5-0.8B (transformer multimodal, imagen-texto-a-texto) |
| Parametros totales | no disponible (modelo base Qwen3.5-0.8B, ~0,8 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | int8 (ficheros `.litertlm` quantizados) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base en safetensors no incluido en este repo |

## Arquitectura y entrenamiento

El modelo es una conversión del modelo original ATH-MaaS/OvisOCR3, que a su vez se construye sobre Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 0,8 mil millones de parámetros con capacidad de entrada de imagen. La variante de litert-community aplica cuantización int8 y empaqueta los pesos en el formato `.litertlm` de Google LiteRT-LM, con dos ficheros diferenciados por backend: uno para CPU y otro para la GPU del Snapdragon SM8850 del Galaxy S26. El manifiesto LiteRT-LM declara `stateful: true`, visión habilitada, audio deshabilitado y modo thinking no declarado con control por switch.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La model card detalla el proceso de conversión, verificación de respuestas y metodología de medición de tiempos en el fichero DETAILS.md, pero no describe el entrenamiento del modelo base. La innovación técnica destacable es el empaquetado para ejecución on-device con backend CPU y GPU específico por SoC, con caché de runtime persistente entre peticiones.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos, con salida en texto plano o Markdown.
- Reconocimiento de tablas y conversión a Markdown (`--task document_markdown`).
- Reconocimiento de fórmulas matemáticas presentes en documentos.
- Extracción de información clave (KIE) por campos, por ejemplo `store_name,date,total` en un recibo.
- Comprensión de imagen y texto conjuntamente (pipeline image-text-to-text).
- Ejecución on-device en Android mediante LiteRT-LM, con backend CPU y GPU.
- Soporte multi-turno stateful dentro de la sesión LiteRT-LM.
- Idiomas: inglés y chino.
- No declara tool calling ni function calling.
- No declara modo de razonamiento (thinking) ni capacidades de audio.
- No declara soporte de agentes multi-paso.

## Casos de uso

- Digitalización de recibos y tickets en aplicaciones móviles: el modelo puede extraer campos concretos (nombre de tienda, fecha, total) mediante la tarea `kie_fields`, ejecutándose localmente en el teléfono sin enviar la imagen a un servidor, lo que protege la privacidad del usuario.
- Conversión de tablas escaneadas a Markdown: con la tarea `document_markdown`, un usuario puede fotografiar una tabla impresa y obtener una representación estructurada lista para pegar en un editor o base de datos, gracias al reconocimiento específico de tablas.
- Procesamiento de páginas de documentos en campo: la ventana de 4096 tokens permite procesar párrafos y páginas completas en una sola petición; los tiempos medidos en CPU de Galaxy S26 (10,1–11,3 s por párrafo y 13,2–13,4 s por página) son compatibles con flujos de digitalización no interactivos.
- Extracción de fórmulas en contextos educativos o de investigación: el modelo reconoce fórmulas matemáticas en documentos, útil para digitalizar apuntes o artículos escaneados y convertirlos a texto estructurado.
- Aplicaciones de accesibilidad: lectura en voz alta o conversión a texto de documentos fotografiados por usuarios con discapacidad visual, ejecutándose en el propio dispositivo con el backend GPU del Snapdragon para reducir latencia (9 s por párrafo, 11 s por página con caché).
- Digitalización de formularios y documentos administrativos en inglés o chino: la combinación de OCR y KIE permite extraer campos estructurados de formularios sin infraestructura cloud, adecuado para entornos con conectividad limitada.
- Procesamiento por lotes en el propio terminal: la naturaleza stateful y la caché de runtime permiten encadenar peticiones sobre múltiples imágenes manteniendo el motor cargado, reduciendo el coste por documento.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K) sino una evaluación propia de fidelidad y tiempos sobre 18 casos de prueba. Se resume a continuación.

| Metrica | Resultado |
|---|---|
| Casos acertados (CPU, Galaxy S26 y Pixel 11 Pro) | 14 de 18 |
| Casos fallidos (CPU) | recibo pequeño, muestra de caligrafía, página de ecuaciones densas, derivación manuscrita |
| Tiempo por párrafo (CPU Galaxy S26) | 10,1–11,3 s |
| Tiempo por página (CPU Galaxy S26) | 13,2–13,4 s |
| Tiempo por párrafo (CPU Pixel 11 Pro) | 19,4–21,0 s |
| Tiempo por página (CPU Pixel 11 Pro) | 23,2–24,5 s |
| Fichero GPU Snapdragon S26, con caché | 9 s por párrafo, 11 s por página |
| Fichero GPU Snapdragon S26, sin caché | 14 s por párrafo, 16 s por página |
| CER del fichero GPU vs CPU en GPU Snapdragon | como máximo +0,0031 |
| Memoria residente pico (GPU Snapdragon) | 1.225–1.295 MiB (frente a 2.890–3.798 MiB del fichero CPU) |
| Fallos del fichero CPU en GPU | 5 de 18 casos |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los ficheros pesan 1,31 GB (CPU) y 1,34 GB (GPU); la memoria residente pico medida en GPU del Snapdragon S26 es de 1.225–1.295 MiB, frente a 2.890–3.798 MiB para el fichero CPU.
- Dispositivos verificados: Galaxy S26 (Snapdragon SM8850) y Pixel 11 Pro (Tensor G6, Imagination PowerVR), ambos en Android con runtime LiteRT-LM 0.19.0.
- Backend CPU: recomendado para ambos dispositivos; el fichero CPU funciona en CPU de ambos teléfonos.
- Backend GPU: solo recomendado para Galaxy S26 con Snapdragon SM8850 mediante el fichero `OvisOCR3_int8_gpu_snapdragon_s26.litertlm`. No usar el fichero CPU en GPU: falla en 5 de 18 casos y es 3,5–5,4 veces más lento en el Snapdragon.
- Cabe en dispositivos móviles de gama alta con al menos ~1,3 GB de almacenamiento y ~1,3–3,8 GB de memoria según backend; no se especifican requisitos para GPU de escritorio (A100, H100, RTX 4090).
- Opciones de despliegue: LiteRT-LM (API Python en escritorio con Python 3.10+ y litert-lm 0.20.0; API Python en Android con `litert-lm-api` 0.19.0). No se ha verificado la API Kotlin.
- Latencia y throughput: ver tabla de benchmarks; los tiempos incluyen creación del motor y respuesta completa, con caché de runtime en las mediciones indicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/Despliegue | Notas |
|---|---|---|---|---|---|
| OvisOCR3 (LiteRT-LM, esta ficha) | ~0,8B (base Qwen3.5-0.8B) | 4096 | Apache 2.0 | `.litertlm`, on-device Android | Especializado en OCR/KIE; int8; CPU y GPU Snapdragon |
| ATH-MaaS/OvisOCR3 (modelo base) | ~0,8B (base Qwen3.5-0.8B) | no disponible | Apache 2.0 | safetensors (presumiblemente) | Modelo original sin empaquetar para edge |
| Qwen3.5-0.8B | ~0,8B | no disponible | no disponible | safetensors, GGUF según distribución | Modelo base generalista sin capacidades OCR específicas declaradas |
| Modelos OCR on-device alternativos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparativa se limita a los modelos citados en la información disponible; no se han encontrado benchmarks cruzados con alternativas de la misma categoría.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se declara soporte de castellano ni de otros idiomas.
- Fallos documentados en CPU: recibo pequeño, muestra de caligrafía, página de ecuaciones densas y derivación manuscrita (4 de 18 casos).
- El fichero CPU no debe usarse en GPU: falla en 5 de 18 casos y es 3,5–5,4 veces más lento en el Snapdragon S26.
- El fichero GPU solo está verificado en la GPU del Snapdragon SM8850 del Galaxy S26; no se garantiza su funcionamiento en otras GPU.
- Ventana de contexto de 4096 tokens, insuficiente para documentos muy extensos o conversaciones multi-turno largas.
- Riesgo de alucinación inherente a modelos de lenguaje pequeños; no se documentan tasas específicas.
- No se declara soporte de tool calling, agentes ni modo thinking; no apto para flujos agénticos complejos.
- No se ha verificado el funcionamiento mediante la API Kotlin de LiteRT-LM.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-0.8B y de ATH-MaaS/OvisOCR3 para producción.
- El modelo está pensado para ejecución on-device; no se proporcionan datos de rendimiento en GPU de servidor ni en entornos cloud.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/OvisOCR3
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR3
- Detalles de conversión y medición: https://huggingface.co/litert-community/OvisOCR3/blob/main/DETAILS.md
- Script de uso: https://github.com/john-rocky/hf-to-litertlm/blob/main/ovisocr3_work/ocr_ovisocr3.py
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Paquete Python en PyPI: `litert-lm-api` (Android) y `litert-lm==0.20.0` (escritorio)
