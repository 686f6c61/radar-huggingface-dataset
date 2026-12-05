# flintglass/PrismParse-35B-A3B

## Resumen

PrismParse-35B-A3B es un modelo de lenguaje y vision (VLM) especializado en OCR de documentos, extraccion de tablas, recibos, facturas y formulas LaTeX. Lo desarrolla el usuario flintglass como un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-35B-A3B, una arquitectura MoE (mezcla de expertos) con 35.107 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token. Forma parte de la familia PrismParse (que incluye variantes de 2B, 4B, 8B, 9B, 27B y este 35B-A3B) y del stack de agentes y RAG Prism de flintglass.

El modelo resuelve el problema de la digitalizacion estructurada de documentos: convertir imagenes de facturas, recibos, tablas y formulas matematicas en JSON estricto, HTML o LaTeX con alta fidelidad. Su principal reclamo es conseguir el mejor resultado publicado por el autor en PubTabNet (Cell F1 del 86,55% y 1-NED del 94,06%) con solo 3B de parametros activos, superando a su variante densa de 27B, y una tasa de JSON valido del 100% en recibos CORD y facturas empresariales.

Es relevante ahora porque ofrece capacidades de Document AI de nivel competitivo con un coste de inferencia propio de un modelo de 3B activos, lo que lo hace atractivo para despliegues en produccion con requisitos de latencia y coste ajustados. La licencia Apache-2.0, heredada del modelo base, facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen3.5 MoE), multimodal image-text-to-text |
| Parametros totales | 35.107.181.936 (35,1B) |
| Parametros activos | Aproximadamente 3B (segun la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q5_K_M; proyector multimodal mmproj-F16; bfloat16 en transformers |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF (repositorio separado) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.5-35B-A3B, una arquitectura de mezcla de expertos (MoE) con 35,1B de parametros totales y aproximadamente 3B activos por token, adaptada para entrada imagen-texto (pipeline image-text-to-text). El ajuste fino lo convierte en un VLM de OCR de documentos: procesa imagenes y genera salidas estructuradas como JSON, HTML de tablas o LaTeX. El repositorio incluye un proyector multimodal (mmproj) en formato F16 para los GGUF.

Segun la model card, el entrenamiento se realizo estrictamente sobre datasets de OCR con licencias permisivas para uso comercial (Apache-2.0 heredada). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La evaluacion reportada se realizo sobre 2.244 imagenes estrictamente reservadas (held-out) de cinco benchmarks de Document AI, lo que sugiere un cuidado por evitar fuga de datos entre entrenamiento y evaluacion.

## Capacidades

- OCR de documentos generales: extraccion de texto desde imagenes de documentos con salida estructurada.
- Extraccion de tablas: genera HTML de tablas con alta fidelidad de celdas (Cell F1 del 86,55% en PubTabNet).
- Extraccion de recibos: salida JSON estricta con campos estructurados (Field F1 del 86,74% en CORD, 100% de JSON valido).
- Extraccion de facturas: parseo de campos y lineas de factura a JSON (Field F1 del 89,67%, 100% de JSON valido).
- OCR de formulas matematicas en LaTeX, incluyendo escritura manuscrita (97,99% de 1-NED y 91,18% de exactitud en matematicas manuscritas).
- Document VQA: respuesta a preguntas sobre el contenido de documentos (ANLS del 93,56% en DocVQA).
- Generacion de JSON estricto como formato de salida controlado.
- Soporte multilingue (etiqueta multilingual en la model card, aunque el idioma principal declarado es el ingles).
- Integracion con transformers mediante AutoProcessor y AutoModelForImageTextToText; plantilla de chat con opcion de desactivar el modo de razonamiento (enable_thinking=False).
- No se documentan en la informacion disponible capacidades de tool calling, agentes multi-paso, audio ni vision general mas alla del parsing de documentos.

## Casos de uso

- Digitalizacion masiva de facturas en departamentos de cuentas a pagar: el modelo convierte imagenes de facturas en JSON estricto con campos y lineas de detalle (Field F1 del 89,67% y 100% de JSON valido), lo que permite alimentar directamente sistemas ERP sin post-procesado manual.
- Procesamiento de recibos y tickets para gestion de gastos: con un 86,74% de Field F1 y salida JSON siempre valida en CORD, encaja en pipelines de conciliacion de gastos corporativos y aplicaciones de finanzas personales.
- Extraccion de tablas de informes y publicaciones: genera HTML de tablas con un 1-NED del 94,06% en PubTabNet, adecuado para convertir escaneos de informes financieros o articulos cientificos en tablas editables.
- Conversion de formulas matematicas a LaTeX: digitaliza apuntes manuscritos y documentos academicos con un 97,99% de similitud en manuscritos, util para plataformas educativas y editoriales cientificas.
- Respuesta a preguntas sobre documentos (DocVQA): con un ANLS del 93,56%, sirve para asistentes que responden preguntas sobre contratos, polizas o manuales a partir de su imagen.
- Automatizacion de ingestion documental en pipelines RAG: el modelo puede actuar como extractor previo que convierte documentos escaneados en texto estructurado antes de la indexacion vectorial, integrandose en el stack Prism de agentes y RAG del mismo autor.
- Procesamiento por lotes con coste contenido: al tener solo unos 3B de parametros activos, permite desplegar extraccion documental a gran escala con latencia y coste de GPU inferiores a los de un modelo denso de 35B.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 2.244 imagenes held-out (cinco benchmarks):

| Benchmark | Imagenes | Metrica | Qwen3.5-35B-A3B (base) | PrismParse-35B-A3B | Delta |
|---|---:|---|---:|---:|---:|
| CORD (recibos) | 100 | Field F1 (JSON valido) | 5,55% (100,0%) | 86,74% (100,0%) | +81,19 pts |
| Facturas empresariales | 76 | Field F1 (JSON valido) | 4,25% (89,5%) | 89,67% (100,0%) | +85,42 pts |
| PubTabNet (tablas) | 500 | Cell F1 (HTML 1-NED) | 80,59% (70,6%) | 86,55% (94,06%) | +5,96 pts |
| LaTeX Math OCR | 568 | 1-NED (exacto) | 93,13% (50,2%) | 96,29% (65,49%) | +3,16 pts |
| — LaTeX manuscrito | 68 | 1-NED (exacto) | 94,86% (77,9%) | 97,99% (91,18%) | +3,13 pts |
| DocVQA | 1.000 | ANLS (exacto) | 95,74% (90,0%) | 93,56% (87,3%) | -2,18 pts |
| Media de 5 benchmarks | 2.244 | Macro avg | 55,85% | 90,56% | +34,71 pts |

Observaciones: el modelo mejora de forma muy marcada en extraccion estructurada (recibos y facturas) y en tablas, pero retrocede ligeramente en DocVQA (-2,18 puntos de ANLS) respecto al modelo base. No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K para este finetune.

## Requisitos de hardware

- VRAM estimada en bfloat16: el repositorio pesa 70,2 GB, por lo que la inferencia en precision completa requiere del orden de 70 GB o mas, lo que implica multiples GPU o GPU de gran memoria.
- Cuantizaciones GGUF disponibles (Q4_K_M y Q5_K_M) mas proyector mmproj-F16; con Q4_K_M el modelo puede caber en configuraciones de una o dos GPU de consumo de gama alta, aunque el peso exacto del fichero no se detalla en la informacion disponible.
- GPU recomendadas: para bfloat16, A100 80GB, H100 80GB o configuraciones multi-GPU; para GGUF cuantizado, RTX 4090 (24 GB) o superiores, segun el tamano final del fichero.
- Despliegue: transformers (AutoProcessor y AutoModelForImageTextToText), llama.cpp u Ollama mediante los GGUF publicados; no se confirma soporte explicito de vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la model card destaca velocidad de inferencia propia de un modelo de 3B activos, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documental | Licencia |
|---|---|---|---|---|
| PrismParse-35B-A3B | 35,1B totales / ~3B activos | no disponible | Media del 90,56% en 5 benchmarks; PubTabNet Cell F1 86,55% | Apache-2.0 |
| PrismParse-27B (mismo autor, denso) | 27B | no disponible | Superado por el 35B-A3B en PubTabNet segun la model card | Apache-2.0 |
| Qwen3.5-35B-A3B (base) | 35,1B totales / ~3B activos | no disponible | Media del 55,85% en los mismos 5 benchmarks; DocVQA 95,74% | Apache-2.0 |

No se dispone en la informacion proporcionada de comparaciones con otros VLMs de OCR de terceros (por ejemplo, variantes de Qwen2.5-VL, InternVL o Donut); esos datos figuran como no disponibles.

## Limitaciones y advertencias

- El modelo es un finetune especializado en OCR documental; su rendimiento en tareas generales de lenguaje o vision no esta documentado y probablemente sea inferior al del modelo base.
- Retroceso medido en DocVQA (-2,18 puntos de ANLS y -2,7 puntos de exactitud) respecto a Qwen3.5-35B-A3B: para preguntas abiertas sobre documentos, el modelo base puede ser preferible.
- La model card declara ingles y multilingue, pero no se detallan los idiomas cubiertos ni su calidad; el uso en castellano no esta verificado.
- No se especifican la longitud de contexto ni el comportamiento con documentos muy largos o de baja calidad de escaneo.
- Riesgo de alucinacion inherente a los VLM: aunque el JSON sea valido, los campos extraidos pueden ser incorrectos en documentos atipicos; se recomienda validacion posterior en produccion.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de los resultados reportados por el autor.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a documentos adversariales.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-35B-A3B de la que se hereda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismParse-35B-A3B
- GGUF: https://huggingface.co/flintglass/PrismParse-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Coleccion del stack Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Variantes de la familia: https://huggingface.co/flintglass/PrismParse-2B, https://huggingface.co/flintglass/PrismParse-4B, https://huggingface.co/flintglass/PrismParse-8B, https://huggingface.co/flintglass/PrismParse-9B, https://huggingface.co/flintglass/PrismParse-27B
- Modelos hermanos del stack: https://huggingface.co/flintglass/PrismGuard-35B-A3B, https://huggingface.co/flintglass/PrismVerify-35B-A3B, https://huggingface.co/flintglass/PrismAgent-35B-A3B, https://huggingface.co/flintglass/PrismSQL-35B-A3B, https://huggingface.co/flintglass/PrismCode-35B-A3B
