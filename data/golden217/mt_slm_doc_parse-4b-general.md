# golden217/mt_slm_doc_parse-4b-general

## Resumen

`mt_slm_doc_parse-4b-general` es un ajuste fino completo (full fine-tune) del modelo multimodal Qwen/Qwen3.5-4B, desarrollado por el usuario golden217 para la arena `doc_parse-4b-general` de Microtensor. Su tarea es concreta: recibe una imagen de una pagina de documento y devuelve esa pagina transcrita a Markdown, con tablas en HTML, ecuaciones en LaTeX, datos de graficos convertidos en tablas Markdown y cabeceras o pies de pagina marcados como comentarios HTML.

El modelo conserva exactamente la arquitectura, configuracion, tokenizador y nombres y formas de tensores del modelo base, con pesos en safetensors a precision bf16. El pipeline declarado es image-text-to-text, con etiquetas de document-parsing y ocr, y el unico idioma declarado es ingles.

Es relevante porque ejemplifica el patron habitual de los modelos especializados para arena: partir de un modelo generalista pequeno y ajustarlo por completo sobre un dataset publico de paginas renderizadas y recortes de elementos, complementado con destilacion de un envio publico de la epoca 0. El resultado es un modelo de 4,66 mil millones de parametros con licencia Apache 2.0, orientado a OCR estructurado y no a conversacion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer multimodal, familia Qwen3.5; configuracion identica al modelo base) |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un full fine-tune de Qwen/Qwen3.5-4B (revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a). No se modifica la arquitectura: config, tokenizador, nombres de tensores y formas son los del base. Al tratarse de un modelo de la familia Qwen3.5 con pipeline image-text-to-text, es un transformer multimodal con capacidad de procesar una imagen junto a una instruccion de texto y generar texto.

Los datos de entrenamiento provienen del conjunto publico `microtensor-io/doc-parse-4b-general`, compuesto por paginas de documento renderizadas y recortes de elementos. A esto se anaden las imagenes de pagina de las entradas de la epoca 0 publicadas por la arena (formularios), con objetivos generados por el envio publico de la epoca 0 `Ramseynouah/mt_slm_doc_parse-4b-general`, usado como profesor de destilacion. El prompt de inferencia esperado es la instruccion de parsing de la arena como mensaje de sistema, la imagen de la pagina y el literal `Page N` como mensaje de usuario, con el modo de razonamiento desactivado (thinking off). No se proporcionan datos sobre numero de tokens de entrenamiento, composicion detallada ni si hubo etapas de RLHF o DPO.

## Capacidades

- Transcripcion de paginas de documento a Markdown a partir de una imagen.
- Conversion de tablas a HTML dentro del Markdown generado.
- Reconocimiento de ecuaciones y salida en LaTeX.
- Extraccion de datos de graficos y su representacion como tablas Markdown.
- Deteccion de cabeceras y pies de pagina, emitidos como comentarios HTML.
- OCR sobre recortes de elementos individuales (el dataset de entrenamiento incluye element crops).
- Procesamiento multimodal imagen-texto a texto mediante el pipeline image-text-to-text.
- No se documenta soporte de tool calling, function calling, uso como agente ni razonamiento multi-paso.
- El modo de razonamiento (etiquetas think) existe en la familia base, pero la model card indica explicitamente que en este ajuste se usa con thinking off.

## Casos de uso

