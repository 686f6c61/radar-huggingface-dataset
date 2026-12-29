# loay/pg-ocr-shared-v1

## Resumen

PG-OCR Shared Pure-CPU Runtime v2.0.0 (repositorio `loay/pg-ocr-shared-v1`) es un stack de componentes ONNX diseñado por el autor `loay` para ejecutarse íntegramente en CPU y dar soporte a los 20 modelos de reconocimiento de texto de la familia PG-OCR (Pretty Good OCR). No es un modelo de reconocimiento de caracteres en sí, sino el runtime compartido que resuelve las etapas de análisis de documento: limpieza de página, detección de líneas de texto, segmentación de layout en 25 clases, razonamiento de orden de lectura posterior al CTC, extracción de estructura de tablas en HTML5, reconocimiento de fórmulas en LaTeX y enrutado ligero de páginas.

El paquete completo ocupa 260,9 MB en disco (repositorio de 0,3 GB) y se distribuye en formato ONNX con cuantizaciones FP16 e INT8, sin dependencia de PyTorch. Está pensado para digitalización y OCR de archivo, con soporte declarado para 15 idiomas y scripts diversos (latino, árabe, CJK, persa, urdu, hindi, ruso, hebreo, tailandés).

Su relevancia actual radica en que ofrece un pipeline de análisis de documento de nivel producción con licencia Apache 2.0 y ejecución en CPU, lo que reduce la barrera de despliegue frente a alternativas basadas en modelos visión-lenguaje de gran tamaño. La versión 2.0.0 incorpora el analizador de layout PP-DocLayoutV4, un razonador multimodal de orden de lectura y el parser de tablas TableFormerV2, manteniendo compatibilidad hacia atrás con los scripts CLI de la v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stack de componentes ONNX: detector de lineas DBNet v2, analizador de layout PP-DocLayoutV4 (25 clases), razonador transformer multimodal de orden de lectura, parser de tablas TableFormerV2 (OTSL) y router de flags de pagina |
| Parametros totales | No disponible (peso total del paquete: 260,9 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision sobre imagen de documento; sin ventana de texto) |
| Tipos de cuantizacion | FP16 (layout y tablas) e INT8 (razonador de layout y router de flags) |
| Idiomas soportados | Multilingue: en, ar, zh, ja, ko, fa, ur, hi, ru, he, fr, de, nl, th |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (runtime `onnxruntime`, ejecucion en CPU) |

## Arquitectura y entrenamiento

PG-OCR Shared v2.0.0 es un runtime modular compuesto por varios grafos ONNX independientes. El detector de líneas (`det_dbnet_v2.onnx`, 7,91 MB) se basa en DBNet v2 y está adaptado a múltiples scripts y documentos de archivo, con mecanismos de rescate de teselas para tablas densas y formatos de gran tamaño. El analizador de layout primario (`layout_ppdocv4_fp16.onnx`, 65,73 MB en FP16) utiliza PP-DocLayoutV4, con orden de lectura D2RO nativo y compartición de mapas de características RoI P3 con coste FLOP cero.

El razonador de layout de nivel 2 (`layout_reasoner.onnx`, 10,96 MB en INT8) es un transformer ONNX de perfil delgado ("deep-thin") con Block Attention Residuals y refinamiento latente opcional en dos pasadas. Razona conjuntamente sobre la geometría de las líneas, las características visuales RoI del nivel 1 y el texto de frontera UTF-8 multilingüe para resolver orden de lectura complejo, encabezados, enlaces estructurales y rechazo de falsas tablas; se omite con 0 ms en páginas simples de una columna y consume entre 0,2 y 16,65 ms por página en 4 hilos de CPU. El parser de tablas TableFormerV2 (`tableformer_v2/fp16/`, 98,17 MB en 3 grafos FP16) emite tablas HTML5 con `<thead>` y `<tbody>`, `rowspan`/`colspan` exactos y orden de columnas RTL/LTR. El router de flags de página (`page_flags.onnx` + `page_flags_thresholds.json`, 4,80 MB) es un modelo de 7 cabezas que en ~7 ms/página clasifica `no_text`, `is_handwritten`, `hard_page_recommend_vlm` y otras señales para saltar páginas en blanco o escalar opcionalmente a un VLM.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens o imágenes empleadas, ni sobre procesos de ajuste como RLHF o DPO.

