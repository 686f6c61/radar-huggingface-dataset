# mobilint/EfficientNet_B1_IMAGENET1K_V2

## Resumen

EfficientNet_B1_IMAGENET1K_V2 es una exportación del modelo de clasificación de imágenes EfficientNet-B1, originalmente disponible en torchvision, publicada por Mobilint en formato MXQv7 para su despliegue en aceleradores de la familia Aries-RB. El modelo resuelve la tarea de clasificación de imágenes sobre las 1.000 clases de ImageNet, con una precisión top-1 de 0,7845 evaluada sobre las 50.000 muestras de validación.

La ficha corresponde a un artefacto de compilación y verificación ("release check 1.5.1") más que a un modelo entrenado desde cero: el repositorio contiene los pesos convertidos y empaquetados para los modos de núcleo `single`, `multi`, `global4` y `global8` del hardware Aries-RB. El fichero MXQ ocupa 11.124.810 bytes (aproximadamente 10,6 MiB), lo que refleja un modelo compacto orientado a inferencia en el borde.

Su relevancia es acotada pero práctica: permite reproducir una línea base de clasificación de imágenes con una arquitectura EfficientNet-B1 conocida sobre el stack de Mobilint, con licencia BSD-3-Clause y trazabilidad completa de la evaluación (hashes de anotaciones y de la lista de muestras).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B1 (red convolucional con compound scaling, origen torchvision) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 ya compilado |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas de ImageNet en ingles) |
| Licencia | BSD-3-Clause |
| Formato de pesos | MXQv7 (artefacto compilado para Aries-RB); el modelo original en torchvision usa PyTorch |

Datos adicionales del artefacto:

| Parametro | Valor |
|---|---|
| Tamano del fichero | 11.124.810 bytes (~10,6 MiB) |
| SHA-256 | 9e9ebfbdbdeec5ddb6ba4c182b861c78c7c48e06acf064d1f5d6d9e00a16ca73 |
| Modos de nucleo soportados | single, multi, global4, global8 |
| Variante | vision-preset-reeval-b1 |
| Release check | 1.5.1, run 20261205T091500Z-6c4fd25a, toolchain 2ce0bc8a4676 |
| Esquema de inferencia | all |
| Dataset de evaluacion | ImageNet, 50.000 muestras (imagenet/val/all-50000) |

## Arquitectura y entrenamiento

EfficientNet-B1 es una red neuronal convolucional de la familia EfficientNet, que aplica escalado compuesto (profundidad, anchura y resolución de entrada de forma conjunta) sobre un bloque base con convoluciones separables en profundidad y módulos de atención squeeze-and-excitation. El modelo original procede del repositorio `pytorch/vision` y se distribuye con pesos preentrenados en ImageNet-1K (variante IMAGENET1K_V2, que emplea un procedimiento de entrenamiento mejorado respecto a la V1 con mayor resolución efectiva y ajuste fino progresivo).

No se dispone en la información proporcionada de detalles sobre el número de tokens o épocas, la composición del dataset de entrenamiento ni el uso de técnicas de ajuste adicionales. Tampoco se documenta en la model card ninguna innovación propia de Mobilint más allá de la compilación del grafo a MXQv7 y la verificación de retención de precisión: el campo `retention_percent` indica que la precisión top-1 tras la compilación conserva el 98,24 % respecto a la referencia. La evaluación se realizó con el esquema de inferencia `all` y el protocolo `imagenet/imagenet-top1@1`.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1K.
- Salida de una única etiqueta top-1 (y, presumiblemente, distribución de probabilidades sobre clases, aunque no se detalla en la model card).
- Ejecución en los cuatro modos de núcleo del acelerador Aries-RB: `single`, `multi`, `global4` y `global8`.
- Inferencia compilada y empaquetada en MXQv7, lista para el runtime de Mobilint.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es un clasificador discriminativo puro.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación de imágenes en el borde con aceleradores Aries-RB: el artefacto MXQv7 está compilado específicamente para estos modos de núcleo, por lo que se puede desplegar directamente en el runtime de Mobilint sin reconversión, con un peso de ~10,6 MiB.
- Filtrado y etiquetado automático de catálogos de producto: clasificar fotografías de inventario en categorías ImageNet como línea base antes de entrenar un clasificador específico del dominio.
- Moderación preliminar de contenido visual: usar las clases de ImageNet (por ejemplo, armas, animales, vehículos) como primera pasada de cribado en pipelines de revisión, combinada con un modelo más específico.
- Validación de pipelines de compilación y cuantización: el repositorio incluye hashes y resultados de release check, por lo que sirve como caso de prueba reproducible para verificar que un toolchain de Mobilint mantiene la precisión (retención del 98,24 % en top-1).
- Benchmark de referencia en hardware Aries-RB: al estar disponibles los cuatro modos de núcleo, permite medir latencia y throughput comparativos entre `single`, `multi`, `global4` y `global8` con una carga de trabajo estandarizada.
- Clasificación en dispositivos con memoria muy limitada: el tamaño del artefacto (10,6 MiB) y la naturaleza convolucional de EfficientNet-B1 lo hacen adecuado para cámaras inteligentes, drones o sistemas embebidos donde no cabe un modelo de visión de mayor tamaño.
- Etiquetado asistido para construcción de datasets: preetiquetar imágenes con clases ImageNet para acelerar la anotación manual en proyectos de visión por computador.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo |
|---|---|---|
| Top-1 accuracy | 0,7845 | ImageNet, 50.000 muestras (imagenet/val/all-50000) |
| Retencion de top-1 tras compilacion | 98,24 % | Respecto a la referencia del modelo original |
| Top-5 accuracy | no disponible | — |
| Latencia / throughput | no disponible | — |

