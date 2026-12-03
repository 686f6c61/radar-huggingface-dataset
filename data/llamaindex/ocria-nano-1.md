# llamaindex/OCRia-nano-1

## Resumen

OCRia-nano-1 es un pipeline de modelos para el parseo de documentos en CPU desarrollado por LlamaIndex. No se trata de un modelo generativo al uso, sino de un conjunto de modelos ONNX especializados (detector de lineas, router de escritura, reconocedores CTC y LayoutNet) que trabajan conjuntamente dentro de LiteParse, el parser de documentos local y open source de LlamaIndex. Con 8,1 millones de parametros en total, es una destilacion de OCRia-1, el VLM de documentos de 4B de LlamaIndex, con 1/500 de sus parametros.

El modelo resuelve el problema del OCR y la extraccion de estructura (tablas, encabezados, listas, bloques de layout) en documentos escaneados y nativos digitales, ejecutandose integramente en CPU y tambien en navegador y edge runtimes mediante WebAssembly. Obtiene 59,2 en ParseBench-2, por delante de otros parsers de CPU como Indra (55,1) y Marker (52,5), y procesa 27,8 paginas por segundo en 16 vCPU.

Es relevante ahora porque demuestra que un pipeline destilado de un VLM grande puede superar a los OCR clasicos (Tesseract) en precision y velocidad manteniendo un consumo minimo de recursos (60-75 MB de modelos y runtime), lo que lo hace viable en entornos sin GPU, en el navegador y en despliegues edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multi-modelo ONNX: detector de lineas (depthwise-separable), router de escritura, reconocedores CTC (Latin, CJK, RTL, world-script) y LayoutNet (tablas y layout) |
| Parametros totales | 8,1M (suma del pipeline: detector 0,08M, router 0,04M, reconocedor Latin 0,80M, world-script 0,98M, mas reconocedores CJK/RTL y LayoutNet) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa pagina a pagina, no secuencia de texto) |
| Tipos de cuantizacion | Reconocedor Latin en int8; resto de modelos en ONNX (cuantizacion especifica no detallada) |
| Idiomas soportados | Multilingue: Latin, CJK, RTL (arabe, hebreo) y un modelo world-script para unos 17 scripts adicionales |
| Licencia | ocria-nano-1-license (licencia propia, categoria "other") |
| Formato de pesos | ONNX (`.onnx`) |

## Arquitectura y entrenamiento

OCRia-nano-1 es un pipeline de varios modelos pequenos que colaboran, no un transformer generativo unico. El detector de lineas (`det.onnx`, 0,08M) produce un mapa de segmentacion de lineas de texto con convoluciones depthwise-separable. El router (`router.onnx`, 0,04M) decide, para cada recorte de linea, que reconocedor usar y detecta lineas invertidas. Hay cuatro reconocedores CTC: Latin (`rec_latin.onnx`, 0,80M, int8, 791 caracteres), world-script (`rec_world.onnx`, 0,98M, unos 17 scripts), CJK y RTL (arabe y hebreo). LayoutNet es un modelo conjunto de tablas y layout que detecta tablas (filas, columnas, celdas de cabecera con spanning) y clasifica bloques de layout (encabezados, listas, pies de figura, cabeceras y pies de pagina).

Los modelos se destilan de OCRia-1, el VLM de documentos de 4B de LlamaIndex, reduciendo el tamano en un factor de 500. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El pipeline se integra en LiteParse, que renderiza la pagina (250 DPI por defecto), ejecuta detector, router y reconocedores, fusiona el texto OCR con la capa de texto del PDF, ejecuta LayoutNet y escribe Markdown o JSON con bounding boxes. La innovacion principal es la destilacion de un VLM grande a un pipeline ONNX de 8,1M de parametros ejecutable en CPU y WASM.

## Capacidades

- OCR de documentos escaneados e imagenes con deteccion de lineas de texto y bounding boxes.
- Enrutado automatico por escritura: Latin, CJK, RTL (arabe, hebreo) y world-script (unos 17 scripts).
- Deteccion de lineas invertidas (upside-down).
- Extraccion de tablas a Markdown o HTML, incluyendo `colspan` y `rowspan` para celdas con spanning.
- Clasificacion de layout: encabezados, listas, parrafos, figuras, pies de figura, cabeceras y pies de pagina.
- Fusion de la capa de texto del PDF con el resultado OCR.
- Salida en Markdown, texto plano o JSON con bounding boxes, confianza OCR y bloques de layout.
- Eliminacion por defecto de cabeceras y pies de pagina en la salida Markdown.
- Ejecucion en CPU, en CLI, Python, Node.js (Linux, macOS, Windows) y en navegador/edge via WebAssembly.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de image-to-text especializado en parsing.

## Casos de uso

