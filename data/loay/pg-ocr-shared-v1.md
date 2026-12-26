# loay/pg-ocr-shared-v1

## Resumen

PG-OCR Shared Pure-CPU Runtime v1 es el paquete de tiempo de ejecución compartido de la familia PG-OCR (Pretty Good OCR), desarrollada por el usuario loay. No es un modelo de reconocimiento de texto en sí, sino el conjunto de módulos auxiliares sobre los que funcionan los 20 modelos de reconocimiento PG-OCR: detector de líneas de texto, analizador de layout, reconocedor de estructura de tablas, reconocedor de fórmulas en LaTeX y un router de página de siete cabezas.

El paquete se distribuye en formato ONNX y funciona íntegramente en CPU, sin dependencias de PyTorch. El repositorio ocupa 0,1 GB (unos 85,7 MB declarados en la model card). Su relevancia radica en que ofrece un pipeline completo de OCR documental (limpieza de página, detección de líneas, segmentación de layout, orden de lectura, extracción de tablas HTML, reconocimiento de fórmulas y enrutado ligero de páginas) con licencia Apache 2.0 y con un consumo muy reducido, lo que lo hace apto para digitalización masiva y archivística en entornos sin GPU.

Los datos de especificaciones son en su mayoría parciales: no se publica la arquitectura exacta de cada submodelo ni el número de parámetros de todos los componentes, pero sí los tamaños en disco y el rol de cada fichero ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stack de múltiples submodelos ONNX (detector de líneas DBNet v2, detector de layout RT-DETRv2, reconocedor de estructura de tablas SLANeT+, reconocedor de fórmulas autorregresivo, router de 7 cabezas) |
| Parametros totales | No disponible de forma agregada (componentes: 7,91 MB DBNet v2, 38,75 MB RT-DETRv2, 7,40 MB SLANeT+, 4,80 MB router, 26,27 MB reconocedor de fórmulas; total del paquete 85,7 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los artefactos se distribuyen en ONNX preconvertidos; no se documentan variantes cuantizadas) |
| Idiomas soportados | Multilingüe: en, ar, zh, ja, ko, fa, ur, hi, ru, he, fr, de, nl, th |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (librería onnxruntime) |

## Arquitectura y entrenamiento

El repositorio no contiene un transformer único, sino un pipeline de visión por computador compuesto por módulos independientes en ONNX. El detector de líneas (DBNet v2, 7,91 MB) localiza líneas de texto en múltiples escrituras e incluye rescate de tiles para tablas densas y páginas de gran formato. El analizador de layout (RT-DETRv2, 38,75 MB) clasifica la página en 12 clases (títulos, párrafos, tablas, figuras, fórmulas, pies de figura, notas al pie, cabeceras y pies). El parser de tablas (SLANeT+, 7,40 MB) reconstruye la estructura HTML de la tabla con atributos colspan y rowspan. El reconocedor de fórmulas (encoder + decoder_step, 26,27 MB) es autorregresivo y genera LaTeX, y se carga de forma perezosa solo cuando se detectan regiones de fórmula. Por último, el router de página (page_flags.onnx, 4,80 MB) usa siete cabezas de clasificación para señalar páginas en blanco, manuscritas o que conviene escalar a un VLM.

La documentación no detalla el número de tokens ni la composición de los conjuntos de entrenamiento, ni si se empleó RLHF o DPO. Tampoco se especifica el diseño interno de la arquitectura de cada submodelo. El paquete incluye módulos de postprocesado (decodificador CTC con beam search, charlm6, surface_freq, script_postproc) que forman parte de la lógica de extracción de texto en la inferencia.

## Capacidades

