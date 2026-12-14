# metrika-labs/FaceDetector-small

## Resumen

FaceDetector-small es un modelo de detección de rostros desarrollado por metrika-labs, diseñado para inferencia en tiempo real sobre flujos de vídeo, aplicaciones móviles y sistemas de seguimiento multi-stream. Forma parte de una familia de cuatro detectores (Large, Medium, Small y Tiny) que cubren distintos compromisos entre precisión y latencia, y se distribuye bajo licencia Apache 2.0. El modelo emplea la arquitectura YuNet-N, una red convolucional ligera orientada a detección de caras con múltiples escalas de salida (strides 8, 16 y 32) y sin dependencia de frameworks pesados.

La relevancia de este modelo radica en su formato de despliegue: se publica en ONNX (compatible con `cv2.FaceDetectorYN` de OpenCV), en TFLite con cuantización int8 para dispositivos edge, y en C++ para su integración en la librería `libfacedetection`. Con una latencia declarada de 0,57 ms y un mAP50-95 del 62,2 %, está pensado para escenarios donde el coste computacional y la tasa de fotogramas son críticos, más que para la máxima precisión en casos difíciles.

No se trata de un modelo de lenguaje ni de un transformer generativo: es un detector de objetos especializado en rostros, por lo que las secciones de esta ficha adaptan los apartados habituales (parametros, contexto, benchmarks de NLP) a las métricas propias de visión por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YuNet-N (red convolucional ligera para detección de rostros) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | int8 (TFLite); ONNX en precisión original |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, TFLite (int8), C++ (fuentes para libfacedetection) |
| Pipeline | object-detection |
| Resolución de entrada | 640 × 640 (en el ejemplo TFLite) |
| Umbral de score | configurable vía `config.json` (0.5 en el ejemplo) |
| Umbral NMS | configurable vía `config.json` (0.45 en el ejemplo) |
| Strides de detección | 8, 16, 32 |
| Tamaño del repo | 0.0 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YuNet, una red convolucional de tipo single-stage con detección multi-escala. Las salidas se organizan en tres niveles (strides 8, 16 y 32), cada uno con ramas separadas para clasificación, objectness y regresión de cajas, que se combinan posteriormente mediante NMS. La variante "N" corresponde a la configuración más ligera de la familia YuNet, orientada a minimizar el coste de cómputo en lugar de maximizar la precisión en rostros pequeños u ocluidos.

No se dispone de información sobre el dataset de entrenamiento, el número de imágenes utilizadas, la composición demográfica del conjunto de datos ni si se aplicaron técnicas de aumento de datos específicas. Tampoco se documenta si hubo destilación desde el modelo Large (SCRFD-10G) hacia esta variante. La model card únicamente proporciona las métricas de evaluación (mAP50-95 y AP50) y la latencia, sin detallar el protocolo de medición ni el hardware empleado para obtener los 0,57 ms declarados.

## Capacidades

- Detección de rostros en imágenes y flujos de vídeo en tiempo real.
- Salida de cajas delimitadoras con coordenadas y puntuación de confianza.
- Detección multi-escala gracias a los tres niveles de stride (8, 16, 32), lo que permite localizar rostros de distintos tamaños en una misma imagen.
- Inferencia en CPU y dispositivos edge mediante el modelo TFLite cuantizado a int8.
- Integración directa con OpenCV a través de `cv2.FaceDetectorYN`.
- Integración en C++ mediante `libfacedetection` de ShiqiYu.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo generativo.
- No incluye detección de landmarks faciales más allá de lo que expone la salida del detector (el ejemplo ONNX extrae el índice 14 de la fila de detección, asociado a la puntuación).

## Casos de uso

- **Videovigilancia en tiempo real**: el modelo procesa fotogramas a 0,57 ms de latencia, lo que permite mantener tasas de refresco altas en múltiples cámaras simultáneas sobre una sola GPU o CPU de gama media.
- **Aplicaciones móviles con procesamiento on-device**: la versión TFLite int8 está pensada para ejecutarse en smartphones sin conexión, habilitando funciones como desenfoque de fondo, encuadre automático o filtros que requieren localizar rostros en cada fotograma.
- **Sistemas de seguimiento multi-persona**: al detectar rostros de forma rápida y con cajas razonablemente precisas (AP50 del 90,1 %), puede alimentar un tracker (por ejemplo, SORT o ByteTrack) para mantener identidades a lo largo de un vídeo.
- **Preprocesado para reconocimiento facial**: las cajas generadas sirven para recortar rostros antes de pasarlos a un modelo de embeddings; el modelo Medium de la misma familia sería más adecuado si se prioriza la precisión del recorte, pero Small es suficiente para escenas con rostros grandes y bien iluminados.
- **Análisis de aforo y métricas de audiencia**: conteo de personas en retail, museos o eventos mediante detección de caras en streams de cámara, con la ventaja de no requerir hardware especializado.
- **Control de acceso y presencia en dispositivos empotrados**: integración en cámaras IP o sistemas de domótica que ejecutan el modelo TFLite en un SoC de bajo consumo para detectar si hay una persona frente a la cámara antes de activar funciones más costosas.
- **Pipelines de vídeo en C++**: gracias a la integración con `libfacedetection`, puede embeberse en aplicaciones nativas de escritorio o sistemas embebidos con CMake, sin dependencias de Python.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card para la familia FaceDetector:

