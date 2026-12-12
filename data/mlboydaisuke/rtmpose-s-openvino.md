# mlboydaisuke/RTMPose-s-OpenVINO

## Resumen

RTMPose-s-OpenVINO es una conversión del modelo de estimación de puntos clave RTMPose-s, originalmente publicado en formato LiteRT (TensorFlow Lite) por la comunidad litert-community, a formatos compatibles con el ecosistema Intel: ONNX (opset 17, generado con tf2onnx 1.17.0), OpenVINO IR con pesos fp32 y un blob precompilado para la NPU integrada de Intel. El autor de la conversión es el usuario de Hugging Face mlboydaisuke, y el trabajo se enmarca en el repositorio windows-zoo, que recoge mediciones de velocidad y verificación de salidas para 52 grafos de LiteRT-Models en distintos aceleradores.

El modelo resuelve la detección de keypoints (esqueletos humanos) en imágenes, con una arquitectura ligera de la familia RTMPose en su variante "s" (small). Su relevancia práctica está en que permite ejecutar esta tarea sobre la NPU Intel AI Boost presente en procesadores Core Ultra, con latencias del orden de 0,89 ms por inferencia en un Core Ultra 9 386H, lo que lo hace adecuado para pipelines de visión en tiempo real en portátiles y dispositivos de borde sin GPU dedicada.

El repositorio es pequeño (0,1 GB) e incluye los pesos ONNX, el IR de OpenVINO y el blob de NPU. Conviene señalar desde el principio que la verificación de salidas del blob de NPU frente a la referencia en CPU no alcanza los umbrales de tolerancia declarados por el autor (coseno 0,9367 frente a un mínimo de 0,99), un dato relevante para cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RTMPose-s (estimación de puntos clave, top-down; arquitectura exacta no detallada en la información disponible) |
| Parametros totales | no disponible (pesos fp16: 22.197.006 bytes en ONNX; IR bin: 21.870.864 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp16 (ONNX de origen), fp32 (IR de OpenVINO), blob precompilado para NPU Intel |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), OpenVINO IR (.xml + .bin), blob de NPU Intel |
| Modelo base | litert-community/RTMPose-s-LiteRT (relación: quantized) |
| Pipeline | keypoint-detection |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de identificarlo como RTMPose-s, la variante pequeña de la familia RTMPose para estimación de puntos clave. Se trata de un modelo de visión orientado a la detección de keypoints, no de un modelo de lenguaje, por lo que no dispone de ventana de contexto ni de capacidades generativas. El modelo de origen es la conversión a LiteRT publicada por litert-community, y esta ficha cubre únicamente la reconversión a formatos Intel.

El proceso de conversión documentado es el siguiente: se parte de `rtmpose_s_fp16` del repositorio LiteRT, se convierte a ONNX con tf2onnx 1.17.0 en opset 17, se genera el IR de OpenVINO con pesos fp32 y se compila un blob para la NPU Intel con OpenVINO 2026.4.1 y el driver de NPU 32.0.100.4841 (NPU_DRIVER_VERSION 1004841, NPU_COMPILER_VERSION 524292). No se documentan datos de entrenamiento, número de tokens ni procesos de ajuste (RLHF/DPO), ya que no aplican a este tipo de modelo. La verificación de fidelidad del ONNX frente al `.tflite` original con el intérprete LiteRT en CPU da un PASS con coseno ≥ 0,9999 en todas las salidas.

## Capacidades

- Detección de puntos clave (keypoints) sobre imágenes, típicamente para estimación de pose humana.
- Ejecución en NPU Intel AI Boost, GPU integrada Intel, CPU Intel y GPU NVIDIA mediante los distintos execution providers.
- Inferencia de baja latencia: 0,89 ms por ejecución en NPU de Core Ultra 9 386H (blob precompilado, entrada y salida numpy).
- Soporte de dos formatos de despliegue: OpenVINO nativo (IR o blob) y ONNX Runtime con el execution provider de OpenVINO.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multilingües, al no ser un modelo de lenguaje.
- No se documentan modos especiales (thinking, visión general, audio) más allá de la tarea de keypoint detection.

