# mlboydaisuke/RF-DETR-Nano-OpenVINO

## Resumen

RF-DETR-Nano-OpenVINO es una conversión del modelo de detección de objetos RF-DETR-Nano (originalmente en formato LiteRT/TFLite) a los formatos ONNX y OpenVINO IR, junto con blobs precompilados para la NPU de Intel. Lo publica el usuario mlboydaisuke y su propósito es permitir la inferencia del detector en aceleradores Intel (NPU AI Boost, iGPU y CPU) y en GPUs NVIDIA mediante ONNX Runtime, sin depender del intérprete LiteRT. El paquete se distribuye bajo licencia Apache 2.0 y ocupa aproximadamente 0,3 GB.

El modelo se desdobla en dos grafos que se ejecutan en secuencia: el grafo A (backbone y encoder) procesa una imagen de 384×384 y produce 300 propuestas; un paso en el host conserva las cajas de mayor puntuación; el grafo B (decoder) recibe esas propuestas junto con la memoria del grafo A y devuelve 300 cajas con sus logits de clase. Esta separación permite ejecutar cada etapa en el acelerador más adecuado y reutilizar la memoria intermedia.

La relevancia actual del paquete radica en que ofrece artefactos listos para producción en NPUs de Intel (Core Ultra), un segmento donde escasean los modelos de detección convertidos y verificados numéricamente. El autor documenta latencias medidas en un Core Ultra 9 386H y en una RTX 5080 Laptop, con comprobaciones de equivalencia frente a la salida de referencia en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (transformer detector, DETR con backbone y encoder/decoder separados en dos grafos) |
| Parametros totales | no disponible (pesos en fp16: grafo A ~96,7 MB ONNX, grafo B ~14,2 MB ONNX) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 384×384) |
| Tipos de cuantizacion | fp16 (ONNX e IR); blobs NPU precompilados en fp16; fp32 en los pesos del IR OpenVINO |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), OpenVINO IR (.xml/.bin) y blobs NPU (.blob) |

## Arquitectura y entrenamiento

RF-DETR es un detector de objetos basado en la familia DETR (Detection Transformer), que combina un backbone convolucional con un encoder y un decoder transformer para producir predicciones de cajas y clases sin necesidad de anclas ni de supresión no máxima (NMS) en el pipeline principal. En esta conversión, el modelo se ha dividido en dos subgrafos: el grafo A contiene el backbone y el encoder, y el grafo B el decoder. El paso intermedio en el host filtra las 300 propuestas de mayor puntuación antes de pasarlas al decoder, lo que reduce el coste computacional de la segunda etapa.

La conversión se realizó con tf2onnx 1.17.0 (opset 17) a partir de los ficheros `.tflite` del modelo base `litert-community/RF-DETR-Nano-LiteRT`. El autor documenta un problema en tf2onnx 1.17.0 que descarta el sesgo de cinco capas FULLY_CONNECTED; los ficheros publicados incorporan un parche de una línea (`convert/patch_tf2onnx.py`) y verifican que las salidas coinciden con las del `.tflite` original (coseno ≥ 0,9999). No se dispone de información sobre el dataset de entrenamiento original, el número de tokens (no aplica) ni el proceso de alineación, ya que esta ficha cubre únicamente la conversión, no el modelo base.

## Capacidades

- Detección de objetos en imágenes de 384×384 píxeles, con salida de hasta 300 cajas y logits de clase.
- Ejecución en NPU de Intel (AI Boost), iGPU Intel, CPU Intel y GPUs NVIDIA mediante ONNX Runtime.
- Separación en dos grafos que permite distribuir la carga entre aceleradores y reutilizar la memoria intermedia del encoder.
- Compatibilidad con OpenVINO 2026.4.1 y con el execution provider de OpenVINO en ONNX Runtime 1.31.1.
- Blobs NPU precompilados que eliminan el tiempo de compilación en el arranque (carga en 0,05 s para el grafo A y 0,01 s para el grafo B).
- No incluye capacidades de lenguaje, tool calling, agentes ni procesamiento multimodal más allá de la visión.

## Casos de uso

