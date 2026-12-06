# llamaindex/OCRia-nano-1

## Resumen

OCRia-nano-1 es un pipeline de modelos para el parseo de documentos en CPU desarrollado por LlamaIndex. No se trata de un modelo generativo al uso, sino de un conjunto de redes especializadas (detector de lineas, enrutador de escrituras, reconocedores OCR y LayoutNet para tablas y maquetacion) que se ejecutan dentro de LiteParse, el parser de documentos local y open source de LlamaIndex. Con solo 8,1 millones de parametros en total, destila las capacidades de OCRia-1, el VLM de documentos de 4B de LlamaIndex, reduciendo el tamano en un factor de 500.

El modelo resuelve un problema muy concreto: extraer texto, tablas y estructura de maquetacion de PDFs escaneados y nativos digitales escribiendo Markdown o JSON con cajas delimitadoras, sin GPU y sin enviar documentos a servicios externos. Alcanza 59,2 en ParseBench-2, por delante de parsers de CPU como Indra (55,1) y Marker (52,5), y mejora la linea base de LiteParse con Tesseract (48,7). Procesa 27,8 paginas por segundo en 16 vCPU y 426 ms por pagina en un solo nucleo.

Su relevancia actual radica en que ofrece un pipeline OCR multilingue (con enrutado por linea entre escrituras latinas, CJK, RTL y un modelo para unas 17 escrituras mas) que cabe en 60-75 MB junto con ONNX Runtime y funciona en CLI, Python, Node.js, navegador y edge runtimes via WebAssembly.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de redes especializadas: detector de lineas (depthwise-separable), enrutador de escrituras, reconocedores CTC y LayoutNet (tablas y maquetacion) |
| Parametros totales | 8,1M (detector 0,08M; router 0,04M; reconocedor latino 0,80M; resto distribuido entre reconocedores y LayoutNet) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa por pagina, no por secuencia de contexto) |
| Tipos de cuantizacion | int8 (reconocedor latino `rec_latin.onnx`); variante `rec_latin.u8.onnx` para x86 sin VNNI; resto en ONNX |
| Idiomas soportados | Multilingue: latin, CJK, RTL (arabe, hebreo) y un modelo de escrituras del mundo para unas 17 escrituras adicionales |
| Licencia | ocria-nano-1-license (license: other) |
| Formato de pesos | ONNX (`det.onnx`, `router.onnx`, `rec_latin.onnx`, `rec_latin.u8.onnx`, modelos de LayoutNet) |

## Arquitectura y entrenamiento

OCRia-nano-1 no es un transformer generativo, sino un pipeline modular de vision por computador optimizado para CPU. El flujo lo orquesta LiteParse: renderiza la pagina (250 DPI por defecto), ejecuta el detector de lineas, el enrutador de escrituras que asigna un reconocedor a cada recorte de linea (y detecta lineas invertidas), aplica el reconocedor correspondiente, fusiona el texto OCR con la capa de texto del PDF y finalmente ejecuta LayoutNet para clasificar bloques de maquetacion (encabezados, listas, pies de pagina, tablas con celdas combinadas) y escribir Markdown o JSON con cajas delimitadoras.

Los modelos se destilan de OCRia-1, el VLM de documentos de 4B de LlamaIndex, con 1/500 de sus parametros. El reconocedor latino usa decodificacion CTC, cuantizacion int8 y soporta 791 caracteres. El entrenamiento y evaluacion se reportan en el informe tecnico (arXiv:2611.38018) y en ParseBench, el benchmark propio de LlamaIndex para parseo de documentos. No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset de entrenamiento.

## Capacidades

- OCR de texto sobre paginas escaneadas y nativas digitales, con cajas delimitadoras y confianza por palabra y linea.
- Deteccion y clasificacion de maquetacion: encabezados, parrafos, listas, figuras, cabeceras y pies de pagina mediante LayoutNet.
- Extraccion de tablas con filas, columnas y celdas de cabecera con expansion, exportadas como tablas Markdown o HTML con `colspan`/`rowspan`.
- Enrutado automatico de escrituras por linea: latin, CJK, RTL (arabe, hebreo) y unas 17 escrituras adicionales mediante el modelo de escrituras del mundo.
- Deteccion automatica de idioma y de lineas invertidas.
- Fusion del texto OCR con la capa de texto del PDF para mejorar la fidelidad en documentos nativos digitales.
- Salida en Markdown, texto plano o JSON con bloques de maquetacion y elementos de texto.
- Ejecucion en CPU en CLI, Python, Node.js (Linux, macOS, Windows) y en navegador y edge runtimes via WebAssembly.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un componente de parseo, no un modelo conversacional.

## Casos de uso

