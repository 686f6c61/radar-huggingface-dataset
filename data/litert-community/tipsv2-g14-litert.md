# litert-community/TIPSv2-G14-LiteRT

## Resumen

TIPSv2-G14-LiteRT es la conversión a formato LiteRT (TFLite) del codificador de imágenes TIPSv2-g/14 de Google, publicada por la comunidad litert-community. No se trata de un modelo generativo ni multimodal completo: es un encoder visual independiente que produce dos embeddings globales (uno entrenado con pies de foto web y otro con pies sintéticos) y características espaciales por parche. Los codificadores de texto y las cabezas de tarea del modelo original no están incluidos.

El modelo resuelve el problema de extraer representaciones visuales de alta calidad en dispositivos móviles y edge, con variantes optimizadas para NPU de Qualcomm y GPU móvil. Empaqueta el encoder en resoluciones nativas de 224 y 448 píxeles, con pesos en FP32 y en cuantización A16W8 (activaciones INT16, pesos INT8), lo que reduce el tamaño de 4,3 GiB a aproximadamente 1,1 GiB.

Es relevante ahora porque permite ejecutar un vision transformer de escala G/14 (aproximadamente 1.000 millones de parámetros, dimensión oculta 1536) en hardware de consumo con latencias de decenas a cientos de milisegundos, sin depender de servidores. Su licencia Apache 2.0 facilita la integración comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision transformer (ViT) tipo TIPSv2-g/14, encoder de imágenes independiente |
| Parámetros totales | no disponible (variante G/14, dimensión oculta 1536, 256/1024 tokens espaciales) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija: 224×224 o 448×448) |
| Tipos de cuantización | FP32 y A16W8 (activaciones INT16, pesos INT8 simétricos por canal); variante UINT16 para NPU Qualcomm |
| Idiomas soportados | no disponible (encoder visual; los embeddings globales se entrenaron con pies de foto en texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (LiteRT); FP32 y A16W8, con variantes para CPU/GPU y para NPU Qualcomm |

## Arquitectura y entrenamiento

El modelo es un vision transformer de tipo ViT con parches de 14×14 y dimensión oculta de 1536. Produce tres salidas: `cls_token` (embedding global entrenado con pies de foto web), `secondary_cls_token` (embedding global entrenado con pies sintéticos) y `patch_features` (256 tokens espaciales a 224 px o 1024 a 448 px). Las salidas son posteriores a LayerNorm y no están normalizadas L2; la normalización debe aplicarse fuera del modelo. La resolución nativa es 448, y 224 reduce cómputo y memoria.

La conversión a LiteRT elimina sumas redundantes de máscara de atención y transposiciones de valor específicas para Qualcomm. La cuantización A16W8 usa quantización estática post-entrenamiento con TorchAO, con 500 imágenes de calibración por resolución; LayerScale se pliega en los pesos y sesgos FP32 de proyección antes de calibrar. Los pesos de las capas fully connected son INT8 simétricos por canal de salida, con sesgos INT64 y rangos de activación ajustados para acumulación INT32. Los ficheros para NPU Qualcomm usan activaciones UINT16, requieren un compilador/runtime de proveedor compatible y no admiten fallback a CPU.

## Capacidades

- Extracción de características de imagen: genera dos embeddings globales de 1536 dimensiones y características espaciales por parche.
- Búsqueda y recuperación visual: los embeddings globales permiten indexar y comparar imágenes, aunque las aplicaciones texto-imagen zero-shot requieren el codificador de texto original, no incluido.
- Segmentación y tareas densas: los `patch_features` (256 o 1024 tokens) sirven como entrada a cabezas de tarea externas para segmentación, detección o profundidad.
- Ejecución en dispositivo: variantes optimizadas para CPU, GPU móvil (MLDrift OpenCL) y NPU Qualcomm (HTP).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni audio.
- Capacidades multilingües: no aplica directamente; el encoder visual no procesa texto.

## Casos de uso

- Búsqueda visual en aplicaciones móviles: extraer embeddings de 1536 dimensiones en el dispositivo con la variante A16W8 a 224 px (1,1 GiB) y comparar por similitud coseno contra un índice local, sin enviar imágenes a un servidor.
- Moderación de contenido en edge: clasificar imágenes en el propio dispositivo con un clasificador ligero entrenado sobre los embeddings globales, reduciendo latencia y coste de ancho de banda.
- Realidad aumentada y visión por computador en tiempo real: usar los 256 tokens espaciales a 224 px como entrada a cabezas de segmentación o detección en un pipeline de cámara.
- Indexación de catálogos de producto: generar embeddings de inventario por lotes en CPU o GPU móvil para búsqueda por similitud visual en comercio electrónico.
- Preprocesamiento en dispositivos con NPU: desplegar la variante `model_qualcomm.tflite` en teléfonos con Snapdragon para obtener características a 448 px en 342 ms, adecuado para análisis post-captura.
- Investigación en visión: usar el encoder como extractor de características congelado para evaluar transferencia en tareas downstream, con la ventaja de ejecutarse en hardware de consumo.
- Aplicaciones de privacidad: procesar imágenes médicas o personales localmente, ya que el modelo no requiere conexión ni envía datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, ImageNet, etc.) en la información disponible. Sí se publican latencias en dispositivo `SM-S937U` (Android 16, Qualcomm QNN/QAIR):

