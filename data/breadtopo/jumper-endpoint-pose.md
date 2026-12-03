# BreadTopo/jumper-endpoint-pose

## Resumen

Jumper Endpoint Pose es un modelo de deteccion de puntos clave (keypoint detection) especializado en el dominio del hardware electronico. Concretamente, detecta los extremos individuales de cables jumper sobre una placa de prototipado (breadboard) y predice un punto clave que marca por donde sale el cable de la carcasa del conector. Lo desarrolla BreadTopo, un proyecto orientado a reconstruir automaticamente el cableado de una breadboard a partir de una fotografia. El modelo no identifica por si mismo el par de agujeros conectados: su salida es la base sobre la que BreadTopo inicializa las etapas posteriores de emparejamiento y trazado.

Tecnicamente es un YOLO11s en variante pose de Ultralytics, con 9.714.556 parametros y una unica clase (`wire_endpoint`). Cada deteccion devuelve una caja del extremo, una confianza y un keypoint con coordenadas x, y y visibilidad. La configuracion registrada usa imagenes de 1280 px de entrada, lo que resulta coherente con la necesidad de resolver carcasas pequenas sobre una placa densa.

Su relevancia es acotada pero clara: es una pieza de un pipeline de vision por computador para documentar o verificar montajes electronicos, no un modelo de proposito general. La model card es inusualmente honesta sobre la trazabilidad del entrenamiento y la evaluacion, advirtiendo de que los datos originales y las etiquetas no pueden verificarse a nivel de byte y de que las cifras publicadas no demuestran rendimiento end-to-end sobre fotos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO11s pose (CNN con bloques Conv, C3k2, SPPF y C2PSA; cabeza pose sobre tres niveles de feature) |
| Parametros totales | 9.714.556 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 1280 px en la configuracion registrada) |
| Tipos de cuantizacion | no disponible (se distribuye un unico checkpoint `model.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`model.pt`), cargable con la libreria `ultralytics` |
| Clase detectada | `wire_endpoint` (una sola clase) |
| Salida | Caja del extremo, confianza de deteccion y un keypoint (x, y, visibilidad) por deteccion |
| SHA-256 del checkpoint | `015d9b520f432c5942396658ffbcecaa9a10f97fc7264c760f018fc90c8b7e83` |
| Version de release | 1.0 |
| Tamano del repo | 0.0 GB (segun Hugging Face) |

## Arquitectura y entrenamiento

El modelo parte de `yolo11s-pose.pt` y sigue la topologia estandar de YOLO11 en su variante pose: una red de extraccion de caracteristicas con bloques Conv y C3k2, seguida de modulos SPPF y C2PSA, fusion multi-escala mediante upsampling y concatenacion, y una cabeza pose que recibe tres niveles de caracteristicas y emite simultaneamente cajas de extremo y un keypoint por deteccion. El keypoint representa la salida visible del cable de la carcasa, no el centro del conector ni el agujero de la placa.

La configuracion de entrenamiento registrada usa entrada de 1280 px, batch de 16, semilla 0 y un objetivo de 100 epocas. Las etiquetas se generan con un conversor sintetico: la region visible de la carcasa define la caja de deteccion y el extremo etiquetado mas cercano aporta el keypoint de salida del cable. La model card advierte explicitamente de que los datos y etiquetas originales no pueden verificarse a nivel de byte, de que el hash del peso inicial y el SHA de Git del codigo de entrenamiento no estan disponibles y de que no se ha establecido un paquete de datos historico recuperable. No se documenta uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de vision de este tipo.

## Capacidades

- Deteccion de extremos de cables jumper sobre imagenes de breadboard, con una unica clase `wire_endpoint`.
- Prediccion de un keypoint de salida de cable por cada extremo detectado, con coordenadas y visibilidad.
- Salida de caja delimitadora y confianza por deteccion, apta para filtrar por umbral (`conf`).
- Inferencia sobre CPU o GPU mediante la API de Ultralytics (`YOLO(...).predict(...)`).
- Integracion como etapa inicial del pipeline BreadTopo, que combina deteccion, punto de salida y posiciones estimadas de agujeros para inferir un identificador de agujero.
- No realiza asignacion de agujero ni emparejamiento de extremos en cables: esas tareas corresponden a etapas posteriores (segmentacion o trazado).
- No soporta tool calling, agentes, razonamiento multi-paso, vision general, audio ni capacidades multilingues; es un detector de keypoints de dominio especifico.

## Casos de uso

- Digitalizacion de prototipos en breadboard: fotografiar un montaje y usar las detecciones de extremos como primer paso para reconstruir el netlist del circuito, combinando la salida con las etapas de asignacion de agujero y trazado de BreadTopo.
- Verificacion de montajes docentes: en un laboratorio de electronica, comparar el cableado detectado con el esquema esperado para senalar errores de conexion antes de energizar el circuito.
- Documentacion automatica de practicas: generar diagramas de conexion a partir de fotos de la placa para incluir en informes o material didactico.
- Control de calidad en fabricacion de kits: inspeccionar imagenes de placas preensambladas y comprobar que los extremos de cable estan presentes y en la posicion esperada.
- Asistencia a tecnicos en reparacion: a partir de una foto de una placa desconocida, extraer los extremos de cable para facilitar el trazado manual o semiautomatico de conexiones.
- Investigacion en vision aplicada a diagramas fisicos: usar el modelo como baseline de deteccion de keypoints en escenas con oclusion y objetos pequenos, y como componente de un pipeline mas amplio de comprension de circuitos.
- Preprocesado para modelos de segmentacion: alimentar el modelo de segmentacion de jumpers del mismo autor con las regiones de interes derivadas de los extremos detectados.

## Benchmarks y rendimiento

La model card recoge una evaluacion historica sobre un conjunto de test de 94 imagenes, con metricas de error calculadas solo sobre keypoints emparejados:

| Metrica | Resultado |
|---|---:|
| Salidas de ground truth emparejadas | 740/746 |
| Recall de extremos | 0.9920 |
| Error mediano en keypoints emparejados | 0.9634 px |
| Error en percentil 90 | 2.2509 px |
| Error en percentil 95 | 3.0123 px |

Advertencias del propio autor sobre estas cifras: el identificador de evaluacion es `pose-big-test-keypoints` y la version de metrica `pose-exit-match-legacy`; el digest del split, los bytes de entrada y el hash del checkpoint no se verificaron en el registro de evaluacion; el resumen no establece el radio de emparejamiento utilizado; y ni el recall ni el error de keypoint miden la asignacion de agujero ni el emparejamiento de cables. El resumen recomienda un radio de llegada de 8 px para el trazado posterior, pero no lo documenta como radio de emparejamiento de la evaluacion. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un YOLO11s pose de unos 9,7 M de parametros, la inferencia cabe holgadamente en GPUs de consumo; una estimacion razonable es de menos de 1 GB en FP16 para el checkpoint y el estado de inferencia a 1280 px, aunque el consumo real depende del framework y del tamano de batch.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente en la practica (RTX 3050, RTX 4060, RTX 4090); en entornos de servidor, A100 o H100 no son necesarias y solo aportarian mayor throughput en lotes grandes.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU discreta moderna; tambien funciona en CPU, como muestra el ejemplo de la model card con `device="cpu"`.
- Opciones de despliegue: Ultralytics (`ultralytics` Python), exportacion a ONNX, TensorRT o TorchScript mediante las utilidades de Ultralytics, y servidores de inferencia que acepten esos formatos. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.
- Latencia y throughput: no disponibles en la informacion proporcionada. A 1280 px y en CPU la inferencia sera notablemente mas lenta que en GPU; se recomienda medir en el hardware objetivo antes de desplegar.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jumper Endpoint Pose (BreadTopo) | 9,7 M | Keypoint detection de extremos de jumper | Imagen 1280 px | AGPL-3.0 | Hugging Face, `ultralytics` |
| Jumper Instance Segmentation (BreadTopo) | no disponible | Segmentacion de instancias de jumpers | no disponible | no disponible en la informacion | Hugging Face |
| Jumper Trace Policy (BreadTopo) | no disponible | Politica de trazado de cables | no disponible | no disponible en la informacion | Hugging Face |
| YOLO11s-pose (Ultralytics, base) | ~9,7 M | Pose estimation generica | Imagen configurable | AGPL-3.0 | Ultralytics |

La comparacion con detectores genericos de keypoints (por ejemplo, variantes de YOLO-pose o modelos tipo HRNet) no puede establecerse con datos: no hay benchmarks comunes publicados en la informacion disponible. La ventaja diferencial de este checkpoint es la especializacion en un dominio muy concreto (carcasas de jumper sobre breadboard) y la definicion operativa del keypoint como salida visible del cable, que no coincide con los esquemas de keypoints de pose humana o de objetos genericos.

## Limitaciones y advertencias

- El modelo no identifica el par de agujeros conectado ni empareja extremos en cables; esas tareas requieren etapas adicionales con sus propios modos de fallo.
- La oclusion de la abertura del agujero por la carcasa complica la inferencia del identificador de agujero, que depende de la estimacion de posiciones de agujeros de la placa.
- Sensible a oclusion, reflejos, carcasas poco habituales, orientacion de la placa e iluminacion, segun la propia model card.
- La procedencia de la evaluacion historica es incompleta: no se verificaron el split, los bytes de entrada ni el hash del checkpoint, y no se conoce el radio de emparejamiento usado. Las cifras no garantizan rendimiento end-to-end sobre fotos reales.
- Los datos y etiquetas de entrenamiento originales no pueden verificarse a nivel de byte; faltan el hash del peso inicial y el SHA de Git del codigo de entrenamiento.
- Licencia AGPL-3.0: el uso comercial en servicios en red puede obligar a liberar el codigo fuente derivado; conviene revisar las implicaciones con el equipo legal antes de integrarlo en un producto.
- No hay informacion sobre sesgos (no aplica en el sentido de sesgos linguisticos, pero si puede haber sesgo hacia el tipo de breadboard, carcasas y condiciones de captura del dataset de entrenamiento).
- Riesgo de falsos positivos y de keypoints mal localizados en escenas con muchos cables solapados; se recomienda validar las asignaciones de agujero y los pares de cables antes de cualquier uso critico.
- No dispone de cuantizaciones publicadas ni de variantes ligeras; el despliegue en dispositivos muy limitados requerira exportar y optimizar por cuenta propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BreadTopo/jumper-endpoint-pose
- Codigo fuente y GUI de BreadTopo: https://github.com/ikuika/BreadTopo
- Modelo de segmentacion de instancias de jumpers: https://huggingface.co/BreadTopo/jumper-instance-segmentation
- Politica de trazado de jumpers: https://huggingface.co/BreadTopo/jumper-trace-policy
- Licencia GNU AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
- Ultralytics (framework de inferencia): https://github.com/ultralytics/ultralytics
