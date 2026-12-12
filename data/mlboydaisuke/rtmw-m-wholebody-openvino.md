# mlboydaisuke/RTMW-m-WholeBody-OpenVINO

## Resumen

RTMW-m-WholeBody-OpenVINO es una conversión y empaquetado del modelo RTMW-m-WholeBody (variante "m", es decir, tamaño medio) orientada a la inferencia en hardware Intel mediante OpenVINO. El modelo original es un estimador de pose de cuerpo completo (whole-body keypoint detection) que detecta puntos clave de cuerpo, manos y rostro sobre imágenes. El autor del repositorio, mlboydaisuke, no entrena un modelo nuevo: parte del checkpoint fp16 publicado por litert-community en formato LiteRT/TFLite, lo convierte a ONNX con tf2onnx 1.17.0 (opset 17) y genera un OpenVINO IR con pesos fp32, además de un blob precompilado para la NPU de Intel.

La relevancia de esta ficha es práctica más que algorítmica: documenta el rendimiento real de un detector de pose whole-body en aceleradores Intel (NPU AI Boost, iGPU y CPU) y en GPUs NVIDIA, con mediciones reproducibles de latencia y verificaciones de salida frente a la referencia en CPU. Es un ejemplo útil de despliegue edge para tareas de visión en tiempo real.

El repositorio ocupa 0,4 GB e incluye el ONNX (unos 132 MB), el IR de OpenVINO (XML de 1,4 MB más bin de 131 MB) y el blob de NPU (68 MB). La licencia es Apache 2.0. No se dispone de información sobre idiomas ni sobre datos de entrenamiento del modelo original en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de estimación de pose whole-body; conversión a ONNX/OpenVINO del checkpoint RTMW-m-WholeBody de LiteRT) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp32 (IR de OpenVINO), fp16 (ONNX de origen y blob de NPU); sin cuantización int8 publicada |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), OpenVINO IR (XML + BIN), blob precompilado para Intel NPU |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original RTMW-m-WholeBody más allá de su tarea (detección de keypoints de cuerpo completo) y de que el checkpoint de partida es la variante fp16 publicada por litert-community en formato LiteRT/TFLite. No se especifican el número de parámetros, la composición del dataset de entrenamiento, el número de imágenes ni si hubo fases de ajuste fino específicas. La tarea declarada en el pipeline es keypoint-detection.

La innovación técnica de este repositorio no está en el entrenamiento, sino en el pipeline de conversión y despliegue: conversión TFLite a ONNX con tf2onnx 1.17.0 (opset 17), generación de un IR de OpenVINO con pesos fp32 y compilación de un blob para la NPU de Intel con OpenVINO 2026.4.1 y driver NPU 32.0.100.4841. El autor verifica la equivalencia numérica del ONNX frente al TFLite original (coseno ≥ 0,9999 en todas las salidas) y documenta el rendimiento de cada backend con un protocolo explícito: carga, una ejecución, cinco de calentamiento y mediana de 30 ejecuciones cronometradas, entrada y salida en numpy.

## Capacidades

- Detección de keypoints de cuerpo completo (cuerpo, manos y rostro) sobre imágenes de entrada.
- Inferencia en CPU, iGPU y NPU de Intel mediante OpenVINO, y en GPU NVIDIA mediante ONNX Runtime con CUDA EP.
- Ejecución en NPU de Intel con blob precompilado, sin compilación en tiempo de carga (0,04 s de carga).
- Compatibilidad con ONNX Runtime mediante el execution provider de OpenVINO y con el runtime nativo de OpenVINO.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es un modelo puramente de visión.
- No se documentan modos especiales (thinking, audio, etc.) en la información disponible.

## Casos de uso

- Análisis de movimiento deportivo en tiempo real: el modelo puede estimar la pose whole-body por fotograma a 8,13 ms en la NPU de un Core Ultra 9 386H, lo que permite procesar vídeo a más de 100 fps en local sin GPU dedicada.
- Control por gestos en aplicaciones de escritorio: la detección de keypoints de manos y rostro permite construir interfaces sin contacto; la latencia de 4,18 ms en iGPU Intel es adecuada para respuesta interactiva.
- Telemetría de ergonomía en puestos de trabajo: procesamiento local de vídeo de cámara para estimar postura y detectar malas posiciones, con el modelo ejecutándose en la NPU del portátil y sin enviar imágenes a la nube.
- Realidad aumentada y filtros en tiempo real: los keypoints de rostro y cuerpo permiten anclar elementos gráficos; la ejecución en iGPU a 4,18 ms deja margen para el resto del pipeline de renderizado.
- Preprocesado para animación y captura de movimiento: extracción de esqueletos whole-body por fotograma como entrada a herramientas de retargeting o animación 3D.
- Despliegue en dispositivos móviles y edge con Qualcomm: el mismo ONNX se ha perfilado en NPU Snapdragon X2 Elite (2,15 ms con QNN precompilado) y Galaxy S26 (2,19 ms), lo que lo hace apto para aplicaciones móviles de fitness o captura de pose.
- Automatización de análisis de vídeo en servidores sin GPU: la ejecución en CPU a 15,62 ms por inferencia permite procesar lotes moderados en infraestructura estándar.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de latencia y verificaciones de salida del autor, no benchmarks de precisión (mAP, PCK, etc.) sobre datasets estándar. Se reproducen a continuación.