- Digitalizacion de facturas y formularios: el modelo convierte una imagen de formulario en Markdown estructurado, con los campos en tablas HTML y las cabeceras o pies marcados como comentarios HTML, lo que facilita el post-procesado automatico con expresiones regulares o parsers de Markdown.
- Extraccion de tablas de informes financieros: al emitir tablas en HTML dentro de Markdown, se pueden recuperar filas y columnas con un parser HTML estandar sin necesidad de OCR adicional.
- Conversion de articulos cientificos a Markdown con LaTeX: las ecuaciones se devuelven en LaTeX, de modo que el resultado puede insertarse directamente en un editor compatible con MathJax o KaTeX.
- Recuperacion de datos de graficos: los graficos se transcriben como tablas Markdown, lo que permite reutilizar las series numericas en hojas de calculo o pipelines de analisis.
- Construccion de corpus para RAG: procesar lotes de PDF renderizados a imagen y almacenar el Markdown resultante como base documental indexable, manteniendo la estructura de tablas y formulas.
- Limpieza de documentos escaneados con encabezados repetidos: al marcar cabeceras y pies como comentarios HTML, es trivial eliminarlos en una etapa posterior sin afectar al cuerpo del documento.
- Evaluacion comparativa en la arena Microtensor: el modelo esta pensado para el envio en la arena `doc_parse-4b-general`, por lo que sirve como referencia reproducible frente a otros envios con el mismo prompt y formato de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos (4,66 B x 2 bytes), mas la cache KV y el procesador de vision; en la practica se recomienda al menos 16 GB de VRAM para una ventana de contexto moderada.
- Cuantizacion: la model card solo publica pesos bf16 safetensors; no se documentan versiones GGUF ni cuantizaciones de 4 o 8 bits. Si se generan cuantizaciones propias, un modelo de 4,66 B en 4 bits ocuparia del orden de 2,5 a 3 GB de pesos.
- GPU recomendadas: A100 40 GB, H100, L40S o A10G para despliegue en servidor; en consumer, una RTX 4090 (24 GB) o RTX 3090 (24 GB) permite bf16 con holgura, y tarjetas de 16 GB como RTX 4080 o RTX 4060 Ti 16 GB son el minimo razonable en bf16.
- Opciones de despliegue: al ser un modelo de la libreria transformers con safetensors, es compatible con vLLM, TGI y transformers con `device_map`; llama.cpp u Ollama requeririan una conversion a GGUF no publicada por el autor.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| golden217/mt_slm_doc_parse-4b-general | 4,66 B | no disponible | Parsing de documentos a Markdown (imagen a texto) | Apache 2.0 | Hugging Face, 30 descargas |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | Multimodal generalista | Apache 2.0 (segun el ajuste) | Hugging Face |
| Ramseynouah/mt_slm_doc_parse-4b-general | no disponible | no disponible | Parsing de documentos (profesor de destilacion) | no disponible | Hugging Face |

El modelo base Qwen3.5-4B es la alternativa natural cuando se necesita un asistente multimodal general en lugar de un parser especializado; este ajuste sacrifica generalidad a cambio de un formato de salida fijo y consistente. El envio de Ramseynouah es el profesor de destilacion utilizado para generar parte de los objetivos de entrenamiento, por lo que ambos comparten dominio de aplicacion.

## Limitaciones y advertencias

- Idioma: solo se declara ingles; el rendimiento en documentos en castellano no esta documentado y no deberia asumirse.
- Formato de salida rigido: el modelo espera un prompt concreto (instruccion de la arena como system message, imagen y `Page N` como user message, thinking off). Usarlo con otras instrucciones puede degradar la calidad de la transcripcion.
- Riesgo de alucinacion en OCR: como cualquier modelo generativo aplicado a documentos, puede inventar texto en zonas ilegibles, degradadas o con baja resolucion; conviene validar campos criticos en produccion.
- Dependencia de la resolucion de la imagen: el rendimiento con paginas muy densas, tablas complejas o formulas manuscritas no esta cuantificado.
- Sesgos: no se documentan evaluaciones de sesgo; el modelo hereda los del base Qwen3.5-4B y los del dataset de paginas renderizadas.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3.5-4B conviene revisar tambien las condiciones del modelo base.
- Madurez: el modelo tiene 30 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados; debe tratarse como un ajuste experimental de arena, no como un modelo validado en produccion.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/golden217/mt_slm_doc_parse-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Envio profesor de destilacion: https://huggingface.co/Ramseynouah/mt_slm_doc_parse-4b-general
- Dataset de entrenamiento (referenciado): `microtensor-io/doc-parse-4b-general`
