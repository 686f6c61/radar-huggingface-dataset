# ColorKeyLab/depth-anything-v2-small-room-structure

## Resumen

Depth Anything V2 Small + room structure es un modelo derivado de Depth Anything V2 Small (variante Small, licencia Apache-2.0) publicado por ColorKeyLab. Sobre el archivo ONNX de 8 bits de `onnx-community/depth-anything-v2-small` se anade una cabeza convolucional ligera que, en una sola pasada, devuelve dos salidas: el mapa de profundidad relativa original y un mapa de logits semanticos sobre la rejilla de parches del codificador para seis clases de estructura de habitacion (other, wall, floor, ceiling, window, door).

El modelo resuelve un problema concreto: obtener simultaneamente profundidad y segmentacion estructural de interiores en el navegador, sin servidor, con transformers.js. Es la pieza que usa Color Key Lab en su consulta de pintura para distinguir paredes, techos y suelos en el dispositivo del propio cliente. La relevancia practica esta en que el mapa de profundidad es identico byte a byte al del modelo original (no se modifica ningun nodo, peso ni salida existente), de modo que la cabeza adicional no degrada la tarea de profundidad.

El repositorio es muy pequeno (0.0 GB reportados) y no tiene descargas ni likes en el momento de la consulta; se trata de un artefacto especializado y reciente (creado el 11 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Depth Anything V2 Small (encoder tipo DINOv2 + decodificador de profundidad) con cabeza convolucional adicional de segmentacion estructural |
| Parametros totales | no disponible (la cabeza anadida tiene aproximadamente 991.000 pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | ONNX de 8 bits (int8) como formato base del repo |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (compatible con transformers.js) |

## Arquitectura y entrenamiento

El modelo parte del archivo ONNX de 8 bits de Depth Anything V2 Small, que mantiene congelado. La cabeza anadida es una red convolucional pequena: BatchNorm, convolucion 1x1 de 1536 a 256, ReLU, convolucion 3x3 de 256 a 256, ReLU y convolucion 1x1 de 256 a 6. Lee las cuatro capas del codificador que tambien consume el decodificador de profundidad (salidas `/norm/Add_1_output_0` y `/norm_1..3/Add_1_output_0` del grafo de 8 bits) y produce `structure_logits` con forma `[1, 6, H/14, W/14]`, es decir, un logit por clase en cada parche de la rejilla del encoder.

El entrenamiento se realizo sobre las imagenes de entrenamiento de scene parsing de ADE20K (20.169 imagenes, con 41 reservadas para evaluacion), ponderando las habitaciones de interior 5x. La preparacion de entrada replica la del modelo de profundidad: reduccion por vecino mas cercano a 518 px en el lado largo y redimensionado del procesador a multiplos de 14. No se menciona RLHF ni ajuste por preferencias, algo esperable en un modelo puramente visual.

## Capacidades

- Estimacion de profundidad relativa (`predicted_depth`) con la misma salida que el modelo original, verificado en 300 fotografias.
- Segmentacion estructural de interiores en seis clases sobre la rejilla de parches: other, wall, floor, ceiling, window, door.
- Inferencia en navegador mediante transformers.js y ONNX, sin backend.
- Ejecucion en el dispositivo del usuario, lo que evita enviar imagenes a un servidor.
- Agrupacion posterior de clases: other, window y door pueden fusionarse en "other" para obtener un mapa pared/suelo/techo/otro.
- No soporta tool calling, agentes, texto ni audio: es un modelo exclusivamente de vision.

## Casos de uso

- Consulta de pintura en comercio electronico: el modelo distingue paredes, techos y suelos en la foto del cliente directamente en su navegador, lo que permite recomendar producto sin subir imagenes a un servidor y sin coste de inferencia en la nube.
- Previsualizacion de reformas: con el mapa estructural y la profundidad se pueden superponer texturas o colores por superficie y generar una vista previa realista en el cliente.
- Segmentacion de interiores en herramientas de diseno 3D: extraer planos de pared, suelo y techo para reconstruir una escena basica a partir de una sola fotografia.
- Realidad aumentada en movil: colocar objetos virtuales sobre el suelo o las paredes detectadas usando la profundidad relativa y las etiquetas estructurales como anclaje.
- Catalogacion automatica de imagenes inmobiliarias: clasificar y etiquetar fotografias de habitaciones por superficies visibles en un pipeline por lotes.
- Filtrado y recorte en edicion fotografica: generar mascaras de pared, suelo y techo para ajustes selectivos de color o sustitucion de fondo.
- Robotica domestica de bajo coste: usar la profundidad y la estructura como senal auxiliar de navegacion en interiores con hardware limitado, dado el reducido tamano del modelo Small.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| IoU de pared (170 salas de validacion de ADE20K) | 78,8 |
| IoU de suelo (170 salas de validacion de ADE20K) | 84,6 |
| IoU de techo (170 salas de validacion de ADE20K) | 78,9 |

No se han publicado resultados de benchmarks de profundidad ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU de navegador mediante transformers.js y ONNX; el modelo Small esta pensado para ejecutarse en cliente.
- VRAM estimada: no disponible con precision; al ser la variante Small en int8, el consumo es bajo y cabe en GPU de consumo, aunque no se publican cifras.
- GPU recomendadas: no disponibles; el caso de uso declarado es el navegador, no un servidor con GPU.
- Cabe en GPU de consumo: si, por el tamano de la variante Small y la cuantizacion de 8 bits, aunque no se aportan medidas exactas.
- Opciones de despliegue: transformers.js (soporte oficial), ONNX Runtime; vLLM, llama.cpp, Ollama y TGI no aplican a un modelo de vision ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Estructura de interiores | Licencia | Formato |
|---|---|---|---|---|---|
| ColorKeyLab/depth-anything-v2-small-room-structure | no disponible (Small + ~991k en la cabeza) | Profundidad + segmentacion estructural | Si (6 clases) | Apache-2.0 | ONNX int8 |
| onnx-community/depth-anything-v2-small | no disponible | Solo profundidad | No | Apache-2.0 | ONNX |
| Depth Anything V2 Base/Large/Giant | no disponible | Solo profundidad | No | CC-BY-NC-4.0 | safetensors / ONNX |

La ventaja frente al modelo base es la salida estructural adicional sin alterar la profundidad; la ventaja frente a las variantes mayores es la licencia Apache-2.0, que permite uso comercial, a cambio de menor precision en profundidad.

## Limitaciones y advertencias

- Solo segmenta seis clases y esta especializado en interiores; en escenas exteriores o con estructuras atipicas la calidad cae.
- El IoU de pared y techo ronda el 78-79, por lo que hay confusion entre superficies en imagenes con iluminacion dificil u oclusiones.
- La evaluacion se limita a 170 salas de validacion de ADE20K; no hay validacion en dominios distintos.
- El mapa de profundidad es relativo, no metrico: no sirve para medir distancias absolutas sin calibracion.
- Riesgo de alucinacion estructural: la cabeza puede etiquetar ventanas o puertas como pared si el contraste es bajo.
- Los datos de entrenamiento (ADE20K) tienen sus propios terminos de uso, independientes de la licencia Apache-2.0 del repositorio.
- El repositorio no tiene descargas ni validacion de la comunidad; conviene verificar el comportamiento en el caso de uso propio antes de produccion.
- No procesa texto ni lenguaje, por lo que no admite prompts ni instrucciones.

## Enlaces

- Hugging Face: https://huggingface.co/ColorKeyLab/depth-anything-v2-small-room-structure
- Modelo base: https://huggingface.co/onnx-community/depth-anything-v2-small
- Dataset ADE20K: https://groups.csail.mit.edu/vision/datasets/ADE20K/
