# mlboydaisuke/RTMPose-Face-WFLW-OpenVINO

## Resumen

RTMPose-Face-WFLW-OpenVINO es una conversión y empaquetado del modelo de detección de keypoints faciales RTMPose-Face-WFLW, originalmente distribuido en formato LiteRT (TFLite) por litert-community. El autor, mlboydaisuke, lo ha convertido a ONNX (opset 17 mediante tf2onnx 1.17.0), generado un IR de OpenVINO con pesos fp32 y compilado un blob precompilado para la NPU de Intel (Intel AI Boost). El objetivo es permitir la inferencia de detección de puntos clave faciales en hardware Intel (NPU, iGPU y CPU) y en plataformas Snapdragon mediante Qualcomm AI Hub.

El modelo resuelve la tarea de keypoint detection facial: dado un recorte de rostro, predice un conjunto de puntos clave (98 puntos, según se deduce de la comprobación de salida con argmax 0/98). Es relevante para desarrolladores que despliegan pipelines de visión por computador en dispositivos de borde con aceleración NPU, ya que ofrece una ruta de despliegue nativa en OpenVINO y ONNX Runtime con tiempos de inferencia de pocos milisegundos.

La información disponible es fundamentalmente de empaquetado y rendimiento; no se detallan la arquitectura interna, el dataset de entrenamiento ni los resultados de benchmarks de precisión más allá de las comprobaciones de consistencia numérica entre formatos. El repositorio ocupa 0,2 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de detección de keypoints faciales; base RTMPose-Face) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp32 (IR de OpenVINO), fp16 (ONNX original y blob NPU); no se documentan otras |
| Idiomas soportados | no disponible (no aplica a la tarea) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), OpenVINO IR (.xml/.bin), blob precompilado para NPU Intel, TFLite de origen |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna del modelo base RTMPose-Face-WFLW en la documentación disponible. Por el nombre y la tarea, se trata de un modelo de estimación de keypoints faciales basado en la familia RTMPose, pero no se detallan capas, backbone, número de parámetros ni diseño de la cabeza de predicción. Tampoco se especifican los datos de entrenamiento (número de imágenes, composición del dataset WFLW, técnicas de aumento de datos) ni si hubo fases de ajuste fino o destilación.

La innovación técnica documentada es de despliegue: la conversión de TFLite a ONNX con tf2onnx 1.17.0 (opset 17), la generación de un IR de OpenVINO con pesos fp32 y la compilación de un blob para la NPU Intel con OpenVINO 2026.4.1 y driver NPU 32.0.100.4841. Se documenta también la verificación de equivalencia numérica entre el ONNX y el TFLite original (coseno ≥ 0,9999 en todas las salidas). El blob NPU precompilado depende de la versión de OpenVINO y del driver, por lo que puede requerir recompilación del IR en otros entornos.

## Capacidades

- Detección de keypoints faciales: predice puntos clave sobre un recorte de rostro (98 puntos según la comprobación de salida).
- Inferencia en NPU Intel (Intel AI Boost), iGPU Intel, CPU Intel y GPU NVIDIA mediante ONNX Runtime con CUDA EP.
- Inferencia en NPU Snapdragon (X2 Elite y Galaxy S26) mediante Qualcomm AI Hub con QNN.
- Ejecución con OpenVINO (importación de blob precompilado o compilación del IR) y con ONNX Runtime (CPU EP, OpenVINO EP, CUDA EP).
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo; es un modelo puramente de visión.
- No se documentan modos especiales como thinking, visión general, audio o decodificación especulativa.

## Casos de uso

- Análisis de expresión facial en tiempo real: el modelo predice 98 keypoints faciales con latencias de 2-4 ms en NPU e iGPU, adecuado para aplicaciones de seguimiento de mirada y expresión en videollamadas o avatares.
- Preprocesamiento para reconocimiento facial: los keypoints permiten alinear y normalizar rostros antes de pasarlos a un modelo de identificación, ejecutándose en la NPU del portátil sin cargar la CPU.
- Detección de somnolencia o fatiga en conducción: el modelo puede estimar la apertura de ojos y la posición de la boca a partir de los keypoints, con inferencia en iGPU o NPU de bajo consumo en sistemas embebidos Intel.
- Filtros y efectos en tiempo real: aplicaciones de maquillaje virtual o superposición de gafas usan los keypoints para anclar elementos gráficos al rostro, con latencia inferior a 5 ms en iGPU.
- Telemetría de atención en entornos educativos o de investigación: el modelo permite registrar métricas de orientación facial en grabaciones, ejecutándose en CPU (9 ms por inferencia) para procesamiento por lotes.
- Despliegue en dispositivos Snapdragon: mediante Qualcomm AI Hub, el mismo ONNX se ejecuta en la NPU de un Galaxy S26 en 1,39 ms, útil para aplicaciones móviles de análisis facial.
- Validación de pipelines de conversión: el repositorio sirve como referencia para verificar la equivalencia numérica entre TFLite, ONNX y OpenVINO IR en tareas de keypoint detection.

## Benchmarks y rendimiento

Los datos disponibles son de latencia y verificación de salida, no de precisión sobre el dataset WFLW (no se publican métricas como NME ni precisión de keypoints).