- Digitalizacion de archivos escaneados: procesar lotes de PDFs escaneados en servidores sin GPU y obtener Markdown estructurado listo para indexar en un RAG, gracias a su velocidad de 27,8 paginas por segundo en 16 vCPU.
- Ingesta de documentos para pipelines RAG: convertir facturas, contratos e informes a Markdown con tablas y encabezados preservados, manteniendo la estructura que necesitan los sistemas de recuperacion.
- Extraccion de tablas financieras o tecnicas: LayoutNet identifica filas, columnas y celdas combinadas y las exporta como tablas Markdown o HTML, adecuado para informes anuales o datasheets.
- Procesamiento en el navegador: usar la variante WebAssembly para parsear PDFs localmente en una aplicacion web sin enviar datos a un servidor, util en entornos con requisitos de privacidad.
- Despliegue en edge y dispositivos sin GPU: el pipeline completo ocupa 60-75 MB con ONNX Runtime y se ejecuta en CPU, lo que permite integrarlo en contenedores ligeros o entornos embebidos.
- Atencion al cliente y back office documental: extraer texto de tickets, albaranes o correspondencia escaneada multilingue (latin, CJK, arabe, hebreo) para alimentar sistemas de gestion documental.
- Normalizacion de documentacion tecnica multilingue: el enrutador por linea permite procesar documentos que mezclan escrituras sin configuracion manual de idioma.

## Benchmarks y rendimiento

| Benchmark / metrica | OCRia-nano-1 | Indra | Marker | LiteParse + Tesseract |
|---|---|---|---|---|
| ParseBench-2 (precision) | 59,2 | 55,1 | 52,5 | 48,7 |
| Throughput (16 vCPU) | 27,8 pag/s | no disponible | no disponible | no disponible |
| Latencia (1 nucleo) | 426 ms/pag | no disponible | no disponible | no disponible |

Los datos de ParseBench-2 y de velocidad provienen de la model card. No se han publicado en la informacion disponible resultados de benchmarks genericos como MMLU, HumanEval o GSM8K, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM: no requiere GPU; el pipeline esta disenado para CPU.
- Almacenamiento: 60-75 MB para los modelos mas ONNX Runtime.
- CPU: 27,8 paginas por segundo en 16 vCPU; 426 ms por pagina en un solo nucleo.
- GPU: no necesaria; no se documenta soporte GPU en la informacion disponible.
- Cabe en cualquier equipo consumer: portatiles, contenedores ligeros y entornos edge.
- Opciones de despliegue: CLI (`lit parse`), Python (`liteparse`), Node.js (`@llamaindex/liteparse`), WebAssembly (`@llamaindex/liteparse-wasm`) y binario Rust (`cargo install liteparse`).
- Variante `rec_latin.u8.onnx` para CPUs x86 sin instrucciones VNNI.
- Se puede limitar la descarga de modelos por escritura (por ejemplo, solo latin sin layout ocupa 1,5 MB).

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | ParseBench-2 | Licencia | Ejecucion |
|---|---|---|---|---|---|
| OCRia-nano-1 | 8,1M | Pipeline OCR + layout en CPU | 59,2 | ocria-nano-1-license | CPU, WASM, edge |
| Indra | no disponible | Parser de CPU | 55,1 | no disponible | CPU |
| Marker | no disponible | Parser de documentos | 52,5 | no disponible | CPU/GPU |
| LiteParse + Tesseract | no disponible | OCR clasico | 48,7 | open source | CPU |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere LiteParse para renderizar paginas, orquestar el pipeline y escribir la salida; no incluye script de inferencia propio.
- Al ser un pipeline OCR, hereda los errores tipicos de reconocimiento en documentos de baja calidad, rotados o con ruido; la confianza por linea permite filtrar, pero no corrige automaticamente.
- Riesgo de alucinacion bajo en el sentido generativo, pero puede producir errores de segmentacion o de asignacion de bloques de maquetacion en paginas con estructuras atipicas.
- La cobertura de escrituras depende del modelo de escrituras del mundo (unas 17 adicionales); no se detalla la lista completa ni la calidad por escritura.
- Licencia `ocria-nano-1-license` (license: other): es necesario revisar el archivo LICENSE del repositorio antes de uso comercial; no se confirma en la informacion disponible que permita uso comercial sin restricciones.
- El rendimiento reportado (27,8 pag/s) se mide en 16 vCPU; en hardware mas limitado la latencia por pagina aumenta (426 ms en un nucleo).
- No soporta razonamiento, tool calling ni conversacion: no debe evaluarse como un LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llamaindex/OCRia-nano-1
- Informe tecnico: https://arxiv.org/abs/2611.38018
- Blog de presentacion: https://www.llamaindex.ai/blog/introducing-ocria-nano-1
- Documentacion de LiteParse para OCRia-nano: https://developers.llamaindex.ai/liteparse/guides/ocria-nano/
- Repositorio LiteParse: https://github.com/run-llama/liteparse
- Modelo OCRia-1: https://huggingface.co/llamaindex/OCRia-1
- Repositorio ParseBench: https://github.com/run-llama/ParseBench
- Licencia: https://huggingface.co/llamaindex/OCRia-nano-1/blob/main/LICENSE
