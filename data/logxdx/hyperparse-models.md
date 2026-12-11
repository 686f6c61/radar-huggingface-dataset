# logxdx/hyperparse-models

## Resumen

hyperparse-models es un repositorio de modelos ONNX publicados por el usuario logxdx que constituye la base del motor de inferencia de hyperparse (`hp`), un analizador de PDF escrito en C++/CUDA que convierte documentos PDF en representaciones estructuradas de layout, texto, formulas y Markdown. No se trata de un modelo de lenguaje generativo, sino de una coleccion de submodelos especializados en tareas de vision documental: deteccion de layout, OCR en multiples scripts, reconocimiento de formulas matematicas, estructura de tablas y orden de lectura. El repositorio actua como fuente de la que los binarios de `hp` descargan los ficheros ONNX, verifican su integridad mediante `manifest.json` y compilan motores TensorRT especificos para la GPU local.

El paquete integra componentes procedentes de varios proyectos open source: el modelo de layout D-FINE de OXR-1.0, los detectores y reconocedores de texto PP-OCRv6 de PaddleOCR, el reconocedor de formulas PP-FormulaNet-S, los modelos de estructura de tablas LayoutNet v1.5.0 y OrderNet, el clasificador de orientacion de pagina PP-LCNet_x1_0_doc_ori y los reconocedores multiescritura de Indra OCR 1.2 y OCRia-nano-1. La mayoria de los ficheros estan convertidos a FP16 (algunos con entradas y salidas en FP32, y uno en INT8 explicito) para acelerar la inferencia en TensorRT.

La relevancia actual del repositorio radica en que ofrece un pipeline completo de parsing documental optimizado para GPU, con modelos empaquetados en ONNX y listos para compilar a TensorRT, lo que reduce la friccion de desplegar OCR y analisis de layout en produccion. El repositorio ocupa aproximadamente 0,5 GB y acumula 2.959 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de submodelos especializados: D-FINE (layout), PP-OCRv6 (deteccion y reconocimiento de texto), PP-FormulaNet-S (formulas), LayoutNet v1.5.0 (tablas), OrderNet (orden de lectura), PP-LCNet_x1_0_doc_ori (orientacion), YOLOv8 (celdas de tabla), Indra OCR 1.2 (router de scripts y reconocedores), OCRia-nano-1 (reconocedor latin INT8) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el decoder de formulas usa una cache de auto-atencion fija de 1.056 slots) |
| Tipos de cuantizacion | FP16 (mayoria de ficheros), FP32 (encoder y prep de formulas, doc_ori, Indra), INT8 simetrico QDQ (nano/rec_latin.onnx) |
| Idiomas soportados | Latin, griego, cirilico, devanagari, bengali (rec_base); CJK incluido hangul (rec_cjk); scripts de derecha a izquierda (rec_rtl); otras escrituras indias, thai, lao, khmer, armenio, georgiano, etiope (rec_world); latin en OCRia-nano-1 |
| Licencia | mixed-apache-2.0-oxr-and-ocria (licencia mixta; enlace a LICENSE-OXR) |
| Formato de pesos | ONNX (compilados a motores TensorRT `.plan` por el binario `hp`) |

## Arquitectura y entrenamiento

El repositorio no contiene un unico modelo entrenado por el autor, sino una coleccion de modelos de terceros convertidos y empaquetados. El componente de layout principal es D-FINE, integrado en SoMark OXR-1.0, exportado a ONNX con entrada fija de 960x960 y convertido a FP16; cubre 12 clases de layout. Como alternativa existe PP-DocLayoutV4 (`layout_v4_800.onnx`), con 25 clases, cabezas de quads y orden de lectura, en FP16 con E/S FP32 y entrada de 800x800 estirada.

