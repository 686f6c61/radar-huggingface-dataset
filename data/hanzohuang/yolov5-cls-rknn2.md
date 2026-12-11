# HanzoHuang/YOLOv5-Cls-RKNN2

## Resumen

YOLOv5-Cls-RKNN2 es un paquete de artefactos precompilados del modelo YOLOv5 en su variante de clasificación de imágenes, convertidos al formato RKNN2 para su ejecución sobre NPU de Rockchip (RK3576 y RK3588). Lo publica el usuario HanzoHuang en Hugging Face como parte de una colección más amplia de exportaciones Ultralytics para Rockchip, y no constituye un modelo entrenado desde cero, sino una distribución de pesos oficiales de YOLOv5 v7.0 recompilados con RKNN Toolkit2.

El problema que resuelve es la brecha entre los pesos de referencia de Ultralytics (PyTorch/ONNX) y el despliegue real en placas embebidas con acelerador NPU Rockchip: el repositorio entrega binarios `.rknn` ya compilados, junto con metadatos y manifiesto de hashes, para variantes n, s y m en FP16 e INT8 y para ambos chips. Esto ahorra al integrador el ciclo de conversión, calibración y validación en placa.

Por su naturaleza, es relevante para quienes despliegan clasificación de imágenes en dispositivos de borde con RK3576 o RK3588, no para entrenamiento ni para inferencia en GPU convencional. El repositorio ocupa 1,2 GB y no registra descargas ni likes en el momento de la consulta. La información disponible no detalla arquitectura interna más allá de la referencia a YOLOv5 v7.0, ni parámetros, ni contexto, ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv5 v7.0, variante de clasificación (CNN), compilada a RKNN2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 e INT8 (calibración INT8 con lista COCO128) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes) |
| Licencia | other, `upstream-terms-by-artifact`; incluye GPL-3.0 de la release original |
| Formato de pesos | RKNN2 (`.rknn`), con ONNX intermedio en el proceso de conversión |

## Arquitectura y entrenamiento

Se trata de una red convolucional de la familia YOLOv5 en su tarea de clasificación, según los pesos de la release v7.0 de Ultralytics. El repositorio no aporta detalles sobre el dataset de entrenamiento original, el número de tokens (no aplica) ni el proceso de ajuste; esa información reside en la documentación de Ultralytics. La innovación técnica del artefacto no está en el modelo, sino en el pipeline de conversión: exportación a ONNX y compilación con RKNN Toolkit2 para las NPU de RK3576 y RK3588.

Los builds se organizan por versión de toolkit (`models/v2.3.2` y `models/v2.5.0`), tarea, variante, chip y precisión. La versión 2.3.2 incluye clasificación, detección y segmentación; la 2.5.0 solo detección y segmentación. La calibración INT8 emplea la lista COCO128 incluida en `source/calibration.json`. El manifiesto `manifest.json` registra los hashes de salida y el recibo de conversión documenta el grafo fuente y el compilador empleado.

## Capacidades

- Clasificación de imágenes en dispositivos con NPU Rockchip RK3576 y RK3588.
- Variantes de tamaño n, s y m en FP16 e INT8 para ambos chips.
- Ejecución acelerada por NPU mediante el runtime RKNN2.
- Conversión reproducible: scripts en `source/convert-extended.py` con soporte para checkout de YOLOv5 v7.0.
- Verificación de integridad mediante hashes en el manifiesto.
- No incluye generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Clasificación en cámaras IP con RK3588: desplegar la variante INT8 m para etiquetar fotogramas en tiempo real en el propio dispositivo, evitando enviar vídeo a la nube.
- Inspección visual en línea de producción con RK3576: usar la variante s FP16 para clasificar piezas por categoría en una placa de bajo consumo integrada en la maquinaria.
- Puerta de acceso con reconocimiento de escena: la variante n INT8 permite clasificar imágenes capturadas por una cámara frontal en un dispositivo alimentado por batería.
- Preprocesado en pipelines de robótica: filtrar imágenes por clase antes de pasarlas a un detector o segmentador del mismo zoo, reduciendo carga computacional.
- Prototipado rápido en placas Rockchip: al estar precompilado, el integrador puede validar latencia y precisión en la placa objetivo sin montar el toolchain de conversión.
- Clasificación de documentos o productos en terminales de punto de venta con RK3588: usar la variante m FP16 para tareas de categorización con requisitos moderados de precisión.
- Evaluación comparativa de precisión FP16 frente a INT8: el par de artefactos por variante permite medir la pérdida de exactitud de la cuantización en el hardware final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU integrada en SoC Rockchip RK3576 y RK3588; no está pensado para GPU de escritorio ni para CPU convencional.
- VRAM: no aplica; el consumo es de memoria del sistema compartida con la NPU, cuyo valor no se detalla en la información disponible.
- GPU recomendadas: no aplica. Para inferencia en GPU habría que usar los pesos originales de YOLOv5 v7.0 de Ultralytics.
- Cabe en hardware de borde: sí, en placas con RK3576 o RK3588; no en GPU de consumo, al no ser un formato ejecutable por CUDA.
- Despliegue: runtime RKNN2 de Rockchip; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que son herramientas para modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Formato | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv5-Cls-RKNN2 (este) | Clasificación | RKNN2 | RK3576, RK3588 | other / GPL-3.0 upstream | Hugging Face |
| YOLOv5 v7.0 (Ultralytics) | Clasificación, detección, segmentación | PyTorch, ONNX | GPU, CPU | GPL-3.0 | GitHub, releases |
| Exportaciones Ultralytics RKNN (colección HanzoHuang) | Detección y segmentación | RKNN2 | RK3576, RK3588 | other | Hugging Face |

La comparación con modelos de lenguaje no procede por tratarse de una red de visión. Frente a los pesos originales de Ultralytics, este repositorio añade la compilación para NPU Rockchip y la calibración INT8, a costa de quedar atado al hardware y al runtime de Rockchip.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Solo ejecutable en NPU Rockchip RK3576 y RK3588 mediante RKNN2; no funciona en CUDA, ROCm ni CPU estándar.
- La licencia es `other` con términos por artefacto (`upstream-terms-by-artifact`) e incluye GPL-3.0 de la release original; conviene revisar `LICENSES.md` antes de un uso comercial.
- La cuantización INT8 puede degradar la precisión respecto a FP16; no se publican métricas de esa pérdida.
- Los builds de la versión 2.3.2 fueron probados en su placa objetivo según el recibo de conversión; no se garantiza el mismo comportamiento en otras revisiones de hardware o firmware.
- No se documentan sesgos ni riesgos de alucinación por no ser un modelo generativo; los sesgos heredados dependen del dataset de entrenamiento original de YOLOv5, no detallado aquí.
- Repositorio sin descargas ni likes registrados: no hay evidencia de uso en producción ni de validación por terceros.
- La información sobre parámetros, latencia y precisión no está disponible en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/HanzoHuang/YOLOv5-Cls-RKNN2
- Colección de exportaciones Ultralytics RKNN: https://huggingface.co/collections/HanzoHuang/ultralytics-rknn-exports-6af1d088ba04ccf2dcbf81c2
- Release YOLOv5 v7.0: https://github.com/ultralytics/yolov5/releases/tag/v7.0
- Código fuente YOLOv5 v7.0: https://github.com/ultralytics/yolov5/tree/v7.0
- Avisos de licencia del repositorio: https://huggingface.co/HanzoHuang/YOLOv5-RKNN2/blob/main/LICENSES.md
