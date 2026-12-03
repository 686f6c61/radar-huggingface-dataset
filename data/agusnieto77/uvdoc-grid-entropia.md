# agusnieto77/uvdoc-grid-entropia

## Resumen

UVDoc with exposed sampling grid (EntropIA) es una variante del modelo UVDoc de PaddleOCR, publicada por el usuario agusnieto77, que anade dos salidas internas al grafo ONNX original sin modificar los pesos ni reentrenar el modelo. UVDoc es una red neuronal disenada para el enderezado de documentos (document dewarping): recibe la imagen de una pagina fotografiada o escaneada con curvatura y devuelve una version aplanada de la misma. Esta variante expone la rejilla de muestreo inversa (`p2o.pd_op.add.41.0`, de forma [N, 2, 45, 31]) para que la aplicacion consumidora pueda recortar la pagina aplanada segun el area que mapea a la pagina original.

El modelo esta pensado como componente de un pipeline mayor, la EntropIA App, donde se usa para el aplanado automatico de paginas con contexto de margen y recorte rectangular posterior. No es un modelo de lenguaje ni un modelo generativo de proposito general: es un modulo de vision por computador especializado, exportado en formato ONNX y con licencia Apache-2.0.

La relevancia de esta publicacion es de nicho: no aporta mejoras de precision ni de arquitectura, sino que facilita la integracion del dewarping en aplicaciones que necesitan conocer la correspondencia geometrica entre la imagen original y la aplanada. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB segun los metadatos, lo que sugiere que los pesos pueden no estar efectivamente alojados o que el dato esta redondeado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para document dewarping (UVDoc, PaddleOCR), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (independiente del idioma del documento) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`uvdoc-grid-entropia.onnx`) |

## Arquitectura y entrenamiento

El modelo deriva directamente de PaddlePaddle/UVDoc_onnx, la version ONNX del modelo UVDoc de PaddleOCR. Segun la model card, el grafo es identico al original: no hay reentrenamiento ni ajuste fino. La unica modificacion consiste en anadir dos tensores internos como salidas adicionales del grafo ONNX. La salida principal `fetch_name_0` es la imagen aplanada y, segun el autor, es byte-identica a la salida del modelo original. Las salidas adicionales son `p2o.pd_op.add.41.0`, la rejilla de muestreo inversa con forma [N, 2, 45, 31], y `auto.cast.40`, un tensor interno conservado por compatibilidad con los scripts de evaluacion.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO (no aplicable en un modelo de vision de este tipo). Tampoco se detalla la arquitectura interna de la red mas alla de su procedencia PaddleOCR. La innovacion tecnica destacable es exclusivamente la exposicion de la rejilla de muestreo, que permite a la aplicacion cliente mapear coordenadas entre la imagen original y la aplanada para aplicar un recorte rectangular ajustado al area de la pagina.

## Capacidades

- Enderezado y aplanado de documentos: recibe una imagen de pagina con curvatura y devuelve una version rectificada.
- Exposicion de la rejilla de muestreo inversa ([N, 2, 45, 31]) para mapear coordenadas entre original y aplanado.
- Salida de un tensor interno adicional (`auto.cast.40`) para compatibilidad con scripts de evaluacion.
- Inferencia via ONNX Runtime u otros runtimes compatibles con ONNX.
- Independiente del idioma del documento: procesa geometria, no texto.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step.
- No dispone de modo thinking, vision generativa, audio ni capacidades multilingues en el sentido de modelos de lenguaje.

## Casos de uso

- Digitalizacion de libros y archivos: el modelo aplana paginas fotografiadas con curvatura de encuadernacion antes de pasarlas a OCR, lo que mejora la tasa de reconocimiento en lineas deformadas.
- Preprocesado en pipelines de OCR: se inserta antes de motores como PaddleOCR o Tesseract para normalizar la geometria de la pagina y reducir errores de segmentacion de lineas.
- Recorte automatico de pagina en aplicaciones de escaneo movil: gracias a la rejilla de muestreo expuesta, la app puede calcular el area de la pagina original sobre la imagen aplanada y recortar margenes de forma precisa.
- Integracion en la EntropIA App: uso previsto por el autor para el aplanado automatico con contexto de margen y recorte rectangular posterior.
- Procesamiento por lotes de documentos escaneados: al ser ONNX, puede ejecutarse en servidores con ONNX Runtime o en GPUs consumer para lotes de imagenes.
- Correccion geometrica previa a la extraccion de tablas o formularios: una pagina aplanada facilita la deteccion de lineas y celdas en pipelines de analisis documental.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache-2.0 permite uso comercial e integracion en productos propietarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo de vision de tamano moderado (procedente de PaddleOCR), es probable que quepa en GPUs consumer, pero no se aportan cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (CPU o GPU); otros runtimes compatibles con ONNX no confirmados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Salidas adicionales | Disponibilidad |
|---|---|---|---|---|---|
| uvdoc-grid-entropia (este modelo) | Dewarping de documentos | ONNX | Apache-2.0 | Rejilla de muestreo y tensor interno | Hugging Face |
| PaddlePaddle/UVDoc_onnx | Dewarping de documentos | ONNX | Apache-2.0 | Solo imagen aplanada | Hugging Face |
| UVDoc (PaddleOCR) | Dewarping de documentos | Paddle | Apache-2.0 | Solo imagen aplanada | Repositorio PaddleOCR |

La comparativa se limita al modelo de origen y su version Paddle, ya que no se dispone de datos de benchmarks ni de otros modelos de dewarping en la informacion proporcionada. La diferencia funcional con el original es unicamente la exposicion de tensores internos; la salida principal es byte-identica.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Sin datos de benchmarks: no hay evidencia publicada de precision o robustez en la informacion disponible.
- Repositorio con 0 descargas y 0 likes: no hay validacion por parte de la comunidad.
- Tamano del repo de 0.0 GB segun metadatos: conviene verificar que el archivo ONNX este realmente disponible y coincida con el sha256 indicado (`e09d22debbb763de681e14cbcd1aa96897cbaefa0d029df45bfa8e52142c8872`).
- Riesgo de alucinacion no aplicable; el riesgo principal es geometrico: deformaciones extremas o imagenes de baja calidad pueden producir aplanados incorrectos.
- Dependencia de la aplicacion cliente: las salidas adicionales solo son utiles si el consumidor implementa el mapeo y recorte correspondiente.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el aviso de licencia y la atribucion a PaddleOCR/UVDoc.
- Sin informacion sobre sesgos ni limitaciones por idioma; al operar sobre geometria, el idioma del documento no deberia afectar, pero no se documenta.
- Para produccion, conviene validar la identidad byte a byte de la salida principal frente al modelo original antes de sustituirlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agusnieto77/uvdoc-grid-entropia
- Modelo de origen: https://huggingface.co/PaddlePaddle/UVDoc_onnx
- Aplicacion consumidora: https://github.com/HumaLab/EntropIA-App
