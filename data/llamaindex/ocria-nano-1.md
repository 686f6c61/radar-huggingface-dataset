# llamaindex/OCRia-nano-1

## Resumen

OCRia-nano-1.5 es un pipeline de modelos de 32 millones de parametros desarrollado por LlamaIndex para el parseo de documentos en CPU. Combina una pila OCR de detector y reconocedor con LayoutNet, un modelo conjunto de tablas y layout, y se ejecuta dentro de LiteParse, el parser de documentos local de codigo abierto de LlamaIndex. No es un modelo autonomo con script de inferencia propio: son los ficheros que LiteParse ejecuta para renderizar la pagina, ejecutar detector, router y reconocedores, fusionar el texto OCR con la capa de texto del PDF, ejecutar LayoutNet y escribir Markdown o JSON con bounding boxes.

El modelo destaca por su eficiencia: mas de 26 paginas por segundo en una maquina de 16 vCPU, solo en CPU, con un total de unos 60 MB de modelos. Su relevancia actual radica en que ofrece parseo de documentos de calidad competitiva sin necesidad de GPU, lo que lo hace adecuado para despliegues en entornos con recursos limitados, navegador y edge runtimes via WebAssembly. La version 1.5 mejora entre 5 y 8 puntos en texto respecto a OCRia-nano-1.0 en ParseBench-2 y OmniParseBench, 6 puntos en tablas de ParseBench-2 y casi 11 puntos en paginas de matematicas arXiv en olmOCR-Bench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR: detector + router + reconocedores (Latin, CJK, RTL, world-script) + LayoutNet con backbone HGNetV2-B0 y cabeza de atencion axial |
| Parametros totales | 32M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa render de pagina 768x768 y crops de texto de 48 px) |
| Tipos de cuantizacion | no disponible (distribucion en ONNX, ~60 MB de modelos) |
| Idiomas soportados | multilingue: Latin, CJK, derecha-a-izquierda (arabe, hebreo) y un modelo world-script para unos 17 scripts adicionales |
| Licencia | ocria-nano-license (licencia "other") |
| Formato de pesos | ONNX (ejecucion via LiteParse; tambien WebAssembly) |

## Arquitectura y entrenamiento

OCRia-nano-1.5 es un pipeline de vision por computador para documentos, no un transformer generativo de texto. La pila consta de un detector y un router que envia cada linea de texto a uno de cuatro reconocedores especializados (Latin, CJK, derecha-a-izquierda y world-script para unos 17 scripts adicionales), que leen crops de texto de 48 px. LayoutNet procesa un render de 768x768 de la pagina mediante un backbone HGNetV2-B0 para detectar tablas, clasificar bloques de layout (titulos, listas, pies de pagina, cabeceras) y establecer el orden de lectura. Una cabeza de atencion axial predice filas, columnas, cabeceras con spanning y celdas multilinea de cada tabla, incluidas cuadriculas sin bordes.

Los reconocedores fueron reentrenados sobre una mezcla de datos multilingue mas amplia. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se empleo RLHF o DPO. La innovacion tecnica destacable es la ejecucion completa en CPU y en WebAssembly, con soporte para CLI, Python, Node.js en Linux, macOS y Windows, y navegador/edge runtimes.

## Capacidades

- OCR de documentos con deteccion y reconocimiento de texto, incluidos escaneos degradados, formularios manchados y cartas manuscritas.
- Parseo de tablas con reconstruccion de cuadriculas: filas, columnas, cabeceras con spanning, celdas multilinea y cuadriculas sin bordes.
- Clasificacion de layout: titulos, parrafos, listas, pies de pagina y cabeceras, con orden de lectura.
- Soporte multilingue con enrutamiento a reconocedores especificos: Latin, CJK, RTL (arabe, hebreo) y world-script para unos 17 scripts mas.
- Salida en Markdown o JSON con bounding boxes.
- Entrada de PDFs, imagenes y documentos de Office.
- Ejecucion en CPU, navegador y edge runtimes via WebAssembly.
- Control selectivo de descarga de modelos (por ejemplo, solo script latin + layout sin tablas, unos 7 MB).
- No dispone de tool calling, agentes, razonamiento multi-paso ni modo thinking: es un modelo de parseo, no un LLM generativo.

## Casos de uso