- Detección de líneas de texto en múltiples escrituras, incluidas páginas de libros históricos y tablas densas.
- Segmentación de layout en 12 clases de regiones documentales.
- Extracción de estructura de tablas a HTML, incluyendo colspan y rowspan.
- Reconocimiento de fórmulas matemáticas en LaTeX (autorregresivo, carga perezosa).
- Enrutado de página con siete cabezas: `no_text`, `is_handwritten`, `hard_page_recommend_vlm`, entre otras, para saltar páginas en blanco y decidir cuándo escalar a un modelo de mayor tamaño.
- Limpieza de página y postprocesado por escritura (script_postproc).
- Decodificación CTC con beam search y beam scoring mediante modelos de lenguaje de caracteres y frecuencias de superficie.
- Inferencia exclusivamente en CPU sin PyTorch; los pesos ONNX se ejecutan con onnxruntime.
- Soporte multilingüe declarado en 14 idiomas, incluidos escrituras de derecha a izquierda y CJK.

## Casos de uso

- Digitalización masiva de archivos y bibliotecas: el pipeline recorre páginas en CPU, salta páginas en blanco con el router y segmenta layout y líneas, lo que reduce el coste de procesar volúmenes completos sin GPU.
- Extracción de tablas de documentos administrativos y científicos: el parser SLANeT+ convierte tablas en HTML con colspan y rowspan, apto para volcar a hojas de cálculo o bases de datos.
- Reconocimiento de fórmulas en literatura científica e histórica: el módulo de fórmulas, que solo se carga al detectar regiones de fórmula, devuelve LaTeX, útil para digitalizar libros con notación matemática.
- Enrutado inteligente en pipelines híbridos CPU-VLM: el router de página identifica páginas difíciles o manuscritas y decide cuándo escalar a un modelo visual más costoso, optimizando el coste global.
- OCR multilingüe sobre documentos con varias escrituras: el paquete cubre árabe, persa, urdu, hebreo, hindi, ruso, chino, japonés y coreano, además de idiomas europeos, lo que permite procesar fondos documentales heterogéneos.
- Integración en pipelines de archivística y conservación digital: la ausencia de PyTorch y el tamaño reducido (85,7 MB) facilitan el despliegue en servidores sin aceleradores y la reproducibilidad en entornos aislados.

## Benchmarks y rendimiento

| Componente | Metrica | Valor |
|---|---|---|
| Router de página (7,2 ms/página en CPU) | AUROC de `is_handwritten` | 0,998 |
| Router de página | F1 de `is_handwritten` | 0,938 (P=0,917, R=0,961) |
| Router de página | Mean AP de las 7 cabezas | 0,9895 |
| Router de página | Precisión en páginas en blanco BHL (`no_text`) | 100% (0 falsos positivos) |
| Reconocedor de fórmulas (9.397 ecuaciones de test) | Mediana CER | 0,0% |
| Reconocedor de fórmulas | CER medio | 1,32% |
| Reconocedor de fórmulas | Exact match | 90,83% |
| Reconocedor de fórmulas | BLEU-4 | 0,9886 |
| Reconocedor de fórmulas | Latencia mediana en CPU | 70 ms |
| Estructura de tablas (Latin multi-domain) | Recall de tablas | 97,7% |
| Estructura de tablas | TEDS mediano / medio | 85,5% / 73,9% |
| Estructura de tablas (Arabic Eval50) | TEDS mediano invariante a dirección | 81,2% |

La model card incluye además una comparativa de los modelos de reconocimiento PG-OCR (no del runtime compartido) frente a VLMs en GPU sobre el benchmark histórico `finebooks/bhl-impact-gt` (slice `strat300`, 300 páginas) y sobre PDFs estructurados en neerlandés (`cast42 dutch-pdf-ocr-poc`), con resultados de CER y WER. Estos datos corresponden a los modelos de reconocimiento PG-OCR Multilingual v1 y PG-OCR Latin v1, no a este repositorio de runtime.

## Requisitos de hardware