- Detección de objetos en tiempo real en portátiles con Core Ultra: el grafo A tarda 18,54 ms y el grafo B 14,99 ms en la NPU del Core Ultra 9 386H, lo que permite pipelines de aproximadamente 30 fps sumando ambas etapas.
- Visión artificial en el borde (edge) sin GPU dedicada: al ejecutarse en la NPU integrada, libera la CPU y la iGPU para otras tareas del sistema, útil en aplicaciones de vigilancia o inspección industrial en equipos compactos.
- Preprocesado en aplicaciones de vídeo: la baja latencia del grafo B (3,90 ms en iGPU, 3,44 ms en RTX 5080 con fp16) permite reutilizar la memoria del encoder y decodificar múltiples conjuntos de propuestas en un mismo fotograma.
- Integración en pipelines ONNX Runtime existentes: al publicarse como ONNX con opset 17, puede incorporarse a flujos que ya usan ONNX Runtime con los execution providers de CUDA, OpenVINO o CPU sin cambiar de framework.
- Despliegue en entornos Windows con OpenVINO: el autor documenta el flujo completo con `huggingface_hub` y OpenVINO 2026.4.1, lo que facilita la puesta en marcha en equipos de desarrollo con Windows 11.
- Evaluación comparativa de aceleradores: las tablas de latencia por procesador (NPU, iGPU, RTX, CPU) permiten seleccionar el hardware adecuado para un presupuesto de latencia concreto antes de desplegar.
- Prototipado de detección en investigación: al ser una conversión verificada numéricamente contra el `.tflite` original, sirve como referencia para validar otras conversiones de RF-DETR a OpenVINO.

## Benchmarks y rendimiento

El autor publica latencias medidas en un MSI Stealth 16 AI+ (Core Ultra 9 386H, RTX 5080 Laptop a 95 W, Windows 11 build 26200.9711), con la mediana de 30 ejecuciones temporizadas tras 5 de calentamiento. No se publican métricas de precisión (mAP, COCO) en la información disponible.

Grafo A (backbone y encoder), imagen 384×384:

| Procesador | Runtime | Fichero | ms | Carga (s) | Comprobación |
|---|---|---|---|---|---|
| Intel AI Boost NPU | OpenVINO 2026.4.1 | blob NPU | 18,54 | 0,05 | PASS (cos ≥ 0,9998) |
| Intel AI Boost NPU | ONNX Runtime 1.31.1 + OpenVINO EP | .onnx | 18,80 | 29,67 | PASS (cos ≥ 0,9999) |
| Intel Graphics (iGPU) | ONNX Runtime 1.31.1 + OpenVINO EP | .onnx | 16,10 | 2,04 | PASS (cos ≥ 0,9999) |
| RTX 5080 Laptop (95 W) | ONNX Runtime 1.31.1, CUDA EP | copia fp16 del .onnx | 14,25 | 1,36 | PASS (cos ≥ 0,9999) |
| RTX 5080 Laptop (95 W) | ONNX Runtime 1.31.1, CUDA EP | .onnx | 23,87 | 2,13 | PASS (cos ≥ 0,9999) |
| Core Ultra 9 386H CPU | ONNX Runtime 1.31.1, CPU EP | .onnx | 60,66 | 0,37 | referencia |

Grafo B (decoder):

| Procesador | Runtime | Fichero | ms | Carga (s) | Comprobación |
|---|---|---|---|---|---|
| Intel AI Boost NPU | OpenVINO 2026.4.1 | blob NPU | 14,99 | 0,01 | PASS (cos ≥ 0,9999) |
| Intel AI Boost NPU | ONNX Runtime 1.31.1 + OpenVINO EP | .onnx | 14,54 | 3,92 | PASS (cos ≥ 0,9999) |
| Intel Graphics (iGPU) | ONNX Runtime 1.31.1 + OpenVINO EP | .onnx | 3,90 | 1,01 | PASS (cos ≥ 0,9999) |
| RTX 5080 Laptop (95 W) | ONNX Runtime 1.31.1, CUDA EP | copia fp16 del .onnx | 3,44 | 1,22 | PASS (cos ≥ 0,9999) |
| RTX 5080 Laptop (95 W) | ONNX Runtime 1.31.1, CUDA EP | .onnx | 3,33 | 1,08 | PASS (cos ≥ 0,9999) |
| Core Ultra 9 386H CPU | ONNX Runtime 1.31.1, CPU EP | .onnx | 13,56 | 0,08 | referencia |

