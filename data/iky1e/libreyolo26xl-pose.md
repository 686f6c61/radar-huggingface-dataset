# iky1e/LibreYOLO26xl-pose

## Resumen

LibreYOLO26xl-pose es un modelo de estimacion de pose humana (deteccion de puntos clave) de la familia LibreYOLO26, en su variante extra large y especializada en pose. El modelo original en PyTorch fue desarrollado por Xuban Ceccon dentro del proyecto LibreYOLO; esta ficha corresponde a la conversion a Core ML en FP16 realizada por Kyle Howells (usuario iky1e), pensada para ejecucion nativa en iOS 17+ y macOS 14+ mediante el paquete Swift LibreYOLO26.

El modelo detecta personas y estima 17 puntos clave corporales por persona (incluidos munecas, rodillas y tobillos) sobre imagenes de 640 x 640 pixeles, con una unica clase (persona) y entrenamiento sobre COCO. Su relevancia practica radica en que ofrece inferencia en el dispositivo (on-device) con latencias de 23,11 ms en un Apple M4, lo que lo hace adecuado para aplicaciones moviles de analisis de movimiento, fitness o realidad aumentada sin depender de la nube.

La distribucion se hace como dos paquetes Core ML (`LibreYOLO26xl-poseSplit.mlpackage` y `LibreYOLO26xl-keypoints.mlpackage`) que suman 120,46 MB, bajo licencia Apache 2.0, con pesos solo para inferencia: el entrenamiento y el ajuste fino deben hacerse con el modelo PyTorch original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de deteccion tipo YOLO (LibreYOLO26) con cabeza de puntos clave; grafo dividido en red primaria y decodificador de keypoints |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 640 x 640 pixeles) |
| Tipos de cuantizacion | FP16 (Core ML); el modelo base en PyTorch se distribuye en FP32 |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage, compilado a .mlmodelc); el modelo base en .pt (PyTorch) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de la familia YOLO (LibreYOLO26) en configuracion extra large, con una cabeza adicional de estimacion de puntos clave que produce 17 landmarks por persona junto con su caja delimitadora y una puntuacion de visibilidad por punto. La conversion a Core ML divide la red en dos grafos: un grafo primario (`Split`) y un decodificador de keypoints (`keypoints`), que la libreria Swift ejecuta en lotes de ocho tras la supresion de cajas. La entrada es fija a 640 x 640 pixeles en FP16.

El modelo original fue entrenado por Xuban Ceccon sobre el conjunto COCO para la tarea de pose humana con una sola clase (persona). No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset, ni sobre el uso de tecnicas de ajuste como RLHF o DPO (no aplicables a un modelo de vision de este tipo). La innovacion destacable de esta version es la conversion a Core ML FP16 con metadatos Swift, que permite ejecutar el pipeline completo (preprocesado, inferencia y postprocesado) en dispositivos Apple con aceleracion por Neural Engine.

## Capacidades

- Deteccion de personas en imagenes (clase unica: persona).
- Estimacion de 17 puntos clave corporales por persona, con puntuacion de visibilidad por landmark.
- Localizacion de munecas, rodillas y tobillos, entre otros puntos.
- Salida de caja delimitadora por persona mas coordenadas de keypoints mapeadas a pixeles de la imagen original (medidas desde la esquina superior izquierda).
- Ejecucion on-device en iOS 17+ y macOS 14+ mediante Core ML y el paquete Swift LibreYOLO26.
- Procesamiento de keypoints en lotes de ocho tras la supresion de detecciones.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente visual).

## Casos de uso

- Analisis de movimiento en apps de fitness: el modelo estima los 17 puntos clave por persona en 23,11 ms en un M4, lo que permite calcular angulos articulares (rodilla, codo, cadera) en tiempo real durante ejercicios grabados con la camara del movil.
- Rehabilitacion y fisioterapia asistida: la puntuacion de visibilidad por landmark permite detectar si una articulacion queda ocluida y avisar al paciente o al terapeuta de que debe recolocarse frente a la camara.
- Realidad aumentada y filtros corporales: la caja delimitadora y los keypoints mapeados a pixeles de origen facilitan anclar elementos graficos (prendas virtuales, esqueletos) sobre el cuerpo en apps de iOS o macOS.
- Monitorizacion de seguridad laboral: deteccion de personas y posturas en imagenes de camaras fijas para identificar situaciones de riesgo (caidas, posturas forzadas) en entornos industriales, ejecutando la inferencia localmente sin enviar video a la nube.
- Deporte y analitica de video: extraccion por lotes de esqueletos de todos los jugadores detectados en cada fotograma para generar trayectorias y estadisticas de movimiento en aplicaciones de escritorio macOS.
- Prototipado rapido en Swift: al integrarse como `.mlpackage` en un target de Xcode con generacion de clases desactivada, permite incorporar pose estimation a una app existente con pocas lineas de codigo y sin dependencias de servidor.
- Control gestual en interfaces: el seguimiento de munecas y codos en secuencias de video permite implementar gestos sencillos para manejar una interfaz en macOS sin perifericos adicionales.

## Benchmarks y rendimiento

