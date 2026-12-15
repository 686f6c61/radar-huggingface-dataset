# llamaindex/OCRia-nano

## Resumen

OCRia-nano-1.5 es un pipeline de 32 millones de parámetros para el parseo de documentos en CPU, desarrollado por LlamaIndex. No es un modelo generativo aislado, sino el conjunto de archivos que ejecuta LiteParse, el parser de documentos local y de código abierto de LlamaIndex: combina un stack OCR de detector y reconocedores con LayoutNet, un modelo conjunto de tablas y layout, y produce Markdown o JSON con cajas delimitadoras.

El modelo resuelve un problema concreto: extraer texto, tablas y estructura de layout de PDFs, imágenes y documentos de Office sin GPU, con más de 26 páginas por segundo en una máquina de 16 vCPU. Su relevancia actual radica en que se distribuye como backend OCR por defecto de LiteParse desde la versión 2.23, funciona en CLI, Python, Node.js, navegador y entornos edge mediante WebAssembly, y ocupa unos 60 MB de modelos más ONNX Runtime.

La versión 1.5 mejora sobre la 1.0 en precisión: 63,1 en ParseBench-2 y 78,3 en OmniParseBench, con entre 5 y 8 puntos más en texto, 6 puntos más en tablas de ParseBench-2 y casi 11 puntos más en páginas de matemáticas de arXiv en olmOCR-Bench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR (detector + enrutador + reconocedores) con LayoutNet (backbone HGNetV2-B0 y cabeza de atención axial) |
| Parametros totales | 32M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX) |
| Idiomas soportados | Multilingüe: latino, CJK, derecha-a-izquierda (árabe, hebreo) y un modelo de escrituras del mundo para unas 17 escrituras adicionales |
| Licencia | ocria-nano-license (licencia propia, categoría "other") |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El pipeline se compone de tres piezas. Primero, un stack OCR de detector y reconocedores: un enrutador envía cada línea de texto a uno de cuatro reconocedores (latino, CJK, derecha-a-izquierda y escrituras del mundo), que leen recortes de texto de 48 px. Segundo, LayoutNet, que procesa un render de la página de 768×768 a través de un backbone HGNetV2-B0 para detectar tablas, clasificar bloques de layout (encabezados, listas, pies de figura, cabeceras y pies de página) y fijar el orden de lectura; una cabeza de atención axial predice filas, columnas, cabeceras con celdas combinadas y celdas multilínea, incluidas cuadrículas sin bordes. Tercero, LiteParse orquesta el render de la página, la ejecución del detector, el enrutador y los reconocedores, la fusión del texto OCR con la capa de texto del PDF, la ejecución de LayoutNet y la escritura de Markdown o JSON con cajas delimitadoras.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card indica que los reconocedores se reentrenaron sobre una mezcla de datos multilingüe más amplia que en la versión 1.0. El informe técnico asociado es arXiv:2611.38018.

## Capacidades

- OCR sobre PDFs, imágenes y documentos de Office (la model card se corta en la descripción de entradas).
- Detección de texto en escaneos degradados, formularios manchados y cartas manuscritas.
- Reconstrucción de estructura de tablas: filas, columnas, cabeceras con celdas combinadas, celdas multilínea y cuadrículas sin bordes.
- Clasificación de bloques de layout (encabezados, párrafos, listas, pies de figura, cabeceras y pies de página) y orden de lectura, incluidos documentos multicolumna.
- Salida en Markdown o JSON con cajas delimitadoras.
- Fusión del texto OCR con la capa de texto del PDF.
- Enrutamiento multilingüe por escritura: latino, CJK, árabe/hebreo y unas 17 escrituras adicionales.
- Ejecución en CPU, en CLI, Python, Node.js (Linux, macOS, Windows), navegador y entornos edge vía WebAssembly.
- Control selectivo de descarga de modelos (por ejemplo, solo escritura latina y sin layout, unos 7 MB).
- No es un modelo de chat ni de generación libre: no hay soporte documentado de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Digitalización de archivos escaneados en servidores sin GPU: LiteParse con OCRia-nano procesa más de 26 páginas por segundo en 16 vCPU, lo que permite convertir lotes de PDFs a Markdown en máquinas modestas.
- Extracción de tablas de formularios y facturas: LayoutNet reconstruye cuadrículas con cabeceras combinadas y celdas multilínea, útil para alimentar pipelines de extracción estructurada con JSON y cajas delimitadoras.
- Preparación de contexto para RAG: el parseo a Markdown con orden de lectura correcto en documentos multicolumna mejora la calidad de los fragmentos que se indexan en un sistema de recuperación.
- Procesamiento de documentos multilingües: el enrutador por escritura permite tratar corpus con latino, CJK, árabe y hebreo en el mismo pipeline sin cambiar de herramienta.
- Parseo en el navegador o en edge: mediante WebAssembly se puede extraer texto y layout de PDFs en el cliente, con descargas de modelos de unos 7 MB si solo se necesita escritura latina y sin layout.
- Automatización documental en escritorio: la CLI y los bindings de Python y Node.js permiten integrar el parseo en scripts locales de clasificación y archivo de documentos.
- Recuperación de texto en escaneos de baja calidad: la detección de líneas en formularios manchados y cartas manuscritas es útil en digitalización de archivos históricos o administrativos.

