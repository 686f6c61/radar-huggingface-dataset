# loay/Arabic-OCR-Nemotron-3.5-Parse-GGUF

## Resumen

Arabic-OCR-Nemotron-3.5-Parse-GGUF es la version cuantizada en formato GGUF del modelo loay/Arabic-OCR-Nemotron-3.5-Parse, un modelo de vision-lenguaje (VLM) especializado en OCR de documentos arabes con salida en Markdown. Lo desarrolla el usuario loay (coleccion "Open Vision, Layout & OCR Models"), con arquitectura NemotronParseForConditionalGeneration de 631 millones de parametros y licencia OpenMDW-1.1.

El modelo resuelve un problema concreto: la extraccion fiable de texto arabe desde documentos archivisticos, incluyendo tablas (genera HTML `<table>` dentro de Markdown) y layout complejo. Sus cuantizaciones se han convertido con SkyVision.cpp y solo se distribuyen F16 y Q8_0 para preservar la fidelidad del OCR arabe, omitiendo deliberadamente q4_0.

Es relevante ahora porque el soporte de OCR arabe de alta precision en modelos abiertos y ejecutables en CPU es escaso: este checkpoint procesa paginas reales en unos 13-19 segundos en una CPU de 8 nucleos y ocupa entre 826 MB y 1,22 GB en disco, lo que facilita el despliegue en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronParseForConditionalGeneration (VLM de tipo image-text-to-text) |
| Parametros totales | 628.701.296 (631M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (1,22 GB) y Q8_0 (826,2 MB); q4_0 omitido intencionalmente |
| Idiomas soportados | arabe (ar) e ingles (en) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF (convertido con SkyVision.cpp) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura NemotronParseForConditionalGeneration, un VLM de 631M de parametros especializado en parseo de documentos y generacion de Markdown. El checkpoint GGUF es una conversion del modelo base loay/Arabic-OCR-Nemotron-3.5-Parse (original en bfloat16) realizada con el convertidor convert_nemotron_parse.py de SkyVision.cpp, con verificacion automatica de formas de tensor. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni proceso de alineacion (RLHF/DPO).

La innovacion practica del repo es su runtime: nemotron_parse no esta soportado en llama.cpp de linea principal, por lo que se distribuye con SkyVision.cpp (vqa-cli, implementacion sobre ggml puro sin dependencia de llama.cpp). El modelo genera Markdown directamente, con tablas en HTML, usando tokens especiales de control como `</s><s><no_bbox><no_classes><output_markdown><predict_no_text_in_pic>` en modo raw.

## Capacidades

- OCR de documentos arabes con salida estructurada en Markdown.
- Reconocimiento de tablas con salida en HTML `<table>` dentro del Markdown.
- Parseo de layout documental y deteccion de contenido grafico (token predict_no_text_in_pic).
- Procesamiento de imagenes de pagina con resolucion configurable (1024 px en las pruebas del autor).
- Soporte de pares de idiomas arabe e ingles.
- Modo raw para emitir directamente la salida del modelo sin postprocesado.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Digitalizacion de archivos historicos arabes: el modelo genera Markdown con el texto de cada pagina usando un prompt de modo raw y `--max-tokens 4096`, adecuado para paginas densas de archivo gracias a su especializacion en OCR arabe.
- Extraccion de tablas de informes y censos: emite HTML `<table>` directamente en el Markdown, lo que evita una etapa separada de reconstruccion tabular; en el benchmark Misraj-DocOCR obtiene un TEDS de 49,96.
- Pipelines de digitalizacion en CPU sin GPU: con Q8_0 (826 MB) y unos 13,4 s por pagina en 8 nucleos, es viable en servidores modestos o entornos air-gapped.
- Conversión de PDF/escaneos a Markdown para alimentar bases RAG: el formato de salida encaja con chunkers Markdown existentes; KITAB_pdf_to_markdown_reviewed registra 15,53% CER baseer y 89,05% de F1 de multiconjunto de tokens.
- Revision editorial asistida de documentos arabes: el checkpoint fidel(Avance) mantiene 436 y 404 caracteres arabes extraidos en las pruebas de paridad, util para revisar transcripciones existentes.
- Integracion en aplicaciones documentales ligeras: al caber en cualquier maquina con >1,3 GB de RAM/VRAM, puede empotrarse en flujos de facturacion, formularios o expedientes administrativos en arabe.

## Benchmarks y rendimiento

Resultados del modelo base (bfloat16) evaluados con nuqta_score.py sin cambios (tabla publicada por el autor):

| Benchmark | Baseer CER | Plain Exact-Letter CER | chrF | TEDS | MARS | Token-Multiset F1 |
|---|---:|---:|---:|---:|---:|---:|
| Misraj/Misraj-DocOCR (n=400) | 12,80% | 10,56% | 89,78 | 49,96 | 69,87 | 90,15% |
| Misraj/KITAB_pdf_to_markdown_reviewed (n=62) | 15,53% | 11,18% | 87,93 | 55,12 | 71,53 | 89,05% |

Paridad de las cuantizaciones GGUF frente a F16 (2 paginas de Misraj-DocOCR, modo raw, max-tokens 512, 1024 px):

| Cuantizacion | CER medio vs. F16 | CER muestra 0 | CER muestra 1 | Caracteres arabes | Tiempo medio (CPU 8 nucleos) |
|---|---:|---:|---:|---:|---:|
| F16 | 0,00% | 0,00% | 0,00% | 436 + 404 | 19,2 s |
| Q8_0 | 1,92% | 0,87% | 2,97% | 437 + 392 | 13,4 s |

No se dispone de comparativas publicadas con otros modelos de OCR arabe en la informacion disponible.

## Requisitos de hardware

- Disco/RAM: 826,2 MB para Q8_0 y 1,22 GB para F16; no requiere GPU.
- VRAM estimada: alrededor de 1 GB para Q8_0 y 1,3 GB para F16 (mas los buffers de imagen); no disponible cifra oficial.
- GPU recomendadas: no se documentan; el runtime SkyVision.cpp usado en las pruebas se compilo con GGML_CUDA=OFF (solo CPU).
- Caben en cualquier GPU consumer (RTX 3050 6 GB o superior) si se habilita CUDA, aunque no se han publicado pruebas de rendimiento en GPU.
- APIs de despliegue: SkyVision.cpp `vqa-cli` (unico soportado; llama.cpp no soporta nemotron_parse aun). No se confirma compatibilidad con vLLM, Ollama, TGI o llama.cpp.
- Latencia medida: F16 19,2 s por pagina en CPU de 8 nucleos; Q8_0 13,4 s por pagina en la misma CPU (modo raw, 1024 px, max-tokens 512).
- Throughput estimado: aproximadamente 2,5-4,5 paginas por minuto en CPU de 8 nucleos segun cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OCR arabe | Licencia | Runtime |
|---|---|---|---|---|---|
| Arabic-OCR-Nemotron-3.5-Parse-GGUF (este) | 631M | no disponible | Si, especializado (CER baseer 12,80% en DocOCR) | OpenMDW-1.1 | SkyVision.cpp (CPU) |
| Arabic-OCR-Nemotron-3.5-Parse (base bfloat16) | 631M | no disponible | Si, mismos resultados | OpenMDW-1.1 | requiere entorno original de inference |
| Otros VLM abiertos (Nemotron VL, Qwen VL, etc.) | no disponible | no disponible | no disponible | no disponible | llama.cpp/vLLM segun modelo |

No se dispone de datos comparativos publicados con otros modelos de OCR arabe dentro de esta ficha; el unico comparable directo es el checkpoint base sin cuantizar, del que este GGUF es una derivacion cuantizada.

## Limitaciones y advertencias

- Requiere SkyVision.cpp `vqa-cli`; no funciona en llama.cpp de linea principal y no se confirma soporte en vLLM, Ollama ni TGI.
- Solo se distribuyen F16 y Q8_0: no hay versiones mas pequenas (q4_0 omitido), y Q8_0 introduce un 1,92% de CER medio frente a F16.
- Idiomas limitados a arabe e ingles; no se documenta soporte multilingue adicional.
- Los benchmarks del modelo base se publican sobre dos datasets de documentos (n=400 y n=62); la paridad GGUF solo se ha verificado con 2 paginas, por lo que la generalizacion de Q8_0 en documentos densos no esta garantizada.
- El prompt y el modo raw son especificos del modelo; valores de `--max-tokens` por debajo de 4000 pueden truncar paginas archivisticas densas.
- Licencia OpenMDW-1.1: consultar los terminos de licencia para uso comercial y las atribuciones del tokenizer (TOKENIZER_ATTRIBUTION.md).
- Riesgo de alucinacion en OCR no cuantificado en la informacion disponible; el modelo puede omitir o reconstruir texto con baja confianza.
- Convertido y publicado el 29 de diciembre de 2026 con 0 descargas y 0 likes: no hay validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loay/Arabic-OCR-Nemotron-3.5-Parse-GGUF
- Modelo base: https://huggingface.co/loay/Arabic-OCR-Nemotron-3.5-Parse
- Runtime SkyVision.cpp: https://github.com/SkYContact/SkyVision.cpp
- Dependencia ggml: https://github.com/ggml-org/ggml
- Coleccion de modelos: https://huggingface.co/collections/loay/open-vision-layout-and-ocr-models-by-loay
- Dataset de referencia: Misraj/Misraj-DocOCR y Misraj/KITAB_pdf_to_markdown_reviewed (mencionados en la model card)
