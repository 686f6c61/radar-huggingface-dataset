# aebayav/tr-techtable-ppocrv5-rec

## Resumen

`aebayav/tr-techtable-ppocrv5-rec` es un modelo de reconocimiento de texto (OCR) de línea o celda, especializado en tablas técnicas escaneadas en turco y alfabeto latino. Lo publica el usuario `aebayav` como un ajuste fino (fine-tuning) del modelo base `PaddlePaddle/latin_PP-OCRv5_mobile_rec`, que a su vez pertenece a la familia PP-OCRv5 de PaddleOCR. El objetivo declarado es mejorar la lectura de tablas de ingeniería escaneadas con ruido: coordenadas, códigos alfanuméricos, números decimales y bordes de celda discontinuos o con motas.

La relevancia de este modelo radica en el salto de precisión que documenta sobre el modelo base en un conjunto de evaluación retenido: pasa de un 61,49 % de coincidencia exacta global a un 85,06 %, y en celdas críticas (numéricas y de código) de un 69,89 % a un 91,82 %, con una reducción de 5,5 veces en el CER crítico. Además, se distribuye en ONNX con inferencia pura en CPU mediante `onnxruntime`, sin dependencia de PaddlePaddle, lo que facilita su despliegue en entornos con recursos limitados.

El repositorio es muy pequeño (en torno a 8 MB por artefacto) y está pensado únicamente como etapa de reconocimiento: no incluye detección de texto ni segmentación de celdas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PPLCNetV3 + SVTR_LCNet (reconocimiento de texto de línea, salida CTC) |
| Parametros totales | no disponible (pesos ONNX de ~8,06 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión OCR; entrada de imagen con altura fija de 48 px y anchura máxima de 1280 px según el ejemplo de uso) |
| Tipos de cuantizacion | no disponible (se distribuye en FP32; el tag `base_model:quantized` aparece en los metadatos de Hugging Face) |
| Idiomas soportados | turco (`tr`) e inglés (`en`); diccionario latino/turco de 836 caracteres con Ç, Ğ, İ, Ö, Ş, Ü, ç, ğ, ı, ö, ş, ü |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 14, 549 nodos tras constant folding con Polygraphy) y PaddleInference (`inference.json`, `inference.pdiparams`, `inference.yml`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `latin_PP-OCRv5_mobile_rec`: un extractor de características PPLCNetV3 combinado con un cabezal de reconocimiento SVTR_LCNet que emite logits CTC sobre 838 clases (token blank, 836 caracteres del diccionario y espacio). La entrada es una imagen de línea de texto normalizada a 48 px de altura y la salida es una secuencia de caracteres con puntuaciones de confianza por paso temporal.

El ajuste fino se realizó sobre 3.292 recortes de línea de entrenamiento y 366 de validación procedentes de cuatro páginas escaneadas de tablas técnicas, sin fuga de documentos entre particiones. La evaluación se hizo sobre una quinta página completamente retenida con 870 celdas, de las que 538 son celdas críticas (numéricas o de código). El entrenamiento consistió en 12 épocas en FP32, tamaño de lote 64, optimizador Adam con Cosine LR (`2e-4`, warmup de 2 épocas) y aumento de datos `RecAug`. La mejor coincidencia exacta en validación fue del 91,53 % con una distancia de edición normalizada de 0,9782. La exportación a ONNX se hizo con `paddle2onnx` en opset 14 y constant folding con Polygraphy, reduciendo el grafo de 1.037 a 549 nodos.

## Capacidades

- Reconocimiento de texto de línea o celda en imágenes escaneadas en turco e inglés.
- Lectura de contenido técnico: coordenadas, números decimales, códigos alfanuméricos y símbolos de tablas de ingeniería.
- Manejo de ruido típico de escaneo: bordes de celda discontinuos, motas y fondo degradado.
- Salida con puntuación de confianza media por celda, útil para filtrado y validación posterior.
- Inferencia en CPU con `onnxruntime` sin dependencias de PaddlePaddle.
- Exportación alternativa en formato PaddleInference para pipelines de PaddleOCR.
- No incluye detección de texto ni segmentación de celdas: requiere un modelo de detección (`det`) o un recortador previo.
- No dispone de tool calling, capacidades de agente, razonamiento multimodal ni generación de texto libre.

## Casos de uso

- Digitalización de planos y tablas de ingeniería escaneados: el modelo reconoce celdas con coordenadas y cotas decimales, y su mejora de 5,5 veces en CER crítico respecto al base lo hace adecuado para pipelines de extracción de datos técnicos donde los errores numéricos tienen coste.
- Extracción de tablas de repuestos o listas de materiales (BOM): se segmentan las celdas con un detector de tablas y se pasa cada recorte al modelo para obtener códigos alfanuméricos y descripciones en turco, con la confianza por celda para marcar revisiones manuales.
- Indexación de documentación técnica en turco: el modelo puede alimentar un pipeline de OCR en servidor CPU para convertir catálogos escaneados en texto buscable, aprovechando su inferencia sin GPU.
- Validación de campos numéricos en facturas o informes escaneados: la puntuación de confianza permite enrutar celdas de baja confianza a revisión humana antes de volcar los datos a un sistema contable o ERP.
- Digitalización de registros de laboratorio o cuadernos de campo con tablas impresas: el ajuste sobre ruido de escaneo ayuda en documentos monocromos con bordes degradados, siempre que el texto sea impreso y no manuscrito.
- Procesamiento por lotes en entornos sin GPU: con `onnxruntime` a 4 hilos el modelo procesa una celda en torno a 13,7 ms y consume unos 315 MB de RSS, lo que permite desplegarlo en contenedores pequeños o en equipos de oficina.
- Preprocesado para sistemas RAG sobre documentación técnica turca: tras el OCR, el texto extraído se indexa en un motor de búsqueda o base vectorial para consultas sobre especificaciones de ingeniería.

## Benchmarks y rendimiento

Evaluación sobre una página de tabla escaneada retenida (870 celdas, 538 críticas):

| Modelo | Exact global % | CER global % | Exact crítico % | CER crítico % | Latencia (870 celdas) |
|---|---|---|---|---|---|
| Base `latin_PP-OCRv5_mobile_rec` | 61,49 | 15,812 | 69,89 | 12,653 | 1,52 s (RTX 3060) |
| Baseline OCR de referencia en CPU | 67,59 | 11,322 | 80,11 | 6,213 | 13,90 s (EPYC 6c) |
| Ajustado (Paddle GPU) | 85,06 | 5,299 | 91,82 | 2,313 | 1,52 s (RTX 3060) |
| Ajustado (ONNX CPU, 4 hilos) | 85,17 | 5,256 | 91,82 | 2,313 | 8,35 s (EPYC 4c, ~315 MB RSS) |

Datos adicionales publicados por el autor:

- Frente al base: +23,57 puntos de coincidencia exacta global, +21,93 puntos en celdas críticas y CER crítico 5,5 veces menor (12,65 % a 2,31 %).
- 219 celdas mejoradas frente a 14 regresiones respecto al base; la mayoría de regresiones son normalizaciones de separador decimal (`,` a `.`).
- Escalado de hilos en CPU (`onnxruntime 1.31.0`, AMD EPYC-Rome, subconjunto de 60 celdas): 2 hilos = 24,5 ms/celda y 302 MB RSS; 4 hilos = 13,7 ms/celda y 315 MB RSS; 6 hilos = 10,2 ms/celda y 326 MB RSS.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo pesa ~8 MB en ONNX y se ejecuta en CPU con unos 300-330 MB de RSS según el número de hilos.
- GPU recomendadas: el autor reporta 1,52 s para 870 celdas en una RTX 3060 usando la versión Paddle; no se han publicado cifras para A100, H100 ni otras GPU.
- Cabe en cualquier GPU de consumo y también en CPU de servidor o portátil; es un modelo mobile por diseño.
- Opciones de despliegue: `onnxruntime` (recomendado, sin dependencias de Paddle), PaddleInference con PaddleOCR, y cualquier runtime compatible con ONNX (por ejemplo, `onnxruntime` en contenedores ligeros). No se ha documentado soporte para vLLM, TGI, llama.cpp ni Ollama, que no aplican a un modelo OCR de este tipo.
- Latencia y throughput: ~13,7 ms/celda con 4 hilos en EPYC-Rome, ~10,2 ms/celda con 6 hilos; 8,35 s para 870 celdas en CPU de 4 hilos y 1,52 s en RTX 3060 con Paddle.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en la evaluación del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `aebayav/tr-techtable-ppocrv5-rec` (este) | ~8 MB en ONNX | Imagen de línea, altura 48 px, ancho máx. 1280 px | 85,06 % exact global; 91,82 % exact crítico | Apache 2.0 | Hugging Face (ONNX + PaddleInference) |
| `PaddlePaddle/latin_PP-OCRv5_mobile_rec` (base) | no disponible | Igual que el anterior | 61,49 % exact global; 69,89 % exact crítico | Apache 2.0 | Hugging Face / PaddleOCR |
| Baseline OCR de referencia en CPU | no disponible | no disponible | 67,59 % exact global; 80,11 % exact crítico | no disponible | no disponible |
| PP-OCRv5 mobile rec (versión general) | no disponible | Imagen de línea | no disponible en la información proporcionada | Apache 2.0 | PaddleOCR |

La comparativa se limita a los datos publicados por el autor en la model card; no hay cifras independientes para otros modelos de reconocimiento de línea en turco.

## Limitaciones y advertencias

- Solo realiza reconocimiento de línea o celda: no incluye detección de texto ni segmentación de tablas, por lo que necesita un pipeline previo de detección y recorte.
- Optimizado para tablas técnicas escaneadas en monocromo o escala de grises; no se ha evaluado en texto manuscrito, texto curvo en escena ni fotografías naturales.
- Entrenado con un conjunto muy pequeño (3.292 recortes de cuatro páginas); puede generalizar peor a dominios distintos de tablas de ingeniería o a otros estilos de escaneo.
- Riesgo de alucinación de caracteres en celdas ruidosas o de baja resolución; el autor recomienda validación posterior específica del dominio en campos numéricos o de ingeniería críticos.
- Regresiones conocidas: normalización de separador decimal (`,` a `.`) en algunos casos frente al modelo base.
- Cobertura lingüística limitada a turco e inglés y al diccionario latino/turco de 836 caracteres; no cubre otros alfabetos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de `PaddlePaddle/latin_PP-OCRv5_mobile_rec` y se entrenó con PaddleOCR, ambos Apache 2.0; conviene conservar las atribuciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de la comunidad.
- El autor declara que no se incluyen imágenes de entrenamiento, documentos fuente, coordenadas ni datos personales en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aebayav/tr-techtable-ppocrv5-rec
- Modelo base: https://huggingface.co/PaddlePaddle/latin_PP-OCRv5_mobile_rec
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
