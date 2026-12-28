# mradermacher/DocPdf-4B-GGUF

## Resumen

DocPdf-4B-GGUF es la version cuantizada en formato GGUF del modelo umianta/DocPdf-4B, un modelo de lenguaje de 4.411.424.256 parametros (~4,4B) especializado en comprension de documentos PDF, question answering sobre documentos, extraccion de informacion y table question answering sin OCR. Lo publica mradermacher, un conocido cuantizador de la comunidad de Hugging Face, y deriva del modelo base de umianta, etiquetado como qwen3 y lora-merged (adaptador LoRA fusionado), lo que indica una arquitectura transformer basada en Qwen3.

El modelo resuelve el problema de extraer y razonar sobre informacion estructurada y no estructurada en PDFs (facturas, formularios, tablas, graficos, layout) evitando la dependencia de OCR, lo que lo hace adecuado para pipelines RAG y automatizacion documental en produccion. Su tamano de 4B y su licencia Apache 2.0 permiten despliegues economicos en GPU consumer o de gama media, con opciones de cuantizacion que van desde 1,9 GB (Q2_K) hasta 8,9 GB (f16).

Es relevante ahora porque combina un tamano pequeno (small-language-model, fast-inference), soporte declarado para vLLM, etiquetas de endpoints_compatible y una ventana de contexto no especificada en la model card, pero suficiente en el ecosistema Qwen3 para tareas documentales. Los datos de descargas y likes son 0 en el momento de la consulta, lo que indica un modelo recien publicado (28 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiquetado como qwen3, con LoRA fusionado; no disponible el detalle exacto de atencion) |
| Parametros totales | 4.411.424.256 (~4,4B) |
| Parametros activos | No disponible (no se declara MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto/conversacional); modelo base en formato transformers/HF |

## Arquitectura y entrenamiento

El modelo base umianta/DocPdf-4B es un transformer de aproximadamente 4,4 mil millones de parametros, etiquetado con la familia qwen3 y publicado como lora-merged, esto es, con un adaptador LoRA fusionado en los pesos base. La model card de la version GGUF no detalla el numero de capas, la configuracion de atencion ni si emplea attention linear o ventana deslizante, por lo que estos detalles quedan como no disponibles. No se menciona decodificacion especulativa ni innovaciones tecnicas adicionales.

En cuanto a datos de entrenamiento, la model card lista los conjuntos de datos next-tat/TAT-DQA (document question answering y table question answering, orientado a documentos) y openai/gsm8k (razonamiento matematico). No se especifica el numero total de tokens, la composicion completa del dataset, ni si se aplicaron fases de RLHF, DPO o post-entrenamiento por refuerzo. Las etiquetas incluyen document-ai, information-extraction, ocr-free, layout, tables, charts, invoices y forms, lo que sugiere un entrenamiento orientado a tareas documentales y extraccion de informacion estructurada, aunque sin datos cuantitativos sobre el corpus.

## Capacidades

- Generacion de texto conversacional (etiqueta conversational) y respuesta a preguntas sobre documentos PDF.
- Document question answering y table question answering, incluyendo extraccion de informacion clave y respuestas sobre tablas.
- Comprension de layout, tablas, graficos, facturas y formularios, con enfoque ocr-free (sin OCR).
- Extraccion de informacion (information extraction, key information extraction) para pipelines de document AI.
- Razonamiento matematico en el dominio de gsm8k (aritmetica y problemas de palabras), segun los datasets declarados.
- Soporte para RAG (retrieval-augmented generation) como modelo generador sobre contexto documental recuperado.
- Etiquetas de fast-inference y endpoints_compatible, orientadas a despliegue en vLLM y endpoints compatibles.
- No se declara soporte de vision, audio, tool calling ni agentes multi-step; no disponible.
- Capacidad multilingue: solo ingles declarado.

## Casos de uso