| Procesador | Runtime | Fichero | Latencia (ms) | Carga (s) | Verificación de salida |
|---|---|---|---|---|---|
| Intel AI Boost NPU | OpenVINO 2026.4.1 | blob de NPU (import_model) | 8,13 | 0,04 | FAIL: NaN en ambas salidas, coseno 0,0000, coincidencia argmax 0/133 |
| Intel AI Boost NPU | ONNX Runtime 1.31.1 + OpenVINO EP 1.8.1 | .onnx | 8,67 | 3,15 | FAIL: NaN en ambas salidas, coseno 0,0000, coincidencia argmax 0/133 |
| Intel Graphics (iGPU) | ONNX Runtime 1.31.1 + OpenVINO EP 1.8.1 | .onnx | 4,18 | 1,32 | FAIL: coincidencia argmax 131/133 |
| RTX 5080 Laptop (95 W) | ONNX Runtime 1.31.1, CUDA EP | copia fp16 del .onnx | 6,18 | 1,21 | FAIL: coincidencia argmax 130/133 |
| RTX 5080 Laptop (95 W) | ONNX Runtime 1.31.1, CUDA EP | .onnx | 7,17 | 1,24 | PASS (coseno ≥ 0,9999) |
| Core Ultra 9 386H CPU | ONNX Runtime 1.31.1, CPU EP | .onnx | 15,62 | 0,48 | Referencia |
| Snapdragon X2 Elite NPU | Qualcomm AI Hub, QNN precompilado | .onnx compilado por AI Hub | 2,15 | 0,34 | No comparado |
| Snapdragon X2 Elite NPU | Qualcomm AI Hub, ONNX Runtime QNN EP | .onnx | 3,04 (3 capas en CPU) | 2,30 | No comparado |
| Galaxy S26 NPU | Qualcomm AI Hub, QNN precompilado | .onnx compilado por AI Hub | 2,19 | 0,20 | No comparado |

El ONNX frente al TFLite original (intérprete LiteRT en CPU) da PASS con coseno ≥ 0,9999 en todas las salidas. No se han publicado resultados de benchmarks de precisión (mAP, PCK) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el ONNX ocupa unos 132 MB y el IR de OpenVINO unos 131 MB en fp32; el blob de NPU ocupa 68 MB. La huella de memoria es pequeña y cabe holgadamente en cualquier acelerador moderno.
- GPU recomendadas: RTX 5080 Laptop (medido a 7,17 ms); cualquier GPU NVIDIA con soporte de CUDA EP de ONNX Runtime debería funcionar, aunque no se aportan mediciones de otras GPU.
- Consumer GPU: sí, cabe en cualquier GPU de consumo actual por tamaño; la latencia medida en una RTX 5080 Laptop es de 7,17 ms con el ONNX fp32.
- Aceleradores Intel: NPU AI Boost (8,13 ms con blob precompilado) e iGPU Intel (4,18 ms), ambas medidas en un Core Ultra 9 386H.
- CPU: 15,62 ms por inferencia en el Core Ultra 9 386H con ONNX Runtime CPU EP.
- Opciones de despliegue: OpenVINO (runtime nativo, versión 2026.4.1), ONNX Runtime 1.31.1 con OpenVINO EP 1.8.1 o CUDA EP, y Qualcomm AI Hub con QNN EP para Snapdragon.
- Advertencia de compatibilidad: el blob de NPU solo es válido para el driver 32.0.100.4841 y OpenVINO 2026.4.1; en otras versiones hay que compilar el IR.
- Throughput estimado: a partir de las latencias, aproximadamente 123 inferencias/s en NPU Intel (8,13 ms), 239/s en iGPU Intel (4,18 ms) y 64/s en CPU (15,62 ms), sin solapamiento.

## Comparativa con modelos similares

No se dispone de información sobre otros modelos comparables en la documentación proporcionada (parámetros, contexto, precisión o licencia de alternativas como RTMPose, MediaPipe Pose o BlazePose). Los datos de esta ficha solo permiten comparar el mismo modelo entre backends, no frente a otros detectores de pose.

| Modelo | Parámetros | Contexto | Precisión publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RTMW-m-WholeBody-OpenVINO | No disponible | No aplica | No disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El blob de NPU falla la verificación de salida en las mediciones del autor: produce NaN en ambas salidas y coincidencia argmax de 0/133 frente a la referencia en CPU. No debe usarse en producción sin validar la salida en el hardware y driver concretos.
- La ejecución en NPU mediante ONNX Runtime con OpenVINO EP también falla la verificación con NaN, con el mismo patrón.
- La iGPU Intel y la RTX 5080 con la copia fp16 del ONNX presentan discrepancias menores (131/133 y 130/133 de coincidencia argmax respectivamente); solo el ONNX fp32 en CUDA EP pasa la verificación con coseno ≥ 0,9999.
- El blob precompilado está atado a OpenVINO 2026.4.1 y al driver NPU 32.0.100.4841; en otro entorno hay que recompilar el IR.
- No se han publicado métricas de precisión del modelo (mAP, PCK) en la información disponible, por lo que no es posible evaluar su calidad de detección a partir de esta ficha.
- No se documentan sesgos, composición del dataset de entrenamiento ni limitaciones idiomáticas o demográficas del modelo original.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base (litert-community/RTMW-m-WholeBody-LiteRT) y de los componentes de terceros.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/RTMW-m-WholeBody-OpenVINO
- Modelo base: https://huggingface.co/litert-community/RTMW-m-WholeBody-LiteRT
- Repositorio de scripts y mediciones: https://github.com/john-rocky/windows-zoo
