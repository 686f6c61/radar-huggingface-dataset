# logxdx/hyperparse-models

## Resumen

hyperparse-models es un repositorio de modelos ONNX de propósito específico publicado por el desarrollador logxdx como dependencia del motor de parsing de PDF `hp` (hyperparse), una herramienta escrita en C++/CUDA que convierte documentos PDF en representaciones estructuradas de layout, texto, fórmulas y Markdown. No es un modelo generativo de lenguaje, sino una colección de submodelos especializados (detección y reconocimiento OCR, análisis de layout, reconocimiento de fórmulas, estructura de tablas, orden de lectura y clasificación de escritura) empaquetados como grafos ONNX optimizados para compilarse a motores TensorRT en la GPU local.

El repositorio, de unos 0,4 GB, agrupa componentes procedentes de distintos proyectos: el modelo de layout D-FINE de OXR-1.0 (SoMark), los detectores y reconocedores PP-OCRv6 y PP-FormulaNet-S de PaddleOCR, un LayoutNet de tablas de OCRia-nano-1, un OrderNet de Indra OCR v1.1.0 y los clasificadores y reconocedores multiescritura de Indra OCR 1.2. La mayoría de los pesos están en FP16 o FP32, con variantes INT8 para tablas y orden de lectura. Su relevancia radica en que ofrece un pipeline de parsing documental completo y ejecutable en local, sin dependencia de APIs externas, con verificación criptográfica de los ficheros mediante `manifest.json`.

La licencia es mixta: Apache-2.0 para los componentes derivados de PaddleOCR y una licencia propia (OCRIA) para los componentes de OCRia e Indra. Al no ser un modelo de lenguaje, carece de parámetros totales comparables, ventana de contexto o capacidades de generación; su unidad de trabajo es la página y la línea de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conjunto de submodelos: D-FINE (layout), PP-OCRv6 det/rec (OCR), PP-FormulaNet-S (fórmulas), LayoutNet (tablas), OrderNet (orden de lectura), PP-LCNet_x1_0_doc_ori (orientación), YOLOv8 (celdas de tabla), Indra OCR 1.2 (router de escritura y reconocedores) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos por página/línea, no generativos de texto libre) |
| Tipos de cuantización | FP32, FP16, INT8 (Q/DQ) en tablas y orden de lectura |
| Idiomas soportados | Multiescritura vía Indra OCR 1.2: latino, griego, cirílico, devanagari, bengalí, CJK (incl. hangul), escrituras RTL, índicas, thai, lao, jemer, armenio, georgiano, etíope; diccionario tiny de 6.904 caracteres |
| Licencia | Mixta: Apache-2.0 (PaddleOCR) y OCRIA (componentes propios); ver LICENSE-OXR |
| Formato de pesos | ONNX (FP32/FP16/INT8); motores TensorRT `.plan` generados en local por `hp` |

## Arquitectura y entrenamiento

El repositorio no entrena modelos: reempaqueta y convierte pesos existentes a ONNX para su ejecución en TensorRT. El layout usa D-FINE con entrada fija de 960×960 y letterbox, exportado desde OXR-1.0 con 12 clases de layout. El OCR se basa en PP-OCRv6 en tres tamaños (tiny, small, medium), con detección de texto y reconocimiento separados; las conversiones a FP16 se hicieron con NVIDIA ModelOpt autocast, manteniendo entradas y salidas en FP32 en los modelos tiny y medium para preservar exactamente las puntuaciones del FP32 original (según el autor, mismas puntuaciones en IDL, BHL, OmniParseBench y olmOCR-bench, con 1,4-2 veces más velocidad en TensorRT).

El reconocimiento de fórmulas emplea PP-FormulaNet-S dividido en tres grafos para permitir decodificación paso a paso en TensorRT: un encoder de imagen (`encoder.onnx`), una proyección key/value de atención cruzada (`prep.onnx`) y un paso de decodificador batcheado de 3 tokens con caché de autoatención fija de 1.056 posiciones (`step_batched_fp16.onnx`). Existe además una variante `step_kvc_fp16.onnx` con caché de solo lectura que devuelve únicamente las nuevas filas de keys y values, evitando copiar la caché completa en cada paso. El encoder y prep se mantienen en FP32 porque, según el autor, FP16 alteraba tokens en algunas fórmulas. La estructura de tablas usa LayoutNet sobre unidades de texto e imagen de página, con variantes FP16 e INT8 Q/DQ, y el orden de lectura usa OrderNet con cabeza de clases en FP32 incluso en la versión FP16.

## Capacidades

- Detección y reconocimiento de texto OCR sobre páginas escaneadas y digitales, con tres perfiles de tamaño (tiny, small, medium).
- Análisis de layout con 12 clases sobre entrada de 960×960.
- Reconocimiento de fórmulas matemáticas a partir de recortes de imagen, con decodificación incremental en TensorRT.
- Detección de estructura de tablas (LayoutNet) y detección de celdas en tablas con líneas (YOLOv8, marcado como solo para pruebas).
- Orden de lectura y agrupación en bloques a partir de líneas de texto (OrderNet).
- Clasificación de orientación de página (0/90/180/270 grados) para enderezar escaneos antes del OCR.
- Enrutado por escritura (script router) que decide qué reconocedor lee cada línea: base, CJK, RTL o world.
- Verificación de integridad de los ficheros descargados mediante SHA-256 en `manifest.json`.
- No soporta tool calling, agentes, generación de texto libre, visión general ni audio.

