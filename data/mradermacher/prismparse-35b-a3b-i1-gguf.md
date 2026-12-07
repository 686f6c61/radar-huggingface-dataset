# mradermacher/PrismParse-35B-A3B-i1-GGUF

## Resumen

PrismParse-35B-A3B es un modelo de lenguaje y vision (VLM) especializado en OCR y parseo de documentos, desarrollado por el usuario flintglass. La version aqui descrita es una cuantizacion GGUF realizada por mradermacher sobre el modelo base original, orientada a su despliegue eficiente en entornos con recursos limitados. El modelo esta disenado para tareas de extraccion estructurada de informacion a partir de imagenes de documentos: tablas, facturas, formulas LaTeX y preguntas sobre documentos (DocVQA).

La arquitectura es de tipo Mixture of Experts (MoE), con 34.660.610.688 parametros totales y aproximadamente 3.000 millones de parametros activos por token (el sufijo A3B indica esta activacion). Segun las etiquetas del autor, deriva de la familia Qwen3.5, lo que sugiere una base transformer con atencion estandar y capacidades multimodales. El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que el repositorio original tiene muy poca documentacion tecnica publicada: no se detallan resultados de benchmarks, composicion del dataset de entrenamiento ni especificaciones completas de contexto. Esta cuantizacion i1-GGUF de mradermacher emplea calibracion con imatrix para preservar la calidad en tasas de compresion agresivas, un aspecto critico en modelos MoE donde los expertos menos activos pueden degradarse desproporcionadamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, multimodal (VLM), base Qwen3.5 segun etiquetas |
| Parametros totales | 34.660.610.688 (34,66 B) |
| Parametros activos | ~3 B (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, small-IQ4_NL, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | ingles y multilingue (sin listado detallado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts multimodal con 34,66 mil millones de parametros totales y aproximadamente 3 mil millones activos por token. La etiqueta qwen3.5 en el repositorio sugiere que la arquitectura deriva de la familia Qwen 3.5, aunque no se dispone de documentacion oficial que confirme la estructura exacta de capas, el numero de expertos por capa ni el mecanismo de enrutamiento. La componente de vision se distribuye mediante archivos mmproj separados en el repositorio estatico de cuantizaciones, lo que confirma que se trata de un VLM con proyector visual independiente.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Las etiquetas del autor (ocr, document-parsing, table-extraction, invoice-extraction, latex-ocr, docvqa) indican un ajuste fino orientado a tareas de extraccion de informacion documental, probablemente mediante instrucciones supervisadas sobre pares imagen-texto. La cuantizacion i1 de mradermacher emplea calibracion imatrix generada con el propio modelo, lo que mejora la preservacion de pesos en cuantizaciones de baja precision respecto a cuantizaciones estaticas.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos.
- Parseo estructurado de documentos: extraccion de campos, secciones y jerarquias.
- Extraccion de tablas a formatos estructurados (Markdown, CSV, JSON).
- Extraccion de datos de facturas (invoice extraction): campos como importes, fechas, emisores y lineas de detalle.
- OCR de formulas matematicas a LaTeX.
- Document VQA: respuesta a preguntas formuladas sobre el contenido de una imagen de documento.
- Generacion de texto conversacional multi-turno.
- Soporte multilingue segun etiquetas, aunque el autor solo declara ingles de forma explicita.
- Capacidades de tool calling y agentes: no confirmadas en la informacion disponible.

## Casos de uso

- Digitalizacion de facturas en departamentos de contabilidad: el modelo recibe la imagen de la factura y devuelve los campos estructurados (numero, fecha, importes, lineas de detalle), lo que permite alimentar un ERP sin intervencion manual. Es adecuado por su ajuste especifico en invoice-extraction.
- Extraccion de tablas de informes financieros: a partir de capturas o escaneos de PDF, el modelo transcribe tablas a Markdown o JSON para su posterior carga en bases de datos o hojas de calculo.
- Conversion de articulos cientificos a LaTeX: el modelo puede transcribir formulas y ecuaciones de imagenes a codigo LaTeX, util para investigadores que digitalizan documentos impresos o capturas de pantalla.
- Atencion al cliente sobre documentos: un usuario sube una imagen de su contrato o recibo y el modelo responde preguntas concretas sobre clausulas o importes (DocVQA), reduciendo la carga del equipo de soporte.
- Procesamiento por lotes de archivos historicos: el modelo puede integrarse en pipelines de digitalizacion masiva de archivos escaneados, extrayendo metadatos y texto estructurado de cada pagina.
- Validacion de documentos en procesos KYC: verificacion de que los datos extraidos de un documento de identidad o comprobante coinciden con los introducidos por el usuario, usando el modelo como extractor previo a las reglas de negocio.
- Automatizacion de la entrada de datos en back-office: su naturaleza MoE con ~3 B de parametros activos permite desplegarlo en infraestructura modesta manteniendo calidad de un modelo de 35 B, lo que lo hace viable para volumenes altos de documentos diarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Para el modelo completo en Q4_K_M se estiman aproximadamente 20-22 GB; en Q2_K, en torno a 12-13 GB; en Q6_K, unos 28-30 GB. Estas cifras son estimaciones a partir del tamano de parametros y no estan confirmadas por el autor.
- GPU recomendadas: A100 40 GB o H100 para cuantizaciones altas (Q6_K, Q5_K_M) con contexto largo; RTX 4090 (24 GB) para Q4_K_M; RTX 3090 (24 GB) equivalente.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas para cuantizaciones Q4 y Q5; en tarjetas de 12-16 GB solo con cuantizaciones IQ2/IQ3, con perdida notable de calidad.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, llama-cpp-python), asi como servidores compatibles con la API de endpoints. Para el modelo base en safetensors, vLLM o TGI si soportan la arquitectura Qwen3.5 multimodal.
- Latencia y throughput: no disponibles. Al ser MoE con ~3 B activos, el throughput por token deberia ser sustancialmente mayor que un denso de 35 B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| PrismParse-35B-A3B (este) | 34,66 B totales / ~3 B activos | no disponible | Apache 2.0 | OCR y parseo de documentos |
| Qwen2.5-VL-32B | 32 B densos | 128 K (segun documentacion publica de Qwen) | Apache 2.0 | VLM generalista |
| InternVL2.5-38B | 38 B densos | 32 K (segun documentacion publica) | MIT | VLM generalista |
| Nougat / Donut | <1 B | limitado | MIT / Apache 2.0 | OCR academico especializado |

La comparativa con modelos generalistas es aproximada: PrismParse esta especializado en documentos y su naturaleza MoE le otorga una ventaja de eficiencia en inferencia frente a densos de tamano similar. No se dispone de datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- No hay benchmarks publicados que permitan verificar la calidad real en tareas de OCR o DocVQA frente a alternativas.
- El autor solo declara ingles de forma explicita; el soporte multilingue es una etiqueta sin detalle, por lo que el rendimiento en castellano no esta garantizado.
- La longitud de contexto no esta documentada, lo que impide planificar su uso con documentos de muchas paginas.
- Riesgo de alucinacion en la extraccion de campos: en documentos con baja calidad de escaneo o tablas complejas, el modelo puede inventar valores; se recomienda validacion posterior.
- Las cuantizaciones IQ1 e IQ2 pueden degradar significativamente la calidad en tareas de OCR, donde la precision en la transcripcion es critica; se recomienda Q4_K_M o superior para produccion.
- Los archivos mmproj (proyector visual) estan en el repositorio estatico, no en este; es necesario descargarlos por separado para usar la componente de vision.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base no incluye garantias ni soporte oficial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/PrismParse-35B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismParse-35B-A3B
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/PrismParse-35B-A3B-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#PrismParse-35B-A3B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
