# ieasybooks-org/waraqa

## Resumen

Waraqa v1 es un sistema de OCR para arabe impreso, tanto moderno como clasico (*turath*), desarrollado por ieasybooks-org y publicado bajo licencia Apache 2.0. Combina un lector de lineas de texto de 24,3 MB (14,4 MB en cuantizacion INT8) con una pipeline de maquetacion que convierte PDFs escaneados en EPUB, DOCX, Markdown, HTML, JSONL por pagina y PDF con capa de texto, todo ello en CPU y sin dependencias de PyTorch en inferencia.

El componente principal de reconocimiento es un modelo ONNX de 11,78 millones de parametros en FP32 (almacenado en FP16 para inferencia) que procesa lineas de texto a unos 80 ms por linea en un solo hilo, con una velocidad aproximada de 2-3 segundos por pagina usando 4 workers. La pipeline completa anade modelos auxiliares de deteccion de lineas (PP-OCRv5 DBNet), deteccion de maquetacion de 20 clases basada en Docling Heron ajustada a libros *turath*, emparejamiento de versos poeticos, estructura de tablas (SLANet+) y un lector de respaldo para latin/ingles.

Su relevancia radica en que ofrece una alternativa offline, ligera y ejecutable en CPU a modelos de OCR de varios gigabytes que requieren GPU, con resultados competitivos en benchmarks publicos de arabe impreso (2,22% CER en el conjunto KITAB Printed-5, por delante de Nuqta-4B con 2,60% CER).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para reconocimiento de lineas de texto en formato ONNX; pipeline con modelos auxiliares de deteccion y maquetacion |
| Parametros totales | 11,78 M (lector de lineas); modelos auxiliares no disponibles en detalle |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen a texto por linea) |
| Tipos de cuantizacion | FP16 (v1.onnx, 24,3 MB), QInt8 por tensor (v1-int8.onnx, 14,4 MB) |
| Idiomas soportados | Arabe (moderno y clasico); respaldo para latin/ingles mediante modelo auxiliar |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (inferencia); safetensors FP32 (47,1 MB) para fine-tuning |

## Arquitectura y entrenamiento

El lector de lineas de Waraqa v1 es un modelo de reconocimiento de texto sobre imagen de 11,78 millones de parametros, exportado a ONNX en FP16 (24,3 MB) y con una variante QInt8 por tensor (14,4 MB) que mantiene un delta de CER inferior al 0,01%. La pipeline completa es modular: un detector de lineas PP-OCRv5 DBNet (4,8 MB), un detector de maquetacion de 20 clases basado en Docling Heron ajustado a libros *turath* (171,8 MB), un emparejador de versos poeticos (7,7 MB), un lector de respaldo latin/ingles condicionado por confianza (7,9 MB) y un modelo de estructura de celdas SLANet+ (7,8 MB).

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona pantallas de solapamiento de datos de entrenamiento (CONTAMINATION.md) para Waraqa, Nuqta y Qari, y senala que el desarrollo evaluo todos los items de ArabicOCR, Hindawi y PATS-OCR, 100 de 500 de SynthesizeAr y 149 de 500 de ISI-PPT. La innovacion destacable es la fidelidad a la pagina impresa: preserva *tashkeel*, `ي`/`ى`, `ة`/`ه`, digitos `٠-٩`/`0-9` y glifos coranicos y honorificos (`﴾ ﴿ ﷺ`), ademas de detectar encabezados, *matn*, *sharh*, marginalia, notas al pie, versos y paginas auto-rotadas.

## Capacidades

