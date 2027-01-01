# loay/pg-ocr-multilingual-v1

## Resumen

PG-OCR Multilingual v1 es un modelo de reconocimiento óptico de caracteres (OCR) de página completa desarrollado por el usuario loay dentro del proyecto Pretty Good OCR (PG-OCR). Está diseñado para ejecutarse íntegramente en CPU mediante ONNX Runtime, sin necesidad de PyTorch, CUDA ni GPU, y reconoce automáticamente 17 sistemas de escritura sin que el usuario deba indicar el idioma.

El modelo emplea una arquitectura de reconocimiento con decodificación CTC, con aproximadamente 47 millones de parámetros y una vocabulario de 1957 clases, y se distribuye en dos precisiones (INT8 de 51,47 MB y FP16 de 89,81 MB). Funciona acompañado del runtime compartido `loay/pg-ocr-shared-v1`, que aporta detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas en HTML y fórmulas matemáticas en LaTeX.

Su relevancia actual reside en que cubre un nicho poco atendido: OCR multilingüe de archivo histórico y documentos impresos con scripts RTL (árabe, persa, urdu, hebreo) y minoritarios (devanagari, cingalés, jemer, tamil, tailandés, amárico, entre otros), con licencia Apache 2.0 y despliegue local ligero. Incluye además un enrutador de página a VLM en CPU que emite indicadores de calidad en unos 7 ms por página.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocimiento OCR con decodificación CTC (modelo de imagen a texto sobre ONNX Runtime) |
| Parametros totales | ~47 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen con anchura dinámica hasta 2048 px, altura 80 px) |
| Tipos de cuantizacion | INT8 (`model_int8.onnx`, 51,47 MB) y FP16 (`model_fp16.onnx`, 89,81 MB) |
| Idiomas soportados | 27 códigos de idioma (ar, fa, ur, en, fr, de, es, nl, tr, vi, ru, uk, bg, hi, mr, sa, he, el, th, bn, km, ta, te, kn, ml, my, am); 17 sistemas de escritura: árabe, persa, urdu, latino, cirílico, devanagari, hebreo, griego, tailandés, bengalí, jemer, tamil, telugu, kannada, malayalam, birmano y amárico |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8 y FP16), acompañado de `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo es un reconocedor OCR de imagen a texto con decodificación CTC, pensado para inferencia pura en CPU mediante `onnxruntime`. El reconocedor tiene una vocabulario de 1957 clases y admite anchura dinámica de hasta 2048 píxeles con altura fija de 80 píxeles. Se acompaña de `script_postproc.py`, un módulo de posprocesado que resuelve homoglifos ambiguos entre scripts (por ejemplo, caracteres confundibles en latino, cirílico, griego y árabe) en líneas mixtas o bilingües.

La card menciona el emparejamiento con `loay/pg-ocr-shared-v1` (versión v2.2.0) para detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas HTML y fórmulas en LaTeX. También describe un enrutador de página a VLM en CPU (`page_flags`) que emite indicadores como `no_text`, `is_handwritten` y `hard_page_recommend_vlm` en aproximadamente 7 ms por página. Los datos de entrenamiento (número de tokens o imágenes, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades

- Reconocimiento OCR de página completa sobre documentos impresos y páginas de archivo histórico, con salida estructurada cuando se combina con el runtime compartido.
- Detección automática de 17 sistemas de escritura sin indicar idioma, incluidas líneas mixtas o bilingües.
- Soporte de escritura de derecha a izquierda (árabe, persa, urdu, hebreo).
- Segmentación de layout, reconstrucción del orden de lectura, extracción de tablas en HTML y fórmulas matemáticas en LaTeX, mediante `loay/pg-ocr-shared-v1`.
- Enrutador de calidad de página en CPU (`page_flags`) para saltar páginas en blanco o derivar páginas manuscritas o complejas a un VLM.
- Posprocesado de limpieza de homoglifos entre scripts (`script_postproc.py`).
- Ejecución pura en CPU con `onnxruntime`, sin PyTorch, CUDA ni GPU.
- No se documentan capacidades de generación de texto libre, razonamiento, código ni tool calling.

## Casos de uso

- Digitalización de archivos históricos: el modelo reconoce páginas de libros antiguos con CER mediana del 1,61 % y recuerdo de tokens del 98,13 % sobre el conjunto BHL, por lo que resulta adecuado para digitalización masiva en CPU sin infraestructura GPU.
- Procesamiento de documentos en árabe y persa: con CER mediana del 2,99 % en evaluación árabe (Eval50) y 2,78 % en libros persas, se puede usar para digitalizar formularios y publicaciones RTL con orden de lectura correcto.
- Extracción de tablas de informes: la combinación con el runtime compartido permite extraer tablas en HTML (TEDS de 73,9 % en el conjunto latino) para pipelines de extracción documental.
- OCR multilingüe sin configuración de idioma: al reconocer automáticamente 17 scripts, es útil en pipelines que procesan lotes heterogéneos (bengalí, jemer, tailandés, tamil, amárico) sin clasificar el idioma previamente.
- Enrutado previo a un VLM: el enrutador `page_flags` emite indicadores en ~7 ms/página, lo que permite descartar páginas en blanco o derivar manuscritos y páginas complejas a un modelo de visión y lenguaje de mayor coste.
- Digitalización de colecciones neerlandesas con diacríticos: la card reporta B3W de 0,069/0,071 y SK de 0,065/0,068, con conservación del 100 % de los diacríticos, aplicable a PDFs rasterizados o nativos.
- Documentación técnica con fórmulas: la conversión de fórmulas matemáticas a LaTeX por medio del runtime compartido permite extraer contenido científico de libros y artículos escaneados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false` en el model-index):

