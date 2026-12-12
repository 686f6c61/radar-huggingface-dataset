# mlboydaisuke/RTMPose-Animal-AP10K-OpenVINO

## Resumen

RTMPose-Animal-AP10K-OpenVINO es una conversión y empaquetado del modelo RTMPose-Animal-AP10K-LiteRT para su ejecución en hardware Intel (NPU, GPU integrada y CPU) mediante OpenVINO y ONNX Runtime. Lo publica el usuario mlboydaisuke y no entrena un modelo nuevo: parte del modelo base de litert-community, lo convierte a ONNX (opset 17, tf2onnx 1.17.0), genera el IR de OpenVINO con pesos fp32 y añade un blob precompilado para la NPU Intel AI Boost.

El modelo resuelve la detección de keypoints (puntos clave) en animales, una tarea de visión por computador empleada en seguimiento de fauna, análisis de comportamiento animal y monitorización en granjas. La relevancia de esta ficha no está en el modelo en sí, sino en la ingeniería de despliegue: ofrece latencias medidas en distintos procesadores y artefactos listos para producción en NPU, algo poco habitual en modelos de keypoint detection.

El repositorio ocupa 0,2 GB e incluye el ONNX de 54,9 MB, el IR de OpenVINO (XML de 0,9 MB más BIN de 54,5 MB) y el blob de NPU de 28,6 MB. La licencia es Apache 2.0. No se dispone de información sobre arquitectura interna, parámetros totales, contexto ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RTMPose (red de estimacion de keypoints; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16 en el modelo base LiteRT; ONNX en fp32; IR de OpenVINO con pesos fp32; blob de NPU precompilado |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), OpenVINO IR (XML + BIN), blob de NPU Intel, TFLite en el modelo base |

## Arquitectura y entrenamiento

No hay información sobre la arquitectura interna de RTMPose en la documentación proporcionada. Se trata de una red de estimación de keypoints para animales entrenada sobre el dataset AP10K, según indica el nombre del modelo. El modelo base es litert-community/RTMPose-Animal-AP10K-LiteRT, del que esta versión es una cuantización/conversión (relación `quantized` declarada en los metadatos).

El proceso de conversión documentado incluye: exportación a ONNX con tf2onnx 1.17.0 y opset 17, generación del IR de OpenVINO con pesos fp32 y compilación de un blob para la NPU Intel AI Boost con OpenVINO 2026.4.1, driver de NPU 32.0.100.4841 (NPU_DRIVER_VERSION 1004841, NPU_COMPILER_VERSION 524292). No se detallan datos de entrenamiento, número de tokens ni técnicas de alineación, al no ser un modelo de lenguaje.

## Capacidades

- Detección de keypoints en animales (puntos clave anatómicos) sobre imágenes, según el pipeline `keypoint-detection`.
- Ejecución en NPU Intel AI Boost, GPU integrada Intel y CPU mediante OpenVINO y ONNX Runtime.
- Ejecución en NPU Qualcomm (Snapdragon X2 Elite, Galaxy S26) mediante ONNX Runtime con el EP QNN, según los perfiles de Qualcomm AI Hub.
- Inferencia de baja latencia: 1,76 ms por ejecución en NPU Intel con el blob precompilado.
- Salidas múltiples (output_0_output, output_1_output) con scores de clase y keypoints; el modelo base produce dos salidas según la comprobación de argmax.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo generativo de texto.

## Casos de uso

- Seguimiento de fauna en vídeo: el modelo detecta keypoints de animales fotograma a fotograma; con 1,76 ms por inferencia en NPU Intel permite procesar vídeo en tiempo real en equipos de bajo consumo.
- Monitorización de ganado en granjas: análisis de postura y cojeras mediante keypoints, desplegado en PCs con Intel Core Ultra sin GPU dedicada, usando la NPU para liberar la CPU.
- Aplicaciones de escritorio en Windows: integración del blob de NPU en herramientas nativas para análisis de imágenes de animales, con carga de 0,03 s y sin compilación en tiempo de ejecución.
- Procesamiento en dispositivos móviles: uso del ONNX con el EP QNN en Snapdragon X2 Elite (0,94 ms) o Galaxy S26 (0,86 ms) para apps de identificación y análisis de animales.
- Investigación en etología computacional: extracción de poses animales en grandes volúmenes de imágenes con la CPU (7,98 ms por ejecución) como referencia de precisión fp32.
- Pipelines de visión en el borde (edge computing): despliegue en iGPU Intel (1,56 ms) para cámaras inteligentes o dispositivos empotrados con verificación de salida PASS (cos ≥ 0,9999).
- Prototipado rápido con ONNX Runtime: uso del ONNX en CUDA EP sobre RTX 5080 Laptop (4,17 ms) para validar resultados antes de pasar a NPU.

## Benchmarks y rendimiento

Los datos disponibles son de latencia y verificación de salida, no de precisión sobre el dataset AP10K.

