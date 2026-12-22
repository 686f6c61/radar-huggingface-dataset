# golden217/mt_slm_doc_parse-4b-general-v1

## Resumen

`mt_slm_doc_parse-4b-general-v1` es un ajuste fino completo (*full fine-tune*) de Qwen/Qwen3.5-4B orientado a una tarea muy concreta: convertir la imagen de una pagina de documento en Markdown estructurado, con un comentario de caja (*box comment*) delante de cada bloque. Lo publica el usuario golden217 dentro del arena `doc_parse-4b-general-v1` de Microtensor, y se distribuye bajo licencia Apache 2.0.

El modelo tiene 4.659.865.088 parametros en pesos bf16 y conserva intactos la arquitectura, la configuracion, el tokenizador y los nombres y formas de tensor del modelo base. Su interes practico esta en la salida: no se limita a transcribir texto, sino que reconstruye la estructura del documento con encabezados, listas, tablas HTML con celdas combinadas, casillas de verificacion, matematicas en LaTeX, diagramas Mermaid, tachado y subrayado, ademas de cabecera, pie y numero de pagina como comentarios y coordenadas de bloque en el rango 0-1000.

El entrenamiento se hizo sobre 49.456 paginas, mezclando paginas generadas por el propio autor (17.308) y documentos publicos con licencia libre. Es un modelo de nicho, con muy poca traccion en el Hub (2 descargas, 0 likes en el momento de la consulta), pensado para pipelines de digitalizacion documental mas que para uso conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), identica a Qwen/Qwen3.5-4B |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el autor indica como limite de salida 8.192 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; los pesos se publican en bf16 safetensors |
| Idiomas soportados | en, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), libreria transformers |
| Tamano del repositorio | 18,7 GB |
| Modelo base | Qwen/Qwen3.5-4B (revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) |
| Pipeline | image-text-to-text |
| Etiquetas | document-parsing, ocr, pdf-to-markdown, layout, microtensor |

## Arquitectura y entrenamiento

La arquitectura, la configuracion, el tokenizador y todos los nombres y formas de tensor son los del modelo base Qwen/Qwen3.5-4B; el autor no introduce cambios estructurales, solo un ajuste fino completo de los pesos. El modelo es multimodal de tipo image-text-to-text: recibe una imagen de pagina y un mensaje de sistema con la instruccion de parseo del arena, y devuelve Markdown. La imagen se procesa con el lado largo a 1.280 px y el prompt incluye la etiqueta `Page N`; el modo de razonamiento (*thinking*) se desactiva durante la inferencia.

El conjunto de entrenamiento suma 49.456 paginas. De ellas, 17.308 son paginas generadas por el propio autor y el resto procede de documentos publicos con licencia libre: proyectos de ley de Texas (capitol.texas.gov), articulos de arXiv, filas de ChartNet y SynthChartNet del dataset `microtensor-io/doc-parse-4b-general-v1`, publicaciones del IRS, leyes de la UE (EUR-Lex), el dataset GNHK y un conjunto de escritura manuscrita ucraniana, el Federal Register, escaneos de Wikisource y articulos de Wikipedia. El dataset incluye ademas versiones de esas mismas paginas con peor calidad de imagen y respuestas de una etapa anterior del propio entrenamiento que se repiten. No se documentan en la informacion disponible detalles sobre RLHF, DPO ni sobre el numero total de tokens vistos durante el entrenamiento.

## Capacidades

- Conversion de imagen de pagina a Markdown estructurado, con un comentario de caja antes de cada bloque y coordenadas de bloque en el rango 0-1000.
- Reconocimiento optico de caracteres (OCR) sobre documentos impresos y escaneados.
- Reconstruccion de estructura de layout: encabezados, listas, casillas de verificacion, tachado y subrayado.
- Generacion de tablas HTML, incluidas tablas con celdas combinadas.
- Reconocimiento de formulas matematicas y salida en LaTeX.
- Generacion de diagramas en sintaxis Mermaid.
- Tratamiento de cabecera, pie de pagina y numero de pagina como comentarios en la salida.
- Capacidad conversacional (etiqueta `conversational` en el Hub) y compatibilidad con endpoints.
- Soporte multilingue declarado (`en`, `multilingual`), con presencia de documentos en ucraniano en el dataset de entrenamiento.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes o razonamiento multi-paso.

## Casos de uso