- OCR de lineas de texto arabe impreso, tanto moderno como clasico (*turath*).
- Conversion de PDFs escaneados completos a EPUB, DOCX, Markdown, HTML, JSONL/TXT por pagina y PDF con capa de texto.
- Deteccion de maquetacion de 20 clases: encabezados, *matn*, *sharh*, marginalia, notas al pie, tablas y figuras.
- Emparejamiento de versos poeticos en pareados.
- Reconocimiento de estructura de tablas (celdas SLANet+).
- Lector de respaldo latin/ingles activado por umbral de confianza.
- Deteccion de paginas rotadas automaticamente.
- Ejecucion completamente offline en CPU, sin GPU, sin PyTorch en inferencia y sin claves de API.
- Preservacion de *tashkeel*, variantes de `ي`/`ى` y `ة`/`ه`, y digitos arabes.
- Interfaz por linea de comandos (`waraqa`) y API Python (`Waraqa.from_hub`, `waraqa.book.convert`).
- Procesamiento paralelo con `--workers` y saltos de pagina con `--page-breaks`.

## Casos de uso

- Digitalizacion de bibliotecas *turath*: conversion de escaneos de libros clasicos arabes a EPUB y Markdown con deteccion de *matn*, *sharh* y marginalia, aprovechando la maquetacion especifica entrenada para este dominio.
- Generacion de PDFs con capa de texto buscable: a partir de escaneos de libros impresos, Waraqa produce PDFs con texto seleccionable y buscable sin necesidad de GPU.
- Procesamiento por lotes en servidores sin GPU: con 2-3 segundos por pagina y 4 workers, se pueden convertir cientos de paginas en una maquina de CPU convencional, reduciendo costes frente a soluciones con GPU.
- Extraccion de notas al pie y versos poeticos: la pipeline separa notas al pie y empareja pareados, util para ediciones criticas y estudios filologicos.
- Reconocimiento de tablas en documentos arabes: el modelo SLANet+ permite extraer la estructura de celdas de tablas escaneadas para su posterior conversion a formatos estructurados.
- Procesamiento en entornos aislados o sin conexion: al no requerir API ni conexion, es adecuado para archivos con documentos sensibles o entornos con restricciones de red.
- Integracion en pipelines de publicacion: la API Python permite incorporar la conversion a EPUB/DOCX en flujos editoriales automatizados.
- OCR de lineas individuales: la interfaz `waraqa line.png` permite reconocer imagenes de una sola linea, util en tareas de preprocesado o verificacion.

## Benchmarks y rendimiento

Waraqa v1 (paquete 0.1.2, commit `03920c5`) se evaluo en los conjuntos publicos completos: los 13 conjuntos OCR de KITAB-Bench (3.760 items), las 400 paginas de Misraj-DocOCR y las 62 paginas revisadas de KITAB-PDF, ademas de un estudio de caso de 50 paginas de libro clasico (Al-Ghayah-50), frente a Nuqta-0.8B, Nuqta-4B, Qari-0.4.0, Gemini 3.8 Flash, Tahweel y Tesseract 5.

| Conjunto | Waraqa v1 | Nuqta-4B | Diferencia |
|---|---|---|---|
| KITAB Printed-5 (n=1.750) | 2,22% CER | 2,60% CER | -0,38 pp (IC 95% [-0,67, -0,12]) |
| KITAB macro oficial | 2,40% CER | 2,60% CER | -0,20 pp |
| KITAB out-of-scope (8 conjuntos, n=2.010) | 39,93% CER | 26,13% CER | +13,79 pp (no significativo, IC 95% [-3,62, +25,23]) |

Desglose por conjunto en KITAB Printed-5 (Waraqa menos Nuqta-4B): ArabicOCR -2,01 pp, Hindawi -0,89 pp, SynthesizeAr -0,30 pp, PATS-OCR +0,51 pp, ISI-PPT +0,78 pp. Sin ArabicOCR (50 items), la media es 2,77% frente a 2,75%.

