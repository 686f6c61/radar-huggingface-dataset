# Ahanmhata/OCRia-nano

## Resumen
OCRia-nano-1.5 es un pipeline de modelos de 32 millones de parametros desarrollado por LlamaIndex para el parseo de documentos (PDF, imagenes y documentos Office) en CPU. Combina un detector y varios reconocedores OCR con LayoutNet, un modelo conjunto de tablas y layout, y se ejecuta dentro de LiteParse, el parser local de codigo abierto de LlamaIndex. El ID de Hugging Face es Ahanmhata/OCRia-nano y la libreria declarada es liteparse.

El modelo esta disenado para resolver la extraccion de texto, tablas y estructura de documentos escaneados sin GPU, con una velocidad superior a 26 paginas por segundo en una maquina de 16 vCPU. Su relevancia actual radica en que ofrece una alternativa local y ligera (unos 60 MB de modelos) frente a pipelines de parseo de documentos basados en modelos de vision-lenguaje de cientos de millones de parametros que requieren GPU.

Segun la model card, obtuvo 63,1 en ParseBench-2 y 78,3 en OmniParseBench, con mejoras de 5 a 8 puntos en texto respecto a OCRia-nano-1.0, 6 puntos en tablas de ParseBench-2 y cerca de 11 puntos en paginas de matematicas de arXiv en olmOCR-Bench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline detector-reconocedor OCR (cuatro reconocedores especializados por script) mas LayoutNet con backbone HGNetV2-B0 y cabeza de atencion axial para tablas |
| Parametros totales | 32 millones (pipeline completo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesamiento pagina a pagina, render de 768x768 para LayoutNet y recortes de texto de 48 px) |
| Tipos de cuantizacion | No disponible (formato ONNX) |
| Idiomas soportados | Multilingue: reconocedores Latin, CJK, derecha-izquierda (arabe, hebreo) y un modelo world-script para unos 17 scripts adicionales |
| Licencia | ocria-nano-license (enlace a LICENSE en el repositorio) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
La arquitectura combina un stack OCR de detector y reconocedor con LayoutNet, un modelo conjunto de tablas y layout. LayoutNet procesa un render de 768x768 de la pagina mediante un backbone HGNetV2-B0 para localizar tablas, clasificar bloques de layout (encabezados, listas, pies de pagina, cabeceras y pies de documento) y establecer el orden de lectura. Una cabeza de atencion axial predice filas, columnas, cabeceras con celdas combinadas y celdas multilinea de cada tabla, incluidas cuadriculas sin bordes.

Un enrutador envia cada linea de texto a uno de cuatro reconocedores: Latin, CJK, derecha-izquierda (arabe y hebreo) y un modelo world-script para unos 17 scripts adicionales. Los reconocedores leen recortes de texto de 48 px y, segun la model card, fueron reentrenados con una mezcla de datos multilingue mas amplia. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El pipeline se integra en LiteParse, que renderiza la pagina, ejecuta el detector, el enrutador y los reconocedores, fusiona el texto OCR con la capa de texto del PDF, ejecuta LayoutNet y genera Markdown o JSON con cajas delimitadoras.

## Capacidades
- Deteccion de texto en escaneos degradados, formularios manchados y cartas manuscritas.
- Extraccion de tablas con reconstruccion de filas, columnas, cabeceras combinadas, celdas multilinea y cuadriculas sin bordes.
- Clasificacion de bloques de layout y orden de lectura en documentos de varias columnas.
- Salida en Markdown o JSON con cajas delimitadoras.
- Procesamiento multilingue mediante enrutado por script: Latin, CJK, derecha-izquierda (arabe, hebreo) y unos 17 scripts adicionales.
- Ejecucion en CPU sin GPU.
- Ejecucion en CLI, Python y Node.js en Linux, macOS y Windows, y en navegador y edge runtimes mediante WebAssembly.
- Control selectivo de modelos descargados (por ejemplo, solo scripts Latin y sin layout para unos 7 MB de modelos).
- No se mencionan tool calling, agentes ni modo de razonamiento.

## Casos de uso
- Digitalizacion de archivos escaneados en servidores sin GPU: el pipeline procesa mas de 26 paginas por segundo en 16 vCPU, adecuado para lotes masivos de PDF escaneados en CPU.
- Extraccion de tablas financieras o administrativas: LayoutNet reconstruye filas, columnas y cabeceras combinadas, util para convertir formularios de gastos o balances en Markdown o JSON estructurado.
- Generacion de Markdown para RAG: la salida con orden de lectura y bloques clasificados alimenta pipelines de recuperacion de informacion a partir de PDFs.
- Parseo en el navegador o edge: mediante LiteParse-WASM, OCRia-nano ejecuta OCR y layout localmente en el cliente sin enviar documentos a servidores.
- Procesamiento de documentos multilingues: el enrutador por script permite extraer texto en latin, CJK, arabe, hebreo y otros scripts sin cambiar de pipeline.
- Digitalizacion de formularios y cartas manuscritas: la deteccion de texto sobre escaneos degradados y formularios manchados permite extraer contenido de documentos de baja calidad.
- Integracion en herramientas de escritorio y CLI: el binario `lit parse` convierte PDFs e imagenes a Markdown o JSON con una sola orden, util en flujos de trabajo de desarrolladores.