- Digitalizacion masiva de expedientes administrativos: el modelo convierte cada pagina escaneada en Markdown con bloques delimitados y coordenadas, lo que permite reconstruir el orden de lectura y mapear cada fragmento a su posicion en la pagina original para auditoria.
- Extraccion de tablas de informes financieros y publicaciones regulatorias: la salida HTML con celdas combinadas evita el trabajo manual de reconstruir tablas complejas de documentos del IRS o del Federal Register, que forman parte del entrenamiento.
- Conversion de articulos cientificos de arXiv a Markdown con formulas: el soporte de LaTeX en la salida permite reutilizar el contenido en plataformas de documentacion tecnica sin retipear ecuaciones.
- Procesamiento de legislacion y boletines oficiales: el modelo esta entrenado con proyectos de ley de Texas y leyes de la UE (EUR-Lex), por lo que encaja en pipelines de seguimiento normativo que necesitan estructura jerarquica de articulos y apartados.
- Digitalizacion de formularios con casillas de verificacion: la salida incluye checkboxes, util para convertir formularios impresos en representaciones legibles por maquina en procesos de back office.
- Reconstruccion de diagramas tecnicos: la generacion de Mermaid permite recuperar esquemas de manuales y documentacion tecnica como codigo editable en lugar de imagen.
- Archivado de documentos historicos escaneados: el entrenamiento incluye escaneos de Wikisource y un conjunto de escritura manuscrita ucraniana, lo que hace al modelo apto para proyectos de preservacion documental con calidad de imagen heterogenea.
- Normalizacion de paginas para un pipeline RAG: al emitir cabecera, pie y numero de pagina como comentarios, el texto resultante se puede trocear en fragmentos limpios antes de indexarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan aproximadamente 9,3 GB (4,66 mil millones de parametros), por lo que se necesita del orden de 10-12 GB de VRAM para cargar el modelo sin cuantizar, mas el coste de procesar imagenes de 1.280 px de lado largo y de generar hasta 8.192 tokens de salida.
- GPU recomendadas: A100 40 GB, H100, L40S o A10G para despliegue en servidor; una RTX 4090 (24 GB) permite inferencia en bf16 con margen amplio.
- GPU de consumo: cabe en tarjetas de 16 GB o superiores en bf16; en tarjetas de 12 GB o menos seria necesario cuantizar, aunque el autor no publica versiones cuantizadas.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles segun las etiquetas del Hub; vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_doc_parse-4b-general-v1 | 4,66 B | no disponible | Imagen de pagina a Markdown con layout | Apache 2.0 | Hugging Face, 2 descargas, 0 likes |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | Multimodal general image-text-to-text | Apache 2.0 | Hugging Face |
| microtensor-io/doc-parse-4b-general-v1 | no disponible | no disponible | Document parsing (fuente de parte de los datos de entrenamiento) | no disponible | Hugging Face (dataset referenciado) |

No se dispone en la informacion proporcionada de datos de rendimiento de estos modelos que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Texto de menos de aproximadamente 8 pixeles de altura no se reconoce correctamente.
- Las respuestas de mas de 8.192 tokens quedan truncadas.
- El modelo es un ajuste fino de nicho: fuera de la tarea de parseo de documentos su comportamiento no esta garantizado y no se han publicado evaluaciones generales.
- La salida incluye comentarios de caja y coordenadas en el rango 0-1000; los consumidores del Markdown deben estar preparados para ese formato y no es Markdown estandar limpio.
- El modo de razonamiento debe permanecer desactivado y el prompt debe seguir el formato del arena (instruccion de sistema, imagen de 1.280 px de lado largo, etiqueta `Page N`); desviarse de ese formato puede degradar la calidad de la salida.
- Riesgo de alucinacion en documentos con baja calidad de imagen, especialmente en tablas densas y formulas; se recomienda validacion posterior en produccion.
- El dataset de entrenamiento incluye paginas generadas sinteticamente y respuestas repetidas de una etapa anterior, lo que puede introducir sesgos hacia formatos concretos.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo base y los documentos fuente tienen sus propias condiciones que conviene revisar.
- Traccion muy baja en el Hub (2 descargas, 0 likes) y ausencia de benchmarks publicados: no hay evidencia externa de calidad mas alla de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/golden217/mt_slm_doc_parse-4b-general-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset referenciado: https://huggingface.co/datasets/microtensor-io/doc-parse-4b-general-v1
- Fuentes citadas en la model card: https://capitol.texas.gov, https://arxiv.org, https://eur-lex.europa.eu, https://www.federalregister.gov, https://www.irs.gov, https://en.wikisource.org, https://www.wikipedia.org
