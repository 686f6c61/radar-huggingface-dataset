# iky1e/LibreYOLO26m-pose

## Resumen

LibreYOLO26m-pose es un modelo de estimacion de pose humana (keypoint detection) de la familia LibreYOLO26, en su variante "medium" (sufijo `m`), entrenado sobre el conjunto COCO con una unica clase (persona) y 17 puntos clave corporales. Esta ficha concreta corresponde a la conversion a Core ML en precision FP16 realizada por iky1e a partir del modelo original en PyTorch de LibreYOLO, pensada para ejecutarse en dispositivos Apple (iOS 17+ y macOS 14+) mediante el paquete Swift LibreYOLO26.

El modelo resuelve la deteccion de personas y la estimacion de sus landmarks corporales (munecas, rodillas, tobillos, etc.) en imagenes de 640 x 640 pixeles, devolviendo la caja delimitadora de cada persona junto con una puntuacion de visibilidad por landmark. Es relevante porque ofrece una alternativa ligera y de codigo abierto (licencia Apache 2.0) para inferencia en el borde en el ecosistema Apple, con una latencia mediana de 9,41 ms en un Apple M4 y un peso total de 33,71 MB para los dos paquetes Core ML.

La conversion divide la red en dos grafos (un grafo principal y un decodificador de keypoints) y fija las dimensiones de entrada. El modelo base es `LibreYOLO/LibreYOLO26m-pose` y los pesos convertidos estan destinados unicamente a inferencia; para entrenamiento o ajuste fino debe usarse el repositorio upstream de LibreYOLO26.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de deteccion de pose derivada de YOLO26 (dos grafos: primario y decodificador de keypoints), convertida a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 640 x 640 pixeles) |
| Tipos de cuantizacion | FP16 (Core ML); el modelo base PyTorch se distribuye en FP32 |
| Idiomas soportados | no aplica (modelo de vision sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlpackage` / `.mlmodelc`); el modelo base en PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El modelo es una red de deteccion de objetos y keypoints de la familia LibreYOLO26, en su variante medium. La inferencia en Core ML se organiza en dos subgrafos: un grafo primario que produce las detecciones de personas y un decodificador de keypoints que estima los 17 landmarks por persona. La biblioteca Swift aplica supresion de no maximos y decodifica los keypoints en lotes de ocho. La entrada esta fijada a 640 x 640 pixeles y los resultados se mapean a pixeles de la imagen original medidos desde la esquina superior izquierda.

El modelo original fue entrenado por Xuban Ceccon sobre COCO para la tarea de pose humana con una sola clase (persona). La conversion a Core ML FP16 fue realizada por Kyle Howells, anadiendo metadatos de modelo para Swift y dimensiones de imagen fijas. No se dispone de informacion sobre el numero de tokens, composicion del dataset de entrenamiento, ni sobre si se aplicaron tecnicas de RLHF o DPO (no aplicables a un modelo de vision de este tipo). Tampoco se detalla la innovacion tecnica concreta de la arquitectura YOLO26 mas alla de la separacion en dos grafos para la conversion.

## Capacidades

- Deteccion de personas en imagenes (clase unica: persona).
- Estimacion de pose humana con 17 puntos clave por persona, incluyendo munecas, rodillas y tobillos.
- Salida de caja delimitadora por persona y puntuacion de visibilidad por cada landmark.
- Inferencia en el borde en iOS 17+ y macOS 14+ mediante Core ML y el paquete Swift LibreYOLO26 (version 0.1.0).
- Procesamiento de imagen con entrada fija de 640 x 640 pixeles y preprocesado/postprocesado gestionados por la API Swift.
- No incluye generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues (es un modelo puramente de vision).

## Casos de uso

- Analisis de ejercicio fisico en apps iOS: el modelo detecta a la persona y estima la posicion de munecas, rodillas y tobillos, lo que permite contar repeticiones o evaluar la postura en tiempo real con una latencia de 9,41 ms por imagen en Apple M4.
- Seguimiento de movimiento en tiempo real con la camara: al cargar el modelo una vez fuera del hilo principal y reutilizarlo entre fotogramas, puede alimentar un pipeline de vision por computador para apps de fitness, danza o rehabilitacion.
- Control gestual y de cuerpo en interfaces: la salida de keypoints con visibilidad permite implementar interacciones basadas en la posicion de las munecas o el cuerpo en apps de realidad aumentada o juegos.
- Monitorizacion de seguridad y ergonomia en el puesto de trabajo: la deteccion de personas y la estimacion de postura pueden usarse en apps internas para avisar de posturas prolongadas o detectar presencia en zonas.
- Analisis de video deportivo offline: procesar fotogramas extraidos de un video para generar esqueletos por persona y analizar trayectorias o tecnicas, aprovechando el bajo peso (33,71 MB) y la ejecucion local sin nube.
- Prototipado rapido de apps de vision en Apple: el paquete Swift y los ejemplos oficiales permiten integrar la deteccion de pose en un proyecto Xcode en pocos pasos, con compilacion automatica de los `.mlpackage` a `.mlmodelc`.

## Benchmarks y rendimiento

Datos publicados en la model card (puntuaciones sobre 100 imagenes de validacion de COCO etiquetadas; latencia mediana de 30 llamadas en caliente sobre Apple M4 con 16 GB de memoria unificada, incluyendo preprocesado y postprocesado, excluyendo decodificacion y carga de fichero):

| Pipeline | Latencia | keypoint AP |
|---|---:|---:|
| Swift · Core ML FP16 | 9,41 ms | 68,84 |
| Python · PyTorch FP32 en MPS | 39,55 ms | 69,18 |

Nota: estas puntuaciones sobre subconjunto y tiempos especificos de hardware pueden diferir de los resultados de validacion completa y del rendimiento en otros dispositivos. El protocolo y resultados completos estan en el enlace de benchmarks indicado en la seccion de enlaces.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los dos paquetes Core ML suman 33,71 MB en disco en FP16, por lo que el consumo en memoria es muy reducido.
- GPU recomendadas: hardware Apple con soporte Core ML; los datos de latencia se han medido en un Apple M4 con 16 GB de memoria unificada.
- Cabe en hardware consumer: si, en dispositivos Apple (iPhone, iPad, Mac) con iOS 17+ o macOS 14+.
- Opciones de despliegue: Core ML en iOS/macOS mediante el paquete Swift LibreYOLO26 (version 0.1.0); el modelo base PyTorch puede ejecutarse con PyTorch sobre MPS (39,55 ms en Apple M4).
- Latencia y throughput estimados: 9,41 ms por imagen en Core ML FP16 sobre Apple M4 (mediana de 30 llamadas en caliente); 39,55 ms en PyTorch FP32 sobre MPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iky1e/LibreYOLO26m-pose (esta ficha) | no disponible | Entrada fija 640 x 640 | keypoint AP 68,84 (Core ML FP16, subconjunto COCO) | Apache 2.0 | Hugging Face (Core ML) |
| LibreYOLO/LibreYOLO26m-pose (base) | no disponible | Entrada 640 x 640 | keypoint AP 69,18 (PyTorch FP32 en MPS, subconjunto COCO) | Apache 2.0 | Hugging Face (PyTorch) |
| Otras variantes de LibreYOLO26 (familia de 30 modelos) | no disponible | no disponible | no disponible | Apache 2.0 | Coleccion en Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de terceros (por ejemplo, otras familias de estimacion de pose) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible; al estar entrenado sobre COCO, su rendimiento puede degradarse en dominios alejados de las imagenes de ese conjunto.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la estimacion de keypoints puede producir landmarks con visibilidad erronea en oclusiones o personas parcialmente visibles.
- Limitaciones de contexto o idioma: no aplica idioma; la entrada esta fijada a 640 x 640 pixeles, lo que limita la resolucion efectiva de personas pequenas o muy grandes en la imagen.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y manteniendo el aviso de licencia; los pesos convertidos son solo para inferencia y el entrenamiento o ajuste fino debe hacerse con el repositorio upstream.
- Caveats para produccion: las puntuaciones de keypoint AP publicadas corresponden a un subconjunto de 100 imagenes de validacion de COCO, no a la validacion completa; la latencia es especifica de un Apple M4 y puede variar en otros dispositivos. Es necesario mantener juntos el decodificador primario y el de keypoints con sus nombres originales, y configurar la generacion de clases del modelo Core ML en "None" en Xcode.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iky1e/LibreYOLO26m-pose
- Modelo base en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26m-pose
- Repositorio upstream LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paquete Swift LibreYOLO26: https://github.com/kylehowells/LibreYOLO26-Swift
- Ejemplos en Swift: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Protocolo y resultados completos de benchmarks: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Coleccion de los 30 modelos LibreYOLO26: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