| Modelo | Arquitectura | mAP50-95 | AP50 | Latencia |
|---|---|---|---|---|
| FaceDetector Large (closed) | SCRFD-10G | 78,2 % | 92,7 % | 2,50 ms |
| FaceDetector Medium | SCRFD-1G | 72,6 % | 91,5 % | 1,03 ms |
| **FaceDetector Small** | **YuNet-N** | **62,2 %** | **90,1 %** | **0,57 ms** |
| FaceDetector Tiny | YuNet-S | 56,4 % | 87,6 % | 0,46 ms |

No se especifica el hardware, la resolución de entrada ni el dataset de evaluación empleados para obtener estas cifras. No se han publicado resultados comparativos con otros detectores de rostros de referencia (RetinaFace, SCRFD, MTCNN) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible. Al ser un modelo convolucional ligero, su huella de memoria es mínima (del orden de decenas de MB en int8), pero no se publica una cifra exacta.
- **GPU recomendadas**: no disponible. El modelo está optimizado para CPU y edge; cualquier GPU consumer (RTX 3060 o superior) sería sobredimensionada para su coste computacional.
- **Consumer GPU**: sí, cabe holgadamente en cualquier GPU consumer e incluso en iGPU; el modelo está pensado para ejecutarse en CPU.
- **Opciones de despliegue**: OpenCV (`cv2.FaceDetectorYN`), TFLite Runtime / `ai-edge-litert`, C++ con `libfacedetection` y CMake. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- **Latencia y throughput**: 0,57 ms declarados por inferencia (hardware no especificado). Con esa cifra, el throughput teórico superaría los 1.700 FPS en el hardware de referencia, aunque en la práctica el coste de preprocesado y NMS reducirá la cifra.

## Comparativa con modelos similares

| Modelo | Arquitectura | mAP50-95 | AP50 | Latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FaceDetector Small | YuNet-N | 62,2 % | 90,1 % | 0,57 ms | Apache 2.0 | Hugging Face (ONNX, TFLite, C++) |
| FaceDetector Tiny | YuNet-S | 56,4 % | 87,6 % | 0,46 ms | Apache 2.0 | Hugging Face |
| FaceDetector Medium | SCRFD-1G | 72,6 % | 91,5 % | 1,03 ms | Apache 2.0 | Hugging Face |
| FaceDetector Large | SCRFD-10G | 78,2 % | 92,7 % | 2,50 ms | no disponible (closed) | no disponible |

La comparación más directa es con el resto de la familia FaceDetector. Frente a alternativas externas como RetinaFace o MTCNN no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- **Precisión limitada en casos difíciles**: con un mAP50-95 del 62,2 %, el modelo está por debajo de las variantes Medium y Large, especialmente en rostros pequeños, lejanos, con oclusiones o en ángulos extremos. Para esos escenarios conviene usar FaceDetector Medium o Large.
- **Riesgo de sesgo demográfico**: no se documenta la composición del dataset de entrenamiento ni se publican métricas desagregadas por género, edad o tono de piel, por lo que no es posible evaluar sesgos de equidad.
- **Alucinaciones**: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos en imágenes con patrones que se parezcan a rostros; el umbral de score es configurable para mitigarlo.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se conserve el aviso de licencia y se indique si se han realizado cambios. No se documentan restricciones adicionales.
- **Caveat para producción**: el modelo Large aparece marcado como `closed` en la tabla comparativa, lo que sugiere que no todos los miembros de la familia están disponibles abiertamente; verificar la licencia y disponibilidad de cada variante antes de integrarla.
- **Dependencia de OpenCV**: la ruta ONNX asume `cv2.FaceDetectorYN`, lo que limita la portabilidad a entornos sin OpenCV; la ruta TFLite requiere implementar manualmente el decodificado de cajas y el NMS, como muestra el ejemplo de la model card.
- **Sin información sobre el protocolo de benchmark**: no se especifica hardware, resolución ni dataset de evaluación, por lo que las cifras de latencia y precisión deben tomarse como orientativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metrika-labs/FaceDetector-small
- Colección FaceDetector: https://huggingface.co/collections/metrika-labs/face-detector
- Repositorio GitHub: https://github.com/metrika-labs/FaceDetector
- FaceDetector Medium: https://huggingface.co/metrika-labs/FaceDetector-medium
- FaceDetector Tiny: https://huggingface.co/metrika-labs/FaceDetector-tiny
- Librería C++ `libfacedetection`: https://github.com/ShiqiYu/libfacedetection
