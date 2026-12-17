# anguoyang/yolo11n

## Resumen

Este repositorio no contiene un modelo entrenado, sino una receta de documentación reproducible para ejecutar YOLOv11-N (detección de objetos de Ultralytics) en hardware Qualcomm real. El autor, anguoyang, publica los pasos exactos, versiones bloqueadas, ajustes de calibración y trampas encontradas al medir el modelo en el Qualcomm AI Hub Workbench, junto con el archivo `measurements.json` que también vive en su repositorio qcs-bench.

El hallazgo principal es que, sobre el mismo chip (RB3 Gen 2 / QCS6490) y el mismo modelo, la ruta de ejecución marca una diferencia de 27×: la ruta TFLite por defecto tarda 134,7 ms con solo 19 de 343 capas en la NPU, mientras que la ruta QNN precompilada en w8a8 tarda 5,03 ms con las 341 capas en la NPU. La conclusión del autor es que la ruta de runtime es, en la práctica, el rendimiento.

El repositorio no incluye pesos ni código: YOLOv11 es propiedad de Ultralytics bajo AGPL-3.0 y debe obtenerse de las fuentes oficiales enlazadas. Lo aportado por el autor son los datos de medición y la documentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv11-N (detector de objetos de una etapa, familia YOLO de Ultralytics); grafo exportado a ONNX opset 13, entrada 1×3×640×640, salida 1×84×8400 |
| Parametros totales | no disponible (el repositorio no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | w8a8 QDQ (ruta QNN precompilada), w8a16 QDQ (falla en compilación), FP32 (TFLite float y QNN DLC) |
| Idiomas soportados | no aplica / no disponible |
| Licencia | AGPL-3.0 (YOLOv11, Ultralytics); la documentación y los datos de medición son del autor |
| Formato de pesos | ONNX (opset 13) como paso intermedio; TFLite float y QNN precompilado/DLC como artefactos de despliegue. No se distribuyen pesos en el repositorio |

## Arquitectura y entrenamiento

YOLOv11-N es un detector de objetos de una etapa de la familia YOLO desarrollada por Ultralytics. El repositorio no describe la arquitectura interna ni el proceso de entrenamiento del modelo: se limita a documentar la exportación a ONNX (opset 13, entrada 1×3×640×640, salida 1×84×8400) y las distintas rutas de compilación y cuantización hacia hardware Qualcomm mediante `qai-hub-models` 0.66.0.

La innovación técnica documentada no está en el modelo, sino en el flujo de despliegue: exportación a ONNX, cuantización a w8a8 en AI Hub, compilación como QNN precompilado para el RB3 Gen 2 y perfilado por capas para verificar la colocación en NPU. El autor advierte que la calibración de esa primera medición usó 24 muestras sintéticas aleatorias, por lo que la latencia es representativa pero la precisión de detección no se verificó para esa celda; en recetas posteriores (NanoDet, DAMO-YOLO) emplea 23 imágenes reales de COCO val2017.

## Capacidades

- Detección de objetos en imágenes (pipeline `object-detection`), con salida de 84×8400 cajas/clases para entrada 640×640.
- Ejecución en NPU Qualcomm mediante QNN precompilado (w8a8 QDQ) con las 341 capas en NPU.
- Ejecución alternativa en TFLite float (con reparto entre NPU, GPU y CPU según el chip).
- Perfilado por capas para auditar la colocación de operadores en NPU/GPU/CPU.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión multimodal, tool calling, agentes ni capacidades multilingües: es un detector de objetos puro.
- No se documentan modos especiales (thinking, audio, etc.).

## Casos de uso

- Despliegue de detección de objetos en dispositivos edge con Snapdragon: el modelo, cuantizado a w8a8 y compilado como QNN precompilado, alcanza 5,03 ms de latencia estimada en RB3 Gen 2 (QCS6490), adecuado para aplicaciones de visión en tiempo real embebidas.
- Auditoría de rendimiento en producción: leer el perfil por capas permite detectar que la ruta TFLite float deja 324 de 343 capas fuera de la NPU (168 en GPU, 156 en CPU) y tarda 134,7 ms; el flujo documentado permite evitarlo.
- Selección de ruta de compilación para un chip concreto: la receta documenta que en Galaxy S25 (SM8750) el grafo float va íntegro a NPU (2,94 ms), mientras que en QCS6490 cae a CPU; sirve para decidir si merece la pena cuantizar según la generación de Snapdragon.
- Reproducción de benchmarks en Qualcomm AI Hub Workbench: los job IDs (por ejemplo `jprdr9kkg`, `jgk01dnv5`, `jp09wkxnp`) permiten a terceros verificar cada número.
- Integración en pipelines de visión embebida con `qai-hub-models==0.66.0`: el comando `qai-hub-models export yolov11_det --device "Dragonwing RB3 Gen 2 Vision Kit"` automatiza la exportación y compilación.
- Depuración de fallos de compilación QNN: la receta documenta que w8a16 falla con `exit code 14` sin diagnóstico y que el DLC FP32 compila pero falla en dispositivo con `MODEL_GRAPH_ERROR`, útil como referencia para equipos que se encuentren los mismos errores.
- Evaluación bajo condiciones propias: el autor ofrece un enlace de solicitudes de evaluación (forwarddeployedge.com) para medir el modelo en hardware o configuración específicos.

## Benchmarks y rendimiento

Datos medidos en hardware real mediante Qualcomm AI Hub Workbench (latencia = estimación de perfil / mediana; colocación de capas según el detalle de ejecución de cada perfil):

| Dispositivo | Ruta | Resultado | Capas en NPU | Latencia (est / mediana) |
|---|---|---|---|---|
| RB3 Gen 2 (QCS6490) | QNN precompilado, w8a8 QDQ | Correcto | 341 / 341 | 5,03 / 6,03 ms (compile `jprdr9kkg`, profile `jgk01dnv5`) |
| RB3 Gen 2 (QCS6490) | TFLite float | Ejecuta, mayoritariamente fuera de NPU | 19 / 343 (GPU 168, CPU 156) | 134,7 / 160,3 ms (job `jp09wkxnp`) |
| RB3 Gen 2 (QCS6490) | QNN DLC, FP32 | Compila en host, falla en dispositivo | — | compile `jp8rn8oqg`, profile `j56mxv6np`: `QnnModel_composeGraphsFromDlc: MODEL_GRAPH_ERROR` |
| RB3 Gen 2 (QCS6490) | QNN precompilado, w8a16 QDQ | Falla en compilación | — | job `jp1193rnp`: `exit code 14` sin diagnóstico |
| Galaxy S25 (SM8750) | TFLite float | Correcto | 343 / 343 | 2,94 / 2,99 ms (profile `j5q1nwjeg`) |
| Galaxy S25 (SM8750) | QNN precompilado, FP32 | Correcto | 341 / 341 | 2,97 / 3,02 ms (profile `jpexq2q8g`) |

Precisión: el autor cita COCO mAP 39,5 como cifra publicada por Ultralytics y aclara que no la ha vuelto a medir. Qualcomm lista 4,10 ms para este modelo en RB3 Gen 2 con calibración real, coherente con los 5,03 ms obtenidos con calibración sintética.

## Requisitos de hardware

- Hardware objetivo: Qualcomm Dragonwing RB3 Gen 2 Vision Kit (QCS6490) y Samsung Galaxy S25 (SM8750).
- En RB3 Gen 2, la ruta w8a8 QNN precompilada requiere entrada/salida cuantizada; el precompilado FP32 se rechaza.
- En Galaxy S25, tanto TFLite float como QNN precompilado FP32 van íntegros a NPU (343/343 y 341/341 capas respectivamente).
- VRAM/RAM estimada: no disponible.
- GPU recomendadas para escritorio: no disponible (el repositorio se centra en NPU Qualcomm).
- Despliegue: Qualcomm AI Hub Workbench con `qai-hub-models==0.66.0`; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia medida: entre 2,94 ms (Galaxy S25, TFLite float) y 160,3 ms (RB3 Gen 2, TFLite float, mediana). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en RB3 Gen 2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLOv11-N (este repositorio) | Detector de objetos de una etapa | no disponible | no aplica | 5,03 ms (QNN w8a8), 134,7 ms (TFLite float) | AGPL-3.0 | Receta en HF; pesos en Ultralytics y Qualcomm |
| NanoDet | Detector de objetos ligero | no disponible | no aplica | no disponible (citado como receta posterior del autor) | no disponible | no disponible |
| DAMO-YOLO | Detector de objetos | no disponible | no aplica | no disponible (citado como receta posterior del autor) | no disponible | no disponible |

El autor menciona NanoDet y DAMO-YOLO como recetas posteriores con calibración sobre 23 imágenes reales de COCO val2017, pero no publica cifras comparativas de latencia en esta información. No se dispone de datos de otros modelos de detección en el mismo hardware.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni código; hay que obtener YOLOv11 de Ultralytics o de la receta oficial de Qualcomm.
- Licencia AGPL-3.0 de Ultralytics: implica obligaciones copyleft para uso en red y distribución; revisar antes de uso comercial.
- La calibración de la celda w8a8 (5,03 ms) usó 24 muestras sintéticas aleatorias; la precisión de detección no se verificó. Para producción, calibrar con imágenes reales (el autor usa 23 imágenes de COCO val2017).
- La ruta TFLite float en QCS6490 deja la mayoría de capas fuera de la NPU (19/343) sin aviso; hay que leer el perfil por capas o se desplegará la ruta lenta.
- w8a16 QNN precompilado falla con `exit code 14` sin diagnóstico accionable (issue ai-hub-models#364).
- El DLC FP32 de QNN compila pero falla al componer el grafo en dispositivo (`MODEL_GRAPH_ERROR`); compilación correcta no garantiza ejecución.
- El precompilado QNN en RB3 requiere E/S cuantizada; el FP32 se rechaza.
- El rendimiento no es extrapolable entre generaciones de Snapdragon: el mismo grafo float va íntegro a NPU en SM8750 y mayoritariamente a CPU en QCS6490.
- Sesgos, riesgo de alucinación y limitaciones de idioma: no aplican o no están documentados (modelo de visión).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es documentación de terceros, no el modelo oficial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anguoyang/yolo11n
- Bench del autor: https://github.com/anguoyang/qcs-bench
- Ultralytics (YOLOv11): https://github.com/ultralytics/ultralytics
- Receta oficial de Qualcomm: https://github.com/qualcomm/ai-hub-models
- Issue de w8a16: https://github.com/qualcomm/ai-hub-models/issues/364
- Perfil del autor: https://huggingface.co/anguoyang
- Solicitudes de evaluación: https://forwarddeployedge.com/solutions/evaluation/
