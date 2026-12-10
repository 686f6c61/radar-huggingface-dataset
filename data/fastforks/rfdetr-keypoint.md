# fastforks/rfdetr-keypoint

## Resumen

RF-DETR Keypoint (fastforks) es un modelo de estimación de pose humana basado en la arquitectura RF-DETR de Roboflow. Combina un backbone DINOv2-small con atención ventaneada y un decodificador transformer deformable que predice directamente personas y 17 articulaciones COCO a partir de la imagen completa, sin necesidad de un detector de personas separado, cajas previas ni NMS. El repositorio es una ficha de modelo distribuida por fastforks que no aloja pesos: descarga los pesos originales de Roboflow y los verifica mediante SHA-256.

La relevancia de este modelo radica en su enfoque end-to-end para pose estimation: elimina el pipeline en dos etapas (detector + estimador por recorte) y opera sobre la imagen completa con consultas de keypoints condicionales. Con 40,7 millones de parámetros y licencia Apache-2.0, se posiciona como una alternativa ligera y de código abierto para tareas de análisis de movimiento, seguimiento de personas y aplicaciones de visión por computador en tiempo real.

El modelo acepta entradas de cualquier resolución H x W mayor o igual a 32, rellenadas a múltiplos de 32, y ha sido probado hasta 3000x4000 píxeles con un pico de 0,5 GiB en fp16 sobre una RTX 5060 Ti. La variante publicada es la Keypoint Preview, con salidas de keypoints, puntuaciones de keypoints, cajas y puntuaciones de persona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR con backbone DINOv2-small, atención ventaneada y decodificador transformer deformable |
| Parametros totales | 40,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de cualquier H x W >= 32, múltiplo de 32) |
| Tipos de cuantizacion | fp32, fp16 (soportados en la implementación portable y kernels); no se documentan GGUF ni int8 |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | .pth (PyTorch); exportable a ONNX y TensorRT según la documentación de benchmarks |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RF-DETR (Roboflow Detection Transformer), que combina un backbone DINOv2-small preentrenado con atención ventaneada y un decodificador transformer deformable. A diferencia de los pipelines clásicos de pose estimation en dos etapas, RF-DETR Keypoint predice directamente las personas y sus 17 articulaciones COCO desde la imagen completa mediante consultas de keypoints condicionales. La confianza de persona incorpora la fusión de incertidumbre de localización del modelo original, mientras que la confianza de articulación se basa en la capacidad de encontrar el keypoint (findability). No requiere detector de personas, cajas ni NMS.

El backbone DINOv2-small procede del preentrenamiento en LVD-142M, el conjunto de imágenes web curado por el equipo de DINOv2 (no publicado). El modelo se ha entrenado con COCO 2017 (anotaciones de instancia del split de entrenamiento) para keypoints de persona. La procedencia completa del entrenamiento intermedio no está declarada por el autor. La implementación de fastforks verifica la paridad con el código original: en CPU y float32 la diferencia máxima absoluta es menor o igual a 0,0001; en GPU y float16 la diferencia media es menor o igual a 0,12 y el p99 menor o igual a 0,32 en los keypoints de salida.

## Capacidades

- Estimación de pose humana end-to-end: predice 17 articulaciones COCO (keypoints) con puntuaciones de confianza para cada persona directamente desde la imagen completa.
- Detección de personas integrada: genera cajas delimitadoras y puntuaciones de persona sin necesidad de un detector externo.
- Sin NMS ni cajas previas: el decodificador transformer produce las predicciones directamente, simplificando el pipeline de inferencia.
- Entrada de resolución variable: acepta cualquier imagen H x W mayor o igual a 32, rellenada a múltiplos de 32, con pruebas documentadas hasta 3000x4000 píxeles.
- Backends de inferencia: portable (PyTorch) y kernels (kernels optimizados), con soporte de fp32 y fp16.
- Exportación: compatible con torch.compile, ONNX y TensorRT (fp16), con tiempos de red de 4,28 ms en TensorRT sobre recortes de persona.
- Sin capacidades de texto, tool calling, agentes ni multilingüismo: es un modelo exclusivamente de visión por computador.