## Benchmarks y rendimiento

| Benchmark | OCRia-nano-1.5 | OCRia-nano-1.0 | Notas |
|---|---|---|---|
| ParseBench-2 | 63,1 | No disponible | Mejora de 5 a 8 puntos en texto y 6 puntos en tablas |
| OmniParseBench | 78,3 | No disponible | Mejora de 5 a 8 puntos en texto |
| olmOCR-Bench (páginas de matemáticas de arXiv) | No disponible | No disponible | Casi 11 puntos más que la 1.0 |

La model card menciona comparaciones con PaddleOCR-VL-1.8 y Granite-Docling-v2-500M en GPU, pero no se proporcionan sus cifras en la información disponible. El rendimiento declarado es de más de 26 páginas por segundo en una máquina de 16 vCPU, solo en CPU.

## Requisitos de hardware

- Inferencia en CPU: es el modo de ejecución previsto; más de 26 páginas por segundo en 16 vCPU.
- VRAM: no aplica en el modo CPU; no se dispone de datos de consumo en GPU.
- GPU recomendadas: no disponible; el modelo está diseñado para CPU y no se documenta uso en GPU.
- Consumer GPU: no aplica; el pipeline no requiere GPU.
- Despliegue: LiteParse en CLI (`pip install liteparse`, `npm i -g @llamaindex/liteparse` o `cargo install liteparse`), Python, Node.js, navegador y edge vía `@llamaindex/liteparse-wasm`. Los modelos se descargan con `lit models pull ocria-nano` (unos 60 MB más ONNX Runtime) y se verifican con sha256.
- Latencia y throughput: más de 26 páginas por segundo en 16 vCPU; no se dispone de latencia por página.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCRia-nano-1.5 | 32M | No disponible | OCR + tablas + layout en CPU | ocria-nano-license | Hugging Face y LiteParse |
| OCRia-nano-1.0 | No disponible | No disponible | OCR + tablas + layout en CPU | ocria-nano-license | Hugging Face y LiteParse |
| OCRia-1 | No disponible | No disponible | Parseo de documentos | No disponible | Hugging Face |
| PaddleOCR-VL-1.8 | No disponible | No disponible | OCR y VL en GPU | No disponible | No disponible |
| Granite-Docling-v2-500M | 500M | No disponible | Parseo de documentos en GPU | No disponible | No disponible |

Los dos últimos se citan en la model card como referencia de comparación en GPU; no se dispone de sus cifras de rendimiento ni de sus condiciones de licencia en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo independiente con script de inferencia propio: los archivos están pensados para ejecutarse dentro de LiteParse; usarlos fuera de ese entorno no está soportado según la model card.
- La licencia es `ocria-nano-license` (categoría "other"), no una licencia open source estándar; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- No se dispone de datos sobre sesgos, tasas de alucinación ni evaluación por idioma o escritura.
- No se documentan límites de longitud de contexto ni de tamaño de página; el rendimiento en documentos muy grandes no está cuantificado.
- El rendimiento declarado (más de 26 páginas por segundo) corresponde a una máquina de 16 vCPU; en hardware más modesto será menor.
- La model card está truncada en la sección de entradas, por lo que no se detallan todos los formatos soportados.
- El modelo no genera texto libre ni razona: es un pipeline de extracción, por lo que no debe usarse para tareas generativas.

## Enlaces

- Hugging Face: https://huggingface.co/llamaindex/OCRia-nano
- Blog post: https://www.llamaindex.ai/blog/introducing-ocria-nano-1-5
- Informe técnico: https://arxiv.org/abs/2611.38018
- Documentación: https://developers.llamaindex.ai/liteparse/guides/ocria-nano/
- LiteParse (GitHub): https://github.com/run-llama/liteparse
- OCRia-1: https://huggingface.co/llamaindex/OCRia-1
- ParseBench (GitHub): https://github.com/run-llama/ParseBench
- LlamaIndex: https://www.llamaindex.ai/
- LlamaParse: https://www.llamaindex.ai/llamaparse