- Extraccion de campos de facturas: el modelo puede recibir el texto y estructura de una factura en PDF y devolver valores clave como importes, fechas, NIF/CIF y lineas de detalle, lo que encaja con las etiquetas invoices y key-information-extraction.
- Procesamiento de formularios: automatizacion de lectura de formularios y mapeo a campos estructurados en un pipeline documental, aprovechando su enfoque ocr-free y el entrenamiento en TAT-DQA.
- Table question answering en informes financieros: responder preguntas sobre cifras y series en tablas y graficos de documentos, adecuado por la etiqueta table-question-answering y el dataset TAT-DQA.
- RAG documental: actuar como modelo generador sobre fragmentos recuperados de un indice vectorial de PDFs, con un tamano de ~4,4B que permite despliegue economico en produccion.
- Asistente de consulta sobre documentacion tecnica: respondiendo preguntas multi-turno sobre manuales y especificaciones en ingles gracias al formato conversacional.
- Automatizacion de compliance y contratos: extraccion de clausulas y datos clave de contratos en PDF para revisiones asistidas, apoyandose en las capacidades de document understanding.
- Razonamiento aritmetico sobre documentos: verificacion de totales y calculos en facturas y presupuestos, dado el entrenamiento declarado en gsm8k.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~1,9 GB; Q3_K_S ~2,2 GB; Q3_K_M ~2,3 GB; Q3_K_L ~2,5 GB; IQ4_XS ~2,6 GB; Q4_K_S ~2,7 GB; Q4_K_M ~2,8 GB; Q5_K_S ~3,2 GB; Q5_K_M ~3,3 GB; Q6_K ~3,7 GB; Q8_0 ~4,8 GB; f16 ~8,9 GB. A estas cifras hay que sumar el overhead de contexto KV-cache, no cuantificado en la informacion disponible.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas usando Q4_K_S/Q4_K_M (~2,7-2,8 GB de pesos mas overhead); Q8_0 y f16 requieren 6-10 GB, asequibles en RTX 3060 12 GB, RTX 4070, RTX 4090, etc.
- GPU recomendadas: para produccion, A100, H100 o L40S en configuracion vLLM; para desarrollo, RTX 4090 o RTX 3090 con holgura para Q8_0 y contexto largo.
- Opciones de despliegue: llama.cpp y Ollama para GGUF en local; vLLM (etiqueta vllm y endpoints_compatible) para servidor; el modelo base en transformers para cuantizacion propia o TGI si se convierte a safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un modelo de 4B en GGUF, se espera una inferencia rapida en GPU consumer, pero sin cifras publicadas.
- Tamano del repositorio: 39,7 GB, repartido entre los distintos ficheros GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/DocPdf-4B-GGUF | ~4,4B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas de umianta/DocPdf-4B, foco documental |
| umianta/DocPdf-4B | ~4,4B | no disponible | Apache 2.0 | transformers/HF | Modelo base, sin cuantizar, origen del GGUF |
| Alternativas de la misma categoria (modelos documentales 4B) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion detallada sobre modelos comparables de la misma categoria en los datos proporcionados, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Idiomas: solo ingles declarado; no se garantiza rendimiento en castellano ni en otros idiomas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de un modelo base Qwen3 con adaptadores LoRA fusionados, hereda los sesgos del modelo base, no documentados aqui.
- Riesgo de alucinacion: presente como en todo modelo generativo; en extraccion de informacion documental conviene validar los campos extraidos contra el texto fuente.
- Contexto: la longitud de contexto no esta declarada en la model card; debe verificarse en la configuracion del modelo base umianta/DocPdf-4B antes de usarlo en documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base umianta/DocPdf-4B y de los datasets (next-tat/TAT-DQA y openai/gsm8k) para confirmar compatibilidad en produccion.
- Cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; la model card recomienda Q4_K_S y Q4_K_M como rapidas y recomendadas, y Q6_K/Q8_0 para maxima calidad.
- Al ser un modelo con 0 descargas y 0 likes en el momento de la consulta, no existe validacion comunitaria publicada de su rendimiento real.
- No se declara soporte de tool calling, agentes ni vision; si el caso de uso requiere esas capacidades, debe complementarse con otro modelo.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/DocPdf-4B-GGUF
- Modelo base: https://huggingface.co/umianta/DocPdf-4B
- Pagina de descargas de quants: https://hf.tst.eu/model#DocPdf-4B-GGUF
- Dataset TAT-DQA: https://huggingface.co/datasets/next-tat/TAT-DQA
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Pagina de solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia de TheBloke sobre GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
