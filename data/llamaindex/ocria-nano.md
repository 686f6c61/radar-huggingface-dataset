# llamaindex/OCRia-nano

## Resumen

OCRia-nano-1.5 es un pipeline de 32 millones de parámetros para el parseo de documentos en CPU, desarrollado por LlamaIndex. No es un modelo único con script de inferencia propio, sino un conjunto de modelos que se ejecuta dentro de LiteParse, el parser de documentos local de código abierto de LlamaIndex. Combina una pila OCR de detector-reconocedor con LayoutNet, un modelo conjunto de tablas y layout, y produce Markdown o JSON con cuadros delimitadores a partir de PDFs, imágenes y documentos de Office.

La propuesta central es la eficiencia: más de 26 páginas por segundo en una máquina de 16 vCPU funcionando exclusivamente en CPU, con unos 60 MB de modelos. Frente a la versión 1.0, mejora entre 5 y 8 puntos en texto en ParseBench-2 y OmniParseBench, 6 puntos en tablas de ParseBench-2 y casi 11 puntos en páginas de matemáticas de arXiv en olmOCR-Bench.

La versión 1.5 incorpora un enrutador que dirige cada línea de texto a uno de cuatro reconocedores (latino, CJK, derecha-a-izquierda y un modelo de escrituras del mundo que cubre unas 17 escrituras adicionales), además de un LayoutNet basado en HGNetV2-B0 que clasifica bloques y reconstruye tablas, incluidas las rejillas sin bordes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de detector-reconocedor OCR + LayoutNet (HGNetV2-B0 con cabeza de atención axial) |
| Parámetros totales | 32 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa páginas renderizadas a 768×768 para layout y recortes de texto de 48 px) |
| Tipos de cuantización | no disponible (se distribuye en ONNX) |
| Idiomas soportados | multilingüe (latino, CJK, árabe, hebreo y unas 17 escrituras adicionales) |
| Licencia | ocria-nano-license (otra, ver LICENSE) |
| Formato de pesos | ONNX |
| Tamaño del repositorio | 0,1 GB (unos 60 MB de modelos) |
| Librería | liteparse |
| Pipeline | image-to-text |

## Arquitectura y entrenamiento

OCRia-nano-1.5 es un pipeline compuesto, no un transformer monolítico. La pila OCR consta de un detector de líneas de texto seguido de un enrutador que clasifica cada línea y la envía a uno de cuatro reconocedores especializados: latino, CJK, derecha-a-izquierda (árabe y hebreo) y un modelo de escrituras del mundo para aproximadamente 17 escrituras más. Los reconocedores leen recortes de texto de 48 px y, según la model card, fueron reentrenados sobre una mezcla de datos multilingüe más amplia.

LayoutNet procesa un render de la página a 768×768 mediante un backbone HGNetV2-B0. Detecta tablas, clasifica bloques de layout (encabezados, listas, pies de figura, cabeceras y pies de página) y establece el orden de lectura. Una cabeza de atención axial predice para cada tabla las filas, columnas, cabeceras con spanning y celdas multilínea, incluidas las rejillas sin bordes. El pipeline completo fusiona el texto OCR con la capa de texto del PDF antes de ejecutar LayoutNet. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- OCR de documentos escaneados, incluidas digitalizaciones degradadas, formularios manchados y cartas manuscritas.
- Detección y reconstrucción de estructura de tablas: filas, columnas, cabeceras con spanning multinivel y celdas multilínea, incluidas tablas sin bordes.
- Análisis de layout: clasificación de bloques (encabezados, párrafos, listas, pies de figura, cabeceras y pies de página) y orden de lectura en documentos multicolumna.
- Parseo multilingüe mediante enrutado por escritura (latino, CJK, árabe, hebreo y otras escrituras).
- Salida en Markdown o JSON con cuadros delimitadores.
- Entrada de PDFs, imágenes y documentos de Office.
- Ejecución en CPU, además de en navegador y edge runtimes vía WebAssembly.
- Fusión de la capa de texto del PDF con el resultado OCR.
- No dispone de tool calling, capacidades de agente ni modo de razonamiento: es un modelo de parseo de documentos, no un LLM conversacional.

## Casos de uso

