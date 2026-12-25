# litert-community/RF-DETR-Seg-Nano-LiteRT

## Resumen

RF-DETR-Seg-Nano-LiteRT es la conversión a LiteRT (el formato de ejecución on-device de Google, antes conocido como TensorFlow Lite) del modelo de segmentación de instancias RF-DETR-Seg Nano de Roboflow. Lo publica la comunidad litert-community y está pensado para ejecutar segmentación de instancias completamente en el dispositivo, sin fallback a CPU ni a ONNX, usando el delegado GPU de LiteRT (ML Drift) en móviles.

El modelo original pertenece a la familia DETR: combina un backbone DINOv2-S/12 con un decodificador de atención deformable y una cabeza de máscaras de estilo ConvNeXt. Cuenta con 33,6 millones de parámetros y una ventana de entrada fija de 312×312 píxeles. Sobre COCO alcanza un AP50 de segmentación de 63,0, según la model card.

Su relevancia radica en que la conversión no es directa: el modelo original resulta incompatible con el delegado GPU (operaciones como `grid_sample` deformable, selección de queries en dos etapas con `TOPK`/`GATHER` y atenciones SDPA en matmuls batcheados de rango 3). La versión LiteRT se ha reescrito operación por operación y se ha dividido en dos grafos con un pequeño paso en host entre ambos, lo que permite latencias de decenas de milisegundos en smartphones de gama alta y en Raspberry Pi 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer DETR: backbone DINOv2-S/12 + decodificador con atención deformable + cabeza de máscaras estilo ConvNeXt |
| Parametros totales | 33,6 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión con entrada fija de 312×312 píxeles) |
| Tipos de cuantizacion | FP16 (grafos LiteRT `rfdetrseg_graphA_fp16.tflite` y `rfdetrseg_graphB_fp16.tflite`); constantes auxiliares en FP32 |
| Idiomas soportados | No disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite / LiteRT (.tflite) con constantes binarias auxiliares (.bin) |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema de RF-DETR-Seg de Roboflow (versión rf-detr 1.9.3): un backbone DINOv2-S/12 extrae características de la imagen de entrada [1, 3, 312, 312]; un codificador con atención deformable procesa esas características; y un decodificador basado en queries (100 queries) predice cajas, logits de clase (91 clases, formato COCO) y máscaras de 78×78 píxeles. La cabeza de máscaras tiene inspiración ConvNeXt. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens o píxeles vistos, ni sobre si se aplicó RLHF/DPO (irrelevante en un modelo de visión).

La aportación técnica de esta ficha es la conversión a LiteRT: se usó litert-torch y se reescribió el grafo operación por operación, dividiéndolo en dos grafos GPU (Graph A: backbone + codificador + cabezas de propuestas, 47,0 MB; Graph B: decodificador + cabezas de cajas/clase + cabeza de máscaras, 14,8 MB) con un paso de host intermedio que realiza la división de la memoria por dos, la combinación de la rejilla de propuestas, un top-100 y una reparametrización. Además, tres constantes grandes (embedding cls+pos, pos-embed de parches y embedding de queries del decodificador) se alimentan como entradas del grafo desde ficheros `.bin` en lugar de estar incrustadas, porque el delegado GPU de ML Drift ejecuta incorrectamente las cadenas que consumen constantes grandes incrustadas (no es un problema de precisión: FP32 y FP16 devuelven los mismos valores erróneos).

## Capacidades

- Segmentación de instancias de imagen: genera máscaras por instancia (hasta 100) con cajas y etiquetas de clase.
- Detección de objetos: salida de cajas en formato cxcywh normalizado [0, 1] y 91 clases del espacio COCO.
- Inferencia 100 % on-device: ejecución completa en el delegado GPU de LiteRT en móviles, GPU/WebGPU en navegador y CPU con XNNPACK en dispositivos como Raspberry Pi 5.
- Ejecución en dos grafos con paso intermedio en host: permite controlar el proceso de selección de queries (top-100, reparametrización) fuera del grafo GPU.
- Soporte de cuantización FP16 en ambos grafos, con constantes auxiliares en FP32.
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingüismo: es un modelo puramente de visión.

## Casos de uso

- Segmentación de objetos en aplicaciones móviles nativas en tiempo real: el modelo puede ejecutarse íntegramente en la GPU del teléfono (22-35 ms p50 en Galaxy S26 con LiteRT 2.2.0) para casos como apps de edición fotográfica que recortan sujetos individualmente sin enviar imágenes a la nube.
- Automatización de procesos industriales en dispositivos de borde: en Raspberry Pi 5 con CPU/XNNPACK el modelo corre en 325-695 ms p50, suficiente para inspección visual de piezas en líneas de bajo coste o como segunda etapa de control de calidad.
- Aplicaciones web de segmentación en el navegador mediante LiteRT.js y WebGPU: con 16,7-24,9 ms p50 en un M4 Max, es viable ofrecer segmentación interactiva de imágenes o vídeo de baja resolución a través del navegador sin backend.
- Realidad aumentada y captura de escena en dispositivos móviles: los 100 queries del modelo y las máscaras por instancia permiten superponer etiquetas y efectos sobre objetos identificados con latencias de decenas de milisegundos.
- Procesado de imagen offline en wearables o cámaras con GPU limitada: el reparto en dos grafos y el uso de constantes en ficheros `.bin` permiten ajustar la memoria y evitar el fallback a CPU en hardware con delegados GPU no estándar.
- Prototipado rápido de pipelines de segmentación: los ficheros `.tflite` se pueden probar en Python con `ai_edge_litert.compiled_model.CompiledModel` antes de desplegar en Android/Kotlin o en web, lo que reduce el ciclo de iteración respecto a un despliegue nativo directo.
- Investigación en conversión de modelos DETR a LiteRT: el desglose de operaciones incompatibles (atención deformable, top-k de queries, SDPA) y las soluciones aplicadas sirven como referencia para portar otros modelos de la familia DETR a GPU móvil.