## Capacidades

- Detección de líneas de texto multiescritura, con soporte específico para tablas densas y formatos de gran tamaño.
- Segmentación de layout en 25 clases mediante PP-DocLayoutV4 y orden de lectura D2RO nativo.
- Razonamiento de orden de lectura y roles semánticos de segundo nivel sobre geometría, características visuales y texto multilingüe.
- Extracción de estructura de tablas como HTML5 con encabezados, cuerpos, spans y orden de columnas según la dirección del script.
- Reconocimiento de fórmulas en LaTeX (componente `formula/formula_en`).
- Enrutado de página en 7 cabezas: página sin texto, manuscrita, recomendación de escalado a VLM y otras.
- Soporte multilingüe con 15 idiomas declarados y cobertura de más de 17 scripts según la model card.
- Ejecución pura en CPU sin PyTorch, con cuantización FP16 e INT8.
- Compatibilidad hacia atrás con los módulos v1 (`layout_rt_detrv2.onnx`, `tables_slanet_plus.onnx`).

## Casos de uso

- Digitalización de archivo a gran escala: el router de flags a ~7 ms/página permite descartar páginas en blanco y detectar manuscritos antes de invocar reconocimiento, reduciendo el coste de procesar miles de páginas en CPU sin GPU.
- Extracción de tablas financieras o técnicas: el parser TableFormerV2 emite HTML5 con `rowspan`/`colspan` y respeta el orden RTL/LTR, lo que permite volcar tablas a un formato canónico para su posterior validación o inserción en bases de datos.
- Ordenación de lectura en documentos multicolumna complejos: el razonador de nivel 2 resuelve encabezados, enlaces estructurales y orden de lectura en páginas de layout complejo con un coste acotado (≤17 ms por página en 4 hilos), mientras que las páginas simples se procesan sin coste adicional.
- Reconocimiento de fórmulas matemáticas en literatura científica: el componente de fórmulas emite LaTeX directamente, utilizable para importar ecuaciones a documentos técnicos o a editores matemáticos.
- Procesamiento de documentos en árabe, persa, urdu y hebreo: el razonamiento conjunto sobre texto UTF-8 de frontera y geometría permite manejar scripts de escritura derecha a izquierda sin reconstrucciones posteriores.
- Pipeline de OCR escalable en CPU con escalado selectivo a VLM: las páginas marcadas por la cabeza `hard_page_recommend_vlm` pueden desviarse a un modelo visión-lenguaje de mayor coste, mientras el resto del corpus permanece en el runtime CPU.
- Limpieza y preprocesado en una cadena de OCR existente: al conservar compatibilidad con los módulos v1 y los scripts CLI de PG-OCR, el paquete puede desplegarse como capa de análisis previa sin reescribir el pipeline de reconocimiento de texto.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, marca `verified: false` en la model-index):

| Benchmark | Conjunto de datos | Metrica | Valor |
|---|---|---|---|
| Document Parsing | opendatalab/OmniDocBench v1.6_full (1.651 p) | Overall | 73,23 |
| Document Parsing | opendatalab/OmniDocBench v1.6_full | Text Edit Distance | 0,1496 |
| Document Parsing | opendatalab/OmniDocBench v1.6_full | Formula CDM | 68,55 |
| Document Parsing | opendatalab/OmniDocBench v1.6_full | Table TEDS | 66,09 |
| Document Parsing | opendatalab/OmniDocBench v1.6_full | Table TEDS-S | 78,07 |
| Document Parsing | opendatalab/OmniDocBench v1.6_full | Reading Order Edit | 0,224 |
| Arabic Document OCR | Misraj/Misraj-DocOCR (400 p) | Baseer CER | 0,157 |
| Arabic Document OCR | Misraj/Misraj-DocOCR | Plain Exact-Letter CER | 0,134 |
| Arabic Document OCR | Misraj/Misraj-DocOCR | chrF | 86,93 |
| Arabic Document OCR | Misraj/Misraj-DocOCR | TEDS (tables) | 43,21 |
| Arabic Document OCR | Misraj/Misraj-DocOCR | MARS | 65,07 |
| Arabic Document OCR | Misraj/Misraj-DocOCR | Token-Multiset F1 | 87,97 |
| Multilingual Document Parsing | ahmedheakl/DocAtlas-Bench (5.575 p, 92 idiomas) | Overall (macro 92 idiomas) | 47,73 |
| Multilingual Document Parsing | ahmedheakl/DocAtlas-Bench | Overall (79 idiomas soportados) | 52,22 |
| Multilingual Document Parsing | ahmedheakl/DocAtlas-Bench | Text Edit Distance | 0,272 |
| Multilingual Document Parsing | ahmedheakl/DocAtlas-Bench | Table TEDS | 22,63 |
| Multilingual Document Parsing | ahmedheakl/DocAtlas-Bench | Reading Order Edit | 0,1 |