La comparacion principal con Nuqta-4B se fijo antes de las ejecuciones (bootstrap emparejado, p = 0,0033). Con correccion de Holm sobre las 21 pruebas por fila, el liderazgo en KITAB Printed-5 no es significativo (p ajustada = 0,056). No se dispone de resultados numericos detallados frente al resto de competidores en la informacion proporcionada.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU.
- Modelo de lineas: 24,3 MB en FP16 o 14,4 MB en INT8.
- Pipeline completa de libro: aproximadamente 224 MB de modelos ONNX en disco (descarga inicial; cache local posterior).
- GPU recomendadas: no aplica; el diseno es para CPU.
- Cabe en cualquier CPU moderna; no necesita GPU de consumo.
- Despliegue: paquete `waraqa` de PyPI, interfaz CLI y API Python; modelos ONNX ejecutables con runtime ONNX en CPU.
- Latencia: aproximadamente 80 ms por linea en un solo hilo; 2-3 segundos por pagina completa con `--workers 4`.
- Throughput estimado: no disponible mas alla de las cifras por linea y por pagina indicadas.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento (KITAB Printed-5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Waraqa v1 | 11,78 M (24,3 MB ONNX FP16; 14,4 MB INT8) | No aplica (imagen a texto por linea) | 2,22% CER | Apache 2.0 | ONNX en Hugging Face, paquete PyPI |
| Nuqta-4B | 4B (9,75 GB en GPU) | No disponible | 2,60% CER | No disponible | No disponible en la informacion |
| Nuqta-0.8B | 0,8B | No disponible | No disponible | No disponible | No disponible en la informacion |
| Qari-0.4.0 | 0,4B | No disponible | No disponible | No disponible | No disponible en la informacion |
| Tesseract 5 | No disponible | No aplica | No disponible | Apache 2.0 (conocida) | Open source |

Waraqa v1 destaca por su tamano reducido y ejecucion en CPU frente a Nuqta-4B, que requiere 9,75 GB de GPU. En conjuntos fuera de alcance (manuscritos, impresion antigua, rotulos) Nuqta-4B obtiene menor CER (26,13% frente a 39,93%), aunque la diferencia no es estadisticamente significativa.

## Limitaciones y advertencias

- El rendimiento en manuscritos medievales, impresion antigua, rotulos de calle y otros conjuntos out-of-scope es notablemente peor (39,93% CER) que en impresion moderna.
- El liderazgo frente a Nuqta-4B en KITAB Printed-5 no es estadisticamente significativo tras correccion de Holm (p ajustada = 0,056); gran parte de la ventaja procede de un unico conjunto (ArabicOCR).
- No se dispone de informacion sobre sesgos del modelo ni sobre riesgos de alucinacion en OCR.
- El soporte multilingue se limita al arabe, con un lector de respaldo latin/ingles condicionado por confianza; no hay soporte para otras escrituras.
- La licencia Apache 2.0 permite uso comercial, pero los modelos auxiliares de terceros (PP-OCRv5 DBNet, SLANet+, Docling Heron) tienen sus propias condiciones que deben verificarse.
- El modelo procesa lineas de imagen, no texto con contexto largo; no es un modelo de lenguaje y no debe usarse para generacion de texto.
- La descarga inicial de la pipeline completa ronda los 224 MB; en entornos con espacio limitado debe considerarse la variante INT8.
- No se han publicado detalles de entrenamiento (tokens, composicion del dataset, RLHF/DPO), lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/ieasybooks-org/waraqa
- GitHub: https://github.com/ieasybooks/waraqa
- PyPI: https://pypi.org/project/waraqa/
- Benchmarks: https://github.com/ieasybooks/waraqa/blob/main/BENCHMARKS.md
- Contaminacion: https://github.com/ieasybooks/waraqa/blob/main/CONTAMINATION.md
- Runners de competidores: https://github.com/ieasybooks/waraqa/tree/main/eval/competitors
- Release v0.1.2: https://github.com/ieasybooks/waraqa/releases/tag/v0.1.2
- Reproduccion: https://github.com/ieasybooks/waraqa/blob/main/eval/REPRODUCE.md
- Visor comparativo: https://9pnhlfpc845l957oi543doi5fdb94plx.pastehtml.dev/
- Licencia: https://github.com/ieasybooks/waraqa/blob/main/LICENSE