- Digitalizacion de archivos escaneados: el pipeline convierte PDFs escaneados en Markdown estructurado con tablas y encabezados, ejecutandose en CPU sin GPU, lo que permite procesar lotes grandes en servidores convencionales.
- Ingesta de documentos para RAG: la salida Markdown con estructura preservada (encabezados, listas, tablas) alimenta pipelines de retrieval sin necesidad de post-procesado manual del layout.
- Extraccion de tablas financieras o tecnicas: LayoutNet detecta filas, columnas y celdas de cabecera con spanning, generando tablas HTML o Markdown listas para analisis posterior.
- Procesamiento en el navegador: mediante WebAssembly, se puede parsear un PDF localmente en el cliente sin enviar el documento a un servidor, util para aplicaciones con requisitos de privacidad.
- Despliegue en edge runtimes: el modelo cabe en 60-75 MB (modelos + ONNX Runtime) y corre en entornos edge, permitiendo parsing de documentos en dispositivos con recursos limitados.
- Automatizacion de facturas y formularios: la deteccion de lineas y la salida JSON con bounding boxes y confianza OCR permiten localizar y extraer campos concretos en documentos estructurados.
- Procesamiento multilingue de documentos: el router selecciona el reconocedor adecuado por linea, lo que permite manejar documentos con mezcla de scripts (Latin, CJK, arabe, hebreo) en un mismo flujo.

## Benchmarks y rendimiento

| Benchmark / metrica | OCRia-nano-1 | Indra | Marker | LiteParse con Tesseract |
|---|---|---|---|---|
| ParseBench-2 (precision) | 59,2 | 55,1 | 52,5 | 48,7 |
| Throughput (16 vCPU) | 27,8 pag/s | no disponible | no disponible | no disponible |
| Latencia (1 core) | 426 ms/pagina | no disponible | no disponible | no disponible |

La model card indica que es el doble de rapido que LiteParse con Tesseract, pero no proporciona cifras concretas de throughput para esa comparacion.

## Requisitos de hardware

- VRAM: no aplica; el pipeline esta disenado para ejecutarse en CPU. No requiere GPU.
- Memoria: los modelos y ONNX Runtime ocupan 60-75 MB en disco.
- GPU recomendadas: no aplica (CPU-only). Puede ejecutarse en cualquier CPU moderna; el throughput medido es de 27,8 paginas/s en 16 vCPU y 426 ms/pagina en un solo nucleo.
- Cabe en cualquier consumer: si, al ser CPU-only y de 8,1M de parametros.
- Opciones de despliegue: LiteParse (CLI, Python via `pip install liteparse`, Node.js via `@llamaindex/liteparse`, Rust via `cargo install liteparse`), navegador y edge via `@llamaindex/liteparse-wasm` (WebAssembly). Usa ONNX Runtime como backend de inferencia.
- Latencia y throughput: 27,8 paginas/s en 16 vCPU; 426 ms/pagina en un nucleo (segun la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | ParseBench-2 | Licencia | Ejecucion |
|---|---|---|---|---|---|
| OCRia-nano-1 | 8,1M | Pipeline ONNX (OCR + layout) | 59,2 | ocria-nano-1-license | CPU, WASM |
| Indra | no disponible | Parser de CPU | 55,1 | no disponible | CPU |
| Marker | no disponible | Parser de CPU | 52,5 | no disponible | CPU |
| LiteParse + Tesseract | no disponible (Tesseract) | OCR clasico | 48,7 | no disponible | CPU |

No se dispone de datos de parametros, contexto ni licencia de Indra, Marker o Tesseract en la informacion proporcionada. OCRia-1 (4B, VLM de documentos del mismo autor) es el modelo del que se destila OCRia-nano-1, pero no se ofrecen sus resultados en ParseBench-2 en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere LiteParse para renderizar la pagina, orquestar el pipeline y generar la salida; no incluye script de inferencia propio.
- Al ser un pipeline de OCR y layout, no realiza razonamiento, generacion libre de texto ni tool calling.
- La precision en ParseBench-2 es 59,2, lo que indica que sigue habiendo errores de parseo en documentos complejos; no es un OCR perfecto.
- La licencia es propia (`ocria-nano-1-license`, categoria "other"); es necesario revisar el archivo LICENSE antes de uso comercial, ya que no es una licencia open source estandar.
- El rendimiento depende del hardware: 426 ms/pagina en un solo nucleo puede ser limitante para grandes volumenes sin paralelizacion.
- La deteccion de scripts cubre Latin, CJK, RTL y unos 17 scripts adicionales, pero no se garantiza cobertura de todos los idiomas del mundo.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede haber errores de reconocimiento y de estructura (tablas mal delimitadas, bloques mal clasificados).
- La cuantizacion solo se detalla como int8 para el reconocedor Latin; el resto de modelos no tiene detalle de cuantizacion en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llamaindex/OCRia-nano-1
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.38018
- Blog post: https://www.llamaindex.ai/blog/introducing-ocria-nano-1
- Documentacion: https://developers.llamaindex.ai/liteparse/guides/ocria-nano/
- Repositorio LiteParse: https://github.com/run-llama/liteparse
- Modelo OCRia-1 (4B): https://huggingface.co/llamaindex/OCRia-1
- ParseBench: https://github.com/run-llama/ParseBench