## Casos de uso

- Digitalización masiva de archivos PDF: el pipeline completo (orientación, OCR, layout, orden de lectura) convierte lotes de documentos en Markdown estructurado ejecutándose en local, sin enviar datos a servicios externos.
- Extracción de contenido científico y técnico: PP-FormulaNet-S reconoce fórmulas matemáticas en artículos y apuntes, y el layout D-FINE separa cuerpo, figuras y tablas para reconstruir el documento.
- Procesamiento de facturas y formularios con tablas: LayoutNet detecta la estructura de tablas y el detector de celdas (en fase de pruebas) ayuda con tablas delimitadas por líneas, permitiendo extraer filas y columnas de forma fiable.
- Digitalización multilingüe: el router de Indra OCR 1.2 selecciona el reconocedor adecuado por línea, lo que permite procesar documentos con mezcla de latino, CJK, árabe o escrituras índicas en un mismo flujo.
- Preprocesado para pipelines RAG: el Markdown con orden de lectura correcto y tablas preservadas sirve como entrada limpia para indexación y búsqueda semántica sobre corpus documentales.
- Archivística y cumplimiento normativo: al ejecutarse íntegramente en GPU local y verificar cada fichero por SHA-256, encaja en entornos donde los documentos no pueden salir de la infraestructura propia.
- Enderezado de escaneos heredados: el clasificador de orientación corrige páginas giradas antes del OCR, reduciendo errores en lotes de digitalizaciones antiguas.

## Benchmarks y rendimiento

El autor menciona que las versiones FP16 de los modelos tiny y medium de OCR obtienen las mismas puntuaciones que FP32 en los conjuntos IDL, BHL, OmniParseBench y olmOCR-bench, y son entre 1,4 y 2 veces más rápidas en TensorRT. No se publican cifras concretas de esos benchmarks en la información disponible.

| Comparativa | Resultado |
|---|---|
| PP-OCRv6 tiny/medium FP16 vs FP32 | Mismas puntuaciones en IDL, BHL, OmniParseBench y olmOCR-bench (sin cifras) |
| Aceleración FP16 en TensorRT | 1,4-2× frente a FP32 |

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- GPU NVIDIA con soporte TensorRT: los motores `.plan` se compilan para la GPU y versión de TensorRT locales en el primer uso.
- VRAM estimada: no disponible en la información proporcionada; el repositorio completo ocupa 0,4 GB, por lo que el peso en disco es reducido, pero la VRAM depende de los motores compilados y del tamaño de lote.
- GPU recomendadas: no disponible; cualquier GPU NVIDIA compatible con TensorRT debería poder compilar los motores, aunque no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Despliegue: el flujo previsto es el binario `hp` (C++/CUDA) con TensorRT; los ONNX también pueden ejecutarse con otros runtimes ONNX, aunque no está documentado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Ejecución | Notas |
|---|---|---|---|---|
| hyperparse-models | Pipeline documental ONNX/TensorRT | Mixta (Apache-2.0 + OCRIA) | Local, TensorRT | OCR, layout, fórmulas, tablas y orden de lectura en un solo paquete |
| PaddleOCR (PP-OCRv6, PP-FormulaNet-S) | Componentes OCR y fórmulas | Apache-2.0 | PaddlePaddle / ONNX | Origen de buena parte de los pesos; hyperparse los reempaqueta en FP16 para TensorRT |
| OXR-1.0 (SoMark) | Layout documental | no disponible | no disponible | Solo se usa su modelo D-FINE de layout |
| Indra OCR 1.2 | OCR multiescritura | no disponible | no disponible | Origen del router de escritura y los reconocedores base/CJK/RTL/world |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre, no razona y no admite instrucciones en lenguaje natural.
- La licencia es mixta y parcialmente propietaria (OCRIA); es imprescindible revisar LICENSE-OXR antes de cualquier uso comercial.
- Los motores TensorRT son específicos de la GPU y la versión de TensorRT: cambiar de hardware obliga a recompilar.
- El detector de celdas de tabla (YOLOv8) está marcado explícitamente como solo para pruebas.
- El encoder y prep de fórmulas se mantienen en FP32 porque FP16 alteraba tokens en algunas fórmulas; forzar FP16 en esos grafos puede degradar la salida.
- Riesgo de errores OCR en escaneos de baja calidad, escrituras poco representadas o tablas sin líneas; no se documentan tasas de error por escritura.
- El modelo de layout cubre 12 clases fijas; layouts atípicos pueden clasificarse mal.
- No se especifican sesgos conocidos ni cobertura idiomática detallada más allá de la lista de escrituras del router.
- El rendimiento depende de la compilación de motores en el primer uso, lo que añade latencia inicial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/logxdx/hyperparse-models
- Modelos FP32 de OCR tiny y medium: https://huggingface.co/logxdx/hyperparse-models-fp32
- Licencia OXR: https://huggingface.co/logxdx/hyperparse-models/blob/main/LICENSE-OXR
- SoMark (OXR-1.0): https://github.com/SoMarkAI
- PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