No se han publicado resultados de comparación frente a modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0 (ejecución en CPU; no requiere GPU).
- Memoria en disco del paquete completo: 260,9 MB.
- GPU recomendadas: ninguna, el runtime está diseñado específicamente para CPU.
- Cabe en GPU consumer: no aplica; se ejecuta sin GPU.
- Opciones de despliegue: `onnxruntime` (biblioteca declarada). No se indican integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de stack.
- Latencia estimada: router de flags ~7 ms/página; razonador de layout 0 ms en páginas simples de una columna y 0,2–16,65 ms/página en layouts complejos con 4 hilos de CPU; parser de tablas 0,0 ms en páginas sin tablas.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PG-OCR Shared v2.0.0 (`loay/pg-ocr-shared-v1`) | Stack ONNX de análisis de documento en CPU | No disponible (260,9 MB totales) | No aplica | Overall 73,23 en OmniDocBench v1.6_full; 52,22 en idiomas soportados de DocAtlas-Bench | Apache 2.0 | Hugging Face, runtime ONNX |
| PP-DocLayoutV4 (componente integrado) | Detector de layout 25 clases | No disponible | No aplica | Integrado como analizador primario del stack | Apache 2.0 | Incluido en el paquete |
| TableFormerV2 (componente integrado) | Decodificador OTSL de tablas | No disponible | No aplica | Incluido como parser primario de tablas | Apache 2.0 | Incluido en el paquete |
| Modelos VLM de OCR generalistas | Visión-lenguaje | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en la model-index del autor; deben considerarse declarativos hasta contar con reproducción independiente.
- El rendimiento multilingüe cae cuando se evalúa sobre los 92 idiomas de DocAtlas-Bench: Overall 47,73 frente a 52,22 en los 79 idiomas declarados como soportados, lo que indica brechas claras en idiomas fuera de la lista.
- El rendimiento en tablas en árabe es notablemente inferior al de tablas en el benchmark principal (TEDS 43,21 en Misraj-DocOCR frente a 66,09 en OmniDocBench).
- No es un modelo de reconocimiento de texto completo: requiere emparejarse con uno de los modelos de la familia PG-OCR (multilingüe o CJK) para obtener la transcripción final.
- El paquete incluye 20 modelos de la familia; las capacidades y la calidad dependen del modelo de reconocimiento concreto elegido, no solo de este runtime.
- El escalado a VLM queda como recomendación del router de flags; las páginas marcadas como difíciles o manuscritas pueden quedar fuera del alcance de calidad del stack en CPU.
- Licencia Apache 2.0: sin restricciones conocidas para uso comercial, pero deben verificarse las licencias de los componentes upstream integrados (PP-DocLayoutV4 y TableFormerV2 se declaran Apache 2.0).
- El repositorio no incluye información sobre sesgos demográficos, de dominio o de idioma más allá de las cifras de DocAtlas-Bench.
- El número de descargas registrado es 0 en el momento de la consulta, por lo que no hay evidencia pública de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingüe PG-OCR: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Modelo CJK PG-OCR: https://huggingface.co/loay/pg-ocr-cjk-v1
- Colección PG-OCR: https://huggingface.co/collections/loay/pretty-good-ocr-pg-ocr-v1
- Dataset OmniDocBench: https://huggingface.co/datasets/opendatalab/OmniDocBench
- Dataset Misraj-DocOCR: https://huggingface.co/datasets/Misraj/Misraj-DocOCR
- Dataset DocAtlas-Bench: https://huggingface.co/datasets/ahmedheakl/DocAtlas-Bench
