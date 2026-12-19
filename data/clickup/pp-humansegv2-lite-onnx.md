# clickup/pp-humansegv2-lite-onnx

## Resumen

PP-HumanSeg v2 Lite (general human segmentation), exportado a ONNX por ClickUp, es un modelo de segmentación de personas orientado a vídeo e imagen. Deriva del modelo de inferencia `human_pp_humansegv2_lite_192x192_inference_model_with_softmax` publicado por PaddleSeg (PaddlePaddle), y su propósito es separar personas (cuerpo completo y rostro) del fondo en cada fotograma sin intervención manual. ClickUp lo usa en la función Remove background on video de su Creative Studio (plugin `@time-loop/scene-studio-plugin-erase`), y lo aloja en Hugging Face para no depender de un repositorio ajeno.

El repositorio contiene dos ficheros ONNX de 12.206.048 bytes cada uno, con los mismos pesos pero distinta resolución de entrada fija: `model.onnx` (192 × 192, para fotogramas en vertical o cuadrados) y `model-320x192.onnx` (192 de alto × 320 de ancho, para fotogramas en horizontal). Ambos devuelven un mapa de probabilidad softmax de dos canales (fondo y persona). La exportación se hizo con paddle2onnx 1.3.1 en opset 14, con diferencias máximas frente a Paddle de 3,6e-7 y 5,7e-7 respectivamente.

Es relevante porque ofrece un segmentador de personas muy ligero (unos 12 MB en fp32), con licencia Apache-2.0 y sin dependencias de framework más allá de un runtime ONNX, lo que facilita su integración en pipelines de vídeo en tiempo real o en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PP-HumanSeg v2 Lite (PaddleSeg); red de segmentación semántica con pyramid pooling |
| Parametros totales | no disponible (peso del fichero ONNX: 12.206.048 bytes en fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 1 × 3 × 192 × 192 o 1 × 3 × 192 × 320) |
| Tipos de cuantizacion | no disponible (solo se publican pesos fp32) |
| Idiomas soportados | no aplica (modelo de imagen; sin texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 14), fp32 |

## Arquitectura y entrenamiento

El modelo es la variante Lite de PP-HumanSeg v2 de PaddleSeg, una red de segmentación semántica binaria (fondo frente a persona) que incluye un módulo de pyramid pooling con operaciones de adaptive average pooling. En la exportación a ONNX, los pools adaptativos de 2 × 2 y 4 × 4 que paddle2onnx escribía con stride cero se sustituyeron por pools explícitos con stride y recogida de filas y columnas concretas: sobre el mapa 6 × 6 de `model.onnx`, un pool 3 × 3 con stride 3 y un pool 2 × 2 con stride 1 que recoge las filas y columnas 0, 1, 3 y 4; sobre el mapa 6 × 10 de `model-320x192.onnx`, un pool 3 × 5 con stride propio y un pool 2 × 3 con stride 1 que recoge las filas 0, 1, 3, 4 y las columnas 0, 2, 5 y 7.

Los pesos son los de PaddleSeg sin modificar. No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni sobre si se aplicó RLHF/DPO (no aplica en un modelo de segmentación). La innovación técnica destacable es la exportación fiel a ONNX con entradas fijas y la verificación numérica frente a Paddle (diferencia máxima de 3,6e-7 y 5,7e-7).

## Capacidades

- Segmentación binaria de personas (cuerpo completo y rostro) frente a fondo, en imagen y en vídeo fotograma a fotograma.
- Entrada RGB normalizada por canal como `(value / 255 − 0,5) / 0,5`.
- Salida softmax de dos canales: canal 0 fondo, canal 1 persona.
- Dos resoluciones de entrada fijas: 192 × 192 (vertical/cuadrado) y 192 × 320 (horizontal).
- Inferencia mediante runtime ONNX, sin necesidad de PaddlePaddle en producción.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No incluye modo thinking, visión general ni audio.

