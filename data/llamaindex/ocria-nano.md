# llamaindex/OCRia-nano

## Resumen

OCRia-nano-1 es un pipeline de modelos ligeros para el análisis de documentos (document parsing) desarrollado por LlamaIndex. No se trata de un modelo único, sino de un conjunto de redes especializadas —detector de líneas, enrutador de escritura, reconocedores OCR y LayoutNet— que trabajan conjuntamente dentro de LiteParse, el parser de documentos local y de código abierto de la compañía. El conjunto suma 8,1 millones de parámetros y está destilado a partir de OCRia-1, un VLM de documentos de 4.000 millones de parámetros, conservando aproximadamente 1/500 de su tamaño.

El objetivo del modelo es convertir documentos escaneados o nativos digitales en Markdown o JSON estructurado (con tablas, encabezados, listas y cajas delimitadoras) ejecutándose íntegramente en CPU, sin GPU. Alcanza 59,2 puntos en ParseBench-2, por delante de parsers de CPU como Indra (55,1) y Marker (52,5), y mejora la línea base de LiteParse con Tesseract (48,7). Su velocidad es de 27,8 páginas por segundo en 16 vCPU y 426 ms por página en un solo núcleo.

Su relevancia actual radica en que ofrece análisis documental de calidad competitiva en hardware modesto, con despliegue en CLI, Python, Node.js, navegador y entornos edge mediante WebAssembly, y con un tamaño de repositorio de solo 0,1 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos ONNX: detector de líneas (depthwise-separable), enrutador de escritura, cuatro reconocedores CTC y LayoutNet (tablas y layout) |
| Parámetros totales | 8,1M (conjunto del pipeline) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa página a página, no secuencia de texto) |
| Tipos de cuantización | int8 (reconocedor latino); variante u8 para x86 sin VNNI; resto no disponible |
| Idiomas soportados | Multilingüe: latino, CJK, escrituras de derecha a izquierda (árabe, hebreo) y un modelo de escrituras del mundo para unas 17 scripts adicionales |
| Licencia | ocria-nano-1-license (license: other) |
| Formato de pesos | ONNX (det.onnx, router.onnx, rec_latin.onnx, rec_latin.u8.onnx y modelos asociados) |

## Arquitectura y entrenamiento

OCRia-nano-1 es un pipeline modular compuesto por varios modelos ONNX especializados. Un detector de líneas de 0,08M parámetros genera un mapa de segmentación de líneas de texto con convoluciones depthwise-separable. Un enrutador de 0,04M parámetros decide, para cada recorte de línea, qué reconocedor emplear y además detecta líneas invertidas. Los reconocedores usan decodificación CTC: el latino (0,80M parámetros, int8, 791 caracteres), el CJK, el de escrituras de derecha a izquierda y un modelo de escrituras del mundo que cubre unas 17 scripts adicionales. LayoutNet se encarga conjuntamente de la detección de tablas (filas, columnas y celdas de cabecera con expansión) y de la clasificación de bloques de layout (encabezados, listas, pies de figura, cabeceras y pies de página).

El entrenamiento se basa en destilación desde OCRia-1, el VLM de documentos de 4B de LlamaIndex. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es la combinación de un enrutador por línea con reconocedores especializados por script, junto con la fusión del texto OCR con la capa de texto del PDF y la integración de LayoutNet en el mismo pipeline, todo ejecutable en CPU y en WebAssembly.

## Capacidades

- OCR de documentos escaneados y nativos digitales, con renderizado de página a 250 DPI por defecto.
- Conversión a Markdown, texto plano o JSON con cajas delimitadoras y confianza OCR por palabra y línea.
- Detección y reconstrucción de tablas, incluyendo celdas con expansión de columna y fila (colspan y rowspan), exportadas como tablas Markdown o HTML.
- Clasificación de bloques de layout: encabezados, párrafos, listas, figuras, cabeceras y pies de página.
- Enrutamiento automático por script: latino, CJK, derecha a izquierda y escrituras del mundo (unas 17 scripts adicionales).
- Detección automática de idioma y de líneas invertidas.
- Eliminación opcional de cabeceras y pies de página en la salida Markdown.
- Extracción de bloques de layout en JSON con vínculos a sus elementos de texto.
- Ejecución en CPU en CLI, Python, Node.js (Linux, macOS, Windows), navegador y entornos edge vía WebAssembly.
- No es un modelo de chat ni de razonamiento general: no soporta tool calling, agentes ni generación libre de texto.

## Casos de uso