No se han publicado en la información disponible resultados de otros benchmarks (por ejemplo, CIFAR, transfer learning o tareas downstream) ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el artefacto MXQv7 de 10,6 MiB sugiere un consumo de memoria muy reducido, pero no se documenta la huella exacta en el acelerador.
- GPU recomendadas: el artefacto está compilado para aceleradores Aries-RB de Mobilint; no se indica compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) ni con CPU.
- Cabe en GPU de consumo: no disponible; la ejecución prevista es sobre hardware Aries-RB, no sobre GPU convencional.
- Opciones de despliegue: runtime de Mobilint con soporte MXQv7 y modos `single`, `multi`, `global4`, `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son stacks orientados a modelos de lenguaje y no aplican a este artefacto).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientNet_B1_IMAGENET1K_V2 (Mobilint, MXQv7) | no disponible | Imagen de entrada (resolucion no especificada) | 0,7845 | BSD-3-Clause | Hugging Face (mobilint) |
| EfficientNet-B1 (torchvision, IMAGENET1K_V2) | ~7,8 M (referencia publica de la arquitectura) | Imagen de entrada | ~0,784 (referencia de la que deriva) | BSD-3-Clause | torchvision |
| EfficientNet-B0 (torchvision) | ~5,3 M | Imagen de entrada | ~0,774 | BSD-3-Clause | torchvision |
| ResNet-50 (torchvision) | ~25,6 M | Imagen de entrada | ~0,80 (V2) | BSD-3-Clause | torchvision |

Nota: los valores de parámetros y precisión de las filas de torchvision son referencias públicas de esas arquitecturas y no aparecen en la información proporcionada; se incluyen solo como contexto orientativo. La única cifra verificada en esta ficha es el 0,7845 del artefacto de Mobilint.

## Limitaciones y advertencias

- El artefacto está compilado exclusivamente para los modos de núcleo de Aries-RB; no es un checkpoint portable a PyTorch, ONNX Runtime genérico ni GPU NVIDIA sin reconversión.
- La model card no documenta sesgos concretos, pero todo clasificador entrenado en ImageNet hereda los sesgos de etiquetado y de representación de ese dataset (clases desbalanceadas, sesgos geográficos y culturales en las anotaciones).
- Riesgo de alucinación en sentido estricto no aplica (no genera texto), pero sí existe riesgo de clasificación errónea fuera de la distribución de ImageNet; el modelo siempre asigna una de las 1.000 clases aunque la imagen no pertenezca a ninguna.
- Limitación de dominio: solo reconoce las 1.000 clases de ImageNet-1K; no cubre categorías personalizadas ni tareas de detección, segmentación o descripción.
- No se documenta la resolución de entrada esperada ni el preprocesado exacto (normalización, recorte central); es necesario consultar el repositorio de referencia de Mobilint para reproducir la evaluación.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribución y sin endoso; hay que conservar el aviso de copyright y la cláusula de no endoso.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado documentación adicional sobre soporte a largo plazo del formato MXQv7.
- El campo `retention_percent` (98,24 %) indica una pérdida de precisión de aproximadamente 1,76 puntos relativos respecto a la referencia; conviene verificarlo en el caso de uso concreto antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/EfficientNet_B1_IMAGENET1K_V2
- Repositorio de artefactos de Mobilint (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/EfficientNet_B1_IMAGENET1K_V2
- Origen del modelo (torchvision): https://github.com/pytorch/vision