## Casos de uso

- Análisis de pose en tiempo real en portátiles con Core Ultra: el blob de NPU permite inferencias de 0,89 ms, adecuado para procesar vídeo a alta frecuencia de fotogramas sin cargar la CPU ni la GPU dedicada.
- Aplicaciones de fitness y rehabilitación: estimación de articulaciones a partir de webcam para corregir posturas, aprovechando la baja latencia en NPU y la privacidad de ejecución local.
- Videoconferencia y avatares: seguimiento de keypoints faciales o corporales para animar avatares o aplicar efectos, con el modelo ejecutándose en la iGPU (0,66 ms) o NPU.
- Control por gestos en interfaces: detección de puntos de manos o cuerpo para interacción sin contacto en quioscos o sistemas embebidos con procesadores Intel.
- Análisis deportivo automatizado: extracción de esqueletos por fotograma en secuencias de vídeo para métricas de movimiento, ejecutando el modelo en el borde (edge) sin enviar vídeo a la nube.
- Robótica y sistemas de borde: integración en pipelines de percepción sobre CPU/NPU de bajo consumo donde no hay GPU disponible, usando el IR de OpenVINO o el blob precompilado.
- Preprocesado en pipelines de visión más amplios: el modelo puede actuar como etapa de keypoint detection dentro de un sistema mayor de análisis de imagen, con la ventaja de su reducido tamaño (22 MB en ONNX).

## Benchmarks y rendimiento

Los datos disponibles son mediciones de latencia y verificación de salidas del autor, no benchmarks estándar de precisión (MMLU, HumanEval, etc., no aplican). Se presentan a continuación las mediciones de velocidad y la comprobación de salida frente a la referencia en CPU (ONNX Runtime CPU EP), con PASS si coseno ≥ 0,99, sin NaN/Inf y acuerdo top-1 ≥ 0,99.

| Procesador | Runtime | Archivo | ms | Carga (s) | Verificación de salida |
|---|---|---|---|---|---|
| Intel AI Boost NPU | OpenVINO 2026.4.1 | blob (`import_model`) | 0,89 | 0,01 | FAIL: cos 0,9367 (output_0), 0,9374 (output_1); acuerdo argmax 15/17 y 10/17 |
| Intel AI Boost NPU | ONNX Runtime 1.31.1 + OpenVINO EP 1.8.1 | `.onnx` | 1,17 | 0,95 | FAIL: mismos valores que el blob |
| Intel Graphics (iGPU) | ONNX Runtime 1.31.1 + OpenVINO EP 1.8.1 | `.onnx` | 0,66 | 0,45 | PASS (cos ≥ 0,9999) |
| RTX 5080 Laptop (95 W) | ONNX Runtime 1.31.1, CUDA EP | copia fp16 del `.onnx` | 2,72 | 1,26 | FAIL: acuerdo argmax 16/17 y 15/17 |
| RTX 5080 Laptop (95 W) | ONNX Runtime 1.31.1, CUDA EP | `.onnx` | 2,94 | 1,16 | FAIL: acuerdo argmax 16/17 (output_1) |
| Core Ultra 9 386H CPU | ONNX Runtime 1.31.1, CPU EP | `.onnx` | 3,23 | 0,07 | referencia |
| Snapdragon X2 Elite NPU | Qualcomm AI Hub, QNN ONNX precompilado | `.onnx` | 0,44 | 0,44 | no comparado |
| Snapdragon X2 Elite NPU | Qualcomm AI Hub, ONNX Runtime QNN EP | `.onnx` | 0,42 | 0,79 | no comparado |
| Galaxy S26 NPU | Qualcomm AI Hub, QNN ONNX precompilado | `.onnx` | 0,36 | 0,15 | no comparado |

Mediciones realizadas en un MSI Stealth 16 AI+ (Core Ultra 9 386H, RTX 5080 Laptop a 95 W, Windows 11 build 26200.9711, con corriente), entre el 6 y el 7 de noviembre de 2026. Cada fila es un proceso independiente: carga, una ejecución, 5 de calentamiento y mediana de 30 ejecuciones cronometradas (2 de calentamiento y 10 cronometradas cuando la primera ejecución supera los 3 s). El ONNX frente al `.tflite` original da PASS con coseno ≥ 0,9999 en todas las salidas.

