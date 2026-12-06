# logxdx/hyperparse-models

## Resumen

hyperparse-models es un repositorio de modelos ONNX publicados por el usuario logxdx que constituye la base del motor de inferencia de hyperparse (`hp`), un analizador de PDF escrito en C++/CUDA que convierte documentos PDF en representaciones estructuradas de maquetacion, texto, formulas y Markdown. No se trata de un modelo de lenguaje generativo, sino de una coleccion de redes especializadas en distintas tareas de vision y reconocimiento documental: deteccion de maquetacion, OCR, reconocimiento de formulas matematicas, estructura de tablas y orden de lectura.

El repositorio empaqueta los pesos en formato ONNX (mayoria en FP16, con algunas partes en FP32) y los binarios de `hp` los compilan a motores TensorRT especificos para la GPU y version de TensorRT locales en el primer uso. Los modelos proceden de terceros: D-FINE de OXR-1.0 (SoMark), PP-OCRv6 y PP-FormulaNet-S de PaddleOCR, PP-DocLayoutV4, PP-LCNet y un detector de celdas YOLOv8, ademas de componentes propios de Indra OCR (clasificador de escritura y reconocedores por grupo de escrituras) y LayoutNet/OrderNet de OCRia-nano e Indra.

Su relevancia radica en que ofrece un pipeline documental completo y optimizado para produccion con TensorRT, con verificacion de integridad mediante `manifest.json` (tamano y SHA-256 por fichero), y con licencia mixta Apache-2.0 para los componentes PaddleOCR y condiciones propias para OXR e OCRia. El repositorio ocupa aproximadamente 0,5 GB y acumula casi 3000 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion de redes especializadas: D-FINE (deteccion de maquetacion), PP-DocLayoutV4 (maquetacion y orden de lectura), PP-OCRv6 det/rec (OCR), PP-FormulaNet-S (formulas, encoder-decoder), LayoutNet (tablas), OrderNet (orden de lectura), PP-LCNet_x1_0_doc_ori (orientacion), YOLOv8 (celdas de tabla), Indra OCR (clasificador de escritura y reconocedores) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el decoder de formulas usa cache de auto-atencion fija de 1056 posiciones) |
| Tipos de cuantizacion | FP16 (mayoria), FP32 (encoder y prep de formulas, orientacion, Indra OCR, fuentes de tablas y orden); conversion FP16 con NVIDIA ModelOpt autocast |
| Idiomas soportados | Multiples escrituras via Indra OCR: latin, griego, cirilico, devanagari, bengali, CJK (incl. hangul), escrituras de derecha a izquierda, indicas, thai, lao, khmer, armenio, georgiano, etiope; idiomas concretos no disponibles |
| Licencia | Mixta: Apache-2.0 (componentes PaddleOCR) + condiciones OXR y OCRia (`mixed-apache-2.0-oxr-and-ocria`) |
| Formato de pesos | ONNX (fuente) y TensorRT `.plan` (generado localmente por `hp`) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios, sino que exporta y convierte modelos de terceros a ONNX para su ejecucion sobre TensorRT. La maquetacion se cubre con D-FINE (12 clases, entrada fija de 960x960 con letterbox) y con PP-DocLayoutV4 (25 clases, quads y cabezas de orden de lectura, entrada de 800x800 estirada). El OCR usa PP-OCRv6 en tres tamanos (tiny, small, medium) con deteccion y reconocimiento separados; los modelos tiny y medium parten de exportaciones ONNX FP32 de PaddleOCR convertidas a FP16 con ModelOpt, manteniendo entradas y salidas en FP32. El reconocimiento de formulas emplea PP-FormulaNet-S dividido en tres grafos (encoder de imagen, proyeccion key/value de atencion cruzada y un paso de decoder por lotes de 3 tokens con cache fija de 1056 ranuras), lo que permite ejecutar el decoder paso a paso en TensorRT.

La estructura de tablas se resuelve con LayoutNet de OCRia-nano-1 (sobre unidades de texto e imagen de pagina) y, para tablas con lineas, con un detector de celdas YOLOv8 a 640x640 en formato NHWC. El orden de lectura usa OrderNet de Indra OCR v1.1.0, que opera sobre lineas de texto y predice clases de bloque y enlaces entre bloques. Indra OCR 1.2 aporta un clasificador de escritura por linea (base, CJK, RTL, world) que enruta cada linea al reconocedor adecuado. La orientacion de pagina se corrige con PP-LCNet_x1_0_doc_ori (0/90/180/270) antes del OCR. No se dispone de datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) porque estos modelos no son generativos de proposito general.

## Capacidades

- Deteccion de maquetacion documental con dos alternativas (D-FINE de 12 clases y PP-DocLayoutV4 de 25 clases con quads y orden de lectura).
- OCR multi-escritura con deteccion y reconocimiento separados y tres tamanos de modelo (tiny, small, medium).
- Enrutado automatico de escritura por linea (latin, CJK, RTL, indicas, thai, lao, khmer, armenio, georgiano, etiope) mediante clasificador Indra OCR.
- Reconocimiento de formulas matematicas con PP-FormulaNet-S y decodificacion paso a paso en TensorRT.
- Deteccion de estructura de tablas (LayoutNet) y deteccion de celdas en tablas con lineas (YOLOv8).
- Prediccion de orden de lectura y clases de bloque con OrderNet.
- Correccion de orientacion de pagina (0, 90, 180, 270 grados).
- Conversion de PDF a Markdown estructurado a traves del binario `hp`.
- Verificacion de integridad de ficheros mediante `manifest.json` (tamano y SHA-256).
- No soporta tool calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.

