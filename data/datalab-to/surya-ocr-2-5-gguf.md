# datalab-to/surya-ocr-2.5-gguf

## Resumen

Surya OCR 2.5 es un modelo especializado en inteligencia documental desarrollado por Datalab, disenado para extraer texto, estructura y diseno de documentos e imagenes de paginas completas. Esta ficha concreta corresponde a la distribucion en formato GGUF del modelo base `datalab-to/surya-ocr-2.5`, empaquetada para su uso con llama.cpp. El modelo combina vision y texto (pipeline image-text-to-text) sobre una arquitectura de tipo Qwen3.5, con 588,8 millones de parametros totales y una ventana de contexto de 98.304 tokens segun la configuracion de servidor recomendada por el autor.

El modelo resuelve el problema de convertir documentos complejos (periodicos, formularios, articulos cientificos, libros de referencia) en Markdown estructurado, incluyendo deteccion de lineas de texto, OCR, analisis de layout con orden de lectura y extraccion de tablas en HTML. Segun la model card, alcanza 85,9 en OmniParseBench y 83,7 % en olmOCR-bench, lo que lo situa como el modelo abierto de menos de 1.000 millones de parametros con mejor puntuacion en OmniParseBench segun la propia evaluacion del autor.

Su relevancia actual radica en la eficiencia: procesa 4,5 paginas por segundo en una H100 a 192 DPI y 0,19 paginas por segundo en un Apple M4 Max de 36 GB con cuantizacion Q8_0, con un consumo de memoria de pico de aproximadamente 4,3 GB. Esto lo hace viable para pipelines de digitalizacion masiva en hardware de consumo, algo poco habitual en modelos de OCR de alta precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text basada en Qwen3.5 (vision encoder + proyector + LLM) |
| Parametros totales | 588.763.968 (aproximadamente 589 M; la model card indica 689 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 98.304 tokens (valor recomendado con `--ctx-size 98304`) |
| Tipos de cuantizacion | bf16, Q8_0 (GGUF); el modelo base admite otras cuantizaciones no listadas en esta ficha |
| Idiomas soportados | 91 idiomas segun benchmark interno del autor; lista concreta no disponible |
| Licencia | OpenRAIL-M (modelo); codigo Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Surya 2.5 es un modelo multimodal compuesto por un codificador visual, un proyector de vision (`surya-2.5-mmproj.gguf`, obligatorio para el funcionamiento) y un modelo de lenguaje de la familia Qwen3.5. La tarea se formula como image-text-to-text: la imagen de la pagina se codifica y el modelo genera una secuencia estructurada en Markdown que incluye etiquetas de bloque (texto, tabla, imagen, cabecera) y coordenadas como tokens especiales. Por eso el servidor llama.cpp debe arrancarse con el flag `--special`, ya que sin el las etiquetas de bloque y las coordenadas no se devuelven en el texto generado.

La model card menciona el uso de MTP (multi-token prediction) como innovacion para mejorar el throughput, con una ganancia de 1,7x respecto a Surya 2. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo incluye capacidades de deteccion de lineas de texto y de errores de OCR en variantes mas pequenas que el autor distribuye por separado.

## Capacidades

- OCR de pagina completa sobre imagenes de documentos a multiples resoluciones (el benchmark usa 96 DPI en M4 Max y 192 DPI en H100).
- Deteccion de lineas de texto y regiones.
- Analisis de layout: identificacion de tablas, imagenes, cabeceras, pies y otros bloques estructurales.
- Orden de lectura de la pagina (reading order), necesario para reconstruir el flujo logico del documento.
- Extraccion de tablas en HTML, con celdas combinadas representadas mediante `colspan` y `rowspan` (la geometria de filas y columnas requiere un checkpoint de Surya 2, segun las limitaciones indicadas por el autor).
- Generacion de Markdown estructurado a partir de la pagina.
- Multilingue: evaluado en un conjunto interno de 91 idiomas con una puntuacion de 74,9 %.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Digitalizacion masiva de archivos PDF: el modelo convierte cada pagina en Markdown con estructura y orden de lectura, lo que permite indexar corpus documentales completos en sistemas de busqueda o RAG. Su throughput de 4,5 paginas/s en H100 hace viable procesar lotes de decenas de miles de paginas en horas.
- Extraccion de tablas financieras o administrativas: la salida HTML con `colspan` y `rowspan` permite reconstruir tablas complejas y volcarlas a bases de datos o hojas de calculo sin postprocesado geometrico manual.
- Procesamiento de formularios y documentos oficiales: la deteccion de layout y el orden de lectura facilitan la localizacion de campos y la extraccion de pares clave-valor en formularios gubernamentales o bancarios.
- Analisis de prensa historica y periodicos: el modelo maneja maquetacion multicolumna y orden de lectura, lo que resulta adecuado para digitalizar hemerotecas y construir archivos consultables.
- Extraccion de contenido de articulos cientificos: combina OCR de texto con deteccion de formulas y tablas, util para alimentar repositorios academicos o herramientas de revision bibliografica.
- Despliegue en local o en el borde: con cuantizacion Q8_0 y unos 4,3 GB de memoria de pico, puede ejecutarse en un portatil Apple Silicon o en un servidor CPU pequeno, lo que sirve para digitalizar documentos sensibles sin enviarlos a la nube.
- Integracion en pipelines de accesibilidad: la conversion a Markdown estructurado con orden de lectura permite generar versiones accesibles de documentos escaneados para lectores de pantalla.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Benchmark | Resultado |
|---|---|
| OmniParseBench | 85,9 |
| olmOCR-bench | 83,7 % |
| Benchmark interno multilingue (91 idiomas) | 74,9 % |

Rendimiento medido en Apple M4 Max (36 GB, alimentacion de red, `--parallel 8`, 8 peticiones concurrentes, OCR de pagina completa a 96 DPI, 32 peticiones):

| Modelo | Paginas/s | Tokens/s | p50 (s) | p95 (s) | Tokens medios/pagina | RSS pico |
|---|---:|---:|---:|---:|---:|---:|
| Surya 2 (bf16) | 0,061 | 274 | 80,6 | 213,8 | 3.907 | 5.875 MB |
| Surya 2.5 (bf16) | 0,190 | 270 | 38,9 | 55,7 | 1.424 | 4.764 MB |
| Surya 2.5 (Q8_0) | 0,198 | 285 | 39,8 | 55,1 | 1.443 | 4.278 MB |

En H100 a 192 DPI el autor reporta 4,5 paginas/s. No se han publicado resultados comparativos con otros modelos de OCR en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 4,3 GB de RSS pico con Q8_0 y 4,8 GB con bf16 en el benchmark del autor (M4 Max, 8 peticiones concurrentes).
- GPU recomendadas: H100 para maximo throughput (4,5 paginas/s a 192 DPI); A100 valida por memoria y arquitectura; RTX 4090 suficiente para inferencia en local con bf16 o Q8_0.
- GPU de consumo: cabe en tarjetas con 8 GB o mas de VRAM; tambien funciona en CPU y Apple Silicon (probado en M4 Max de 36 GB).
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj` y `--special`), paquete `surya-ocr` (descarga el bf16 y arranca `llama-server` automaticamente en Apple Silicon y CPU), y backend compatible con la API de OpenAI (`SURYA_INFERENCE_BACKEND=llamacpp`, `SURYA_INFERENCE_URL`).
- Latencia: p50 de 38,9 s y p95 de 55,7 s por pagina a 96 DPI en M4 Max con 8 peticiones concurrentes; 0,19 paginas/s agregadas.
- Configuracion recomendada por el autor: `--parallel 8 --ctx-size 98304 -ngl 99 --port 8080`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Surya 2.5 (este) | ~589 M | 98.304 tokens | OCR + layout + tablas + orden de lectura | OpenRAIL-M | GGUF y safetensors en HF |
| Surya 2 | no disponible | no disponible | OCR + layout | OpenRAIL-M | HF |
| Chandra | no disponible | no disponible | Document intelligence de mayor precision (plataforma gestionada) | no disponible | Plataforma Datalab |

No se dispone de datos de benchmarks de modelos de terceros en la informacion proporcionada, por lo que no se incluye comparacion cuantitativa con alternativas como olmOCR o modelos OCR de otros autores.

## Limitaciones y advertencias

- La geometria de filas y columnas en tablas requiere un checkpoint de Surya 2; con Surya 2.5 las celdas combinadas se representan con `colspan`/`rowspan`, pero no se garantiza la reconstruccion geometrica completa.
- El flag `--special` es obligatorio en llama.cpp; sin el, las etiquetas de bloque y las coordenadas no aparecen en la salida y el resultado pierde estructura.
- El proyector de vision (`surya-2.5-mmproj.gguf`) es necesario junto con cualquiera de los pesos; no es un modelo de solo texto.
- Licencia OpenRAIL-M: impone restricciones de uso (uso responsable y prohibicion de aplicaciones daninas); revisar los terminos antes de uso comercial.
- No se documentan sesgos especificos ni tasas de alucinacion medidas; en OCR, los errores tipicos son confusion de caracteres y omisiones en regiones de baja calidad.
- El rendimiento multilingue se mide en un benchmark interno del autor (74,9 % en 91 idiomas), no en un conjunto publico independiente.
- El modelo esta optimizado para documentos e imagenes de pagina; no se documenta su comportamiento en otros dominios visuales.
- La model card indica 689 M de parametros mientras que el dato de safetensors es 588,8 M; conviene verificar la cifra efectiva para planificacion de memoria.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/datalab-to/surya-ocr-2.5-gguf
- Modelo base: https://huggingface.co/datalab-to/surya-ocr-2.5
- Dataset OmniParseBench: https://huggingface.co/datasets/datalab-to/omni_parse_bench
- Dataset olmOCR-bench: https://huggingface.co/datasets/allenai/olmOCR-bench
- Repositorio Chandra: https://github.com/datalab-to/chandra
- Web de Datalab: https://www.datalab.to
- Documentacion: https://docs.datalab.to
- Playground: https://www.datalab.to/playground
- Comunidad Slack: https://www.datalab.to/community
- Precios y licencia: https://www.datalab.to/pricing
- Paper de referencia citado en los tags (arXiv:2105.15203): https://arxiv.org/abs/2105.15203