Datos publicados por el autor de la conversion, medidos sobre 100 imagenes etiquetadas de validacion de COCO y con latencia mediana de 30 llamadas en caliente sobre un Apple M4 con 16 GB de memoria unificada (incluye preprocesado y postprocesado, excluye carga y decodificacion de ficheros):

| Pipeline | Latencia | keypoint AP |
|---|---:|---:|
| Swift - Core ML FP16 | 23,11 ms | 74,17 |
| Python - PyTorch FP32 en MPS | 100,04 ms | 73,89 |

El autor advierte de que estas puntuaciones sobre subconjunto y los tiempos dependen del hardware, y pueden diferir de los resultados de validacion completa y del rendimiento en otros dispositivos.

## Requisitos de hardware

- VRAM/memoria: los paquetes Core ML suman 120,46 MB en FP16; el modelo cabe holgadamente en la memoria unificada de cualquier dispositivo Apple compatible.
- GPU recomendadas: no aplica GPU dedicada; el modelo esta pensado para Neural Engine y GPU integrada de Apple Silicon. Se ha medido en un Apple M4 con 16 GB de memoria unificada.
- Compatibilidad: iOS 17+ y macOS 14+ con el paquete Swift LibreYOLO26 version 0.1.0.
- No cabe en GPU consumer NVIDIA en su formato actual: los pesos estan en formato Core ML, no en GGUF ni safetensors; para GPUs NVIDIA o AMD habria que usar el modelo PyTorch original.
- Opciones de despliegue: Core ML (`.mlpackage`/`.mlmodelc`) con Swift en Xcode; el modelo base PyTorch puede ejecutarse con PyTorch (MPS/CUDA) o exportarse a otros formatos usando el repositorio upstream LibreYOLO26.
- Latencia y throughput: 23,11 ms por imagen en Swift + Core ML FP16 y 100,04 ms en Python + PyTorch FP32 sobre MPS (Apple M4). No se han publicado datos de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | keypoint AP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreYOLO26xl-pose (Core ML FP16) | no disponible | 640 x 640 | 74,17 (subconjunto de 100 imagenes COCO) | Apache 2.0 | Hugging Face (iky1e/LibreYOLO26xl-pose) |
| LibreYOLO26xl-pose (PyTorch FP32) | no disponible | 640 x 640 | 73,89 (mismo subconjunto) | Apache 2.0 | Hugging Face (LibreYOLO/LibreYOLO26xl-pose) |
| Otras variantes LibreYOLO26-pose (tamanos menores de la coleccion de 30 modelos) | no disponible | 640 x 640 | no disponible | Apache 2.0 | Coleccion iky1e/libreyolo26 en Hugging Face |
| Otros estimadores de pose (p. ej. familias YOLO-pose o MediaPipe Pose) | no disponible | no disponible | no disponible | variable | no disponible en la informacion proporcionada |

La comparativa se limita a las variantes de la propia familia LibreYOLO26 porque la informacion proporcionada no incluye datos de benchmarks de modelos de terceros.

## Limitaciones y advertencias

- Entrenado unicamente para la clase persona sobre COCO: no detecta otras categorias de objetos ni puntos clave de animales o rostro.
- Solo 17 puntos clave: no cubre manos completas (dedos), pies detallados ni expresiones faciales.
- Entrada fija de 640 x 640 pixeles: objetos muy pequenos o personas lejanas pueden perder precision; no hay resolucion dinamica en esta conversion.
- Los pesos convertidos son solo para inferencia; para entrenar o hacer ajuste fino hay que usar el modelo PyTorch original del repositorio LibreYOLO26.
- La puntuacion de 74,17 de keypoint AP se ha medido sobre un subconjunto de 100 imagenes de validacion de COCO, no sobre el conjunto completo, por lo que no es directamente comparable con cifras publicadas de validacion completa.
- La latencia de 23,11 ms corresponde a un Apple M4 con 16 GB; en dispositivos mas antiguos o con menos memoria el rendimiento puede degradarse.
- Dependencia de plataforma: el formato Core ML solo se ejecuta en el ecosistema Apple (iOS 17+, macOS 14+); no es portable a Linux, Windows o Android sin reconvertir el modelo.
- Riesgo de fallos en oclusiones severas, posturas atipicas o imagenes con poca luz; la puntuacion de visibilidad por landmark ayuda a filtrar detecciones poco fiables, pero no las elimina.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y el fichero NOTICE con las atribuciones.
- No se han publicado datos sobre sesgos del dataset COCO (demograficos, de genero o de contexto) que puedan afectar a la precision en determinados grupos de personas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iky1e/LibreYOLO26xl-pose
- Modelo base PyTorch: https://huggingface.co/LibreYOLO/LibreYOLO26xl-pose
- Repositorio Swift: https://github.com/kylehowells/LibreYOLO26-Swift
- Aplicaciones de ejemplo: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Protocolo y resultados completos de benchmarks: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Repositorio upstream LibreYOLO26: https://github.com/LibreYOLO/libreyolo26/tree/47873d71d1b95d3c06532a5bb1ac725984bb1e7c
- Coleccion con los 30 modelos: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