Para OCR se emplean los modelos PP-OCRv6 de PaddleOCR en tres tamanos (tiny, small y medium) para deteccion y reconocimiento, convertidos desde el modelo de inferencia PaddlePaddle a ONNX con batch y anchura dinamicos y posteriormente a FP16 mediante NVIDIA ModelOpt autocast. Los modelos tiny y medium conservan entradas y salidas en FP32 y, segun la model card, mantienen las mismas puntuaciones que FP32 en IDL, BHL, OmniParseBench y olmOCR-bench con una mejora de velocidad de 1,4 a 2 veces en TensorRT. El reconocimiento de formulas usa PP-FormulaNet-S, exportado como tres grafos (encoder de imagen, proyeccion key/value de atencion cruzada y un paso de decoder por lotes de 3 tokens con cache de auto-atencion fija de 1.056 slots) para permitir decodificacion paso a paso en TensorRT. La estructura de tablas se cubre con LayoutNet v1.5.0 (canvas de 768x768, rama de imagen HGNetV2-B0) y OrderNet para orden de lectura. El enrutado multiescritura lo realiza Indra OCR 1.2, con un clasificador de script por linea y cuatro reconocedores especializados. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion de datasets ni procesos de RLHF/DPO, ya que estos modelos se distribuyen como artefactos de inferencia preentrenados por sus proyectos de origen.

## Capacidades

- Deteccion de layout documental con D-FINE (12 clases, entrada 960x960) y PP-DocLayoutV4 (25 clases, quads y orden de lectura, entrada 800x800).
- OCR de texto con PP-OCRv6 en variantes tiny, small y medium, con deteccion y reconocimiento separados y diccionarios de caracteres (6.904 caracteres en el diccionario tiny).
- Reconocimiento de formulas matematicas con PP-FormulaNet-S mediante decodificacion por pasos en TensorRT.
- Analisis de estructura de tablas con LayoutNet v1.5.0 y un detector de celdas basado en YOLOv8 para tablas con lineas.
- Determinacion del orden de lectura con OrderNet.
- Clasificacion de orientacion de pagina (0, 90, 180 y 270 grados) con PP-LCNet_x1_0_doc_ori para enderezar escaneos antes del OCR.
- Enrutado multiescritura con Indra OCR 1.2: clasificador de script por linea y reconocedores para latin/griego/cirilico/devanagari/bengali, CJK, derecha-a-izquierda y otras escrituras.
- Reconocimiento de texto latin con OCRia-nano-1 en INT8 (818 caracteres en su charset).
- Conversion de PDF a Markdown como salida final del pipeline `hp`.
- No dispone de tool calling, function calling, capacidades de agente ni generacion de texto libre, al no ser un modelo de lenguaje.

## Casos de uso

- Digitalizacion masiva de archivos PDF: el pipeline `hp` aplica deteccion de layout, OCR y orden de lectura para convertir lotes de documentos escaneados en Markdown estructurado, aprovechando la compilacion a TensorRT para acelerar el procesamiento en GPU.
- Extraccion de texto de documentos multilingues: el router de scripts de Indra OCR 1.2 permite procesar lineas en latin, CJK, arabe, hebreo o escrituras indias dentro del mismo documento, seleccionando el reconocedor adecuado por linea.
- Conversion de articulos cientificos a Markdown: PP-FormulaNet-S reconoce formulas matematicas y LayoutNet v1.5.0 reconstruye tablas, lo que permite generar versiones legibles de papers con ecuaciones y tablas complejas.
- Procesamiento de facturas y formularios con tablas: el detector de celdas YOLOv8 y LayoutNet v1.5.0 identifican la estructura de tablas con lineas para extraer filas y columnas de forma programatica.
- Normalizacion de escaneos girados: PP-LCNet_x1_0_doc_ori clasifica la orientacion de cada pagina y la endereza antes del OCR, util en lotes de documentos escaneados con orientaciones mixtas.
- Indexacion y busqueda documental: la salida en Markdown con layout preservado facilita la fragmentacion y el volcado a motores de busqueda o bases vectoriales para RAG sobre corpus PDF.
- Preprocesado para pipelines de IA generativa: el texto y las formulas extraidos pueden alimentar modelos de lenguaje posteriores, usando hyperparse como etapa de extraccion previa.

## Benchmarks y rendimiento

La model card menciona que los modelos PP-OCRv6 tiny y medium en FP16 mantienen las mismas puntuaciones que sus equivalentes FP32 en IDL, BHL, OmniParseBench y olmOCR-bench, con una mejora de velocidad de 1,4 a 2 veces en TensorRT. No se proporcionan los valores numericos de dichas puntuaciones.