- Digitalizacion masiva de archivos escaneados: el modelo procesa mas de 26 paginas por segundo en 16 vCPU, lo que permite convertir lotes de PDFs escaneados a Markdown o JSON con bounding boxes en servidores sin GPU.
- Extraccion de tablas financieras o de seguros: LayoutNet reconstruye cuadriculas con cabeceras multi-nivel y celdas con spanning, adecuado para formularios de gastos, facturas y estados financieros donde la estructura tabular es critica.
- Pipeline RAG sobre documentos corporativos: la salida en Markdown con orden de lectura y layout clasificado alimenta directamente indices de LlamaIndex para recuperacion aumentada, sin necesidad de servicios en la nube.
- Procesamiento en navegador o edge: via WebAssembly, permite parsear documentos localmente en el cliente sin enviar datos sensibles a un servidor, util en aplicaciones con requisitos de privacidad.
- Extraccion de texto de documentos multilingues: el router envia cada linea al reconocedor adecuado, lo que permite procesar documentos que mezclan latin, CJK, arabe o hebreo en una misma pagina.
- Digitalizacion de articulos cientificos con formulas: la version 1.5 mejora casi 11 puntos en paginas de matematicas arXiv en olmOCR-Bench, adecuada para repositorios academicos.
- Automatizacion de entrada de datos en formularios: deteccion de texto en formularios degradados o manchados con salida estructurada en JSON y coordenadas para mapear campos.

## Benchmarks y rendimiento

| Benchmark | OCRia-nano-1.5 | Notas |
|---|---|---|
| ParseBench-2 | 63.1 | Mejora de 5 a 8 puntos en texto respecto a 1.0; +6 puntos en tablas |
| OmniParseBench | 78.3 | Mejora de 5 a 8 puntos en texto respecto a 1.0 |
| olmOCR-Bench (arXiv math) | no disponible (cifra exacta) | Mejora de casi 11 puntos respecto a 1.0 |
| Velocidad | >26 paginas/s en 16 vCPU, solo CPU | — |

La model card menciona comparaciones graficas con PaddleOCR-VL-1.8 y Granite-Docling-v2-500M en GPU, pero no se proporcionan cifras numericas de esos modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB (ejecucion en CPU; los modelos ocupan unos 60 MB en disco).
- GPU recomendadas: no requiere GPU; funciona en CPU exclusivamente.
- Cabe en cualquier equipo: si, incluidos portatiles consumer y navegadores via WebAssembly.
- Opciones de despliegue: LiteParse (CLI, Python, Node.js, Rust via cargo), WebAssembly para navegador y edge runtimes. Requiere ONNX Runtime, descargado por `lit models pull`.
- Latencia y throughput: mas de 26 paginas por segundo en una maquina de 16 vCPU en CPU. Con configuracion reducida (solo latin, sin layout) el modelo descargado baja a unos 7 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCRia-nano-1.5 | 32M | no disponible | OCR + layout + tablas en CPU | ocria-nano-license | Hugging Face, LiteParse |
| OCRia-nano-1.0 | no disponible | no disponible | Version anterior | ocria-nano-license | Hugging Face |
| PaddleOCR-VL-1.8 | no disponible | no disponible | OCR en GPU | no disponible | no disponible |
| Granite-Docling-v2-500M | 500M | no disponible | Parseo de documentos en GPU | no disponible | no disponible |

OCRia-nano-1.5 se posiciona como alternativa de bajo coste computacional frente a modelos de parseo que requieren GPU (PaddleOCR-VL-1.8, Granite-Docling-v2-500M), con la ventaja de ejecucion en CPU y WebAssembly, y con mejoras sustanciales sobre su version anterior 1.0.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere LiteParse para la inferencia; no incluye script de inferencia propio.
- La licencia ocria-nano-license es de tipo "other"; deben revisarse los terminos del fichero LICENSE antes de uso comercial.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion en OCR ni tasas de error por idioma o tipo de documento.
- El rendimiento en scripts distintos de Latin, CJK y RTL depende del modelo world-script, con cobertura de unos 17 scripts; no se detallan cuales.
- La salida depende de la calidad del render de la pagina (768x768 para layout, crops de 48 px para texto), lo que puede afectar a documentos con tipografia muy pequena.
- No soporta tool calling, agentes ni razonamiento multi-paso; su ambito es exclusivamente el parseo de documentos.
- Los benchmarks comparativos con PaddleOCR-VL-1.8 y Granite-Docling-v2-500M se presentan solo en graficas, sin cifras numericas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/llamaindex/OCRia-nano-1
- Blog post: https://www.llamaindex.ai/blog/introducing-ocria-nano-1-5
- Technical report: https://arxiv.org/abs/2611.38018
- Documentacion: https://developers.llamaindex.ai/liteparse/guides/ocria-nano/
- LiteParse (GitHub): https://github.com/run-llama/liteparse
- OCRia-1: https://huggingface.co/llamaindex/OCRia-1
- ParseBench (GitHub): https://github.com/run-llama/ParseBench
- LlamaIndex: https://www.llamaindex.ai/
