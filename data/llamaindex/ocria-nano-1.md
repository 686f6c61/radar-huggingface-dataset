# llamaindex/OCRia-nano-1

## Resumen

OCRia-nano-1.5 es una pipeline de 32 millones de parámetros para el parseo de documentos en CPU, desarrollada por LlamaIndex. No se trata de un modelo único con script de inferencia propio, sino de un conjunto de archivos (detector, enrutador, reconocedores y LayoutNet) que se ejecutan dentro de LiteParse, el parser de documentos local y de código abierto de LlamaIndex. Su función es convertir PDFs, imágenes y documentos de Office escaneados en Markdown o JSON con coordenadas de bounding box, incluyendo reconstrucción de tablas y orden de lectura.

El sistema combina un stack OCR de detector-reconocedor con LayoutNet, un modelo conjunto de tablas y layout. Un enrutador envía cada línea de texto a uno de cuatro reconocedores (latino, CJK, derecha-a-izquierda y un modelo de escrituras del mundo que cubre unas 17 escrituras adicionales). Los reconocedores leen recortes de texto de 48 px y fueron reentrenados sobre una mezcla multilingüe más amplia que la versión 1.0.

La relevancia de esta versión está en su relación precisión-velocidad: alcanza 63,1 en ParseBench-2 y 78,3 en OmniParseBench, con más de 26 páginas por segundo en una máquina de 16 vCPU usando solo CPU, y funciona en CLI, Python, Node.js, navegador y runtimes de edge mediante WebAssembly. Compite directamente con soluciones que requieren GPU, como PaddleOCR-VL-1.8 o Granite-Docling-v2-500M.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline OCR detector-reconocedor + LayoutNet (HGNetV2-B0 con cabeza de atención axial) + enrutador de escrituras; runtime ONNX |
| Parámetros totales | 32 millones (pipeline completo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa página a página, no secuencia de tokens) |
| Tipos de cuantización | No disponible (pesos ONNX listos para CPU; LiteParse permite seleccionar subconjuntos de modelos) |
| Idiomas soportados | Multilingüe: latino, CJK, derecha-a-izquierda (árabe, hebreo) y unas 17 escrituras adicionales vía modelo de escrituras del mundo |
| Licencia | ocria-nano-license (licencia propia, categoría "other") |
| Formato de pesos | ONNX (runtime ONNX Runtime; también WebAssembly) |

## Arquitectura y entrenamiento

La arquitectura es una pipeline modular, no un transformer generativo único. Un detector localiza líneas de texto; un enrutador clasifica cada línea por escritura y la dirige a uno de cuatro reconocedores especializados que operan sobre recortes de 48 px. En paralelo, LayoutNet procesa un render de 768×768 de la página a través de un backbone HGNetV2-B0 para detectar tablas, clasificar bloques de layout (encabezados, listas, pies de figura, cabeceras y pies de página) y establecer el orden de lectura. Una cabeza de atención axial predice filas, columnas, cabeceras con spanning y celdas multilínea de cada tabla, incluidas cuadrículas sin bordes.

LiteParse orquesta el flujo completo: renderiza la página, ejecuta detector, enrutador y reconocedores, fusiona el texto OCR con la capa de texto del PDF, ejecuta LayoutNet y escribe Markdown o JSON con bounding boxes. Los reconocedores de la versión 1.5 se reentrenaron sobre una mezcla de datos multilingüe más amplia. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- OCR de texto impreso y manuscrito sobre escaneos degradados, formularios manchados y cartas manuscritas.
- Parseo de PDFs, imágenes y documentos de Office a Markdown o JSON con bounding boxes.
- Reconstrucción de estructura de tablas: filas, columnas, cabeceras con spanning multinivel, celdas multilínea y cuadrículas sin bordes.
- Clasificación de layout y orden de lectura en documentos multicolumna (encabezados, párrafos, listas, cabeceras y pies de página).
- Fusión de la capa de texto del PDF con el texto OCR para mejorar la fidelidad.
- Soporte multilingüe con enrutamiento por escritura: latino, CJK, árabe, hebreo y unas 17 escrituras adicionales.
- Ejecución en CPU, navegador y edge mediante WebAssembly.
- Control selectivo de descarga de modelos (por ejemplo, solo escritura latina sin layout, unos 7 MB).

## Casos de uso

- Digitalización de archivos escaneados: LiteParse con OCRia-nano-1.5 convierte lotes de PDFs e imágenes en Markdown estructurado sin GPU, adecuado para pipelines de ingesta documental a gran escala a más de 26 páginas por segundo en 16 vCPU.
- Extracción de tablas financieras y administrativas: la cabeza de atención axial reconstruye formularios con cabeceras multinivel y celdas combinadas, útil para digitalizar balances, formularios de gastos o inventarios manteniendo la estructura de la cuadrícula.
- Procesamiento de documentos multicolumna: LayoutNet asigna orden de lectura a bloques en guías, artículos académicos o periódicos, lo que permite generar Markdown coherente a partir de maquetaciones complejas.
- Ingesta para RAG: la salida Markdown con bounding boxes se integra directamente en pipelines de recuperación aumentada, preservando la estructura de tablas y secciones para mejorar la calidad de los fragmentos indexados.
- Despliegue en edge y navegador: la variante WebAssembly permite parsear documentos en el cliente o en dispositivos sin servidor, reduciendo costes de infraestructura y manteniendo los datos en local.
- Digitalización multilingüe: el enrutador por escritura permite procesar documentos en árabe, hebreo, CJK y otras escrituras con el reconocedor adecuado, útil para organismos con fondos documentales heterogéneos.
- Automatización de back office: integración vía CLI, Python o Node.js en flujos de contabilidad, seguros o administración pública para extraer datos de formularios escaneados sin depender de servicios en la nube.

