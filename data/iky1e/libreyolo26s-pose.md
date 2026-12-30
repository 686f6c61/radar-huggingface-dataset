# iky1e/LibreYOLO26s-pose

## Resumen

LibreYOLO26s-pose en formato Core ML es una conversión a FP16 del modelo de estimación de pose humana LibreYOLO26s-pose, desarrollado originalmente por Xuban Ceccon (proyecto LibreYOLO) y convertido a Core ML por Kyle Howells (cuenta iky1e). El modelo detecta personas en una imagen y estima 17 puntos clave del cuerpo (incluidas muñecas, rodillas y tobillos) para cada persona detectada, con una puntuación de visibilidad por punto clave. Es un modelo de la familia YOLO de tamaño "small", entrenado sobre COCO con una única clase (persona).

La relevancia de esta publicación reside en la conversión al ecosistema Apple: el modelo se empaqueta como dos paquetes Core ML (un grafo principal y un decodificador de puntos clave) de tamaño fijo 640 × 640, ejecutables en iOS 17+ y macOS 14+ mediante el paquete Swift LibreYOLO26. Según las mediciones del autor, la inferencia FP16 en Core ML sobre un Apple M4 reduce la latencia a 8,24 ms frente a 32,88 ms con PyTorch FP32 sobre MPS, con una precisión (keypoint AP) ligeramente superior en el subconjunto de validación evaluado.

El modelo está pensado exclusivamente para inferencia; para entrenamiento o ajuste fino debe utilizarse el modelo PyTorch original. Los pesos conservan la licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red tipo YOLO (familia LibreYOLO26, tamaño small), dividida en grafo principal y decodificador de puntos clave; conversión Core ML con dimensiones de imagen fijas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada fija de 640 × 640 píxeles |
| Tipos de cuantizacion | FP16 (Core ML); el modelo base PyTorch está en FP32 |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML: `LibreYOLO26s-poseSplit.mlpackage` (grafo principal) y `LibreYOLO26s-keypoints.mlpackage` (decodificador de puntos clave); compilados a `.mlmodelc` en Xcode |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia LibreYOLO26 en su variante small, una red de detección de objetos YOLO adaptada a estimación de pose: detecta la caja delimitadora de cada persona y predice 17 puntos clave de COCO por persona, cada uno con su puntuación de visibilidad. La conversión a Core ML separa la red de pose en dos grafos, un grafo principal y un decodificador de puntos clave, que deben mantenerse juntos con sus nombres originales. La biblioteca Swift decodifica los puntos clave en lotes de ocho tras la supresión de detecciones.

El modelo original fue desarrollado por Xuban Ceccon y publicado en el repositorio LibreYOLO/LibreYOLO26s-pose. La model card no detalla el número de tokens equivalente, composición del dataset de entrenamiento (más allá de COCO como conjunto de evaluación y clase), ni si hubo etapas de RLHF/DPO, por lo que esos datos no están disponibles. La conversión a Core ML es de Kyle Howells y se realizó en FP16 con dimensiones de imagen fijas y metadatos de modelo Swift. Los pesos convertidos son de solo inferencia; el entrenamiento o ajuste fino debe hacerse sobre el modelo PyTorch upstream.

## Capacidades

- Detección de personas en imagen (una clase: persona) sobre el dataset COCO.
- Estimación de 17 puntos clave del cuerpo por persona, incluidas muñecas, rodillas y tobillos.
- Puntuación de visibilidad para cada punto clave.
- Salida de caja delimitadora por persona más puntos clave mapeados a píxeles de la imagen original (medidos desde la esquina superior izquierda) mediante la API Swift.
- Inferencia en dispositivo Apple (iOS 17+, macOS 14+) con Core ML FP16.
- Entrada de imagen fija de 640 × 640 píxeles.
- Procesamiento por lotes interno de puntos clave (lotes de ocho) tras la supresión de detecciones.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multilingüismo: es un modelo puramente de visión por computador.

## Casos de uso

- Seguimiento de ejercicio en apps iOS: el modelo estima las 17 articulaciones a partir de la cámara del iPhone y la API Swift devuelve posiciones y visibilidad por punto, lo que permite calcular ángulos (rodilla, codo) y contar repeticiones en tiempo real con inferencia a 8,24 ms en Core ML sobre Apple M4.
- Análisis de vídeo en macOS para ergonomía o rehabilitación: al procesar fotogramas con el modelo cargado una sola vez y reutilizado entre fotogramas, se pueden medir posturas y detectar malas posiciones en flujos de trabajo de escritorio dentro de macOS 14+.
- Moda y comercio electrónico: extracción de medidas corporales aproximadas a partir de fotos de producto o de usuario, usando los puntos clave de hombros, caderas y tobillos para estimar proporciones y recomendar tallas.
- Animación y captura de movimiento de bajo coste: generación de esqueletos 2D a partir de vídeo grabado con móvil para previsualizar animaciones o crear rigs de personajes, aprovechando la salida de caja y puntos clave mapeados a píxeles de origen.
- Análisis deportivo y de danza: detección automática de posturas en fotogramas clave de vídeo para generar informes técnicos con las coordenadas de muñecas, rodillas y tobillos y sus visualizaciones de confianza.
- Sistemas de seguridad y control de aforo en apps nativas Apple: combinado con la detección de personas por caja delimitadora, permite contar individuos y registrar su posición en escenas, ejecutándose localmente en el dispositivo sin enviar imágenes a un servidor.
- Investigación de visión por computador en entornos Apple sin GPU dedicada: como referencia rápida y reproducible de estimación de pose con un pipeline Core ML + Swift ya resuelto y licencia permisiva (Apache 2.0).