| Resolución | Fichero | Backend / precisión | Latencia (ms) |
|---|---:|---|---:|
| 224 | fp32/224 | LiteRT GPU (MLDrift OpenCL, FP16) | 198,9 |
| 224 | fp32/224 | Qualcomm NPU (HTP, FP16) | 62,7 |
| 224 | a16w8/224 (Qualcomm) | Qualcomm NPU (HTP, A16W8) | 71,0 |
| 448 | fp32/448 | LiteRT GPU (MLDrift OpenCL, FP16) | 996,8 |
| 448 | fp32/448 | Qualcomm NPU (HTP, FP16) | 470,6 |
| 448 | a16w8/448 (Qualcomm) | Qualcomm NPU (HTP, A16W8) | 342,2 |

En `SM-S937U`, la NPU de Qualcomm es entre 2,1 y 3,2 veces más rápida que la GPU OpenCL con FP16, con un uso de memoria del host de aproximadamente 1,1–2,3 GB frente a 7,8–8,0 GB. A 448 px, A16W8 en NPU (342,2 ms) es 2,9 veces más rápido que FP16 en GPU OpenCL y 1,4 veces más rápido que FP16 en NPU.

## Requisitos de hardware

- VRAM/RAM estimada: FP32 ocupa 4,3 GiB de pesos; A16W8 aproximadamente 1,1 GiB. En NPU, RSS del host de 1,1–2,3 GB; en GPU OpenCL, 7,8–8,0 GB.
- GPU recomendadas: GPU móvil con soporte OpenCL (MLDrift); en escritorio, GPU con suficiente memoria para 4,3 GiB en FP32.
- Consumer GPU: la variante A16W8 (1,1 GiB) cabe en GPUs de consumo con 4 GB o más; la FP32 requiere al menos 6 GB.
- Despliegue: LiteRT (`ai-edge-litert==2.3.0`), con soporte de CPU, GPU OpenCL y NPU Qualcomm HTP. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia: 62,7–996,8 ms según resolución y backend en el dispositivo de referencia; el rendimiento en CPU A16W8 puede ser lento según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| TIPSv2-G14-LiteRT | no disponible (G/14) | 224/448 | TFLite | Apache 2.0 | Optimizado para móvil y NPU |
| google/tipsv2-g14 (original) | no disponible | 448 | PyTorch | no disponible | Modelo fuente completo, con codificadores de texto y cabezas |
| CLIP ViT-L/14 | ~428 M | 224 | PyTorch/ONNX | MIT (variantes) | Multimodal texto-imagen, no optimizado para NPU móvil |

No se dispone de datos de benchmarks comparativos de precisión en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo ni multimodal completo: no incluye codificador de texto ni cabezas de tarea; las aplicaciones texto-imagen requieren el modelo original.
- Las salidas no están normalizadas L2; es necesario aplicar normalización específica de la tarea.
- El preprocesamiento es estricto: RGB, redimensionado bilineal directo al cuadrado, división por 255, sin recorte ni normalización ImageNet.
- La variante A16W8 en CPU puede ser lenta; su uso principal es NPU o GPU.
- Los ficheros para NPU Qualcomm no admiten fallback a CPU y requieren compilador/runtime de proveedor compatible.
- Riesgo de sesgos y alucinaciones: no aplica generación de texto, pero los embeddings heredan sesgos de los datos de entrenamiento (pies de foto web y sintéticos).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `google/tipsv2-g14` puede tener condiciones adicionales no detalladas.
- Solo se publican latencias en un dispositivo concreto (`SM-S937U`); el rendimiento en otros hardware puede variar.

## Enlaces

- [Hugging Face: litert-community/TIPSv2-G14-LiteRT](https://huggingface.co/litert-community/TIPSv2-G14-LiteRT)
- [Modelo base: google/tipsv2-g14](https://huggingface.co/google/tipsv2-g14)
- Ficheros de validación y cuantización: `validation.json` y `quantization.json` en el repositorio
- Script de ejemplo: `run_tipsv2_tflite.py` en el repositorio
- Paper de referencia: arXiv:2604.12012 (citado en los tags)