## Requisitos de hardware

- VRAM/espacio: el ONNX ocupa 22,2 MB; el IR de OpenVINO, 645 KB (.xml) más 21,9 MB (.bin); el blob de NPU, 11,9 MB. El modelo cabe holgadamente en cualquier GPU de consumo y en memoria integrada.
- NPU Intel: requiere OpenVINO 2026.4.1 y driver de NPU 32.0.100.4841 para importar el blob precompilado; si `import_model` rechaza el blob en otra versión de driver u OpenVINO, debe compilarse el IR en la máquina destino.
- GPU integrada Intel: funciona con ONNX Runtime 1.31.1 y el EP de OpenVINO 1.8.1, con la mejor latencia medida (0,66 ms) y verificación PASS.
- GPU dedicada: RTX 5080 Laptop a 95 W con CUDA EP da 2,72-2,94 ms, más lento que la iGPU en este caso por el reducido tamaño del modelo.
- CPU: Core Ultra 9 386H con CPU EP de ONNX Runtime, 3,23 ms.
- Despliegue: OpenVINO (Python, `openvino==2026.4.1`), ONNX Runtime con EP de OpenVINO (`onnxruntime==1.31.1`, `onnxruntime-ep-openvino==1.8.1`), ONNX Runtime con CUDA EP, y Qualcomm AI Hub para NPU Snapdragon.
- Latencia y throughput: 0,89 ms por ejecución en NPU Intel (blob) y 0,66 ms en iGPU; no se documenta throughput agregado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de precisión ni de comparativas con otros modelos de keypoint detection en la información proporcionada. La comparación más directa disponible es entre los formatos y aceleradores del propio modelo, recogida en la tabla de benchmarks. Como referencia de categoría, el modelo base litert-community/RTMPose-s-LiteRT es la alternativa en formato TensorFlow Lite, con verificación PASS frente al ONNX (coseno ≥ 0,9999) y ejecutable con el intérprete LiteRT en CPU. Para el resto de alternativas de la familia RTMPose (otras variantes de tamaño) no se han publicado datos en la información disponible.

## Limitaciones y advertencias

- La verificación de salidas del blob de NPU y del ONNX en NPU Intel no alcanza el umbral declarado por el autor: coseno 0,9367 frente a un mínimo de 0,99, con acuerdo de argmax de 15/17 y 10/17 en las dos salidas. Esto indica divergencia numérica respecto a la referencia en CPU y desaconseja su uso en producción sin una validación adicional específica de la tarea.
- El blob precompilado está ligado a OpenVINO 2026.4.1 y al driver de NPU 32.0.100.4841; en otras versiones puede fallar `import_model` y es necesario recompilar el IR.
- Las ejecuciones en RTX 5080 con CUDA EP también dan FAIL en la verificación (acuerdo de argmax 16/17 y 15/17), por lo que la fp16 en CUDA no es fiable para esta tarea sin ajuste.
- La iGPU Intel es el único acelerador con verificación PASS (cos ≥ 0,9999) además de la CPU de referencia.
- No hay información sobre sesgos del modelo, composición del dataset de entrenamiento ni evaluación de precisión en dominios concretos (pose humana, manos, cara).
- El modelo es de visión y no soporta texto, contexto largo ni capacidades multilingües; no debe evaluarse con criterios de modelos de lenguaje.
- Licencia Apache 2.0: permite uso comercial y modificación, pero debe conservarse el aviso de licencia y la atribución correspondiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad sobre estas conversiones.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/RTMPose-s-OpenVINO
- Modelo base: https://huggingface.co/litert-community/RTMPose-s-LiteRT
- Repositorio de mediciones y scripts: https://github.com/john-rocky/windows-zoo
- Qualcomm AI Hub (mediciones Snapdragon): https://aihub.qualcomm.com/