## Benchmarks y rendimiento

El autor publica mediciones sobre 100 imágenes etiquetadas del conjunto de validación de COCO y latencias medidas como mediana de 30 llamadas en caliente sobre un Apple M4 con 16 GB de memoria unificada, incluyendo preprocesado y postprocesado (excluyendo decodificación de archivo y carga):

| Pipeline | Latencia | keypoint AP |
|---|---:|---:|
| Swift · Core ML FP16 | 8.24 ms | 65.02 |
| Python · PyTorch FP32 on MPS | 32.88 ms | 64.63 |

El autor advierte explícitamente de que estas puntuaciones sobre subconjunto y las latencias dependientes del hardware pueden diferir de los resultados completos de validación y del rendimiento en otros dispositivos. No se proporcionan otros benchmarks (por ejemplo, AP completo de COCO ni comparación con otras familias de pose) en la información disponible.

## Requisitos de hardware

- Los dos paquetes Core ML ocupan un total de 23,75 MB, por lo que la huella de memoria del modelo es muy reducida.
- Destinado a inferencia en Apple silicon con Core ML: iOS 17+ y macOS 14+; la medición de referencia se realizó en Apple M4 con 16 GB de memoria unificada (8,24 ms por imagen).
- No cabe plantear VRAM de GPU dedicada: el modelo no está publicado en formatos GGUF ni safetensors, solo como paquetes Core ML y pesos PyTorch upstream.
- Opciones de despliegue: Core ML a través del paquete Swift LibreYOLO26 (versión 0.1.0), con generación automática de clases de Xcode desactivada y los dos `.mlpackage` añadidos al target de la app. Para PyTorch/MPS, el modelo original `LibreYOLO26s-pose.pt` de LibreYOLO/LibreYOLO26s-pose.
- Latencia estimada: 8,24 ms por imagen de 640 × 640 en Apple M4 (Core ML FP16) y 32,88 ms (PyTorch FP32 en MPS), según las mediciones del autor. No se proporciona throughput para otros dispositivos.
- Descarga del repositorio con `hf download iky1e/LibreYOLO26s-pose --local-dir LibreYOLO26s-pose`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreYOLO26s-pose (Core ML FP16, este) | no disponible | 640×640 fija | keypoint AP 65,02 (subconjunto 100 imágenes COCO) | Apache 2.0 | Core ML + Swift; iOS 17+/macOS 14+ |
| LibreYOLO26s-pose (PyTorch FP32, base) | no disponible | 640×640 | keypoint AP 64,63 (mismo subconjunto) | Apache 2.0 | Hugging Face (`.pt`); inference, training y fine-tuning |
| Otras variantes LibreYOLO26 (colección de 30 modelos) | no disponible | no disponible | no disponible | Apache 2.0 (según colección) | Hugging Face (colección iky1e/libreyolo26) |
| Otras familias de estimación de pose (p. ej. YOLOv8-pose, MediaPipe Pose) | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos comparativos con modelos de terceros en la información proporcionada; la comparativa se limita a las dos variantes del propio modelo para las que el autor publica métricas.

## Limitaciones y advertencias

- Modelo de una sola clase (persona) y dominio COCO: no detecta objetos de otras categorías ni puntos clave fuera de los 17 definidos por COCO.
- Las puntuaciones (keypoint AP) se calcularon sobre un subconjunto de 100 imágenes de validación de COCO, no sobre la validación completa, por lo que pueden no ser representativas.
- Las latencias (8,24 ms) son específicas de Apple M4 con 16 GB y de la implementación Swift; en dispositivos más antiguos o con mayor resolución de entrada el rendimiento variará.
- Las dimensiones de entrada están fijas a 640 × 640, lo que obliga a redimensionar las imágenes antes de la inferencia; no se ofrece soporte de entrada dinámica.
- Los pesos convertidos son solo para inferencia; no deben usarse para entrenamiento o ajuste fino, que requiere el modelo PyTorch original.
- Riesgo de alucinación no aplica en el sentido de texto, pero la estimación de puntos clave puede producir posiciones erróneas en oclusiones, posturas atípicas o personas parcialmente visibles, con visibilidad baja que la aplicación debe filtrar.
- No se proporcionan datos sobre sesgos del dataset de entrenamiento ni sobre el idioma/documentación (la model card está en inglés; los metadatos de idioma no están disponibles).
- La licencia Apache 2.0 permite uso comercial con atribución; deben consultarse el archivo LICENSE y NOTICE del repositorio para los créditos exigidos.
- La API Swift retorna coordenadas en píxeles de la imagen original medidas desde la esquina superior izquierda; la aplicación debe gestionar correctamente la orientación de la cámara (EXIF) antes de mapear resultados.
- El modelo se distribuye sin garantías del autor de la conversión ni del proyecto upstream.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/iky1e/LibreYOLO26s-pose
- Modelo base PyTorch: https://huggingface.co/LibreYOLO/LibreYOLO26s-pose
- Colección con los 30 modelos: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
- Paquete Swift LibreYOLO26: https://github.com/kylehowells/LibreYOLO26-Swift
- Aplicaciones de ejemplo: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Protocolo y resultados completos de benchmarks: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Repositorio upstream LibreYOLO26: https://github.com/LibreYOLO/libreyolo26/tree/47873d71d1b95d3c06532a5bb1ac725984bb1e7c
