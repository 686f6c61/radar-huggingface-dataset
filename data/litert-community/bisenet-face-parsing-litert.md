# litert-community/BiSeNet-Face-Parsing-LiteRT

## Resumen

BiSeNet-Face-Parsing-LiteRT es un modelo de segmentación facial (face parsing) en tiempo real diseñado para ejecutarse íntegramente en dispositivos móviles mediante LiteRT, el sucesor de TFLite. Lo publica la comunidad litert-community y convierte el modelo BiSeNet original de zllrunning/face-parsing.PyTorch a un grafo compatible con el delegado GPU de LiteRT, sin caída a CPU. El modelo segmenta un rostro en las 19 clases de CelebAMask-HQ (piel, cejas, ojos, nariz, labios, orejas, pelo, gafas, cuello, ropa, etc.), lo que lo hace idóneo para aplicaciones de realidad aumentada, belleza y maquillaje virtual.

La arquitectura es una CNN pura con backbone ResNet18, unos 13,3 millones de parámetros y un tamaño de 53 MB. La conversión requirió tres parches de re-autoría del grafo para lograr compatibilidad total con el delegado GPU: cambiar `align_corners` de `True` a `False`, sustituir el pooling global por una reducción `mean([2,3])` y añadir zero-padding explícito en el maxpool de la etapa ResNet. El resultado es un grafo con 74 de 74 nodos en GPU, una sola partición y una correlación de 0,99999 frente a PyTorch. En un Pixel 8a se alcanzan ~22 ms por fotograma con LiteRT y en un Snapdragon 8 Elite Gen 5 se baja a ~7,88 ms usando la NPU Hexagon.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiSeNet (ResNet18 backbone + context path + feature-fusion) |
| Parametros totales | ~13,3 millones |
| Parametros activos | no aplicable (no es MoE) |
| Longitud de contexto | no aplicable (modelo de visión) |
| Tipos de cuantizacion | fp16 (no requiere int8 para NPU) |
| Idiomas soportados | no aplicable |
| Licencia | MIT |
| Formato de pesos | LiteRT (TFLite), 53 MB |

## Arquitectura y entrenamiento

BiSeNet (Bilateral Segmentation Network) es una red convolucional pura diseñada para segmentación semántica en tiempo real. Se compone de un path espacial que conserva detalles de baja resolución y un path de contexto que captura información global mediante pooling y atención, fusionándose en una etapa final. El backbone es ResNet18 y la salida son logits de 19 canales a resolución 512×512. Los pesos provienen del repositorio zilliz/face-parsing.PyTorch, entrenados con el dataset CelebAMask-HQ, y se convirtieron con la herramienta `litert-torch` aplicando los tres parches de compatibilidad GPU. No se ha publicado información sobre el número exacto de tokens de entrenamiento ni sobre el uso de RLHF o DPO, al ser un modelo de visión supervisada clásica.

## Capacidades

- Segmentación facial píxel a píxel en 19 clases: fondo, piel, cejas, ojos, gafas, orejas, pendientes, nariz, boca, labios, cuello, collar, ropa, pelo y sombrero.
- Ejecución en tiempo real en dispositivos móviles: ~22 ms en GPU (Pixel 8a) y ~7,88 ms en NPU Hexagon (Samsung Galaxy S26 con Snapdragon 8 Elite Gen 5).
- Inferencia totalmente en GPU sin caída a CPU: 74 de 74 nodos en el delegado, 1 partición.
- Soporte de ejecución en NPU Qualcomm Hexagon sin conversión previa, compilando el modelo en el dispositivo.
- Precisión alta frente a PyTorch: correlación de 0,99999 y coincidencia de argmax del 99,96 %.
- Entrada RGB normalizada con media y desviación de ImageNet; salida de logits por píxel sobre 19 clases.

## Casos de uso

- Realidad aumentada y filtros faciales: el modelo puede superponer máscaras, maquillaje o accesorios sobre el rostro en tiempo real, con latencias de ~22 ms en GPU móvil y ~8 ms en NPU, lo que permite una experiencia fluida en videollamadas o streaming.
- Maquillaje virtual y belleza: segmenta labios, ojos, cejas y piel para aplicar color o retoques de forma precisa, sin necesidad de marcadores manuales.
- Análisis de expresiones faciales: al aislar componentes como ojos, cejas y boca, sirve como entrada para sistemas de detección de emociones o animación de avatares.
- Detección de accesorios: identifica gafas, pendientes, sombreros y collares, útil en aplicaciones de moda o comercio electrónico para probar productos virtualmente.
- Salud y dermatología: la segmentación de piel y lesiones visibles puede ayudar en herramientas de análisis de la piel, aunque con las limitaciones de un modelo entrenado en CelebAM-HQ.
- Integración en apps Android/iOS: el formato LiteRT permite desplegar el modelo en producción móvil con la API `CompiledModel` de LiteRT, con opción de aceleración GPU o NPU según el hardware disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU o HumanEval porque el modelo es de visión, no de lenguaje. El rendimiento se mide en latencia de inferencia sobre un Pixel 8a (Tensor G3, Android 16) y un Samsung Galaxy S26 (Snapdragon 8 Elite Gen 5, Hexagon v81):

| Runtime | Backend | Grafo en GPU | Latencia media |
|---|---|---|---|
| LiteRT `CompiledModel` (LITERT_CL) | GPU | 74 / 74 | ~22 ms |
| TFLite `benchmark_model` (TfLiteGpuDelegateV2) | GPU (OpenCL) | 74 / 74 | 52,9 ms |
| TFLite `benchmark_model` | CPU (XNNPACK, 4 hilos) | — | 229,4 ms |
| LiteRT `CompiledModel` (NPU, primera carga) | Hexagon NPU | — | 7,89 ms (mediana) |
| LiteRT `CompiledModel` (NPU, en caché) | Hexagon NPU | — | 7,88 ms (mediana) |
| LiteRT `CompiledModel` (GPU, en caché) | Adreno | — | 26,02 ms (mediana) |