## Benchmarks y rendimiento

La model card no presenta resultados de benchmarks en conjuntos de datos públicos más allá del COCO seg AP50 de 63,0 indicado en la descripción del modelo. Sí incluye mediciones de latencia en dispositivo:

| Dispositivo | Runtime | Hardware | Latencia p50 |
|---|---|---|---|
| Galaxy S26 | LiteRT 2.2.0 | GPU (ML Drift) | 35,3 ms (graphA) / 22,7 ms (graphB) |
| Galaxy S26 | LiteRT 2.2.0 | NPU (QNN/HTP) | 27,8 ms (graphA) / 64,1 ms (graphB) |
| Raspberry Pi 5 | LiteRT 2.2.0.dev20260804 | CPU/XNNPACK, 4 hilos | 695 ms (graphA) / 325 ms (graphB) |
| Navegador (Chromium 151, M4 Max) | LiteRT.js 2.5.3 | WebGPU | 24,9 ms (graphA) / 16,7 ms (graphB) |

Notas sobre las mediciones: en el navegador las salidas difieren del CPU (max rel diff 0,19 en graphA y 15 en graphB, según la model card). El resto de mediciones son de agosto de 2026.

## Requisitos de hardware

- VRAM/RAM estimada: los dos grafos FP16 suman aproximadamente 62 MB (47,0 MB + 14,8 MB) más las constantes auxiliares (unos 2,5 MB), con lo que el modelo cabe holgadamente en cualquier dispositivo con más de 100 MB libres.
- GPU recomendadas: GPU integrada de smartphones de alta gama (Galaxy S26 con ML Drift), NPU Qualcomm (QNN/HTP), GPU de Apple M4 Max con WebGPU, y CPU con XNNPACK en Raspberry Pi 5.
- Compatibilidad con GPU de consumo: sí, cabe en cualquier GPU de consumo moderna; las pruebas publicadas se centran en móvil, Raspberry Pi y navegador, no en GPUs de escritorio con CUDA.
- Opciones de despliegue: LiteRT (CompiledModel en Android/Kotlin, API Python `ai_edge_litert.compiled_model.CompiledModel`), LiteRT.js con WebGPU en navegador, y LiteRT CPU con XNNPACK en Linux/ARM. No se documenta compatibilidad con vLLM, llama.cpp ni TGI (son runtimes de modelos de lenguaje y no aplican a este modelo de visión).
- Latencia y throughput: p50 entre 16,7 y 35,3 ms por grafo en Galaxy S26 y navegador; entre 325 y 695 ms por grafo en Raspberry Pi 5 con 4 hilos de CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR-Seg-Nano-LiteRT (esta ficha) | 33,6 M | 312×312 píxeles | COCO seg AP50 63,0 | Apache-2.0 | Hugging Face (litert-community) |
| Roboflow/rf-detr-seg-nano (modelo base) | 33,6 M | No disponible | COCO seg AP50 63,0 | No disponible | Hugging Face (Roboflow) |
| Otros segmentadores DETR convertidos a LiteRT | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye datos de otros modelos segmentadores comparables (por ejemplo, variantes de Mask2Former, YOLO-seg o SOLO) que permitan una comparativa numérica fiable.

## Limitaciones y advertencias

- La salida del delegado GPU en navegador puede diferir de la de CPU: la model card reporta una diferencia relativa máxima de 0,19 en graphA y de 15 en graphB. En graphB, esa discrepancia es lo suficientemente alta como para que los resultados de segmentación puedan variar significativamente entre WebGPU y CPU.
- El paso intermedio en host (división de memoria, combinación de rejilla de propuestas, top-100, reparametrización) debe implementarse correctamente: omitirlo o equivocar su orden produce salidas incorrectas o vacías.
- La entrada es fija (312×312 píxeles) y el número de consultas está limitado a 100 instancias, con máscaras de resolución 78×78. Objetos pequeños o escenas muy densas pueden perderse.
- El modelo no es multilingüe ni genera texto: no debe usarse para tareas fuera de visión por computador.
- Licencia Apache-2.0 en esta conversión; el modelo base de Roboflow indica una licencia no especificada en la información proporcionada. Conviene verificar las condiciones del modelo base antes de uso comercial.
- Las mediciones de rendimiento están fechadas en agosto de 2026 y se realizaron con versiones concretas de LiteRT (2.2.0 y 2.2.0.dev20260804) y LiteRT.js (2.5.3); los resultados pueden variar con otras versiones.
- No se dispone de información sobre sesgos del modelo (sesgos de clase o demográficos en las predicciones) ni sobre tasas de alucinación (concepto propio de modelos de lenguaje, no aplicable).

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/RF-DETR-Seg-Nano-LiteRT
- Repositorio RF-DETR de Roboflow: https://github.com/roboflow/rf-detr
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-nano
- Tarjeta edge-compat para graphA: https://github.com/john-rocky/edge-compat/blob/main/cards/rf-detr-seg-nano__rfdetrseg_grapha_fp16/CARD.md
- Tarjeta edge-compat para graphB: https://github.com/john-rocky/edge-compat/blob/main/cards/rf-detr-seg-nano__rfdetrseg_graphb_fp16/CARD.md
