# golden217/mt_slm_doc_parse-4b-general-dec

## Resumen

`golden217/mt_slm_doc_parse-4b-general-dec` es un ajuste fino completo (full fine-tune) de `Qwen/Qwen3.5-4B` orientado a la conversion de imagenes de paginas de documentos a Markdown estructurado. Lo desarrolla el usuario de Hugging Face golden217 para el arena `doc_parse-4b-general` de Microtensor, una competicion de parsing de documentos. El modelo recibe una imagen de pagina y devuelve el contenido en Markdown, incluyendo tablas HTML, ecuaciones en LaTeX, datos de graficos convertidos a tablas Markdown y cabeceras/pies de pagina como comentarios HTML.

El modelo conserva la arquitectura, configuracion, tokenizador y nombres/formas de tensores del modelo base Qwen3.5-4B, con pesos en safetensors en bf16. Cuenta con 4.659.865.088 parametros totales y un tamano de repositorio de 9,3 GB. Es relevante porque demuestra un caso de uso especializado de un modelo multimodal pequeno (4B) para digitalizacion documental, con una licencia permisiva (Apache 2.0) y un pipeline estandar de `image-text-to-text` en transformers.

Se trata de un modelo de nicho con 0 descargas y 0 likes en el momento de la consulta, y la model card no detalla la longitud de contexto, los idiomas completos ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-4B (transformer multimodal, image-text-to-text); arquitectura exacta del base no detallada |
| Parametros totales | 4.659.865.088 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `Qwen/Qwen3.5-4B` (revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a). Conserva la arquitectura, configuracion, tokenizador y todos los nombres y formas de tensores del modelo base. El pipeline es `image-text-to-text`, por lo que combina un codificador visual con un modelo de lenguaje para procesar imagenes de documentos y generar texto.

El entrenamiento se realizo sobre el conjunto publico `microtensor-io/doc-parse-4b-general` (paginas de documentos renderizadas y recortes de elementos) y sobre las imagenes de paginas de las entradas del epoch-0 del arena (formularios), con objetivos generados por la submission publica `Ramseynouah/mt_slm_doc_parse-4b-general` usada como profesor de destilacion. El prompt de inferencia emplea la instruccion de parsing del arena como mensaje de sistema, la imagen de la pagina y `Page N` como mensaje de usuario, con el modo de razonamiento desactivado. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Conversion de imagenes de paginas de documentos a Markdown estructurado.
- Generacion de tablas en HTML dentro del Markdown de salida.
- Transcripcion de ecuaciones matematicas en LaTeX.
- Conversion de datos de graficos a tablas Markdown.
- Tratamiento de cabeceras y pies de pagina como comentarios HTML.
- Procesamiento multimodal imagen-texto (entrada de imagen, salida de texto).
- Soporte de conversacion (tag `conversational`), con prompt de sistema y usuario.
- Modo de razonamiento desactivado en el prompt recomendado (etiquetas think no activas).
- No se documentan capacidades de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Digitalizacion de documentos escaneados a Markdown: el modelo convierte una imagen de pagina en Markdown con estructura preservada, adecuado para pipelines de ingestion de documentos donde se necesita texto estructurado a partir de escaneos.
- Extraccion de tablas financieras o tecnicas: la salida en HTML permite recuperar tablas complejas de informes y facturas para su posterior procesamiento en bases de datos o hojas de calculo.
- Conversion de articulos cientificos con ecuaciones: la transcripcion a LaTeX facilita la reutilizacion de formulas en publicaciones y repositorios tecnicos.
- Digitalizacion de graficos y figuras: la conversion de datos de graficos a tablas Markdown permite recuperar series numericas de informes sin acceso a los datos originales.
- Procesamiento de formularios: el entrenamiento incluye paginas de formularios del arena, lo que lo hace adecuado para extraer campos estructurados de documentos administrativos.
- Construccion de corpus de entrenamiento: puede usarse para generar pares imagen-Markdown de alta calidad destinados a entrenar o evaluar otros modelos de OCR y parsing documental.
- Integracion en pipelines de RAG documental: al producir Markdown con encabezados y tablas, el texto resultante se indexa y segmenta con mayor fidelidad que el texto plano de un OCR convencional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 4.659.865.088 parametros en bf16, los pesos ocupan aproximadamente 9,3 GB; en cuantizacion de 8 bits rondaria los 4,7 GB y en 4 bits unos 2,3 GB (estimaciones basadas en el numero de parametros, no confirmadas por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria en GPUs de 16 GB o superiores en bf16 (por ejemplo, RTX 4090, A100 40 GB, H100), y en GPUs consumer de 8-12 GB con cuantizacion.
- Cabe en GPU consumer: probablemente si, con cuantizacion, aunque no hay datos oficiales de VRAM.
- Opciones de despliegue: transformers (libreria indicada en la model card) y endpoints compatibles (tag `endpoints_compatible`). No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| golden217/mt_slm_doc_parse-4b-general-dec | 4,66B | No disponible | Parsing de documentos a Markdown | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | Modelo multimodal general | No disponible en la informacion | Hugging Face |
| Ramseynouah/mt_slm_doc_parse-4b-general | No disponible | No disponible | Parsing de documentos (profesor de destilacion) | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre un dataset publico de documentos renderizados, puede heredar sesgos de formato y dominio de ese conjunto.
- Riesgo de alucinacion: no evaluado; en tareas de OCR y parsing, el modelo podria reconstruir texto o tablas de forma incorrecta en imagenes de baja calidad o documentos fuera de dominio.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles (`en`); la longitud de contexto no esta disponible. Documentos en otros idiomas pueden degradar el rendimiento.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero sujeta a las condiciones de la licencia del modelo base Qwen3.5-4B, que no se detallan en la informacion disponible.
- Caveats para produccion: es un modelo de nicho con 0 descargas y 0 likes, sin benchmarks publicados ni evaluacion independiente; el modo de razonamiento debe mantenerse desactivado segun el prompt recomendado; el entrenamiento incluye destilacion desde una submission publica del arena, lo que puede limitar la generalizacion fuera de ese dominio.

## Enlaces

- Hugging Face: https://huggingface.co/golden217/mt_slm_doc_parse-4b-general-dec
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Submission profesora de destilacion: https://huggingface.co/Ramseynouah/mt_slm_doc_parse-4b-general
- Dataset de entrenamiento: `microtensor-io/doc-parse-4b-general` (referenciado en la model card; sin URL directa en la informacion disponible)
