# diarizeapp/rvm-mobilenetv3-onnx-qnn

## Resumen

El modelo `diarizeapp/rvm-mobilenetv3-onnx-qnn` es una compilación precompilada de Robust Video Matting (RVM) con backbone MobileNetV3, exportada a ONNX y optimizada para el backend QNN (Qualcomm Neural Network) sobre el acelerador Hexagon HTP de los SoC Snapdragon X Elite. Lo mantiene la organización `diarizeapp` para su uso interno en la herramienta `diarize`, con resolución automática de modelos según el hardware disponible. El modelo base es `PeterL1n/RobustVideoMatting`.

La tarea es image-to-image (matting de vídeo, es decir, separación de primer plano y fondo con canal alfa de alta calidad), y se distribuye en tres variantes precompiladas con buckets de resolución fija: 288x512 (proxy 16:9 horizontal), 512x288 (proxy 9:16 vertical) y 512x512 (proxy 1:1 cuadrado). Cada bucket incluye un grafo ONNX con contexto EPContext y un binario `*_qnn.bin` asociado.

La relevancia de esta ficha es acotada: no se trata de un modelo de lenguaje ni de un modelo generativo generalista, sino de un artefacto de despliegue específico para hardware Qualcomm. Su interés radica en la compilación AOT (ahead-of-time) para el HTP, que evita la compilación en tiempo de ejecución y reduce la latencia en inferencia sobre Snapdragon X Elite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Robust Video Matting (RVM) con backbone MobileNetV3, exportado a ONNX y compilado para QNN EPContext |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (el repo distribuye grafos compilados para QNN, sin detallar precisión) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX con EPContext (`*_qnn_ctx.onnx`) + binarios `*_qnn.bin` |

## Arquitectura y entrenamiento

El modelo base es Robust Video Matting, una red de matting de vídeo con backbone MobileNetV3 y un módulo recurrente que propaga información temporal entre fotogramas para estabilizar el canal alfa. La variante MobileNetV3 es la versión ligera de RVM, pensada para inferencia en tiempo real en hardware modesto. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, número de tokens (no aplica) ni procesos de RLHF/DPO.

La innovación de este artefacto concreto es la compilación AOT para el Qualcomm Hexagon HTP mediante `QNNExecutionProvider`. Se ofrecen tres buckets de resolución fija (288x512, 512x288, 512x512) en lugar de un grafo de forma dinámica, lo que permite al HTP ejecutar el grafo sin recompilación en tiempo de ejecución. Cada bucket incluye su propio binario de contexto QNN. No se detalla en la model card si la compilación usa cuantización de 8 bits, 16 bits u otra precisión.

## Capacidades

- Matting de vídeo image-to-image: separación de primer plano y fondo con canal alfa por fotograma.
- Propagación temporal recurrente entre fotogramas (característica del RVM base).
- Tres resoluciones de entrada precompiladas: 288x512, 512x288 y 512x512.
- Ejecución acelerada en el Hexagon HTP de Snapdragon X Elite mediante QNN EPContext.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No se documentan capacidades de visión general (detección, segmentación semántica, OCR); la tarea es exclusivamente matting.

## Casos de uso

- Sustitución de fondo en videollamadas en tiempo real: el bucket 512x288 (9:16) o 288x512 (16:9) permite procesar fotogramas de webcam con baja latencia sobre Snapdragon X Elite, usando el HTP en lugar de CPU/GPU.
- Edición de vídeo en portátiles ARM: integración en pipelines de postproducción que necesiten extraer alfa por fotograma con propagación temporal, aprovechando la compilación AOT para evitar recompilación en cada arranque.
- Generación de máscaras para composición en streaming: el bucket 512x512 sirve para contenido cuadrado (redes sociales) con recorte de primer plano.
- Preprocesado para modelos generativos de vídeo: generar alfa de alta calidad como entrada para sustitución de fondo o reiluminación en pipelines de difusión.
- Herramientas de accesibilidad: eliminación de fondo en tiempo real para videollamadas o grabaciones en dispositivos Snapdragon X Elite sin depender de la nube.
- Automatización de producción audiovisual: procesado por lotes de clips con resolución fija conocida de antemano, beneficiándose de los buckets precompilados para minimizar el overhead de inicialización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de calidad de matting (MSE, MAD, IoU), latencia ni throughput sobre Snapdragon X Elite.

## Requisitos de hardware

- Hardware objetivo: SoC Snapdragon X Elite con acelerador Hexagon HTP y soporte de QNNExecutionProvider (ONNX Runtime con backend QNN).
- VRAM/RAM estimada: no disponible.
- GPU recomendadas: no aplica; el artefacto está compilado específicamente para HTP Qualcomm, no para GPU NVIDIA/AMD.
- ¿Cabe en GPU de consumo? No aplica: los grafos EPContext están ligados al backend QNN y al hardware Snapdragon X Elite; no son portables a CUDA ni a Metal.
- Opciones de despliegue: ONNX Runtime con QNNExecutionProvider sobre Snapdragon X Elite. Para el modelo base sin compilar, ONNX Runtime estándar o PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Resoluciones | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| diarizeapp/rvm-mobilenetv3-onnx-qnn | MobileNetV3 | 288x512, 512x288, 512x512 (fijas) | ONNX EPContext QNN | GPL-3.0 | Snapdragon X Elite (HTP) |
| PeterL1n/RobustVideoMatting (base) | MobileNetV3 / ResNet50 | dinámicas | PyTorch / ONNX | GPL-3.0 | CPU / GPU genérica |
| Alternativas de matting ligeras (p. ej. BackgroundMattingV2) | ResNet / MobileNet | dinámicas | PyTorch | según variante | GPU genérica |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso comercial en productos propietarios requiere cumplir las obligaciones de copyleft; revisar implicaciones antes de integrar en software cerrado.
- Artefacto ligado al hardware: los grafos EPContext QNN solo funcionan sobre Snapdragon X Elite con el backend QNN adecuado; no son portables a otras plataformas.
- Resoluciones fijas: solo se ofrecen tres buckets; entradas de otras proporciones requieren redimensionado previo, lo que puede degradar la calidad del alfa.
- Sin datos de cuantización ni precisión: no se puede evaluar la pérdida de calidad frente al modelo base en FP32.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad de matting ni de latencia.
- Repo de 0.0 GB y 0 descargas: el artefacto parece recién publicado y sin validación comunitaria; verificar la integridad de los binarios `*_qnn.bin` antes de usarlos en producción.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero el matting puede producir artefactos en bordes, pelo fino o movimiento rápido, especialmente con buckets de baja resolución.
- Sin información sobre sesgos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/diarizeapp/rvm-mobilenetv3-onnx-qnn
- Modelo base: https://huggingface.co/PeterL1n/RobustVideoMatting
- Organización mantenedora: https://huggingface.co/diarizeapp
