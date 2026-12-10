# clickup/pp-humansegv2-lite-onnx

## Resumen

PP-HumanSeg v2 Lite es un modelo de segmentación semántica binaria de personas desarrollado originalmente por el equipo de PaddlePaddle dentro del proyecto PaddleSeg, y reexportado a ONNX por ClickUp para su uso interno en la función "Remove background on video" de su producto Creative Studio. El modelo separa cada fotograma en dos clases: fondo (canal 0) y persona (canal 1), cubriendo cuerpos completos y rostros de todos los individuos presentes en la imagen. Se trata de un modelo convolucional ligero, no de un transformer, con una entrada fija de 192 × 192 píxeles RGB.

La relevancia de esta ficha no reside en una innovación arquitectónica, sino en el empaquetado: ClickUp publica un único fichero ONNX de 12.206.048 bytes (fp32, opset 14) con los pesos de PaddleSeg sin modificar, verificado contra la implementación original de Paddle con una diferencia máxima de 3,6e-7. El objetivo declarado es que el producto no dependa de un repositorio que ClickUp no controla, y el repositorio se marca como inmutable: cualquier reexportación constituirá una nueva revisión.

El modelo está pensado para segmentación de personas fotograma a fotograma en vídeo, sin necesidad de interacción del usuario ni de tracking explícito. Su tamaño reducido (unos 12 MB) y su ventana de entrada pequeña lo hacen adecuado para inferencia en tiempo real sobre clips, aunque no para tareas de segmentación de alta resolución ni para clases distintas de "persona".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de segmentación semántica (PP-HumanSeg v2 Lite, basada en PaddleSeg; incluye pyramid pooling con pools adaptativos 2 × 2 y 4 × 4) |
| Parametros totales | no disponible (pesos en fp32, fichero ONNX de 12.206.048 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 1 × 3 × 192 × 192) |
| Tipos de cuantizacion | solo fp32 en este repositorio; no se publican variantes cuantizadas |
| Idiomas soportados | no aplica (modelo de imagen; sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 14), fichero único `model.onnx` |

## Arquitectura y entrenamiento

El modelo es una red convolucional de segmentación semántica binaria propia de la familia PP-HumanSeg v2 en su variante Lite. La entrada es un tensor `x` de forma 1 × 3 × 192 × 192 en float32, RGB, con el fotograma estirado a un cuadrado y normalización por canal `(valor / 255 − 0,5) / 0,5`. La salida es un tensor `save_infer_model/scale_0.tmp_0` de forma 1 × 2 × 192 × 192 en float32, que representa la softmax sobre fondo (canal 0) y persona (canal 1). La arquitectura incorpora un módulo de pyramid pooling cuyos pools adaptativos 2 × 2 y 4 × 4 fueron reescritos manualmente durante la exportación, ya que paddle2onnx los genera con strides nulos.

Los pesos son los de PaddleSeg, sin modificar. La exportación partió del modelo de inferencia `human_pp_humansegv2_lite_192x192_inference_model_with_softmax.zip` (11.350.232 bytes), fijó la entrada a 1 × 3 × 192 × 192 y se convirtió con paddle2onnx 1.3.1 a opset 14. No se dispone de información sobre el dataset de entrenamiento, el número de tokens o imágenes, ni sobre si hubo etapas de ajuste fino con datos propios de ClickUp; la model card no detalla la composición del corpus de entrenamiento original de PaddleSeg.

## Capacidades

- Segmentación semántica binaria de personas en imágenes: separa fondo y persona en cada fotograma.
- Segmentación de cuerpos completos y de rostros de todos los individuos presentes en la escena.
- Segmentación de vídeo fotograma a fotograma sin necesidad de tracking explícito ni de clics del usuario.
- Entrada de resolución fija 192 × 192 con estirado a cuadrado, lo que permite procesar fotogramas de cualquier relación de aspecto.
- Salida probabilística por píxel (softmax de dos canales), apta para umbralización configurable y para composición alfa.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un modelo de visión.

## Casos de uso