- Digitalización masiva de archivos escaneados: el pipeline procesa más de 26 páginas por segundo en 16 vCPU sin GPU, lo que permite convertir fondos documentales completos en Markdown indexable en horas en lugar de días.
- Extracción de tablas financieras: LayoutNet reconstruye filas, columnas y cabeceras con spanning, incluidos formularios de gastos con varias tablas por página (la model card cita una puntuación de tabla de 0,99 en una página de ParseBench-2).
- Ingesta para RAG sobre documentos corporativos: la salida en Markdown con orden de lectura correcto alimenta pipelines de recuperación sin necesidad de limpieza manual de layout.
- Procesamiento en el navegador o en el edge: mediante WebAssembly se puede parsear un PDF en el cliente, con opción de descargar solo unos 7 MB de modelos (escritura latina sin layout), lo que evita enviar documentos sensibles a un servidor.
- Procesamiento de documentos multilingües: el enrutador por escritura permite tratar expedientes con secciones en latino, CJK y árabe sin cambiar de herramienta.
- Extracción de datos de formularios y manuscritos: la detección de texto funciona sobre escaneos degradados y cartas manuscritas, útil en administración pública y seguros.
- Automatización en CI/CD de pipelines documentales: al ser una CLI (`lit parse`) con verificación sha256 de los modelos, se puede integrar en flujos automatizados de conversión y validación.

## Benchmarks y rendimiento

| Benchmark | OCRia-nano-1.5 | Notas |
|---|---|---|
| ParseBench-2 | 63,1 | Frente a 1.0: +5 a +8 puntos en texto, +6 en tablas |
| OmniParseBench | 78,3 | +5 a +8 puntos en texto frente a 1.0 |
| olmOCR-Bench (arXiv math) | no disponible (mejora de ~11 puntos frente a 1.0) | |
| Velocidad | >26 páginas/s en 16 vCPU, solo CPU | |

La model card compara con PaddleOCR-VL-1.8 y Granite-Docling-v2-500M ejecutados en GPU. No se han publicado en la información disponible los valores numéricos de esos competidores ni resultados de benchmarks generales tipo MMLU o HumanEval, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM: no requiere GPU; el pipeline está diseñado para CPU.
- Modelos: unos 60 MB en total (aproximadamente 7 MB si se limita a escritura latina sin layout).
- CPU: la cifra de referencia es más de 26 páginas por segundo en una máquina de 16 vCPU.
- GPU: no necesaria; no se documentan requisitos de GPU.
- Cabe en cualquier equipo de consumo, incluido un portátil o un navegador.
- Despliegue: CLI de LiteParse (`pip install liteparse`, `npm i -g @llamaindex/liteparse` o `cargo install liteparse`), Python, Node.js, WebAssembly para navegador y edge, con ONNX Runtime.
- Latencia y throughput: más de 26 páginas por segundo en 16 vCPU; no se detallan cifras para otros tamaños de máquina.

## Comparativa con modelos similares

| Modelo | Parámetros | Ejecución | Licencia | Disponibilidad |
|---|---|---|---|---|
| OCRia-nano-1.5 | 32 M | CPU (ONNX, WASM) | ocria-nano-license | Hugging Face, LiteParse |
| OCRia-nano-1.0 | no disponible | CPU | ocria-nano-license | Hugging Face, LiteParse |
| PaddleOCR-VL-1.8 | no disponible | GPU | no disponible | no disponible |
| Granite-Docling-v2-500M | 500 M | GPU | no disponible | no disponible |

La model card sitúa a OCRia-nano-1.5 frente a PaddleOCR-VL-1.8 y Granite-Docling-v2-500M en los mismos benchmarks, pero ejecutando estos últimos en GPU y OCRia-nano en CPU. No se han publicado en la información disponible los valores numéricos de los competidores ni sus condiciones de licencia.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere LiteParse para renderizar la página, ejecutar el detector, el enrutador y los reconocedores, y generar la salida. No tiene script de inferencia propio.
- La licencia `ocria-nano-license` es de tipo "other"; hay que revisar el archivo LICENSE antes de cualquier uso comercial.
- Al ser un pipeline OCR, los errores de reconocimiento en escaneos muy degradados o manuscritos pueden propagarse a la salida sin aviso.
- La cobertura de escrituras, aunque amplia, no es universal: el modelo de escrituras del mundo cubre aproximadamente 17 escrituras adicionales a las cuatro categorías del enrutador.
- Riesgo de alucinación estructural: LayoutNet puede asignar orden de lectura o estructura de tabla incorrectos en layouts atípicos.
- No se han publicado en la información disponible datos sobre sesgos, número de tokens de entrenamiento ni composición del dataset.
- La versión 1.5 requiere LiteParse 2.23 o posterior; tras actualizar desde 1.0 hay que volver a ejecutar `lit models pull ocria-nano`.

## Enlaces

- Hugging Face: https://huggingface.co/llamaindex/OCRia-nano
- Blog post: https://www.llamaindex.ai/blog/introducing-ocria-nano-1-5
- Informe técnico: https://arxiv.org/abs/2611.38018
- Documentación: https://developers.llamaindex.ai/liteparse/guides/ocria-nano/
- Repositorio LiteParse: https://github.com/run-llama/liteparse
- Modelo OCRia-1: https://huggingface.co/llamaindex/OCRia-1
- ParseBench: https://github.com/run-llama/ParseBench
- LlamaIndex: https://www.llamaindex.ai
