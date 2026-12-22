# meganpark/mt_slm_doc_parse-4b-general-v1

## Resumen

`mt_slm_doc_parse-4b-general-v1` es un modelo especializado en parseo de paginas de documentos desarrollado por el usuario meganpark para la arena `doc_parse-4b-general-v1` de Microtensor. Su tarea es convertir una imagen de pagina en Markdown siguiendo un contrato fijo: cada bloque va precedido de una caja de bloque, las tablas se emiten como HTML, las formulas como LaTeX, los graficos como titulo mas tabla HTML, y las cabeceras, pies y numeros de pagina como comentarios HTML.

El modelo parte de Qwen/Qwen3.5-4B (revision 851bf6e806ef, licencia Apache-2.0) y se ha afinado mediante LoRA con rango 64 y alpha 128 en seis etapas supervisadas consecutivas, fusionando despues los adaptadores en pesos bf16. El repositorio ocupa 9,3 GB y los metadatos del Hub declaran 4.659.865.088 parametros de pesos completos.

Es relevante porque aborda un problema concreto de ingenieria documental (extraccion estructurada de paginas con layout complejo, tablas, graficos y matematicas) con un modelo de 4B parametros, lo que permite despliegues en hardware modesto comparado con modelos de vision-lenguaje de mayor tamano. La model card indica que las puntuaciones de la arena se rellenaran desde el ledger tras la primera epoca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen/Qwen3.5-4B (entrada imagen de pagina, salida Markdown) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (los datos de entrenamiento incluyen paginas en arabe, urdu y persian) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del modelo base Qwen/Qwen3.5-4B, con arquitectura transformer multimodal heredada del base. El ajuste se realizo con LoRA de rango 64 y alpha 128 en seis etapas supervisadas continuadas, y los adaptadores se fusionaron en los pesos bf16 finales. La receta completa se encuentra en `training/recipe.json` dentro del repositorio.

El entrenamiento acumula 29.484 filas en total: 16.834 filas sinteticas propias y 12.650 filas del conjunto publico de estudio `microtensor-io/doc-parse-4b-general` (revision 5c4c37b1a346). Contando cada fila del conjunto de estudio una sola vez entre todas las etapas, se usaron 6.409 filas distintas. Las fuentes subyacentes son DocLayNet v1.2 (3.609 filas, CDLA-Permissive-1.0), PubTables-1M (1.500 filas, CDLA-Permissive-2.0 en anotaciones y CC BY/CC0 por articulo en contenido), ChartNet (800 filas, CDLA-Permissive-2.0) y SynthChartNet (500 filas, CDLA-Permissive-2.0). Las etapas cubren formularios sinteticos, tareas de sistema, HTML sintetico, graficos dibujados, paginas de texto de Wikipedia renderizadas (incluyendo arabe, urdu y persian, multi-columna densa y tablas de contenido) y copias de "loop-escape" para evitar bucles repetitivos en la generacion. En la etapa s6_v1fb se anaden paginas del conjunto de estudio v1 renderizadas a 1.280 px de lado largo, con categorias como charts, cross_page_tables, dense_forms, formatting, long_lists, math, multilingual y needle_in_haystack.

## Capacidades

