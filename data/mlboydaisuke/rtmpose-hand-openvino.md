# mlboydaisuke/RTMPose-Hand-OpenVINO

## Resumen

RTMPose-Hand-OpenVINO es una conversión y empaquetado del modelo RTMPose-Hand, originalmente distribuido en formato LiteRT (TensorFlow Lite) por la comunidad litert-community, a los formatos ONNX y OpenVINO IR, junto con un blob precompilado para la NPU de Intel. Lo publica el usuario mlboydaisuke y su objetivo es facilitar la inferencia de estimación de puntos clave de manos (21 keypoints) en hardware Intel (NPU, iGPU y CPU) con latencias muy bajas.

El modelo resuelve la tarea de detección de puntos clave de mano (keypoint detection), una etapa habitual en pipelines de seguimiento de manos, reconocimiento de gestos, control por gestos e interacción persona-ordenador. Al estar empaquetado como ONNX (opset 17) y OpenVINO IR con pesos fp32, permite desplegarlo con OpenVINO, ONNX Runtime y el Execution Provider de OpenVINO, además de ofrecer un blob compilado para la NPU Intel AI Boost.

La relevancia actual reside en la aceleración en NPUs de consumo: según la model card, el blob precompilado se ejecuta en 1,77 ms por inferencia en la NPU de un Core Ultra 9 386H, y el modelo ONNX alcanza 1,58 ms en la iGPU Intel. El repositorio ocupa 0,2 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RTMPose (estimación de pose/keypoints, CNN); pesos fp16 convertidos a ONNX opset 17 y OpenVINO IR fp32 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp16 (ONNX de origen), fp32 (OpenVINO IR), blob precompilado para NPU Intel |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (.onnx), OpenVINO IR (.xml + .bin), blob NPU (.blob) |
| Tamano del repositorio | 0,2 GB |
| Entrada | imagen preprocesada (típicamente 256 × 256, float32) |
| Salida | mapas de puntuación por keypoint (eje x y eje y); 21 keypoints de mano |
| Hardware objetivo | NPU Intel AI Boost, iGPU Intel, CPU Intel, GPU NVIDIA (CUDA EP), NPU Qualcomm (QNN) |

## Arquitectura y entrenamiento

El modelo subyacente es RTMPose-Hand, un modelo de estimación de pose de la familia RTMPose orientado a la detección de 21 puntos clave de la mano. La arquitectura es una red convolucional que produce mapas de calor/puntuación por coordenada (un mapa para el eje x y otro para el eje y por keypoint), a partir de los cuales se extrae la posición de cada punto clave. Esta ficha no dispone de detalles sobre el dataset de entrenamiento, el número de tokens (no aplica) ni si hubo ajuste fino específico; esa información corresponde al modelo base litert-community/RTMPose-Hand-LiteRT.

La innovación de este repositorio no está en el entrenamiento, sino en la conversión y el empaquetado: se convierte el archivo `rtmhand_fp16` de LiteRT a ONNX mediante tf2onnx 1.17.0 (opset 17), se genera el IR de OpenVINO con pesos fp32 y se compila un blob para la NPU Intel con OpenVINO 2026.4.1 y el driver NPU 32.0.100.4841. El blob precompilado evita la compilación en tiempo de carga (0,02 s de carga frente a 1,33 s del ONNX compilado al cargar la sesión). El autor verifica la equivalencia numérica frente al `.tflite` original con coseno ≥ 0,9999 en todas las salidas.

## Capacidades

- Detección de 21 puntos clave de una mano a partir de una imagen de entrada.
- Inferencia de baja latencia en NPU Intel (1,77 ms con el blob precompilado).
- Ejecución en iGPU Intel (1,58 ms con ONNX Runtime + OpenVINO EP).
- Ejecución en CPU Intel (7,44 ms con ONNX Runtime CPU EP, referencia fp32).
- Ejecución en GPU NVIDIA mediante CUDA EP (4,31 ms en RTX 5080 Laptop a 95 W).
- Ejecución en NPU Qualcomm vía QNN (0,87–0,96 ms en Snapdragon X2 Elite y Galaxy S26, según Qualcomm AI Hub).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de keypoints.

## Casos de uso

- Control por gestos en aplicaciones de escritorio: el modelo extrae los 21 keypoints de la mano en tiempo real sobre la NPU de un portátil Intel, permitiendo mapear gestos a acciones sin cargar la CPU ni la GPU.
- Seguimiento de manos en videoconferencia: integrado en un pipeline de captura de webcam, la latencia de 1,77 ms en NPU permite procesar cada fotograma sin afectar a la codificación de vídeo.
- Realidad aumentada y filtros: la estimación de keypoints alimenta la superposición de elementos gráficos sobre la mano del usuario en aplicaciones móviles o de escritorio.
- Reconocimiento de lengua de signos: los keypoints por fotograma sirven como entrada a un clasificador de secuencias para reconocer signos, aprovechando la baja latencia para mantener la tasa de fotogramas.
- Robótica e interacción humano-máquina: la detección de la pose de la mano permite interpretar gestos de un operador en un entorno industrial o de teleoperación.
- Evaluación de ergonomía y rehabilitación: el modelo puede analizar la posición de la mano en vídeo para medir rangos de movimiento o posturas, desplegado en CPU o iGPU sin hardware especializado.
- Integración en navegador o aplicaciones de borde: al existir versión ONNX y blob NPU, se puede desplegar en equipos con Core Ultra sin GPU dedicada, reduciendo coste y consumo.

## Benchmarks y rendimiento

La model card proporciona tiempos de inferencia medidos (entrada numpy a salida numpy, mediana de 30 ejecuciones) y una comprobación de salida frente a la CPU en fp32. No se publican métricas de precisión (mAP, PCK) en la información disponible.