## Requisitos de hardware

- NPU Intel AI Boost: requiere OpenVINO 2026.4.1 y el driver Intel NPU 32.0.100.4841 (NPU_DRIVER_VERSION 1004841, NPU_COMPILER_VERSION 524292) para importar los blobs precompilados; con otra versión de driver u OpenVINO hay que recompilar el IR.
- iGPU Intel: ejecutable mediante ONNX Runtime con el execution provider de OpenVINO 1.8.1.
- CPU Intel: referencia de corrección; el grafo A tarda 60,66 ms y el grafo B 13,56 ms en el Core Ultra 9 386H.
- GPU NVIDIA: RTX 5080 Laptop a 95 W con ONNX Runtime 1.31.1 y CUDA EP; la copia fp16 del ONNX mejora el grafo A de 23,87 ms a 14,25 ms.
- VRAM estimada: no disponible en la información proporcionada; el tamaño de los pesos (grafo A ~96,7 MB ONNX, grafo B ~14,2 MB) sugiere un consumo moderado, pero no se documenta.
- Opciones de despliegue: OpenVINO (importación de blobs o compilación del IR), ONNX Runtime con execution providers de OpenVINO, CUDA o CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: los valores por etapa están en la tabla de benchmarks; el autor no publica throughput agregado ni FPS del pipeline completo.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formatos | Licencia | Notas |
|---|---|---|---|---|---|
| RF-DETR-Nano-OpenVINO | no disponible (pesos fp16: ~111 MB total) | 384×384 | ONNX, OpenVINO IR, blob NPU | Apache 2.0 | Conversión verificada contra el .tflite; soporte de NPU Intel |
| litert-community/RF-DETR-Nano-LiteRT (modelo base) | no disponible | 384×384 | .tflite (LiteRT) | Apache 2.0 | Ejecutable con el intérprete LiteRT; sin soporte nativo de NPU Intel |
| RF-DETR (familia original) | no disponible en la información | no disponible | no disponible | no disponible | Modelo de referencia de la familia DETR; esta ficha no cubre sus variantes |

No se dispone de datos de precisión (mAP) ni de comparativas con otros detectores (YOLO, DETR estándar) en la información proporcionada, por lo que la comparación se limita a formatos, licencia y disponibilidad.

## Limitaciones y advertencias

- Los blobs NPU están compilados para OpenVINO 2026.4.1 y el driver Intel NPU 32.0.100.4841; en otras versiones `import_model` puede rechazarlos y hay que recompilar el IR.
- La conversión con tf2onnx 1.17.0 descarta el sesgo de cinco capas FULLY_CONNECTED; los ficheros publicados incluyen el parche, pero cualquier reconversión debe aplicarlo para no degradar la salida.
- No se publican métricas de precisión (mAP, COCO) en la información disponible; solo se verifica la equivalencia numérica con el `.tflite` original (coseno ≥ 0,99), no la calidad de detección.
- No hay filas de rendimiento para Snapdragon: Qualcomm AI Hub midió los ficheros antes del parche de sesgo y sus números no son representativos.
- El modelo es un detector de objetos de visión; no procesa lenguaje, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- No se documentan sesgos del modelo base ni restricciones de uso comercial más allá de la licencia Apache 2.0, que permite uso comercial con atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad fuera de las pruebas del autor.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/RF-DETR-Nano-OpenVINO
- Modelo base: https://huggingface.co/litert-community/RF-DETR-Nano-LiteRT
- Repositorio con scripts y tablas: https://github.com/john-rocky/windows-zoo
- Revisión concreta del modelo base referenciada: https://huggingface.co/litert-community/RF-DETR-Nano-LiteRT/tree/de052d53117ab26ccae6718713628ab6fe1683c5