La fila NPU es 3,3 veces más rápida que la GPU en el mismo dispositivo (7,88 ms frente a 26,02 ms) y la carga inicial en NPU es 7 veces menor (116 ms frente a 816 ms) porque la GPU reconstruye los shaders en cada arranque. No se han publicado resultados de precisión sobre conjuntos de datos de segmentación más allá de la correlación frente a PyTorch.

## Requisitos de hardware

- GPU móvil compatible con OpenCL (Adreno, Mali, etc.) para ejecutar el delegado GPU de LiteRT; se recomienda al menos un SoC de gama media-alta para alcanzar latencias de ~22 ms.
- NPU Qualcomm Hexagon (v81 o superior) para el mejor rendimiento: ~7,88 ms de inferencia y 116 ms de carga en caché.
- CPU XNNPACK con 4 hilos: 229 ms por frame, viable solo para uso de baja frecuencia o depuración.
- El modelo pesa 53 MB y requiere memoria RAM suficiente para la entrada y salida de 512×512×3 y 512×512×19 en float32 (aproximadamente 3 MB de entrada y 20 MB de salida).
- Despliegue mediante LiteRT (`CompiledModel` con acelerador GPU o NPU) o TFLite clásico (`TfLiteGpuDelegateV2`); para NPU se necesitan las librerías `libLiteRtDispatch_Qualcomm.so` y `libLiteRtCompilerPlugin_Qualcomm.so` del SDK de Qualcomm, no distribuidas en el repositorio.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| BiSeNet-Face-Parsing-LiteRT | BiSeNet (ResNet18) | ~13,3 M | 512×512 | 22 ms GPU, 7,88 ms NPU | MIT |
| BiSeNet (zllrunning/face-parsing.PyTorch) | BiSeNet (ResNet18) | ~13,3 M | 512×512 | no disponible (CPU/PyTorch) | MIT |
| Yakhyo/face-parsing (BiSeNet) | BiSeNet (ResNet18) | ~13,3 M | 512×512 | no disponible | MIT |

Los tres comparten la misma arquitectura y pesos base; la diferencia de LiteRT es la conversión a formato TFLite con los parches de compatibilidad GPU y la medición de latencia en dispositivos móviles. No se dispone de datos de otros modelos de segmentación facial comparable en formato móvil.

## Limitaciones y advertencias

- El modelo está entrenado con CelebAMask-HQ, un dataset con predominancia de rostros de celebridades; puede presentar sesgos de edad, tono de piel, etnia y condiciones de iluminación que limiten su generalización en producción.
- La salida es un mapa de clases de 19 etiquetas; no distingue entre individuos ni detecta rostros múltiples (se espera una entrada de un único rostro).
- La entrada está normalizada con media y desviación de ImageNet; un preprocesado incorrecto degrada significativamente la precisión.
- El modelo no es un LLM y no admite tool calling, agentes ni razonamiento de texto; su única salida es la segmentación por píxel.
- El rendimiento de la NPU depende de las librerías de Qualcomm que no se distribuyen en el repositorio; su integración requiere pasos manuales adicionales.
- La licencia MIT permite uso comercial, pero los datos de entrenamiento (CelebAMask-HQ) pueden tener restricciones de uso no cubiertas por la licencia del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/BiSeNet-Face-Parsing-LiteRT
- Repositorio de pesos originales: https://github.com/zllrunning/face-parsing.PyTorch
- Repositorio de conversión y scripts: https://github.com/john-rocky/LiteRT-Models/blob/main/faceparsing/README.md
- Paper de BiSeNet: https://arxiv.org/abs/1808.00897
- Repositorio de referencia de face parsing: https://github.com/yakhyo/face-parsing</think>## Resumen

BiSeNet-Face-Parsing-LiteRT es un modelo de segmentación facial (face parsing) en tiempo real diseñado para ejecutarse íntegramente en dispositivos móviles mediante LiteRT, la evolución de TensorFlow Lite. Lo publica la comunidad litert-community y convierte los pesos de BiSeNet (zllrunning/face-parsing.PyTorch) a un formato de grafo compatible con el delegado GPU de LiteRT, sin caída a CPU. El modelo clasifica cada píxel de un rostro en una de las 19 clases de CelebAMask-HQ (piel, cejas, ojos, nariz, labios, pelo, gafas, cuello, ropa, etc.), lo que lo hace idóneo para aplicaciones de realidad aumentada, maquillaje virtual y análisis facial.

La arquitectura es una CNN pura con backbone ResNet18, unos 13,3 millones de parámetros y un tamaño de 53 MB. Para lograr compatibilidad total con el delegado GPU se aplicaron tres parches de re-escritura del grafo: cambiar `align_corners` de `True` a `False`, sustituir el pooling global por una reducción `mean([2,3])` y añadir zero-padding explícito en el maxpool del stem de ResNet. El resultado es un grafo con 74 de 74 nodos en GPU y una correlación de 0,99999 frente a PyTorch. En un Pixel 8a se alcanzan ~22 ms por fotograma con LiteRT GPU, y en un Samsung Galaxy S26 con Snapdragon 8 Elite Gen 5 se baja a ~7,88 ms usando la NPU Hexagon, siendo 3,3 veces más rápido que la GPU.
