# Ahanmhata/Agentx-ocr

## Resumen

OCRia-nano-1.5 es un pipeline de 32 millones de parámetros para el parseo de documentos en CPU, desarrollado por LlamaIndex. El modelo combina un stack de OCR compuesto por un detector y varios reconocedores con LayoutNet, un modelo conjunto de tablas y layout, y se ejecuta dentro de LiteParse, el parser de documentos local de código abierto de LlamaIndex. No es un modelo autónomo con su propio script de inferencia: los ficheros publicados en `Ahanmhata/Agentx-ocr` son los pesos ONNX/LiteParse que consume la librería.

La relevancia de esta versión reside en la mejora de precisión frente a OCRia-nano-1.0: entre 5 y 8 puntos más en texto en ParseBench-2 y OmniParseBench, 6 puntos más en tablas de ParseBench-2 y cerca de 11 puntos más en páginas de matemáticas de arXiv en olmOCR-Bench. Todo ello manteniendo una velocidad superior a 26 páginas por segundo en una máquina de 16 vCPU, sin GPU.

El modelo está etiquetado en Hugging Face con el ID `Ahanmhata/Agentx-ocr`, pero la model card corresponde a OCRia-nano-1.5 de LlamaIndex. El repositorio ocupa 0,1 GB, admite licencia `ocria-nano-license` y soporta múltiples idiomas mediante un enrutador de escrituras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR (detector + enrutador de escrituras + reconocedores) más LayoutNet con backbone HGNetV2-B0 y cabeza de atención axial para tablas y layout |
| Parametros totales | 32 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión por línea/recorte; procesa páginas renderizadas a 768×768 y recortes de texto de 48 px) |
| Tipos de cuantizacion | No disponible en la model card; el formato distribuido es ONNX |
| Idiomas soportados | Multilingüe: reconocedores separados para latino, CJK, derecha-a-izquierda (árabe, hebreo) y un modelo de escrituras mundiales que cubre unos 17 alfabetos adicionales |
| Licencia | `ocria-nano-license` (enlace a LICENSE en el repositorio) |
| Formato de pesos | ONNX (runtime ONNX Runtime; también WebAssembly para navegador y edge) |

## Arquitectura y entrenamiento

El modelo se articula en tres componentes. Primero, un detector de texto que localiza las líneas en la página renderizada. Segundo, un enrutador que clasifica cada línea según su escritura y la envía a uno de cuatro reconocedores (latino, CJK, RTL y escrituras mundiales), que operan sobre recortes de 48 px. Tercero, LayoutNet, que lee un render de 768×768 con backbone HGNetV2-B0 para detectar tablas, clasificar bloques de layout (encabezados, listas, pies de página, etc.) y establecer el orden de lectura; una cabeza de atención axial predice filas, columnas, cabeceras con spanning y celdas multilínea, incluidas rejillas sin bordes.

La model card indica que los reconocedores se reentrenaron con una mezcla multilingüe más amplia, pero no detalla el volumen de tokens, la composición del dataset ni si se aplicó RLHF o DPO, que son técnicas pensadas para modelos generativos de lenguaje y no constan en esta ficha. No hay innovaciones del tipo decodificación especulativa mencionadas.

## Capacidades

- Detección de texto en escaneos degradados, formularios manchados y cartas manuscritas.
- Reconocimiento OCR multilingüe con enrutamiento por escritura (latino, CJK, árabe, hebreo y ~17 alfabetos adicionales).
- Extracción y reconstrucción de tablas, incluyendo cabeceras con spanning, celdas multilínea y rejillas sin bordes.
- Clasificación de bloques de layout (encabezados, párrafos, listas, pies de página) y establecimiento del orden de lectura en documentos multicolumna.
- Salida en Markdown o JSON con bounding boxes.
- Ejecución en CPU pura, con soporte para CLI, Python, Node.js en Linux/macOS/Windows y navegador/edge vía WebAssembly.
- No dispone de tool calling, razonamiento multi-paso ni modo thinking: es un modelo de percepción, no un LLM generativo.

## Casos de uso