- Eliminación de fondo en vídeo: el modelo se aplica fotograma a fotograma para conservar a las personas de un clip y descartar el resto de la escena, que es exactamente el uso que ClickUp le da en Creative Studio mediante el plugin `@time-loop/scene-studio-plugin-erase`.
- Generación de máscaras alfa para postproducción: la salida de dos canales permite construir un canal alfa por píxel y componer a continuación sobre un fondo nuevo, útil en edición de vídeo y publicidad.
- Videollamadas y herramientas de reunión: sustitución o desenfoque de fondo en tiempo real, aprovechando el reducido tamaño del modelo (12 MB) y su entrada de 192 × 192, que mantiene el coste por fotograma bajo.
- Moderación y análisis de contenido audiovisual: detección de presencia y extensión de personas en fotogramas para tareas de recuento aproximado, censura automática o alertas de exposición.
- Preprocesado en pipelines de visión: generación de máscaras de persona como etapa previa a modelos de pose, reidentificación o análisis de comportamiento, reduciendo el área de búsqueda de etapas posteriores.
- Prototipado y demos en navegador o en el borde: al ser un único fichero ONNX de 12 MB, puede ejecutarse con onnxruntime en clientes ligeros o en dispositivos sin GPU dedicada para demos de segmentación en vivo.
- Automatización de recortes para e-commerce o redes sociales: extracción de la figura humana de clips cortos para generar versiones con fondo transparente o con fondo corporativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la verificación numérica de la exportación: la diferencia máxima frente a la implementación de Paddle sobre las mismas entradas es de 3,6e-7. No se proporcionan métricas de IoU, mIoU, FPS ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero ONNX ocupa 12.206.048 bytes en fp32, por lo que la huella de pesos ronda los 12 MB y el total con activaciones a 192 × 192 es del orden de decenas de MB.
- GPU recomendadas: cualquier GPU con soporte de onnxruntime, incluidas GTX 1650, RTX 3050, RTX 4090, A100 o H100; el modelo no aprovecha las GPU de gama alta por su reducido tamaño, por lo que la elección vendrá determinada por el número de flujos concurrentes.
- Cabe holgadamente en GPU de consumo e incluso en CPU; también es viable en dispositivos embebidos con onnxruntime.
- Opciones de despliegue: onnxruntime (CPU y GPU), TensorRT previa conversión desde ONNX, OpenVINO, y cualquier runtime compatible con ONNX opset 14. No se distribuye en GGUF ni en formatos para llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y del runtime, pero el tamaño del modelo sugiere latencias de milisegundos por fotograma en GPU moderna.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-HumanSeg v2 Lite (este) | CNN de segmentación binaria | 1 × 3 × 192 × 192 | 1 × 2 × 192 × 192 (softmax) | Apache-2.0 | ONNX en Hugging Face |
| PP-HumanSeg v2 (variante completa de PaddleSeg) | CNN de segmentación binaria | resolución mayor, según exportación | máscara probabilística | Apache-2.0 | Repositorio PaddleSeg |
| Modelos de matting o segmentación de personas genéricos | CNN o transformer | variable | máscara o alfa | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada, por lo que la comparación se limita a aspectos de formato, licencia y disponibilidad. La variante Lite aquí publicada se distingue por su entrada fija de 192 × 192 y su empaquetado ONNX único, mientras que la versión completa de PaddleSeg ofrece resoluciones superiores a costa de mayor coste computacional.

## Limitaciones y advertencias

- El modelo solo distingue dos clases (fondo y persona); no segmenta ropa, accesorios, animales ni otras categorías.
- La entrada está fijada a 192 × 192 con estirado a cuadrado, lo que deforma la geometría de fotogramas no cuadrados y limita el detalle de las máscaras en resoluciones altas.
- No se documenta el dataset de entrenamiento ni sus posibles sesgos demográficos, de iluminación, de vestimenta o de contexto; es esperable un rendimiento inferior en escenas no representadas en el corpus original de PaddleSeg.
- Riesgo de alucinación en el sentido de falsos positivos y falsos negativos en la máscara: personas parcialmente ocluidas, en movimiento rápido, con fondos del color de la piel o en condiciones de baja luminosidad pueden segmentarse incorrectamente.
- No hay información sobre el rendimiento en vídeo con cambios bruscos de escena ni sobre la estabilidad temporal de la máscara; el modelo no incorpora memoria entre fotogramas.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución; la model card exige acreditar a los autores de PaddlePaddle por PP-HumanSeg (PaddleSeg).
- El repositorio se declara inmutable: no se actualizarán los ficheros existentes, y cualquier cambio se publicará como nueva revisión, lo que conviene tener en cuenta para fijar versiones en producción.
- No se ofrecen variantes cuantizadas ni formatos alternativos en este repositorio; quien necesite INT8 u otros formatos deberá convertirlos por su cuenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/clickup/pp-humansegv2-lite-onnx
- PP-HumanSeg en PaddleSeg (release 2.9): https://github.com/PaddlePaddle/PaddleSeg/tree/release/2.9/contrib/PP-HumanSeg
- Modelo de inferencia original de PaddleSeg: https://paddleseg.bj.bcebos.com/dygraph/pp_humanseg_v2/human_pp_humansegv2_lite_192x192_inference_model_with_softmax.zip
- PaddleSeg (repositorio principal): https://github.com/PaddlePaddle/PaddleSeg
- ClickUp: https://clickup.com/