## Benchmarks y rendimiento

| Benchmark | OCRia-nano-1.5 | Comentario (segun model card) |
|---|---|---|
| ParseBench-2 (global) | 63,1 | 5 a 8 puntos mas en texto que OCRia-nano-1.0; 6 puntos mas en tablas |
| OmniParseBench (global) | 78,3 | 5 a 8 puntos mas en texto que OCRia-nano-1.0 |
| olmOCR-Bench (paginas de matematicas arXiv) | cerca de 11 puntos de mejora frente a OCRia-nano-1.0 | Valor absoluto no disponible |
| Tabla ParseBench-2 (ejemplo) | 0,99 en una pagina de ejemplo | Ejemplo ilustrativo de la model card |

No se han publicado resultados numericos completos por tarea para otros benchmarks en la informacion disponible; la model card menciona comparaciones graficas con PaddleOCR-VL-1.8 y Granite-Docling-v2-500M en GPU, pero sin cifras en texto.

## Requisitos de hardware
- Inferencia en CPU: el modelo esta disenado para CPU y funciona en una maquina de 16 vCPU a mas de 26 paginas por segundo.
- Memoria: el repositorio ocupa 0,1 GB y la descarga de modelos es de unos 60 MB (con ONNX Runtime aparte); no se especifica VRAM porque el despliegue objetivo es CPU.
- GPU: no se menciona soporte GPU ni GPU recomendadas (A100, H100, RTX 4090); no disponible.
- Despliegue: LiteParse (CLI `lit`, librerias Python `liteparse` y Node.js `@llamaindex/liteparse`, y `@llamaindex/liteparse-wasm` para navegador y edge). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mas de 26 paginas por segundo en 16 vCPU; no hay datos de latencia por pagina.
- Modo reducido: descarga de unos 7 MB de modelos si se limita a scripts Latin y se desactiva el layout.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCRia-nano-1.5 | 32 M (pipeline) | No disponible | 63,1 ParseBench-2; 78,3 OmniParseBench; >26 pag/s en CPU | ocria-nano-license | ONNX via LiteParse |
| OCRia-nano-1.0 | No disponible | No disponible | 5 a 8 puntos menos en texto que 1.5 | No disponible | Versión anterior de LiteParse |
| OCRia-1 | No disponible | No disponible | No disponible | No disponible | Hugging Face (llamaindex/OCRia-1) |
| PaddleOCR-VL-1.8 | No disponible | No disponible | Representado en las graficas de benchmark de la model card; sin cifras en texto | No disponible | Requiere GPU segun la model card |
| Granite-Docling-v2-500M | 500 M (segun nombre) | No disponible | Representado en las graficas de benchmark de la model card; sin cifras en texto | No disponible | Requiere GPU segun la model card |
| Tesseract | No aplica (OCR clasico) | No aplica | Backend OCR alternativo en LiteParse; sin datos comparativos | No disponible | Disponible en LiteParse |

## Limitaciones y advertencias
- No es un modelo autonomo con script de inferencia propio: debe usarse a traves de LiteParse, que renderiza la pagina, ejecuta el detector, el enrutador, los reconocedores y LayoutNet, fusiona con la capa de texto del PDF y genera la salida.
- Licencia ocria-nano-license: no se detallan en la informacion disponible los terminos para uso comercial; es necesario consultar el archivo LICENSE antes de desplegar en produccion.
- Riesgo de alucinacion y errores de reconocimiento en escaneos degradados, manuscritos y documentos con calidad muy baja; los benchmarks publicados muestran puntuaciones no perfectas (63,1 en ParseBench-2).
- La cobertura multilingue depende de un conjunto finito de reconocedores por script; el numero exacto de scripts y su cobertura por idioma no se detalla (unos 17 adicionales en world-script).
- No se dispone de datos sobre sesgos ni sobre el conjunto de entrenamiento.
- El limite de contexto y el comportamiento en paginas con layouts complejos o tablas muy grandes no se documentan.
- Requiere versiones de LiteParse 2.23 o posteriores; tras actualizar desde OCRia-nano-1.0 hay que ejecutar `lit models pull ocria-nano` de nuevo.
- El formato de salida con coordenadas depende de LiteParse; no se documenta la precision de las cajas delimitadoras por separado.

## Enlaces
- Hugging Face: https://huggingface.co/Ahanmhata/OCRia-nano
- Blog post: https://www.llamaindex.ai/blog/introducing-ocria-nano-1-5
- Informe tecnico (arXiv 2611.38018): https://arxiv.org/abs/2611.38018
- Documentacion de LiteParse para OCRia-nano: https://developers.llamaindex.ai/liteparse/guides/ocria-nano/
- Repositorio LiteParse: https://github.com/run-llama/liteparse
- Modelo OCRia-1: https://huggingface.co/llamaindex/OCRia-1
- Repositorio ParseBench: https://github.com/run-llama/ParseBench
- Sitio de LlamaIndex: https://www.llamaindex.ai