## Casos de uso

- Eliminación de fondo en vídeo: aplicar el modelo fotograma a fotograma para conservar a las personas de un clip sin selección manual, tal como hace ClickUp en Remove background on video.
- Videollamadas y streaming con fondo virtual: segmentar la silueta de la persona en tiempo real y sustituir el fondo por una imagen o un vídeo.
- Edición de vídeo en el navegador: al ser un ONNX de 12 MB, puede ejecutarse con onnxruntime-web para recortar o aislar personas en clips cortos sin subir el material a un servidor.
- Preprocesado para pipelines de análisis: generar máscaras de persona antes de tareas de seguimiento, conteo o reidentificación, reduciendo el ruido de fondo.
- Creación de miniaturas y carteles: recortar automáticamente a las personas de una fotografía para componer materiales promocionales.
- Anonimización selectiva: combinar la máscara de persona con un desenfoque para ocultar rostros o cuerpos en grabaciones antes de publicarlas.
- Control de calidad en producción audiovisual: detectar fotogramas en los que la persona queda fuera de cuadro o mal segmentada comparando la máscara con umbrales de IoU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una prueba interna de scene-studio frente a las máscaras de DAVIS 2017: 0,841 IoU con la entrada 320 × 192 frente a 0,770 IoU con la entrada cuadrada en clips horizontales.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero fp32 ocupa unos 12 MB y las activaciones a 192 × 192 o 192 × 320 son mínimas (del orden de decenas de MB en total).
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (CUDA o TensorRT), incluidas GTX 1060, RTX 3060, RTX 4090, A100 o H100; el modelo no aprovecha GPUs de gama alta por su tamaño.
- Cabe en GPU de consumo y también en CPU; es apto para ejecución en navegador con onnxruntime-web.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, DirectML), onnxruntime-web, OpenVINO, o conversión a TensorFlow Lite o Core ML.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-HumanSeg v2 Lite ONNX (este) | no disponible (12,2 MB fp32) | 192 × 192 o 192 × 320 fijos | 0,841 IoU en DAVIS 2017 (entrada 320 × 192, prueba interna) | Apache-2.0 | Hugging Face (clickup/pp-humansegv2-lite-onnx) |
| PP-HumanSeg v2 Lite original (PaddleSeg) | mismos pesos | 192 × 192 | equivalente al exportado | Apache-2.0 | PaddleSeg / BOS |
| Otras alternativas de segmentación de personas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo segmenta personas; no detecta otras clases (animales, vehículos, objetos).
- La entrada está fija a 192 × 192 o 192 × 320; fotogramas de mayor resolución deben reescalarse, lo que degrada los bordes finos (pelo, dedos, ropa).
- En clips verticales o cuando la persona ocupa todo el encuadre, la entrada 320 × 192 rinde peor que la cuadrada, según la propia model card.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero puede producir máscaras erróneas con oclusiones severas, movimiento rápido o iluminación pobre.
- No hay información sobre sesgos demográficos del dataset de entrenamiento.
- Licencia Apache-2.0: permite uso comercial con atribución a los autores de PaddlePaddle por PP-HumanSeg (PaddleSeg); incluye el fichero LICENSE en el repositorio.
- Los ficheros no cambian entre revisiones: una nueva exportación se publica como nueva revisión, por lo que conviene fijar el hash SHA-256 en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de uso fuera de ClickUp.

## Enlaces

- Hugging Face: https://huggingface.co/clickup/pp-humansegv2-lite-onnx
- PaddleSeg PP-HumanSeg (release 2.9): https://github.com/PaddlePaddle/PaddleSeg/tree/release/2.9/contrib/PP-HumanSeg
- Modelo de inferencia original: https://paddleseg.bj.bcebos.com/dygraph/pp_humanseg_v2/human_pp_humansegv2_lite_192x192_inference_model_with_softmax.zip
- ClickUp: https://clickup.com/