- Inferencia exclusivamente en CPU: los artefactos ONNX se ejecutan con onnxruntime sin GPU.
- Huella del paquete completo: 85,7 MB (line detector 7,91 MB, layout 38,75 MB, tables 7,40 MB, router 4,80 MB, fórmulas 26,27 MB).
- No requiere VRAM; el router funciona a aproximadamente 7,2 ms por página en CPU y el reconocedor de fórmulas a 70 ms medianos por ecuación.
- Cualquier CPU moderna es suficiente; no se documentan requisitos mínimos de memoria RAM ni número de núcleos.
- Opciones de despliegue: onnxruntime con el paquete Python incluido `pg_ocr/` (módulos `cpu_page_pipeline`, `sota_detector`, `ctc_model`, `ctc_beam_decoder`, `charlm6`, `surface_freq`, `formula_recognizer`, `page_flags_router`, `page_cleaner`, `script_postproc`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje generativo estándar.
- Throughput y latencia agregados: solo se publican las cifras por componente indicadas arriba.

## Comparativa con modelos similares

Este repositorio es un runtime de análisis documental, no un modelo de reconocimiento. Los elementos comparables son los pipelines de OCR en CPU. La comparativa de la model card se refiere a los modelos PG-OCR (que usan este runtime) frente a otros pipelines:

| Pipeline | Tipo y hardware | Parametros / tamano | CER (All) en BHL `strat300` |
|---|---|---|---|
| PG-OCR Multilingual v1 | ONNX puro en CPU | ~47M (51,5 MB) | 0,0360 |
| PG-OCR Latin v1 | ONNX puro en CPU | ~18M (21,6 MB) | 0,0382 |
| kraken PP-OCRv6 | CPU puro | 15,9M | 0,0338 |
| LiteParse + OCRia-nano-1 | CPU puro | 8,2M | 0,0462 |
| Tesseract 5 | CPU puro | No disponible | 0,0642 |
| Chandra-OCR-2 | VLM en GPU | 5,30B | 0,0213 |
| PaddleOCR-VL-1.8 | VLM en GPU | 0,96B | 0,0236 |
| olmOCR-2 | VLM en GPU | 8,29B | 0,0370 |

La ventaja declarada de PG-OCR es la combinación de CER competitivo con Tesseract y los pipelines CPU, con una huella 50-200 veces menor que los VLMs en GPU y sin ciclos de repetición (0,0%). La model card también reporta que PG-OCR Multilingual v1 obtiene WER de 0,069/0,071 en B3W y 0,065/0,068 en SportKompas, frente a LiteParse + OCRia-nano, con diacríticos y símbolo del euro correctos al 100%.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de reconocimiento de texto completo: requiere uno de los modelos PG-OCR (Multilingual, CJK o Latin) para producir texto final.
- No se documentan sesgos específicos, pero el rendimiento en escrituras no incluidas en la lista de idiomas (por ejemplo, escrituras minoritarias) se desconoce.
- Riesgo de alucinación: el reconocedor de fórmulas es autorregresivo; la model card reporta CER medio del 1,32% y exact match del 90,83%, por lo que una parte de las ecuaciones puede salir incorrecta.
- El router de página puede clasificar erróneamente páginas no representativas; la precisión reportada del 100% corresponde únicamente a páginas en blanco de BHL.
- Licencia Apache 2.0: permite uso comercial con atribución, pero conviene revisar las condiciones de los modelos PG-OCR asociados si se redistribuyen.
- Algunos subcomponentes (layout, tablas, fórmulas) tienen un tamaño moderado; la carga perezosa del reconocedor de fórmulas es importante para no penalizar páginas sin fórmulas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de uso en producción.
- La documentación no detalla los datos de entrenamiento ni el control de calibrar el router de página, lo que complica estimar su comportamiento fuera de los benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-shared-v1
- Co-autor: https://huggingface.co/loay
- Modelo multilingüe PG-OCR: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Modelo CJK PG-OCR: https://huggingface.co/loay/pg-ocr-cjk-v1
- Colección completa de modelos OCR de loay: https://huggingface.co/collections/loay/open-vision-layout-and-ocr-models-by-loay