| Benchmark | Métrica | Valor |
|---|---|---|
| Árabe — Misraj/Misraj-DocOCR (400p) | Baseer CER | 0,157 |
| Árabe — Misraj/Misraj-DocOCR (400p) | Plain Exact-Letter CER | 0,134 |
| Árabe — Misraj/Misraj-DocOCR (400p) | Plain Median CER | 0,051 |
| Árabe — Misraj/Misraj-DocOCR (400p) | chrF | 86,98 |
| Árabe — Misraj/Misraj-DocOCR (400p) | TEDS (tablas) | 43,21 |
| Árabe — Misraj/Misraj-DocOCR (400p) | MARS | 65,08 |
| Árabe — Misraj/Misraj-DocOCR (400p) | Token-Multiset F1 | 87,97 |
| Libros históricos — finebooks/bhl-impact-gt (2.165p) | Reading CER (todas las páginas) | 0,0257 |
| Libros históricos — finebooks/bhl-impact-gt (2.165p) | Content CER | 0,0239 |
| Libros históricos — finebooks/bhl-impact-gt (2.165p) | Median Page CER | 0,0161 |
| Libros históricos — finebooks/bhl-impact-gt (2.165p) | Diplomatic CER | 0,0627 |
| Libros históricos — finebooks/bhl-impact-gt (2.165p) | Token Recall | 0,9813 |
| Libros históricos — finebooks/bhl-impact-gt (2.165p) | Over-Extraction | 0,0204 |

Comparativa adicional publicada en la model card (datos del autor):

| Benchmark | Modelo / motor | CER rel. mediana | CER rel. micro/media | CER estricto | TEDS / WER / notas |
|---|---|---|---|---|---|
| Libros históricos BHL (2.165p, v2.2.0) | PG-OCR Multilingual v1 (CPU) | 1,61 % | 2,57 % | 6,27 % dipl. | 98,1 % rec / 2,04 % OE |
| PDFs neerlandeses (cast42) | PG-OCR Multilingual v1 (CPU) | B3W 0,069 / 0,071 | SK 0,065 / 0,068 | 100 % diac. | símbolo € preservado |
| Árabe (Eval50, n=50) | PG-OCR Multilingual v1 (CPU) | 2,99 % | 10,91 % media | 4,46 % med. | 0,0 % bucles |
| Latín (n=179p) | PG-OCR Multilingual v1 (CPU) | 9,92 % | 15,39 % | 18,94 % | 73,9 % TEDS / 24,1 % WER |
| Latín (n=179p) | Indra OCR 1.3.1 (v1.2.0, OpenRAIL-M, CPU) | 6,51 % | 16,29 % | 19,95 % | 71,3 % TEDS / 24,1 % WER (0,45 s med.) |
| Latín (n=179p) | Myna OCR 1.1.1 (Apache 2.0, CPU) | 13,26 % | 18,57 % | 21,97 % | 70,2 % TEDS / 28,0 % WER (0,76 s med.) |
| Libros persas (n=80p) | PG-OCR Multilingual v1 (CPU) | 2,78 % | 2,92 % | no disponible | no disponible |