- Digitalización masiva de archivos escaneados: el modelo procesa más de 26 páginas por segundo en CPU, lo que permite pipelines de ingesta de miles de PDFs sin depender de GPU.
- Extracción estructurada de formularios: LayoutNet reconstruye tablas con cabeceras en varios niveles y celdas multilínea, lo que resulta adecuado para formularios de seguros o declaraciones con múltiples tablas por página.
- Procesado de documentos multicolumna: la asignación de orden de lectura en bloques etiquetados permite convertir guías, artículos y boletines en Markdown legible.
- Integración en aplicaciones de escritorio o servidor CLI: LiteParse permite llamar a `lit parse scan.pdf --format markdown` localmente sin infraestructura cloud ni costes de API.
- Ejecución en el navegador o en el borde: mediante WebAssembly es posible ofrecer parseo de PDF local en cliente, sin enviar documentos a un servidor.
- Corpus multilingüe: la combinación de reconocedores latino, CJK, RTL y de escrituras mundiales sirve para lotes mixtos de documentos internacionales.
- Evaluación con benchmarks propios: el proyecto se acompaña de ParseBench y OmniParseBench, lo que permite reproducir la evaluación del pipeline en el mismo entorno.

## Benchmarks y rendimiento

| Benchmark | OCRia-nano-1.5 | Referencia |
|---|---|---|
| ParseBench-2 (global) | 63,1 | OCRia-nano-1.0 con LiteParse en CPU (comparativa en la model card; valores concretos de la versión anterior no visibles) |
| OmniParseBench | 78,3 | Ídem |
| Tablas en ParseBench-2 | +6 puntos frente a 1.0 | Ídem |
| Páginas de matemáticas arXiv (olmOCR-Bench) | +~11 puntos frente a 1.0 | Ídem |
| Texto (ParseBench-2 y OmniParseBench) | +5 a 8 puntos frente a 1.0 | Ídem |

La model card menciona comparaciones gráficas frente a PaddleOCR-VL-1.8 y Granite-Docling-v2-500M ejecutados en GPU, pero los valores exactos de esos modelos no aparecen en texto, solo en las imágenes.

## Requisitos de hardware

- No requiere GPU: el modelo está diseñado para ejecutarse en CPU.
- Velocidad de referencia: más de 26 páginas por segundo en una máquina de 16 vCPU.
- Tamaño de los pesos: aproximadamente 60 MB de modelos ONNX, más ONNX Runtime.
- Despliegue: LiteParse (CLI, Python, Node.js, Rust/cargo), WebAssembly para navegador y edge. No se mencionan vLLM, llama.cpp, Ollama ni TGI porque el modelo no es un LLM generativo.
- Selección de modelos para descargas parciales en WASM: se puede limitar a `scripts: ["latin"]` y desactivar layout para ~7 MB.
- Latencia y throughput por página individual: no disponibles más allá del dato agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Ejecución | Licencia | Referencia |
|---|---|---|---|---|---|
| OCRia-nano-1.5 | Pipeline OCR + layout | 32 M | CPU | ocria-nano-license | Esta ficha |
| OCRia-nano-1.0 | Versión previa del mismo pipeline | No disponible | CPU | ocria-nano-license | Menos precisión: -5 a -8 pts texto, -6 pts tablas, -11 pts arXiv |
| PaddleOCR-VL-1.8 | Pipeline OCR (VL) | No disponible | GPU | No disponible en esta ficha | Comparado gráficamente |
| Granite-Docling-v2-500M | Pipeline OCR (VL) | 500 M | GPU | No disponible en esta ficha | Comparado gráficamente |

## Limitaciones y advertencias

- La model card avisa explícitamente de que estos ficheros no son un modelo autónomo: requieren LiteParse para la inferencia.
- La licencia `ocria-nano-license` no es una licencia estándar; hay que revisar el fichero LICENSE del repositorio antes de uso comercial.
- Los identificadores del repositorio (`Ahanmhata/Agentx-ocr`) y de la model card (`OCRia-nano-1.5` de LlamaIndex) no coinciden, lo que sugiere un espejo o no oficial; conviene validar el origen y el hash SHA-256 de los ficheros.
- Riesgo de errores en tablas sin bordes o layouts muy irregulares: la reconstrucción de rejillas depende de la calidad del render y del backbone.
- En OCR de manuscritos y escaneos muy degradados, los resultados son variables (la model card muestra ejemplos concretos, pero no garantiza robustez universal).
- No soporta razonamiento, agentes ni generación libre: es solo perceptual.
- Algunos valores de benchmarks comparativos aparecen solo en imagen, por lo que no se ha podido extraer cifra exacta de las alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Ahanmhata/Agentx-ocr
- Blog de LlamaIndex: https://www.llamaindex.ai/blog/introducing-ocria-nano-1-5
- Informe técnico (arXiv 2611.38018): https://arxiv.org/abs/2611.38018
- Documentación de LiteParse: https://developers.llamaindex.ai/liteparse/guides/ocria-nano/
- Repositorio LiteParse: https://github.com/run-llama/liteparse
- Repositorio ParseBench: https://github.com/run-llama/ParseBench
- OCRia-1 (modelo de referencia): https://huggingface.co/llamaindex/OCRia-1