## Casos de uso

- Digitalizacion masiva de PDF escaneados: el pipeline aplica correccion de orientacion, OCR multi-escritura y reconstruccion de maquetacion para producir texto estructurado y Markdown, adecuado para archivos documentales y bibliotecas digitales.
- Extraccion de contenido de articulos cientificos: la combinacion de PP-FormulaNet-S para formulas y LayoutNet para tablas permite recuperar ecuaciones y tablas junto al texto, util para bases de conocimiento cientifico.
- Procesamiento de facturas y documentos financieros: el detector de celdas YOLOv8 y LayoutNet reconstruyen tablas con lineas, lo que facilita la extraccion de importes y conceptos en pipelines contables.
- Conversion de documentacion tecnica a Markdown para bases de conocimiento internas: `hp` genera Markdown con maquetacion, listo para ingestarse en sistemas RAG o wikis.
- Digitalizacion multilingue y multiescritura: el clasificador Indra enruta lineas en latin, CJK, arabe, indicas y otras escrituras, permitiendo procesar corpus heterogeneos sin cambiar de pipeline.
- Despliegue en produccion sobre GPU con TensorRT: los motores `.plan` se compilan para la GPU local, lo que reduce latencia y permite servir el parser en entornos con requisitos de rendimiento (1,4-2x mas rapido en FP16 frente a FP32 segun la model card).
- Preprocesado de corpus para entrenamiento de modelos de lenguaje: la salida estructurada (texto, formulas, tablas, orden de lectura) sirve como etapa de limpieza y normalizacion de documentos.

## Benchmarks y rendimiento

La model card indica que los modelos tiny y medium de OCR obtienen las mismas puntuaciones en FP16 que en FP32 sobre los conjuntos IDL, BHL, OmniParseBench y olmOCR-bench, y que son entre 1,4 y 2 veces mas rapidos en TensorRT. No se publican cifras absolutas de dichos benchmarks en la informacion disponible.

| Metrica | Resultado |
|---|---|
| Precision FP16 vs FP32 (OCR tiny/medium) | Identica en IDL, BHL, OmniParseBench y olmOCR-bench |
| Aceleracion FP16 vs FP32 en TensorRT | 1,4-2x |
| Valores absolutos de benchmarks | no disponibles |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa 0,5 GB y los motores TensorRT se compilan para la GPU local, por lo que el consumo depende del modelo cargado y del tamano de lote.
- GPU recomendadas: no se especifican modelos concretos; se requiere una GPU NVIDIA compatible con TensorRT y con la version de TensorRT usada para compilar los motores.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano reducido de los modelos (OCR tiny/small/medium, D-FINE, PP-FormulaNet-S), aunque no se confirma en la informacion disponible.
- Opciones de despliegue: binario `hp` (C++/CUDA) con TensorRT; los ficheros ONNX pueden usarse con otros runtimes ONNX, pero el flujo documentado es TensorRT.
- Latencia y throughput: solo se indica una mejora de 1,4-2x en FP16 frente a FP32; cifras absolutas no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hyperparse-models | Pipeline documental ONNX/TensorRT (OCR, maquetacion, formulas, tablas) | no aplica | Mixta Apache-2.0 + OXR/OCRia | Hugging Face, ~2952 descargas |
| PaddleOCR (PP-OCRv6, PP-FormulaNet-S) | Modelos OCR y formulas individuales | no aplica | Apache-2.0 | PaddleOCR, ampliamente disponible |
| OXR-1.0 (SoMark) | Modelo de maquetacion | no aplica | Condiciones OXR | GitHub SoMarkAI |
| OCRia-nano-1 | Modelo de estructura de tablas | no aplica | Condiciones OCRia | Incluido en este repositorio |

No se dispone de datos de rendimiento comparativos entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre, no razona y no soporta tool calling ni agentes.
- La licencia es mixta y no completamente permisiva: los componentes OXR y OCRia tienen condiciones propias que deben revisarse antes de uso comercial; el enlace a la licencia OXR esta en el repositorio.
- Los motores TensorRT se compilan para la GPU y version de TensorRT locales, por lo que la portabilidad entre entornos exige recompilacion.
- Algunos ficheros (fuentes FP32 de tablas y orden) no estan en el manifiesto y no se descargan automaticamente.
- El detector de celdas YOLOv8 para tablas con lineas esta marcado como "testing only" en la model card.
- Riesgo de errores en OCR y reconocimiento de formulas en documentos de baja calidad o escrituras poco representadas; no se documentan tasas de error absolutas.
- Sesgos conocidos: no documentados.
- Idiomas concretos soportados: no disponibles; solo se detallan grupos de escrituras.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/logxdx/hyperparse-models
- Fuentes FP32 de OCR tiny y medium: https://huggingface.co/logxdx/hyperparse-models-fp32
- Licencia OXR: https://huggingface.co/logxdx/hyperparse-models/blob/main/LICENSE-OXR
- PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- SoMark (OXR-1.0): https://github.com/SoMarkAI
