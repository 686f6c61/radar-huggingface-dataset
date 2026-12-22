# htoomyattun/BurVision-BookLayout-RTDETR-v0.1

## Resumen

BurVision-BookLayout-RTDETR-v0.1 es un modelo de deteccion de layout de documentos basado en RT-DETR-L, desarrollado por el usuario htoomyattun y publicado en Hugging Face. Su proposito es localizar y clasificar regiones de maquetacion en paginas de libros y textos escolares en birmano (Myanmar), identificando nueve clases de elementos como cuerpo de texto, encabezados, tablas, figuras, pies de pagina o marcas de agua.

El modelo se distribuye en dos formatos: ONNX FP32 (`best.onnx`, 131,8 MB) para inferencia con ONNX Runtime en CPU o GPU CUDA, y un checkpoint PyTorch (`best.pt`, 66,3 MB). Fue entrenado con Ultralytics 8.4.239 a partir de `rtdetr-l.pt` y se publica bajo licencia AGPL-3.0. Es relevante porque cubre un nicho poco atendido: el analisis de layout de documentos en birmano, un idioma con escasos recursos y con poca oferta de modelos de vision especificos para OCR y digitalizacion de libros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR-L (detector de objetos transformer end-to-end) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 800x800 px) |
| Tipos de cuantizacion | no disponible (solo se publica FP32 en ONNX y PyTorch) |
| Idiomas soportados | birmano (my), ingles (en) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`best.onnx`, FP32) y PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura RT-DETR-L, un detector de objetos end-to-end basado en transformer que elimina la necesidad de post-procesado NMS. Se entreno con Ultralytics 8.4.239 partiendo del checkpoint `rtdetr-l.pt`. La entrada se preprocesa a 800x800 en RGB normalizado con division por 255,0. La salida del modelo ONNX tiene forma `[300, 6]` con las componentes `cx, cy, bw, bh, conf, cls_id`.

El entrenamiento se orienta a paginas de libros y textos escolares en birmano, con nueve clases de layout: `body`, `heading`, `header`, `footer`, `page_number`, `watermark`, `table`, `figure` y `caption`. No se especifican en la informacion disponible el numero de imagenes de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de aumento de datos o ajuste fino adicional. Las metricas de validacion reportadas en `best.pt` son: precision 0,836, recall 0,952, mAP50 0,939 y mAP50-95 0,787.

## Capacidades

- Deteccion de regiones de layout en paginas de libros y textos en birmano con nueve clases predefinidas.
- Localizacion de bloques de texto, encabezados, cabeceras, pies de pagina, numeros de pagina, marcas de agua, tablas, figuras y leyendas.
- Inferencia mediante ONNX Runtime en CPU o GPU CUDA, y mediante PyTorch con el checkpoint `best.pt`.
- Integracion en pipelines de OCR como etapa previa de segmentacion de regiones.
- Soporte de entrada de imagen fija a 800x800 px con normalizacion RGB.
- No soporta tool calling, agentes, generacion de texto ni capacidades multimodales de otro tipo; es exclusivamente un detector de objetos.

## Casos de uso

- Digitalizacion de libros en birmano: el modelo segmenta cada pagina en regiones (cuerpo, encabezados, tablas, figuras) para alimentar un pipeline de OCR que aplique reconocimiento de texto solo a las zonas relevantes, reduciendo errores y coste computacional.
- Extraccion estructurada de tablas en textos escolares: la deteccion de la clase `table` permite recortar y enviar esas regiones a un OCR de tablas o a un parser especifico, facilitando la conversion a formatos estructurados.
- Reconstruccion de jerarquia documental: las clases `heading`, `header`, `footer` y `page_number` permiten inferir la estructura de capitulos y la paginacion de un libro para generar indices o metadatos.
- Limpieza de ruido en escaneos: la deteccion de `watermark` permite enmascarar o eliminar marcas de agua antes del OCR, mejorando la precision del reconocimiento.
- Extraccion de figuras y leyendas: las clases `figure` y `caption` permiten separar ilustraciones y sus pies de texto para catalogacion o para generar descripciones asistidas.
- Procesamiento por lotes en servidores sin GPU: al disponer de `best.onnx` FP32 y un script de inferencia con ONNX Runtime, se puede desplegar en CPU para digitalizacion masiva de fondos documentales.
- Preprocesado para motores de busqueda documental: la segmentacion por regiones facilita indexar contenido por tipo de elemento (texto, tabla, figura) en sistemas de recuperacion de informacion.

## Benchmarks y rendimiento

Metricas de validacion reportadas en el checkpoint `best.pt`:

| Metrica | Valor |
|---|---:|
| Precision | 0,836 |
| Recall | 0,952 |
| mAP50 | 0,939 |
| mAP50-95 | 0,787 |

No se han publicado resultados comparativos con otros modelos de layout en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo ONNX FP32 ocupa 131,8 MB en disco y el checkpoint PyTorch 66,3 MB, por lo que el consumo en memoria es reducido y compatible con GPU de gama baja.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; no se requieren A100 ni H100. Una RTX 4090 o incluso GPUs consumer de gama media-baja pueden ejecutar la inferencia con holgura.
- Compatibilidad con GPU consumer: si, el modelo cabe sin problemas en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (`onnxruntime-gpu` o `onnxruntime` en CPU), PyTorch con Ultralytics, y el script proporcionado `infer_layout.py`. No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BurVision-BookLayout-RTDETR-v0.1 | RT-DETR-L (deteccion de layout) | no disponible | 800x800 px | mAP50 0,939; mAP50-95 0,787 | AGPL-3.0 | Hugging Face (ONNX y PyTorch) |
| RT-DETR-L (Ultralytics, base) | RT-DETR-L generico | no disponible | 640x640 px por defecto | no disponible en esta ficha | AGPL-3.0 | Ultralytics |
| Modelos de layout genericos (p. ej. basados en YOLO o Detectron2) | Deteccion de layout | no disponible | variable | no disponible | variable | variable |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas de layout documental en birmano.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft en caso de distribucion o uso en red del software derivado; puede no ser adecuada para productos comerciales cerrados sin revision legal.
- El modelo esta especializado en libros y textos escolares en birmano; su rendimiento en otros dominios documentales (facturas, formularios, periodicos) no esta verificado.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos o falsos negativos en la deteccion de regiones, especialmente en paginas con maquetacion atipica o baja calidad de escaneo.
- Preprocesado fijo a 800x800 px: imagenes con relaciones de aspecto muy distintas pueden sufrir distorsion si no se aplica un redimensionado con padding adecuado.
- No se documentan sesgos especificos ni limitaciones de idioma mas alla de la cobertura declarada (my, en).
- El modelo no realiza OCR ni reconocimiento de texto; solo localiza regiones, por lo que debe combinarse con un motor OCR para tareas de extraccion de contenido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/htoomyattun/BurVision-BookLayout-RTDETR-v0.1
- Ultralytics (framework de entrenamiento): https://github.com/ultralytics/ultralytics
- ONNX Runtime: https://onnxruntime.ai/