| Benchmark | Resultado | Notas |
|---|---|---|
| IDL | mismo que FP32 (sin cifra) | PP-OCRv6 tiny/medium FP16 |
| BHL | mismo que FP32 (sin cifra) | PP-OCRv6 tiny/medium FP16 |
| OmniParseBench | mismo que FP32 (sin cifra) | PP-OCRv6 tiny/medium FP16 |
| olmOCR-bench | mismo que FP32 (sin cifra) | PP-OCRv6 tiny/medium FP16 |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 0,5 GB en disco y los modelos se compilan a motores TensorRT especificos para la GPU local, por lo que el consumo depende del submodelo y del tamano de lote.
- GPU recomendadas: no disponible; el pipeline requiere una GPU compatible con TensorRT y CUDA, ya que `hp` compila los motores `.plan` para la GPU y version de TensorRT locales.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; al tratarse de modelos de vision de tamano moderado (D-FINE 960, PP-OCRv6 tiny/small/medium, LayoutNet v1.5.0 con HGNetV2-B0), es plausible que quepan en GPU de consumo, pero no se aportan cifras.
- Opciones de despliegue: el unico mecanismo documentado es el binario `hp` (C++/CUDA) que descarga el repositorio, verifica `manifest.json` y compila motores TensorRT. Los ficheros ONNX podrian usarse con otros runtimes ONNX, pero no se documenta soporte oficial.
- Latencia y throughput: la model card indica que los modelos PP-OCRv6 tiny y medium FP16 son entre 1,4 y 2 veces mas rapidos que FP32 en TensorRT; no se proporcionan cifras absolutas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyperparse-models (logxdx) | Suite de modelos de vision documental en ONNX/TensorRT | no disponible | no aplica | mixed-apache-2.0-oxr-and-ocria | Hugging Face (logxdx/hyperparse-models) |
| PaddleOCR (PP-OCRv6) | Deteccion y reconocimiento de texto | no disponible | no aplica | Apache-2.0 | GitHub y modelos PaddlePaddle |
| PP-FormulaNet-S (PaddleOCR) | Reconocimiento de formulas | no disponible | no aplica | Apache-2.0 | PaddleOCR |
| SoMark OXR-1.0 | Layout documental (D-FINE) | no disponible | no aplica | licencia OXR (ver LICENSE-OXR) | GitHub SoMarkAI |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo de lenguaje: no genera texto libre, no soporta tool calling ni razonamiento multi-paso, y no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- La licencia es mixta (Apache-2.0 para componentes PaddleOCR, licencia OXR para el layout D-FINE y licencia OCRia para el reconocedor nano); es necesario revisar cada licencia de origen antes de un uso comercial.
- Los motores TensorRT se compilan para la GPU y version de TensorRT locales, por lo que los artefactos `.plan` no son portables entre maquinas con hardware o versiones distintas.
- El detector de celdas de tabla YOLOv8 se marca explicitamente como "testing only" en la model card, lo que desaconseja su uso en produccion sin validacion adicional.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de idioma mas alla de la cobertura de scripts de los reconocedores.
- La calidad del OCR depende de la resolucion del escaneo y de la orientacion de la pagina; el pipeline incluye un clasificador de orientacion, pero no se detallan umbrales de calidad.
- No se proporcionan cifras de benchmarks absolutas, por lo que la evaluacion comparativa con otros pipelines de parsing documental requiere pruebas propias.
- El repositorio contiene solo los ficheros que usa `hp`; las fuentes FP32 de varios modelos estan en un repositorio privado (`logxdx/hyperparse-models-fp32`) no accesible publicamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/logxdx/hyperparse-models
- Licencia OXR: https://huggingface.co/logxdx/hyperparse-models/blob/main/LICENSE-OXR
- Repositorio de fuentes FP32 (privado): https://huggingface.co/logxdx/hyperparse-models-fp32
- SoMark OXR-1.0 (GitHub): https://github.com/SoMarkAI
- PaddleOCR (GitHub): https://github.com/PaddlePaddle/PaddleOCR
