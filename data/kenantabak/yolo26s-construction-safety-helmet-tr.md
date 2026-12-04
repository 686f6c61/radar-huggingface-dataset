# kenantabak/yolo26s-construction-safety-helmet-tr

## Resumen

YOLO26s construction safety helmet es un modelo de deteccion de objetos basado en la arquitectura YOLO26s, en su variante "s" (small), especializado en la identificacion de cascos y equipos de proteccion de cabeza en entornos de obra y vigilancia de seguridad laboral. Lo desarrolla el autor kenantabak y se distribuye con licencia Apache 2.0 tanto en formato PyTorch (`best.pt`) como en ONNX (`best.onnx`), lo que facilita su despliegue en CPU y en navegador sin dependencias de GPU.

El modelo resuelve un problema acotado pero critico en el ambito de la seguridad en el trabajo: la deteccion automatica del uso de casco por parte de los trabajadores en imagenes o video de camaras de vigilancia. Con un `mAP@50` del 95,57 % y un `mAP@50-95` del 64,53 % sobre su conjunto de validacion, ofrece una precision alta para la tarea especifica, aunque el autor no detalla la composicion del dataset ni el numero de clases.

Es relevante ahora por su formato ONNX verificado, que permite inferencia pura en CPU y en el navegador, y por su tamano reducido (18,47 MB en PyTorch, 36,29 MB en ONNX), lo que lo hace apto para despliegues en el borde (edge) y en sistemas de videovigilancia con recursos limitados. La model card esta redactada en turco e ingles y el autor lo publica a traves de la plataforma EVREN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (detector de objetos, familia YOLO, variante small) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en float32 para ONNX) |
| Idiomas soportados | tr, en (etiquetas y documentacion; la tarea es visual) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`best.pt`) y ONNX (`best.onnx`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26s, un detector de objetos de la familia YOLO en su variante "small", con resolucion de entrada de 640×640 pixeles. La entrada ONNX tiene forma `float32 [1, 3, 640, 640]` y la salida `[1, 6, 8400]`, lo que indica 6 valores por deteccion (probablemente 4 coordenadas de caja, confianza y clase) sobre 8400 anclas, coherente con una unica clase de deteccion o un numero reducido de clases.

El autor indica que entreno el modelo en la plataforma EVREN con una GPU NVIDIA H200. No se especifica en la model card el numero de imagenes de entrenamiento, la composicion del dataset, el numero de epocas ni si se aplicaron tecnicas de aumento de datos o ajuste fino especifico. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia arquitectura YOLO26 y la exportacion verificada a ONNX.

## Capacidades

- Deteccion de objetos en imagenes: localiza cascos y equipos de proteccion de cabeza con cajas delimitadoras y puntuaciones de confianza.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Despliegue en navegador y en el borde gracias al formato ONNX y al tamano reducido del modelo.
- Procesamiento de imagenes a resolucion 640×640 con una unica pasada (single-shot detection).
- Compatibilidad con el ecosistema PyTorch a traves de `best.pt` para reentrenamiento o ajuste fino.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje: es exclusivamente un modelo de vision por computador.
- Capacidades multilingues limitadas a las etiquetas y documentacion en turco e ingles; la tarea en si es independiente del idioma.

## Casos de uso

- Monitorizacion de seguridad en obra: el modelo se integra en el circuito de camaras de una obra para detectar trabajadores sin casco y generar alertas en tiempo real, aprovechando su inferencia en CPU y su bajo coste de despliegue.
- Auditoria de imagenes historicas: procesamiento por lotes de grabaciones o fotografias de inspeccion para verificar el cumplimiento del uso de equipo de proteccion y elaborar informes de cumplimiento.
- Control de acceso en zonas de riesgo: verificacion automatica del uso de casco antes de permitir la entrada a areas de obra mediante una camara y una placa de bajo consumo con ONNX Runtime.
- Despliegue en navegador para formacion: aplicacion web que analiza la webcam del usuario y le indica si lleva correctamente el casco, util en programas de concienciacion de seguridad laboral.
- Integracion en drones de inspeccion: analisis a bordo de imagenes capturadas por drones en obras extensas, donde el bajo peso del modelo (18,47 MB en PyTorch) reduce el consumo energetico.
- Sistema de alertas en plantas industriales: combinacion con un pipeline de videovigilancia existente para disparar notificaciones cuando se detecte personal sin proteccion de cabeza en zonas delimitadas.
- Punto de partida para ajuste fino: al estar disponible `best.pt`, un equipo puede reentrenar el modelo con su propio dataset de cascos y condiciones de iluminacion especificas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| mAP@50 | 95,57 % |
| mAP@50-95 | 64,53 % |
| Resolucion de entrada | 640×640 |
| Peso PyTorch (`best.pt`) | 18,47 MB |
| Peso ONNX (`best.onnx`) | 36,29 MB |
| Forma de entrada ONNX | float32 [1, 3, 640, 640] |
| Forma de salida ONNX | [1, 6, 8400] |

No se han publicado resultados comparativos con otros modelos ni metricas de latencia o throughput en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo (18,47 MB en PyTorch) la huella de memoria es muy reducida, del orden de cientos de MB incluyendo buffers de activacion a 640×640.
- GPU recomendadas: el autor entreno con una NVIDIA H200, pero para inferencia basta una GPU consumer; cualquier GPU con soporte CUDA es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), PyTorch, TensorRT (previa conversion desde ONNX), y despliegue web via ONNX Runtime Web.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLO26s construction safety helmet (este modelo) | YOLO26s | no disponible | 640×640 | mAP@50 95,57 %; mAP@50-95 64,53 % | Apache 2.0 | Hugging Face, PyTorch y ONNX |
| YOLOv8s (generico) | YOLOv8s | no disponible | 640×640 | no disponible para esta tarea | AGPL-3.0 / comercial | Ultralytics |
| YOLOv5s (generico) | YOLOv5s | no disponible | 640×640 | no disponible para esta tarea | GPL-3.0 | GitHub Ultralytics |

No se dispone de datos de benchmarks de modelos alternativos especificos para deteccion de cascos en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al no detallarse la composicion del dataset, se desconoce si cubre diversidad de tonos de piel, condiciones de iluminacion, tipos de casco o entornos geograficos.
- Riesgo de falsos positivos y negativos: las metricas de validacion (mAP@50 95,57 %) no garantizan el mismo rendimiento en dominios distintos al de entrenamiento; es recomendable validar con imagenes propias antes de produccion.
- Limitaciones de contexto o idioma: es un modelo de vision; no procesa texto ni mantiene contexto conversacional. Las etiquetas y la documentacion estan en turco e ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, pero se debe conservar el aviso de licencia y no se ofrece garantia alguna.
- Caveat para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad; conviene tratarlo como un punto de partida y no como un componente probado en produccion.
- No se documenta el numero de clases ni la taxonomia exacta de deteccion (por ejemplo, si distingue casco puesto, casco en mano o ausencia de casco), lo que limita la interpretacion de la salida `[1, 6, 8400]`.

## Enlaces

- Hugging Face: https://huggingface.co/kenantabak/yolo26s-construction-safety-helmet-tr
- Pagina del modelo en EVREN: https://evren.ssyz.org.tr/models/01a224b5-bc14-7fc2-acf5-29dcb3015810
- Plataforma EVREN: https://evren.ssyz.org.tr