| Procesador | Runtime | Archivo | ms | Carga (s) | Comprobación de salida |
|---|---|---|---|---|---|
| Intel AI Boost NPU | OpenVINO 2026.4.1 | blob NPU (`import_model`) | 1,77 | 0,02 | FAIL en salidas crudas; keypoints coinciden |
| Intel AI Boost NPU | ONNX Runtime 1.31.1 + OpenVINO EP 1.8.1 | `.onnx` | 1,99 | 1,33 | FAIL en salidas crudas; keypoints coinciden |
| Intel Graphics (iGPU) | ONNX Runtime 1.31.1 + OpenVINO EP 1.8.1 | `.onnx` | 1,58 | 1,05 | PASS (cos ≥ 0,9999) |
| RTX 5080 Laptop (95 W) | ONNX Runtime 1.31.1, CUDA EP | copia fp16 del `.onnx` | 3,52 | 1,16 | FAIL en salidas crudas; keypoints coinciden |
| RTX 5080 Laptop (95 W) | ONNX Runtime 1.31.1, CUDA EP | `.onnx` | 4,31 | 1,15 | PASS (cos ≥ 0,9999) |
| Core Ultra 9 386H CPU | ONNX Runtime 1.31.1, CPU EP | `.onnx` | 7,44 | 0,13 | referencia |
| Snapdragon X2 Elite NPU | Qualcomm AI Hub, QNN precompilado | `.onnx` | 0,96 | 0,59 | no comparado |
| Snapdragon X2 Elite NPU | Qualcomm AI Hub, ONNX Runtime QNN EP | `.onnx` | 0,96 | 1,13 | no comparado |
| Galaxy S26 NPU | Qualcomm AI Hub, QNN precompilado | `.onnx` | 0,87 | 0,20 | no comparado |

Según la model card, las filas marcadas como FAIL en las salidas crudas coinciden con la CPU al leerlas como keypoints: en la comprobación `task-keypoints` de windows-model-zoo, los 21 keypoints quedan dentro de 0,5 px del resultado de la CPU en una entrada de 256 × 256.

## Requisitos de hardware

- NPU Intel: requiere OpenVINO 2026.4.1 y driver NPU 32.0.100.4841 para el blob precompilado; si el driver o la versión difieren, hay que recompilar el IR.
- iGPU Intel: funciona con ONNX Runtime 1.31.1 y el EP de OpenVINO 1.8.1; 1,58 ms por inferencia.
- CPU: cualquier CPU x86 con ONNX Runtime CPU EP; 7,44 ms por inferencia en un Core Ultra 9 386H.
- GPU NVIDIA: CUDA EP de ONNX Runtime; 4,31 ms en una RTX 5080 Laptop limitada a 95 W.
- VRAM: el modelo pesa unos 55 MB en ONNX y 55 MB en IR; cabe holgadamente en cualquier GPU de consumo, incluida una RTX 4090 o una RTX 3060.
- Opciones de despliegue: OpenVINO (Python API), ONNX Runtime con EP de OpenVINO, CUDA EP o QNN EP; también es posible usar el `.onnx` con otros runtimes compatibles con opset 17.
- Throughput: no se publica una cifra de imágenes por segundo; a partir de la latencia de 1,77 ms en NPU se puede estimar un orden de cientos de inferencias por segundo, pero es una estimación, no un dato medido.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| RTMPose-Hand-OpenVINO (este) | RTMPose-Hand convertido | imagen 256 × 256 | Apache 2.0 | ONNX, OpenVINO IR, blob NPU | Optimizado para NPU/iGPU Intel; 1,77 ms en NPU |
| litert-community/RTMPose-Hand-LiteRT | RTMPose-Hand original | imagen 256 × 256 | Apache 2.0 | LiteRT (.tflite) | Modelo base; orientado a LiteRT/Android |
| MediaPipe Hands | Detección de manos de Google | imagen | Apache 2.0 | TFLite, soluciones | Incluye detección de palma y landmarks; ecosistema más amplio |
| RTMPose (cuerpo completo) | RTMPose para pose corporal | imagen | Apache 2.0 | ONNX, otros | Detecta keypoints corporales, no específicos de mano |

No se dispone de datos de precisión comparables (mAP, PCK) en la información proporcionada para establecer una comparación cuantitativa de calidad entre estos modelos.

## Limitaciones y advertencias

- El blob NPU está compilado para una versión concreta de OpenVINO (2026.4.1) y un driver NPU concreto (32.0.100.4841); en otras versiones `import_model` puede rechazarlo y habrá que compilar el IR.
- Las salidas crudas del modelo en NPU y en la copia fp16 para CUDA no coinciden exactamente con la CPU (acuerdo de argmax 16/21 y 20/21 en las salidas); el autor indica que los keypoints sí coinciden, pero conviene validar en el pipeline propio.
- No se publican métricas de precisión (mAP, PCK) ni detalles del dataset de entrenamiento en la información disponible; no se puede evaluar la calidad del modelo solo con esta ficha.
- Es un modelo de un solo dominio (manos); no detecta cuerpos completos, caras ni objetos.
- El rendimiento depende del preprocesado: la entrada debe coincidir con la forma y el tipo que espera el modelo (float32, típicamente 256 × 256).
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir al modelo base litert-community/RTMPose-Hand-LiteRT.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/RTMPose-Hand-OpenVINO
- Modelo base: https://huggingface.co/litert-community/RTMPose-Hand-LiteRT/tree/df8c0805d04910fc7ff02800e43fdda38a415309
- Repositorio de scripts y mediciones: https://github.com/john-rocky/windows-zoo
- Comprobación de keypoints: https://github.com/john-rocky/windows-model-zoo/tree/main/models/rtmhand_fp16
