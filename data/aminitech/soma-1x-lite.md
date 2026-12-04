# AminiTech/Soma-1X-lite

## Resumen

Soma-1X Lite es un modelo de visión-lenguaje de 2.213 millones de parámetros desarrollado por Amini (amini.ai) y especializado en inteligencia documental. Convierte imágenes de documentos en representaciones estructuradas y legibles por máquina, preservando el contenido textual, los elementos semánticos, la información espacial (bounding boxes) y el orden de lectura. Está construido sobre el modelo base Qwen/Qwen3.5-2B y emplea la arquitectura qwen3_5 con pipeline image-text-to-text.

El modelo resuelve el problema del parsing documental de extremo a extremo: extrae tablas en HTML, expresiones matemáticas en LaTeX, etiqueta elementos como encabezados, firmas, sellos o diagramas, y devuelve cada bloque con su caja delimitadora normalizada en una rejilla 0-1000 sobre la imagen. Su propuesta diferencial es combinar un rendimiento competitivo en benchmarks públicos (84,7 en olmOCR-Bench y 84,37 en OmniParse-Bench) con transcripción multilingüe de calidad, incluyendo diez lenguas africanas con un error medio de carácter del 2,90%.

Es relevante ahora por tres motivos: se distribuye con pesos abiertos bajo licencia Apache 2.0, ofrece builds GGUF para llama.cpp y Ollama que permiten ejecución en una sola GPU o incluso en CPU, y puede servirse mediante una API compatible con OpenAI a través de vLLM, lo que facilita su integración en infraestructura privada sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (qwen3_5, `Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; existen builds GGUF para llama.cpp/Ollama |
| Idiomas soportados | en, fr, es, sw, yo, ha, wo, ln, xh, af, rw, ny, sg |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo separado |

## Arquitectura y entrenamiento

Soma-1X Lite es un modelo vision-lenguaje construido sobre Qwen/Qwen3.5-2B como modelo base. La arquitectura corresponde a la clase `Qwen3_5ForConditionalGeneration` de la librería transformers, con un procesador multimodal (`AutoProcessor`) que combina imagen y texto. El modelo procesa imágenes de documento renderizadas (por ejemplo, páginas PDF rasterizadas con PyMuPDF a una resolución de borde largo de 1792 píxeles) y genera una secuencia estructurada de bloques `<block>` en orden de lectura, cada uno con una etiqueta semántica y coordenadas `x0 y0 x1 y1` sobre una rejilla normalizada 0-1000.

El entrenamiento está orientado a tareas de document intelligence: parsing de documentos, OCR, análisis de layout, reconocimiento de tablas, transcripción de escritura manuscrita y transcripción multilingüe. La model card menciona un prompt de sistema y un prompt de usuario específicos con los que fue entrenado (`system_prompt.txt` y `user_prompt.txt`), y el modelo soporta el modo thinking de la familia Qwen3.5, que en los ejemplos de inferencia se desactiva con `enable_thinking=False`. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

Una innovación destacable es el harness de inferencia multi-paso: reprocesa selectivamente regiones difíciles del documento para elevar la puntuación en OmniParse-Bench de 84,37 a 86,53. El modelo emite etiquetas semánticas ricas (`text`, `heading`, `caption`, `footnote`, `page_header`, `page_footer`, `annotation`, `image`, `chart`, `diagram`, `map`, `stamp`, `signature`, `table`, `equation`) y puede generar hasta 16.384 tokens nuevos por página.

## Capacidades

- Parsing documental estructurado: extracción conjunta de contenido, elementos semánticos, bounding boxes y orden de lectura en una sola pasada.
- Reconocimiento de tablas con salida en HTML.
- Reconocimiento de expresiones matemáticas con salida en LaTeX.
- Análisis de layout con quince etiquetas semánticas de bloque (encabezados, pies de página, notas, firmas, sellos, gráficos, mapas, diagramas, etc.).
- OCR y transcripción multilingüe, incluyendo diez lenguas africanas evaluadas (sw, yo, ha, wo, ln, xh, af, rw, ny, sg) además de inglés, francés y español.
- Reconocimiento de escritura manuscrita.
- Conversación multimodal multi-turno mediante plantilla de chat.
- Modo thinking configurable (desactivado por defecto en los ejemplos de parsing).
- Servido como API compatible con OpenAI a través de vLLM.
- Ejecución local en GPU o CPU mediante builds GGUF para llama.cpp y Ollama.

## Casos de uso

- Digitalización de archivos administrativos y formularios: el modelo convierte imágenes de documentos como fichas de estado mensual en bloques estructurados con etiquetas y coordenadas, preservando el orden de lectura para su posterior indexación o carga en bases de datos.
- Extracción de tablas financieras o contables: genera HTML de tablas directamente desde la imagen, lo que permite integrar los datos en hojas de cálculo o pipelines ETL sin post-procesado manual de layout.
- Procesamiento de PDF por lotes: combinado con PyMuPDF para rasterizar páginas a 1792 píxeles de borde largo, se puede desplegar en vLLM y procesar colecciones completas de documentos con una ventana de 32.768 tokens por página.
- Digitalización de documentación multilingüe en África subsahariana: su error medio de carácter del 2,90% en diez lenguas africanas lo hace adecuado para proyectos de preservación documental y administración pública en regiones donde otros modelos tienen cobertura limitada.
- Reconocimiento de manuscritos y firmas: las etiquetas `signature`, `stamp` y `annotation` permiten detectar y aislar elementos manuscritos o sellos en documentos escaneados, útil en verificación documental y archivo histórico.
- Extracción de fórmulas científicas y técnicas: la salida en LaTeX de ecuaciones facilita la conversión de artículos y apuntes escaneados a formatos editables o bases de conocimiento científico.
- Despliegue en infraestructura privada: al ser Apache 2.0 y ejecutable en una sola GPU o CPU con GGUF, encaja en entornos con requisitos de soberanía de datos donde no se permite enviar documentos a APIs externas.
- Asistente conversacional sobre documentos: gracias a su plantilla de chat multimodal y contexto de 32.768 tokens, puede responder preguntas multi-turno sobre el contenido de una o varias páginas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| olmOCR-Bench | 84,7 | Evaluación reportada por el autor |
| OmniParse-Bench (OPB) | 84,37 | Inferencia de una pasada |
| OmniParse-Bench (OPB) | 86,53 | Con harness de inferencia multi-paso |
| Error medio de carácter (10 lenguas africanas) | 2,90% | Transcripción multilingüe |

No se han publicado en la información disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K u otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,5 GB solo para pesos (2,21 mil millones de parámetros a 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda reservar entre 6 y 10 GB según la longitud de contexto y el tamaño de imagen.
- GPU recomendadas: A100 o H100 para servir con vLLM en producción con contexto completo de 32.768 tokens; RTX 4090 o GPUs con 16-24 GB para inferencia en bfloat16 con margen holgado.
- Cabe en GPU de consumo: sí, con 8-12 GB de VRAM en cuantizaciones GGUF; en bfloat16 completo es ajustado en GPUs de 8 GB pero viable en 12 GB o más.
- Ejecución en CPU: posible mediante los builds GGUF para llama.cpp y Ollama, con latencia mayor.
- Opciones de despliegue: transformers (con `device_map="auto"`), vLLM con API compatible con OpenAI (`vllm serve`), llama.cpp y Ollama mediante GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Soma-1X-lite | 2,21B | 32.768 | Parsing documental y OCR multilingüe | Apache 2.0 | Hugging Face, GGUF, vLLM |
| Qwen/Qwen3.5-2B (modelo base) | ~2B | no disponible | Vision-lenguaje general | no disponible | Hugging Face |
| Otros modelos de document parsing | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de benchmarks ni especificaciones de modelos competidores directos en parsing documental, por lo que no es posible establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No se han publicado en la información disponible datos sobre sesgos conocidos del modelo; al derivar de Qwen3.5-2B y entrenarse con datos multilingües, puede heredar sesgos del modelo base y del corpus de documentos utilizado.
- Riesgo de alucinación inherente a los modelos generativos: en tareas de OCR y parsing puede generar texto o estructuras que no aparecen en la imagen, especialmente en documentos degradados, manuscritos difíciles o tablas complejas.
- La cobertura lingüística declarada es de trece idiomas; para lenguas fuera de esa lista el rendimiento no está garantizado ni documentado.
- La ventana de contexto de 32.768 tokens limita el número de páginas o la resolución de imagen procesables en una sola petición; documentos muy densos pueden requerir segmentación.
- El harness multi-paso que eleva OmniParse-Bench a 86,53 implica reprocesar regiones y, por tanto, mayor coste computacional y latencia que la inferencia de una pasada.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene revisar las condiciones del modelo base Qwen3.5-2B por si imponen restricciones adicionales.
- El modelo está especializado en documentos; su uso como modelo de propósito general fuera de tareas de visión documental no está validado en la información disponible.
- Para producción se recomienda fijar `enable_thinking=False` y usar los prompts de sistema y usuario exactos del repositorio, ya que el modelo fue entrenado con ellos y desviarse puede degradar la salida estructurada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AminiTech/Soma-1X-lite
- Builds GGUF: https://huggingface.co/AminiTech/Soma-1X-lite-GGUF
- Sitio del desarrollador: https://amini.ai
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