## Benchmarks y rendimiento

| Benchmark | OCRia-nano-1.5 | Referencia |
|---|---|---|
| ParseBench-2 (global) | 63,1 | OCRia-nano-1.0: 5-8 puntos menos en texto; 6 puntos menos en tablas |
| OmniParseBench | 78,3 | OCRia-nano-1.0: 5-8 puntos menos en texto |
| olmOCR-Bench (páginas de matemáticas arXiv) | No disponible (cifra absoluta) | Casi 11 puntos más que OCRia-nano-1.0 |
| Velocidad | >26 páginas/s en 16 vCPU, solo CPU | PaddleOCR-VL-1.8 y Granite-Docling-v2-500M requieren GPU |

No se han publicado en la información disponible los resultados numéricos completos de olmOCR-Bench ni comparativas detalladas por categoría frente a PaddleOCR-VL-1.8 y Granite-Docling-v2-500M más allá de la figura del blog.

## Requisitos de hardware

- Inferencia en CPU: el diseño está optimizado para CPU; no requiere GPU. Más de 26 páginas por segundo en una máquina de 16 vCPU.
- Memoria: el conjunto completo de modelos ocupa unos 60 MB, más ONNX Runtime; cabe holgadamente en cualquier equipo.
- GPU: no necesaria; no se documentan requisitos de VRAM porque el runtime es ONNX en CPU.
- GPU de consumo: irrelevante para este modelo; funciona en hardware sin GPU dedicada.
- Despliegue: LiteParse en CLI (`pip install liteparse`, `npm i -g @llamaindex/liteparse`, `cargo install liteparse`), Python, Node.js, navegador y edge vía `@llamaindex/liteparse-wasm`, con ONNX Runtime como motor.
- Latencia y throughput: más de 26 páginas por segundo en 16 vCPU; se puede reducir la descarga a unos 7 MB limitando a escritura latina y desactivando layout.
- Almacenamiento: repositorio de 0,1 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Hardware |
|---|---|---|---|---|---|
| OCRia-nano-1.5 | 32 M | No aplica (por página) | 63,1 ParseBench-2; 78,3 OmniParseBench | ocria-nano-license | CPU, WASM |
| PaddleOCR-VL-1.8 | No disponible | No disponible | Comparado en figura del blog; requiere GPU | No disponible | GPU |
| Granite-Docling-v2-500M | 500 M | No disponible | Comparado en figura del blog; requiere GPU | No disponible | GPU |
| OCRia-nano-1.0 | 32 M (versión previa) | No aplica | 5-8 puntos menos en texto; 6 menos en tablas; ~11 menos en matemáticas arXiv | ocria-nano-license | CPU |

## Limitaciones y advertencias

- No es un modelo autónomo: los archivos deben usarse a través de LiteParse, que orquesta renderizado, detección, enrutamiento, reconocimiento y layout.
- La licencia `ocria-nano-license` es una licencia propia (categoría "other"); es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial.
- El rendimiento publicado se basa en benchmarks propios (ParseBench-2, OmniParseBench) y en una figura comparativa del blog; no se dispone de resultados independientes detallados.
- El modelo procesa páginas individualmente; no mantiene contexto entre páginas ni razona sobre el documento completo.
- La cobertura de escrituras, aunque amplia (latino, CJK, RTL y unas 17 adicionales), no está cuantificada por idioma en la información disponible.
- Riesgo de errores en escaneos muy degradados, manuscritos complejos o tablas con estructuras irregulares no representadas en el entrenamiento; no se documentan tasas de error por categoría.
- No se dispone de información sobre sesgos, composición del dataset de entrenamiento ni evaluaciones de robustez frente a documentos adversarios.
- Requiere LiteParse 2.23 o posterior; tras actualizar desde OCRia-nano-1.0 es necesario volver a ejecutar `lit models pull ocria-nano`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llamaindex/OCRia-nano-1
- Blog post: https://www.llamaindex.ai/blog/introducing-ocria-nano-1-5
- Informe técnico (arXiv): https://arxiv.org/abs/2611.38018
- Documentación de LiteParse: https://developers.llamaindex.ai/liteparse/guides/ocria-nano/
- Repositorio LiteParse: https://github.com/run-llama/liteparse
- OCRia-1 (modelo mayor): https://huggingface.co/llamaindex/OCRia-1
- ParseBench: https://github.com/run-llama/ParseBench
- Sitio de LlamaIndex: https://www.llamaindex.ai