- Generacion de Markdown estructurado a partir de imagenes de pagina, con cajas de bloque delimitando cada bloque.
- Conversion de tablas a HTML y de formulas matematicas a LaTeX.
- Representacion de graficos como titulo seguido de tabla HTML.
- Emision de cabeceras, pies y numeros de pagina como comentarios HTML.
- Manejo de paginas multilingues (se entrenaron paginas en arabe, urdu y persian).
- Manejo de layouts densos multi-columna, tablas de contenido y listas largas.
- Capacidad de "needle in haystack" sobre paginas (segun la categoria de entrenamiento de la etapa s6_v1fb).
- No se documentan capacidades de tool calling, function calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Digitalizacion de archivos administrativos: el modelo convierte imagenes de formularios y paginas escaneadas en Markdown estructurado con cajas de bloque, lo que permite indexar y buscar el contenido sin perder la geometria del layout.
- Extraccion de tablas de publicaciones cientificas: al emitir tablas como HTML, se puede integrar en pipelines de mineria de articulos de PubMed Central (fuente de PubTables-1M) y alimentar bases de datos estructuradas.
- Procesamiento de informes con graficos: los graficos se devuelven como titulo mas tabla HTML, lo que facilita su ingest en sistemas de analitica sin necesidad de OCR adicional.
- Conversion de documentacion tecnica con matematicas: la salida LaTeX permite renderizar formulas en wikis o sistemas de documentacion tecnica de forma fiel.
- Pipelines de RAG sobre PDFs corporativos: al producir Markdown limpio con cabeceras y pies separados como comentarios HTML, se evita que esos elementos contaminen los chunks indexados.
- Extraccion de paginas multilingues: el entrenamiento con paginas en arabe, urdu y persian permite procesar documentos en esos idiomas, aunque no se documentan metricas por idioma.
- Generacion de datos sinteticos de layout: el contrato de salida fijo (cajas de bloque, HTML, LaTeX, comentarios) simplifica la validacion automatica de la salida en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las puntuaciones de la arena `doc_parse-4b-general-v1` se rellenaran desde el ledger tras la primera epoca.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo de pesos, mas overhead de activaciones y cache de atencion; en la practica se recomienda al menos 16-24 GB para imagenes de pagina de resolucion alta.
- Cuantizacion: el autor no publica cuantizaciones (GGUF, AWQ, GPTQ). Al ser un modelo multimodal con vision, la cuantizacion puede degradar la torre visual.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 24 GB para bf16.
- GPU de consumo: cabe en RTX 4090 24 GB y en GPUs de 16 GB con cuantizacion, aunque no se documenta soporte oficial.
- Opciones de despliegue: vLLM o TGI para servidores; llama.cpp u Ollama solo si se generan cuantizaciones compatibles con la torre visual (no disponibles en el repo).
- Latencia y throughput: no disponibles; la carga de imagen a 1.280 px de lado largo anade coste de preprocesado y vision por pagina.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_doc_parse-4b-general-v1 | 4,66 B | no disponible | Parseo de paginas a Markdown con contrato fijo | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4 B | no disponible | Modelo general multimodal | Apache-2.0 | Hugging Face |
| Docling (pipeline de conversion) | no aplica (sistema) | no aplica | Conversion de PDF a Markdown | MIT | GitHub / PyPI |
| Granite-Docling / modelos de parseo de documentos | no disponible | no disponible | Parseo de documentos | Apache-2.0 | Hugging Face |

La comparativa detallada con alternativas del mismo tamano no esta disponible en la informacion proporcionada. El modelo se distingue por un contrato de salida muy especifico (cajas de bloque, HTML, LaTeX, comentarios HTML) orientado a la arena de Microtensor, en lugar de Markdown generico.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento usa fuentes publicas (DocLayNet, PubTables-1M, ChartNet, SynthChartNet) y datos sinteticos propios, con posible sesgo hacia layouts y tipografias presentes en esas fuentes.
- Riesgo de alucinacion: no se documenta tasa de error; en tareas de parseo de imagen a texto el riesgo tipico es inventar contenido en regiones ilegibles o con baja resolucion.
- La model card menciona explicitamente copias de "loop-escape" para mitigar bucles repetitivos, lo que sugiere que el modelo puede entrar en repeticiones si no se controla la generacion.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto; los idiomas soportados no estan listados en los metadatos, aunque el entrenamiento incluye arabe, urdu y persian.
- Restricciones de licencia: el modelo es Apache-2.0, pero los datos publicos de estudio tienen terminos propios (Microtensor dataset terms, CDLA-Permissive-1.0/2.0, CC BY/CC0 por articulo en PubTables-1M). El uso comercial del modelo no esta restringido por la licencia Apache-2.0, pero conviene revisar los terminos de los datasets si se redistribuyen derivados.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay benchmarks publicados; no hay cuantizaciones oficiales; el contrato de salida es especifico de la arena y no necesariamente compatible con pipelines de Markdown generico.
- La model card indica que las puntuaciones de la arena se rellenaran tras la primera epoca, por lo que el rendimiento real no esta validado publicamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meganpark/mt_slm_doc_parse-4b-general-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de estudio: https://huggingface.co/datasets/microtensor-io/doc-parse-4b-general
- Terminos del dataset Microtensor: https://www.microtensor.cloud/terms
- DocLayNet v1.2: https://huggingface.co/datasets/docling-project/DocLayNet-v1.2
- PubTables-1M: https://huggingface.co/datasets/bsmock/pubtables-1m
- ChartNet: https://huggingface.co/datasets/ibm-granite/ChartNet
- SynthChartNet: https://huggingface.co/datasets/docling-project/SynthChartNet
- PubMed Central (fuente de articulos de PubTables-1M): https://pmc.ncbi.nlm.nih.gov/articles/