## Casos de uso

- Análisis de movimiento deportivo: el modelo estima las 17 articulaciones COCO sobre la imagen completa sin detector previo, lo que permite analizar la postura de atletas en vídeo o secuencias de imágenes con un pipeline simplificado y latencias de 8,98 ms por frame en el backend kernels.
- Seguridad y monitorización de espacios: detección de personas y sus poses en imágenes de vigilancia de alta resolución (hasta 3000x4000) para identificar caídas, aglomeraciones o posturas anómalas, aprovechando que no requiere NMS ni cajas previas.
- Rehabilitación y fisioterapia: seguimiento de ejercicios y evaluación de rangos de movimiento mediante la comparación de keypoints entre frames, con la ventaja de que el modelo funciona con imágenes de cualquier resolución y mantiene la paridad numérica con el código original.
- Animación y captura de movimiento: extracción de esqueletos 2D para rigging o motion capture de bajo coste, usando la salida de keypoints con puntuaciones de confianza para filtrar articulaciones ocluidas.
- Robótica e interacción humano-robot: percepción de la pose de personas en entornos controlados para tareas de seguimiento o evitación de colisiones, con despliegue en GPU de consumo (RTX 5060 Ti) y un pico de memoria de 176 MiB en el backend portable.
- Investigación en visión por computador: modelo de referencia Apache-2.0 con paridad verificada frente al código original, útil para reproducir experimentos de pose estimation end-to-end y para comparar estrategias de decodificación y fusión de confianza.
- Análisis de vídeo a gran escala: con 8,98 ms por frame en kernels y 4,28 ms en TensorRT sobre recortes de persona, el modelo permite procesar flujos de vídeo en tiempo real en hardware de gama media.

## Benchmarks y rendimiento

### Precisión (COCO val2017, OKS AP)

| Variante | Dataset | original fp32 | original fp16 | portable | portable fp32 | kernels |
|---|---|---|---|---|---|---|
| rf-detr-keypoint-preview | COCO val2017, predicted people, keypoint AP | 71,8 | 71,8 | 71,8 | no disponible | 71,8 |
| rf-detr-keypoint-preview | COCO val2017, every 10th image, predicted people, keypoint AP | 72,7 | 72,9 | 72,9 | 72,7 | 72,8 |

### Velocidad y memoria (pose sintética, 1080x1920, RTX 5060 Ti 16 GB)

| Modelo | original fp32 (ms) | original (ms) | portable (ms) | kernels (ms) | Aceleración kernels vs original | Aceleración kernels vs portable | Memoria pico portable (MiB alloc/reserved) | Memoria pico kernels (MiB alloc/reserved) |
|---|---|---|---|---|---|---|---|---|
| rf-detr-keypoint-preview | 29,4 | 19,3 | 17,2 | 8,98 | 2,1x | 1,9x | 176 / 202 | 176 / 224 |

### torch.compile y TensorRT

| Modelo | Entrada | portable | compile | TensorRT (fp16) | kernels | Compilación (s) | Construcción ONNX + engine (s) | Memoria pico TensorRT (MiB alloc/reserved) |
|---|---|---|---|---|---|---|---|---|
| rf-detr-keypoint-preview | 1080x1920 | 17,2 ms | 7,82 ms | 4,28 ms (red sobre recortes de persona) | 8,98 ms | no disponible | 67,2 | 264 / 294 |

### Arranque y primera llamada

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| rf-detr-keypoint-preview | 1,49 | 2,66 | 2,70 | 0,08 | 0,39 | 0,38 |

## Requisitos de hardware

