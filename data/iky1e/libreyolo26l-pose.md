# iky1e/LibreYOLO26l-pose

## Resumen

LibreYOLO26l-pose es un modelo de estimacion de pose humana (keypoint detection) de la familia LibreYOLO26, en su variante "large" y entrenado sobre el conjunto COCO para detectar personas y localizar 17 puntos clave del cuerpo (incluyendo munecas, rodillas y tobillos). El modelo original en PyTorch fue desarrollado por Xuban Ceccon dentro del proyecto LibreYOLO, una implementacion abierta de la arquitectura YOLO26.

Esta ficha corresponde a la conversion a Core ML en precision FP16 realizada por Kyle Howells, pensada para ejecucion en dispositivos Apple (iOS 17+ y macOS 14+). El paquete divide la red en dos grafos —un detector primario y un decodificador de keypoints— y se distribuye junto a una libreria Swift que gestiona el preprocesado y devuelve las cajas delimitadoras y las puntuaciones de visibilidad de cada landmark.

Su relevancia radica en que ofrece una alternativa con licencia Apache 2.0 a las soluciones propietarias de estimacion de pose, con un rendimiento medido de 16,12 ms por imagen en un Apple M4 y una precision (keypoint AP) de 72,97 sobre un subconjunto de 100 imagenes de validacion de COCO. El repositorio ocupa aproximadamente 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (familia LibreYOLO26), red dividida en grafo primario y decodificador de keypoints |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de 640 x 640 px) |
| Tipos de cuantizacion | FP16 (Core ML); el modelo base en PyTorch se distribuye en FP32 |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage / .mlmodelc); el modelo base en .pt (PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO26 en su variante "large" para estimacion de pose. La red se ha dividido en dos grafos independientes: un grafo primario que realiza la deteccion de personas y un decodificador de keypoints que estima los 17 landmarks por persona. La inferencia se ejecuta con entrada fija de 640 x 640 pixeles y decodifica los keypoints en lotes de ocho tras la supresion de cajas. El modelo esta entrenado sobre COCO con una unica clase (persona) y 17 puntos clave por instancia.

La conversion a Core ML en FP16 fue realizada por Kyle Howells a partir de los pesos originales `LibreYOLO26l-pose.pt` de Xuban Ceccon. Los pesos convertidos estan destinados exclusivamente a inferencia; para entrenamiento o fine-tuning se debe utilizar el proyecto upstream LibreYOLO26 en PyTorch. No se dispone de informacion sobre el numero de tokens, la composicion detallada del dataset ni el uso de tecnicas de RLHF/DPO, ya que se trata de un modelo de vision y no de lenguaje.

## Capacidades

- Deteccion de personas en imagenes con una unica clase (persona).
- Estimacion de 17 puntos clave por persona, incluyendo munecas, rodillas y tobillos.
- Devolucion de caja delimitadora por persona y puntuacion de visibilidad por landmark.
- Ejecucion nativa en dispositivos Apple mediante Core ML (iOS 17+, macOS 14+).
- Integracion con la libreria Swift LibreYOLO26 v0.1.0, que gestiona preprocesado y mapeo de resultados a pixeles de la imagen original.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo de vision puro.
- No dispone de modo thinking ni capacidades de audio.

## Casos de uso

- Analisis de movimiento deportivo en apps iOS: el modelo estima los 17 landmarks por persona en 16,12 ms en un Apple M4, lo que permite procesar video en tiempo real para correccion de postura o tecnica de ejercicio.
- Rehabilitacion y fisioterapia asistida: la puntuacion de visibilidad por landmark permite detectar articulaciones ocultas y avisar al paciente o terapeuta, con la ventaja de ejecutarse localmente sin enviar video a la nube.
- Seguridad y control de aforo en camaras: al detectar personas y sus cajas delimitadoras, puede integrarse en pipelines de conteo y seguimiento en dispositivos Apple sin conexion.
- Animacion y captura de movimiento ligera: los keypoints de munecas, rodillas y tobillos sirven para rigging basico de avatares en apps de creadores, aprovechando la latencia baja del modelo FP16.
- Monitorizacion de caidas en entornos domesticos: la combinacion de caja delimitadora y landmarks permite heuristica de postura horizontal en apps de cuidado de personas mayores, ejecutandose en macOS o iOS.
- Prototipado rapido en Swift: la API de la libreria devuelve directamente posiciones en pixeles de origen, lo que acelera el desarrollo de demos y pruebas de concepto en Xcode sin escribir preprocesado manual.
- Evaluacion comparativa de rendimiento en Apple Silicon: util como referencia para medir el impacto de Core ML FP16 frente a PyTorch MPS en tareas de vision, como muestra el benchmark incluido en la model card.

## Benchmarks y rendimiento

La model card reporta mediciones sobre un subconjunto de 100 imagenes etiquetadas de validacion de COCO. La latencia es la mediana de 30 llamadas en caliente a una sola imagen en un Apple M4 con 16 GB de memoria unificada, incluyendo preprocesado y postprocesado, pero excluyendo la carga y decodificacion de ficheros.

| Pipeline | Latencia | keypoint AP |
|---|---:|---:|
| Swift · Core ML FP16 | 16,12 ms | 72,97 |
| Python · PyTorch FP32 en MPS | 63,96 ms | 73,10 |

El autor advierte que estas puntuaciones sobre subconjunto y los tiempos especificos de hardware pueden diferir de los resultados de validacion completa y del rendimiento en otros dispositivos.

## Requisitos de hardware

- El paquete Core ML FP16 ocupa 72,93 MB en total (dos .mlpackage), por lo que cabe holgadamente en memoria de cualquier dispositivo Apple moderno.
- Ejecucion nativa en iOS 17+ y macOS 14+ sobre Apple Silicon (medido en Apple M4 con 16 GB de memoria unificada).
- No se proporcionan requisitos de VRAM para GPU dedicadas; el modelo esta orientado a Core ML en Apple Silicon.
- Opciones de despliegue: Core ML en Xcode (compilacion a .mlmodelc) con la libreria Swift LibreYOLO26 v0.1.0; el modelo base PyTorch puede ejecutarse con PyTorch en MPS o CPU.
- Latencia medida: 16,12 ms por imagen en Core ML FP16 frente a 63,96 ms en PyTorch FP32 sobre MPS (aproximadamente 4x mas rapido con Core ML).
- Throughput estimado: no disponible de forma explicita; a partir de la latencia mediana de 16,12 ms se puede inferir del orden de 60 imagenes por segundo en el M4, aunque el dato no esta publicado como tal.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de estimacion de pose en la informacion disponible. La unica comparacion presente es entre las dos variantes de ejecucion del propio modelo (Core ML FP16 frente a PyTorch FP32 en MPS), recogida en la seccion de benchmarks.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreYOLO26l-pose (Core ML FP16) | no disponible | 640 x 640 px | keypoint AP 72,97 (subconjunto COCO) | Apache 2.0 | Hugging Face, Core ML |
| LibreYOLO26l-pose (PyTorch FP32) | no disponible | 640 x 640 px | keypoint AP 73,10 (subconjunto COCO) | Apache 2.0 | Hugging Face, .pt |
| Otros modelos de pose | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de vision puro: no procesa texto ni tiene capacidades linguisticas, de razonamiento o de agentes.
- Entrenado unicamente sobre COCO con una clase (persona) y 17 keypoints; no detecta otras categorias de objetos ni landmarks fuera de ese esquema.
- Entrada fija de 640 x 640 px en la version Core ML; imagenes de otra resolucion requieren redimensionado previo.
- Las metricas publicadas corresponden a un subconjunto de 100 imagenes de validacion, no a la validacion completa de COCO, por lo que pueden no ser representativas del rendimiento global.
- Los tiempos de latencia son especificos de un Apple M4 con 16 GB y pueden variar en otros dispositivos.
- Los pesos convertidos son solo para inferencia; para entrenamiento o fine-tuning debe usarse el proyecto upstream LibreYOLO26.
- Riesgo de sesgo y alucinacion no evaluado en la informacion disponible; como todo modelo de vision entrenado en COCO, puede degradarse en escenas con oclusiones severas, iluminacion adversa o personas parcialmente fuera de cuadro.
- Licencia Apache 2.0: permite uso comercial con atribucion; consultar el fichero NOTICE para creditos.
- La libreria Swift requiere la version 0.1.0 y cargar el modelo una sola vez fuera del hilo principal, reutilizandolo entre fotogramas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iky1e/LibreYOLO26l-pose
- Modelo base en PyTorch: https://huggingface.co/LibreYOLO/LibreYOLO26l-pose
- Repositorio upstream LibreYOLO26: https://github.com/LibreYOLO/libreyolo26/tree/47873d71d1b95d3c06532a5bb1ac725984bb1e7c
- Libreria Swift LibreYOLO26: https://github.com/kylehowells/LibreYOLO26-Swift
- Aplicaciones de ejemplo: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Protocolo y resultados completos de benchmarks: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Coleccion con los 30 modelos de la familia: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
