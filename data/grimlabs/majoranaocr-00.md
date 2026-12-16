# Grimlabs/MajoranaOCR-00

## Resumen

MajoranaOCR-00 es un modelo vision-language compacto de 0,85B de parametros desarrollado por Grimlabs LLC, especializado en parsing de documentos: convierte imagenes de paginas en representaciones digitales estructuradas (Markdown de pagina completa, bloques con bounding boxes, formulas LaTeX, tablas HTML, regiones de figuras y orden de lectura). Es un fine-tune de ATH-MaaS/OvisOCR3, con arquitectura basada en Qwen3.5 (tag `qwen3_5` en el Hub) y pipeline `image-text-to-text`.

Su relevancia radica en la combinacion de tamano reducido (pesos completos de 852.985.920 parametros, repo de 1,7 GB) con resultados competitivos en OmniDocBench v1.6: 96,75 de puntuacion global en modo raw y 97,87 con el Grimlabs Harness, con una distancia de edicion de texto a nivel de pagina de 0,0248. Todo ello con licencia Apache-2.0, lo que facilita su adopcion comercial.

El modelo se distribuye con un conjunto de prompts congelados en el repositorio (`prompts/`) que activan cada capacidad, y esta pensado para ejecutarse con vLLM o transformers en GPUs de consumo (el autor reporta mediciones en una RTX 4070 de 12 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en Qwen3.5 (tag `qwen3_5`), fine-tune de ATH-MaaS/OvisOCR3 |
| Parametros totales | 852.985.920 (0,85B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (hasta 16.384 tokens de salida por pagina en la configuracion de referencia) |
| Tipos de cuantizacion | No disponible en la model card (existe una build FP8 separada: Grimlabs/MajoranaOCR-00-FP8) |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MajoranaOCR-00 es un modelo vision-language de tipo transformer, derivado mediante fine-tuning de ATH-MaaS/OvisOCR3 (Apache-2.0), que a su vez se apoya en la familia Qwen3.5 segun los tags del Hub. El modelo procesa imagenes de documentos junto con texto de prompt y genera salidas estructuradas; el procesador fija la resolucion de pagina con borde corto de 448² y borde largo de 2880², con presupuestos de pixeles independientes para los crops.

No se dispone de datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor indica que los corpus de evaluacion (OmniDocBench) se usan solo para evaluacion y nunca para entrenamiento. La innovacion destacable no esta tanto en la arquitectura como en el sistema de inferencia que la acompania: el Grimlabs Harness, que mantiene la lectura del modelo como linea base, recopila evidencia independiente sobre la misma pagina (vistas estructuradas, re-reconocimiento por crops, modelos verificadores independientes) y solo inserta alternativas cuando la evidencia estructural supera a la linea base. Cada decision queda registrada en un recibo reproducible byte a byte sin llamadas al modelo.

## Capacidades

- Parsing de documentos a Markdown de pagina completa en orden de lectura natural, con formulas en LaTeX, tablas en HTML e imagenes/graficos como etiquetas `<img>` posicionadas con coordenadas en espacio normalizado [0, 1000).
- Parsing estructurado: array JSON de bloques con `bbox`, `category` y `content` en orden de lectura.
- Deteccion de layout: geometria y categorias semanticas sin transcripcion completa del contenido.
- Reconocimiento de texto: transcripcion simple, transcripcion por region, word spotting con cajas a nivel de palabra y grounding de consultas.
- Reconocimiento de formulas: LaTeX autocontenido para expresiones en bloque y en linea.
- Tablas: HTML con rowspan/colspan y cabeceras multinivel; reconstruccion de tablas entre paginas como JSON (`source_pages`, `html`).
- Figuras y graficos: captioning localizado y parsing de graficos a JSON con titulo, fuente, titulos de ejes y valores de series.
- Extraccion de informacion clave: extraccion abierta, campos con nombre y JSON guiado por esquema.
- QA visual y tareas de lenguaje: VQA con respuestas en caja, VQA con caja de evidencia, clasificacion de imagenes y traduccion de texto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa (el Harness actua como capa externa de verificacion).
- Capacidades multilingues: limitadas a ingles y chino.

## Casos de uso

- Digitalizacion de archivos historicos y administrativos: el modelo convierte paginas escaneadas en Markdown con orden de lectura y tablas HTML, lo que permite indexar el contenido en sistemas de busqueda o RAG sin OCR tradicional por bloques.
- Extraccion de datos de facturas y formularios: con los prompts `kie_fields.txt` o `kie_schema.txt` se obtiene JSON con campos nombrados o guiado por esquema, adecuado para pipelines de contabilidad y back office.
- Conversion de articulos cientificos a LaTeX: el prompt `formula_recognition.txt` produce LaTeX autocontenido para expresiones en bloque y en linea, util para reconstruir publicaciones o alimentar bases de conocimiento matematicas.
- Reconstruccion de tablas financieras entre paginas: el prompt `crosspage_table.txt` devuelve JSON con `source_pages` y `html`, lo que resuelve el caso de tablas que se parten entre paginas consecutivas en informes anuales.
- Parsing de graficos en informes: `chart_parsing.txt` extrae titulo, fuente, titulos de ejes y valores de series a JSON, permitiendo reutilizar datos de graficos sin acceso a la fuente original.
- Atencion al cliente sobre documentacion escaneada: los prompts de VQA (`visual_question_answering.txt`, `position_aware_vqa.txt`) responden preguntas sobre una pagina con caja de evidencia, util para asistentes que deben citar el fragmento exacto.
- Clasificacion y enrutado de documentos: `image_classification.txt` permite etiquetar imagenes de documentos antes de decidir que pipeline de extraccion aplicar.
- Traduccion de documentos entre ingles y chino: `text_translation.txt` cubre el par de idiomas soportado por el modelo.

## Benchmarks y rendimiento

Resultados en el protocolo OmniDocBench v1.6 (331 paginas, scorer oficial), segun el autor:

| Medicion | Valor |
|---|---|
| OmniDocBench overall, raw | 96,75 |
| OmniDocBench overall, con Grimlabs Harness | 97,87 |
| Distancia de edicion de texto a nivel de pagina (harness) | 0,0248 |
| Distancia de edicion de texto a nivel de pagina (raw) | 0,0317 |
| Mejora del harness en table TEDS | +1,8 |
| Mejora del harness en formula CDM | +0,9 |
| Build FP8: overall | 96,33 (-0,42 respecto a raw) |
| Build FP8: velocidad | 0,56 paginas/s (1,84x mas rapida) |

Mediciones de inferencia en RTX 4070 (12 GB), vLLM 0.22.1, decodificacion greedy, batch 8, pixeles de pagina limitados a 8.294.400:

| Medicion | Valor |
|---|---|
| Markdown pass | 2,07 s/pagina (~1.205 tokens de salida/pagina) |
| Structured pass | 3,98 s/pagina (~2.386 tokens de salida/pagina) |
| Throughput Markdown en batch | 0,30 paginas/s (469 tokens de salida/s) |
| Harness completo, protocolo de 331 paginas, extremo a extremo | 41,0 min incluyendo modelos verificadores |
| VRAM | 1,72 GiB de pesos, 6,68 GiB de KV cache con utilizacion 0,85 |

## Requisitos de hardware

- VRAM estimada: 1,72 GiB para pesos en la configuracion medida; 6,68 GiB de KV cache con `gpu_memory_utilization=0.85` en una RTX 4070 de 12 GB.
- GPU recomendadas: el autor reporta mediciones en RTX 4070 (12 GB); por el tamano del modelo cabe en GPUs de consumo con 8-12 GB o mas. No se reportan datos en A100 ni H100.
- Cabe en GPU de consumo: si, con 12 GB de VRAM segun las mediciones publicadas.
- Opciones de despliegue: vLLM (configuracion de referencia con `gpu_memory_utilization=0.85`, `limit_mm_per_prompt={"image": 2}`, `max_num_seqs=8`, `max_num_batched_tokens=8192`) y transformers. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,07 s/pagina en Markdown pass y 3,98 s/pagina en structured pass en RTX 4070 con batch 8; 0,30 paginas/s en batch; la build FP8 alcanza 0,56 paginas/s.
- Decodificacion de referencia: greedy (temperatura 0), hasta 16.384 tokens de salida por pagina.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos OCR en la informacion disponible. Como referencia del mismo linaje, el modelo base ATH-MaaS/OvisOCR3 es el unico punto de comparacion documentado (fine-tune del mismo, Apache-2.0), y existe una build FP8 propia (Grimlabs/MajoranaOCR-00-FP8) con 96,33 de overall y 0,56 paginas/s frente a 96,75 y 0,30 paginas/s del modelo principal.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MajoranaOCR-00 | 0,85B | No disponible | 96,75 OmniDocBench v1.6 raw | Apache-2.0 | Hugging Face |
| MajoranaOCR-00-FP8 | 0,85B | No disponible | 96,33 OmniDocBench v1.6 | Apache-2.0 | Hugging Face |
| ATH-MaaS/OvisOCR3 | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Idiomas: el modelo solo cubre ingles y chino; no hay soporte declarado para castellano ni otras lenguas.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica en la model card; el Grimlabs Harness existe precisamente para mitigar errores mediante verificacion con evidencia independiente, lo que sugiere que la salida raw puede contener imprecisiones.
- Restricciones de licencia: Apache-2.0 permite uso comercial; se incluye el aviso de la obra derivada ATH-MaaS/OvisOCR3. Los corpus de evaluacion (OmniDocBench) no se usaron para entrenamiento.
- Caveats para produccion: la decodificacion de referencia es greedy con temperatura 0; el limite de 16.384 tokens de salida por pagina puede truncar documentos muy densos; el rendimiento reportado corresponde a una unica GPU (RTX 4070) y no hay datos de escalado en A100/H100.
- Los prompts de `prompts/` son artefactos congelados de la release; modificarlos puede alterar el comportamiento esperado.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica una release muy reciente sin validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grimlabs/MajoranaOCR-00
- Build FP8: https://huggingface.co/Grimlabs/MajoranaOCR-00-FP8
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR3
- Technical Report (PDF en el repo): https://huggingface.co/Grimlabs/MajoranaOCR-00/blob/main/MajoranaOCR-00_Technical_Report.pdf
- Grimlabs Harness (repositorio): https://github.com/grimlabs-llc/ocr-harness