| Procesador | Runtime | Archivo | ms | Carga (s) | Verificación de salida |
|---|---|---|---|---|---|
| Intel AI Boost NPU | OpenVINO 2026.4.1 | blob NPU (import_model) | 2,99 | 0,02 | FAIL: NaN en salidas, cos 0,0000 |
| Intel AI Boost NPU | ONNX Runtime 1.31.1 + OpenVINO EP 1.8.1 | .onnx | 3,39 | 1,88 | FAIL: NaN en salidas, cos 0,0000 |
| Intel Graphics (iGPU) | ONNX Runtime 1.31.1 + OpenVINO EP 1.8.1 | .onnx | 2,20 | 1,05 | PASS (cos ≥ 0,9999) |
| RTX 5080 Laptop (95 W) | ONNX Runtime 1.31.1, CUDA EP | copia fp16 del .onnx | 3,94 | 1,14 | FAIL: acuerdo argmax 95/98 |
| RTX 5080 Laptop (95 W) | ONNX Runtime 1.31.1, CUDA EP | .onnx | 4,47 | 1,15 | PASS (cos ≥ 0,9999) |
| Core Ultra 9 386H CPU | ONNX Runtime 1.31.1, CPU EP | .onnx | 9,02 | 0,16 | referencia |
| Snapdragon X2 Elite NPU | Qualcomm AI Hub, QNN precompilado | .onnx | 1,44 | 0,33 | no comparado |
| Snapdragon X2 Elite NPU | Qualcomm AI Hub, ONNX Runtime QNN EP | .onnx | 1,44 | 1,30 | no comparado |
| Galaxy S26 NPU | Qualcomm AI Hub, QNN precompilado | .onnx | 1,39 | 0,18 | no comparado |

Nota: las ejecuciones en NPU Intel producen NaN en las salidas y no superan la verificación de coseno; el autor lo documenta como FAIL. La comparación del ONNX contra el TFLite original en CPU da PASS con coseno ≥ 0,9999.

## Requisitos de hardware

- VRAM estimada: el ONNX pesa 67,1 MB (fp16) y el IR de OpenVINO 66,6 MB (fp32); el blob NPU ocupa 35,3 MB. La huella en memoria es inferior a 100 MB en todos los formatos.
- GPU recomendadas: RTX 5080 Laptop (probado, 4,47 ms con CUDA EP en fp32); cualquier GPU NVIDIA con soporte CUDA puede ejecutar el ONNX. La iGPU Intel rinde 2,20 ms con OpenVINO EP.
- Consumer GPU: sí, cabe holgadamente en cualquier GPU de consumo por su reducido tamaño; también en iGPU Intel y NPU Intel AI Boost.
- Opciones de despliegue: OpenVINO (import_model del blob o compile_model del IR), ONNX Runtime con CPU EP, OpenVINO EP o CUDA EP, y Qualcomm AI Hub con QNN EP para Snapdragon.
- Latencia y throughput: 2,99 ms en NPU Intel (aunque con salidas NaN), 2,20 ms en iGPU Intel, 4,47 ms en RTX 5080 Laptop, 9,02 ms en CPU Core Ultra 9 386H, 1,39-1,44 ms en NPU Snapdragon. No se documenta throughput por segundo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base litert-community/RTMPose-Face-WFLW-LiteRT es el origen directo, en formato TFLite; este repositorio es una conversión del mismo. No se han publicado comparativas con otras implementaciones de RTMPose-Face ni con modelos alternativos de keypoint detection facial.

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| RTMPose-Face-WFLW-OpenVINO | no disponible | no aplica | Apache 2.0 | ONNX, OpenVINO IR, blob NPU | Hugging Face |
| litert-community/RTMPose-Face-WFLW-LiteRT | no disponible | no aplica | no disponible | TFLite | Hugging Face |
| Otros modelos de keypoint detection | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La inferencia en NPU Intel produce NaN en las salidas y falla la verificación de coseno (cos 0,0000) tanto con el blob precompilado como con ONNX Runtime + OpenVINO EP; no es apta para producción en ese backend sin resolver el problema.
- La copia fp16 del ONNX en CUDA EP falla la verificación de argmax (95/98), por lo que se recomienda usar el ONNX en fp32 para GPU NVIDIA.
- El blob NPU está compilado para OpenVINO 2026.4.1 y driver NPU 32.0.100.4841; en otras versiones puede ser rechazado y requerir recompilación del IR.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de idioma (no aplica a un modelo de visión), pero tampoco se documenta el rendimiento de precisión sobre WFLW, por lo que no se puede evaluar su exactitud real.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base LiteRT no especifica licencia en la información disponible; conviene verificar la cadena de licencias antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en noviembre de 2026; no hay evidencia de uso en producción ni validación por terceros.
- No se proporcionan instrucciones completas de preprocesamiento (normalización, tamaño de entrada) más allá de que la entrada es float32 con las formas que imprime el modelo compilado.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/RTMPose-Face-WFLW-OpenVINO
- Modelo base LiteRT: https://huggingface.co/litert-community/RTMPose-Face-WFLW-LiteRT/tree/064ec3a623667ef50e3963d4721390b4e6f237f3
- Repositorio de scripts y resultados: https://github.com/john-rocky/windows-zoo
- Qualcomm AI Hub: no disponible (no se proporciona URL directa)