| Procesador | Runtime | Fichero | ms | Carga (s) | Comprobacion de salida |
|---|---|---|---|---|---|
| Intel AI Boost NPU | OpenVINO 2026.4.1 | blob (`import_model`) | 1,76 | 0,03 | FAIL: argmax 15/17 en ambas salidas |
| Intel AI Boost NPU | ONNX Runtime 1.31.1 + OpenVINO EP 1.8.1 | `.onnx` | 1,95 | 2,90 | FAIL: argmax 15/17 en ambas salidas |
| Intel Graphics (iGPU) | ONNX Runtime 1.31.1 + OpenVINO EP 1.8.1 | `.onnx` | 1,56 | 1,09 | PASS (cos ≥ 0,9999) |
| RTX 5080 Laptop (95 W) | ONNX Runtime 1.31.1, CUDA EP | copia fp16 del `.onnx` | 3,94 | 1,16 | FAIL: argmax 16/17 y 15/17 |
| RTX 5080 Laptop (95 W) | ONNX Runtime 1.31.1, CUDA EP | `.onnx` | 4,17 | 1,15 | PASS (cos ≥ 0,9999) |
| Core Ultra 9 386H CPU | ONNX Runtime 1.31.1, CPU EP | `.onnx` | 7,98 | 0,14 | referencia |
| Snapdragon X2 Elite NPU | Qualcomm AI Hub, QNN ONNX precompilado | `.onnx` | 0,94 | 0,35 | no comparado |
| Snapdragon X2 Elite NPU | Qualcomm AI Hub, ONNX Runtime QNN EP | `.onnx` | 0,94 | 1,04 | no comparado |
| Galaxy S26 NPU | Qualcomm AI Hub, QNN ONNX precompilado | `.onnx` | 0,86 | 0,16 | no comparado |

Mediciones realizadas en un MSI Stealth 16 AI+ (Core Ultra 9 386H, RTX 5080 Laptop a 95 W, Windows 11 build 26200.9711) entre el 6 y el 7 de noviembre de 2026, con mediana de 30 ejecuciones cronometradas tras 5 de calentamiento. El ONNX comparado contra el `.tflite` original da PASS con cos ≥ 0,9999 en todas las salidas. No se han publicado resultados de benchmarks de precisión (AP, PCK, etc.) en la información disponible.

## Requisitos de hardware

- NPU Intel AI Boost: blob precompilado de 28,6 MB, 1,76 ms por ejecución, carga de 0,03 s. Requiere OpenVINO 2026.4.1 y driver de NPU 32.0.100.4841; con otro driver puede fallar `import_model` y hay que compilar el IR.
- GPU integrada Intel: ONNX con OpenVINO EP, 1,56 ms por ejecución, carga de 1,09 s, salida PASS.
- CPU Intel Core Ultra 9 386H: ONNX con CPU EP, 7,98 ms por ejecución, carga de 0,14 s; sirve como referencia fp32.
- GPU dedicada: RTX 5080 Laptop a 95 W con CUDA EP, 4,17 ms en fp32 (PASS) y 3,94 ms en fp16 (FAIL por argmax); no se recomienda fp16 si se exige concordancia de clase.
- NPU Qualcomm: Snapdragon X2 Elite (0,94 ms) y Galaxy S26 (0,86 ms) mediante QNN.
- Cabe en cualquier equipo con CPU moderna: el ONNX ocupa 54,9 MB y el IR 55,4 MB, por lo que no hay requisito de VRAM significativo.
- Opciones de despliegue: OpenVINO (Python), ONNX Runtime con OpenVINO EP o CUDA EP, ONNX Runtime con QNN EP, y el blob de NPU con `core.import_model`.
- Throughput estimado: hasta unas 568 inferencias por segundo en NPU Intel (1,76 ms) y unas 125 en CPU (7,98 ms), en régimen de una sola petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| RTMPose-Animal-AP10K-OpenVINO | no disponible | no aplica | ONNX, IR, blob NPU | Apache 2.0 | Optimizado para NPU Intel; 1,76 ms en NPU |
| litert-community/RTMPose-Animal-AP10K-LiteRT | no disponible | no aplica | TFLite | no disponible | Modelo base; referencia de precision |
| Otros modelos de keypoint detection (p. ej. variantes de RTMPose o YOLO-pose) | no disponible | no aplica | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

No se dispone de información suficiente para comparar precisión con alternativas de la misma categoría.

## Limitaciones y advertencias

- El blob de NPU falla la comprobación de concordancia de argmax (15/17 en ambas salidas) frente a la referencia CPU fp32; puede degradar la clasificación de keypoints en producción.
- La copia fp16 en CUDA EP también falla (16/17 y 15/17); usar fp32 si se requiere fidelidad de salida.
- El blob está compilado para OpenVINO 2026.4.1 y driver de NPU 32.0.100.4841; en otras versiones puede ser necesario recompilar el IR.
- No hay información sobre sesgos, robustez frente a oclusiones, especies cubiertas ni condiciones de iluminación.
- No se han publicado métricas de precisión (AP, PCK) sobre AP10K en esta ficha; no se puede validar la calidad del modelo solo con latencias.
- Las mediciones en Snapdragon y Galaxy S26 provienen de trabajos de perfilado de Qualcomm AI Hub y no se compararon con la salida de referencia.
- Licencia Apache 2.0: permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base LiteRT.
- El repositorio tiene 0 descargas y 0 likes; es un artefacto reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/RTMPose-Animal-AP10K-OpenVINO
- Modelo base: https://huggingface.co/litert-community/RTMPose-Animal-AP10K-LiteRT/tree/1daee634c9db6889268124735374e6a9c1c2fc7b
- Repositorio de scripts y mediciones: https://github.com/john-rocky/windows-zoo
- Metodología de medición (METHOD.md): https://github.com/john-rocky/windows-zoo (ruta METHOD.md)