- VRAM estimada para inferencia: 176 MiB de memoria pico asignada en el backend portable y kernels para una entrada de 1080x1920 en fp16; 264 MiB en TensorRT (incluyendo engine y torch). Para entradas de 3000x4000, el pico es de 0,5 GiB asignados y 0,6 GiB reservados en portable fp16.
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware de referencia de los benchmarks); cualquier GPU NVIDIA con soporte CUDA y al menos 1 GiB de VRAM libre puede ejecutar el modelo en fp16. Para TensorRT se recomienda una GPU con soporte de tensor cores.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 en adelante) gracias a su reducido tamaño de 40,7 M de parámetros y su bajo consumo de memoria.
- Opciones de despliegue: fastforks (backend portable y kernels), PyTorch nativo, torch.compile, ONNX Runtime y TensorRT. No se documenta soporte de llama.cpp, Ollama, vLLM ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput: 8,98 ms por frame en kernels (1080x1920), 7,82 ms con torch.compile y 4,28 ms con TensorRT sobre recortes de persona. La primera llamada tarda 0,38-0,39 s en portable y kernels, y la carga del modelo entre 1,49 y 2,70 s según backend.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Keypoint AP (COCO val2017) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rf-detr-keypoint-preview (fastforks) | 40,7 M | cualquier H x W >= 32, probado hasta 3000x4000 | 71,8 (predicted people) | Apache-2.0 | Pesos en repo.roboflow.com, ficha en Hugging Face |
| RTMPose (MMPose) | no disponible en la información proporcionada | no disponible | no disponible | Apache-2.0 | Disponible en OpenMMLab |
| YOLOv8-pose (Ultralytics) | no disponible en la información proporcionada | no disponible | no disponible | AGPL-3.0 / comercial | Disponible en Ultralytics |
| MediaPipe Pose (Google) | no disponible en la información proporcionada | no disponible | no disponible | Apache-2.0 | Disponible en MediaPipe |

No se han publicado en la información disponible resultados de benchmarks comparativos directos con estos modelos; la comparativa se limita a parámetros, licencia y disponibilidad cuando estos datos están accesibles.

## Limitaciones y advertencias

- Requiere las librerías opcionales transformers y torchvision para su funcionamiento.
- Solo se incluye el checkpoint Keypoint Preview con licencia Apache-2.0; las variantes restringidas de detección RF-DETR Plus no están cubiertas.
- La exportación mediante module() devuelve cajas crudas, logits de clase y predicciones de keypoints; la fusión de confianza y el umbralizado quedan fuera del grafo exportado.
- Float16 y float32 pueden retener personas diferentes cerca del umbral de puntuación; las consultas crudas pueden variar entre precisiones.
- El repositorio no aloja pesos: es una ficha de modelo que descarga los pesos del autor original y los verifica por SHA-256, lo que introduce una dependencia de disponibilidad de los enlaces externos.
- La procedencia completa del entrenamiento intermedio no está declarada por el autor; el backbone DINOv2-small se preentrenó en LVD-142M, un conjunto no publicado.
- Riesgo de alucinación en keypoints ocluidos o fuera de distribución: al ser un modelo de regresión directa, puede predecir articulaciones con confianza alta en personas parcialmente visibles o en poses atípicas.
- Sesgos potenciales derivados de los datos de entrenamiento (COCO 2017) en cuanto a diversidad de cuerpos, poses, iluminación y contextos culturales.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingües.
- La licencia del código original es Apache-2.0, pero la model card advierte de que es un paquete de uso de investigación y recomienda revisar las cadenas de licencia antes de cualquier otro uso.

## Enlaces

- Ficha del modelo en Hugging Face: https://huggingface.co/fastforks/rfdetr-keypoint
- Repositorio de código de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend kernels: https://huggingface.co/fastforks/kernels
- Código original de Roboflow RF-DETR: https://github.com/roboflow/rf-detr (commit 5b22dfc09406)
- Pesos originales (rf-detr-keypoint-preview-xlarge.pth): https://repo.roboflow.com/rfdetr/rf-detr-keypoint-preview-xlarge.pth
- Evidencia de licencia del código original: https://github.com/roboflow/rf-detr/blob/5b22dfc0940697ce1abdfa681a5f7392b3eddbfb/README.md#keypoints
- Documentación de benchmarks de fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Ficha de modelo en formato TOML (hashes SHA-256 completos): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/pose/models/rfdetr_keypoint/card.toml