- Digitalización de archivos escaneados: procesar lotes de PDFs de imágenes y obtener Markdown estructurado con tablas y encabezados, aprovechando los 27,8 páginas por segundo en 16 vCPU para grandes volúmenes.
- Ingesta de documentos para RAG: convertir facturas, informes y contratos a Markdown limpio con cajas delimitadoras, de modo que los pipelines de recuperación dispongan de texto y estructura fiables sin depender de servicios en la nube.
- Extracción de tablas financieras: usar LayoutNet para reconstruir tablas con celdas expandidas y exportarlas como HTML o Markdown, útil en informes trimestrales y estados contables.
- Procesamiento en el navegador: integrar el parser vía WebAssembly en una aplicación web para que el usuario suba un PDF y vea el resultado sin que el documento salga de su equipo, con un subconjunto de modelos de solo 1,5 MB si se limita a latino y sin layout.
- Despliegue en entornos edge o air-gapped: ejecutar LiteParse con OCRia-nano en servidores sin GPU o en dispositivos con recursos limitados, descargando los modelos una sola vez (60-75 MB con ONNX Runtime) y verificando su sha256.
- Análisis de documentos multilingües: procesar documentos con mezcla de latino, CJK y árabe gracias al enrutador por línea, sin configurar manualmente el idioma.
- Automatización de back-office: extraer texto y estructura de albaranes, pólizas o expedientes en un pipeline de CI/CD o un servicio interno, sustituyendo a Tesseract con el doble de velocidad y mayor precisión.

## Benchmarks y rendimiento

| Benchmark / métrica | OCRia-nano-1 | Indra | Marker | LiteParse + Tesseract |
|---|---|---|---|---|
| ParseBench-2 (precisión) | 59,2 | 55,1 | 52,5 | 48,7 |
| Rendimiento (16 vCPU) | 27,8 páginas/s | no disponible | no disponible | no disponible |
| Latencia (1 núcleo) | 426 ms/página | no disponible | no disponible | no disponible |

No se han publicado en la información disponible resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- Inferencia en CPU; no requiere GPU.
- VRAM estimada: no aplica (0 GB de VRAM).
- Modelos y ONNX Runtime: 60-75 MB de descarga total; subconjunto mínimo de 1,5 MB (solo latino, sin layout) para WebAssembly.
- Hardware recomendado: 16 vCPU para alcanzar 27,8 páginas/s; un solo núcleo basta para 426 ms por página.
- Cabe en cualquier equipo consumer, incluidos portátiles modestos y navegadores.
- Despliegue mediante LiteParse: CLI (`lit`), Python (`pip install liteparse`), Node.js (`@llamaindex/liteparse`) y WebAssembly (`@llamaindex/liteparse-wasm`).
- Latencia y throughput: 426 ms por página en un núcleo y 27,8 páginas/s en 16 vCPU, el doble de rápido que LiteParse con Tesseract.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ParseBench-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCRia-nano-1 | 8,1M | No aplica (por página) | 59,2 | ocria-nano-1-license | Hugging Face, LiteParse |
| OCRia-1 | 4B | No disponible | No disponible | No disponible | Hugging Face (llamaindex/OCRia-1) |
| Indra | No disponible | No disponible | 55,1 | No disponible | No disponible |
| Marker | No disponible | No disponible | 52,5 | No disponible | No disponible |
| LiteParse + Tesseract | No disponible (Tesseract) | No aplica | 48,7 | No disponible | LiteParse |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere LiteParse para renderizar páginas, ejecutar el detector, el enrutador y los reconocedores, fusionar el texto OCR con la capa del PDF y escribir la salida.
- No dispone de script de inferencia propio ni de API de chat; no sirve para generación de texto, razonamiento o tool calling.
- La precisión en ParseBench-2 es de 59,2 sobre 100, lo que implica errores residuales en documentos complejos, tablas densas o escaneos de baja calidad.
- El rendimiento depende de la calidad del escaneo y del DPI configurado (250 DPI por defecto).
- La licencia ocria-nano-1-license es de tipo "other"; deben revisarse sus términos antes de un uso comercial.
- La cobertura de escrituras del mundo es de aproximadamente 17 scripts adicionales; no se garantiza cobertura de todas las lenguas.
- No se detallan en la información disponible los sesgos del modelo ni el riesgo de alucinación en la reconstrucción de tablas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llamaindex/OCRia-nano
- Informe técnico: https://arxiv.org/abs/2611.38018
- Blog de presentación: https://www.llamaindex.ai/blog/introducing-ocria-nano-1
- Documentación: https://developers.llamaindex.ai/liteparse/guides/ocria-nano/
- Repositorio LiteParse: https://github.com/run-llama/liteparse
- Modelo OCRia-1: https://huggingface.co/llamaindex/OCRia-1
- Repositorio ParseBench: https://github.com/run-llama/ParseBench
- Sitio de LlamaIndex: https://www.llamaindex.ai