## Requisitos de hardware

- Inferencia pura en CPU con `onnxruntime`; no requiere GPU, CUDA ni PyTorch.
- Huella de los pesos: 51,47 MB en INT8 y 89,81 MB en FP16; el repositorio completo ocupa aproximadamente 0,1 GB.
- Cabe en cualquier equipo de consumo, incluidos portátiles sin GPU; la VRAM no es un requisito.
- Despliegue mediante ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son motores orientados a LLM, no a este modelo).
- Latencia: el enrutador de página emite indicadores en unos 7 ms/página; la card no publica latencia ni throughput del reconocedor. Como referencia, los modelos comparables citados reportan 0,45 s y 0,76 s medianos por página en CPU.
- Para el pipeline completo (layout, tablas, LaTeX) se necesita además `loay/pg-ocr-shared-v1`, también sobre ONNX Runtime.

## Comparativa con modelos similares

| Modelo | Enfoque / hardware | Idiomas o scripts | CER rel. mediana (latín, n=179p) | TEDS (latín) | Licencia |
|---|---|---|---|---|---|
| PG-OCR Multilingual v1 | OCR por CTC, CPU (ONNX) | 17 scripts, 27 códigos de idioma | 9,92 % | 73,9 % | Apache 2.0 |
| Indra OCR 1.3.1 | OCR en CPU | No disponible | 6,51 % | 71,3 % | OpenRAIL-M |
| Myna OCR 1.1.1 | OCR en CPU | No disponible | 13,26 % | 70,2 % | Apache 2.0 |

En el conjunto latino, Indra OCR obtiene mejor CER mediana que PG-OCR (6,51 % frente a 9,92 %), mientras que PG-OCR supera a ambos comparables en TEDS (73,9 % frente a 71,3 % y 70,2 %) y en CER micro/estricto frente a Myna. La ventaja diferencial de PG-OCR es el número de scripts cubiertos: Indra y Myna no documentan cobertura multilingüe comparable.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como `verified: false`; conviene reproducirlos en el propio corpus antes de adoptarlos como referencia.
- En el conjunto latino el CER mediana (9,92 %) y el WER (24,1 %) son peores que en Indra OCR 1.3.1 (6,51 % de CER mediana), por lo que en documentos latinos densos puede ser preferible otro modelo.
- La capa de escritura de derecha a izquierda y scripts minoritarios no tiene comparativa independiente en la información disponible.
- El modelo no es un LLM: no genera texto, no razona, no hace tool calling ni agentes; es un OCR con salida limitada al texto reconocido y el layout extraído por el runtime compartido.
- Los sesgos lingüísticos y de dominio no están documentados; la cobertura de idiomas se expresa en códigos de idioma y sistemas de escritura, sin métricas por cada uno.
- Riesgo de alucinación de caracteres propio de CTC en imágenes de baja calidad; la card reporta un over-extraction del 2,04 % en libros históricos, y recomienda derivar manuscritos o páginas difíciles a un VLM con `page_flags`.
- Licencia Apache 2.0, permisiva para uso comercial; el runtime compartido `loay/pg-ocr-shared-v1` debe revisarse por separado.
- Es necesario usar `script_postproc.py` en líneas con mezcla de scripts para evitar errores por homoglifos; omitirlo puede degradar la precisión.
- La fecha de creación del repositorio es el 26 de diciembre de 2026, muy reciente, con 213 descargas y 0 likes; no hay evidencia de adopción amplia en producción.
- Gran parte de los parámetros de entrenamiento (datos, composición, técnicas de ajuste) no están disponibles, lo que dificulta auditar posibles sesgos de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Colección PG-OCR v1: https://huggingface.co/collections/loay/pretty-good-ocr-pg-ocr-v1
- Perfil del autor: https://huggingface.co/loay
- Dataset Misraj/Misraj-DocOCR: https://huggingface.co/datasets/Misraj/Misraj-DocOCR
- Dataset de evaluación BHL: https://huggingface.co/datasets/loay/bhl-impact-gt-pg-ocr-v2
- Modelo comparable Indra OCR 1.3.1: https://huggingface.co/datalab-to/indra-ocr
- Modelo comparable Myna OCR 1.1.1: https://huggingface.co/greasebird/myna-ocr
