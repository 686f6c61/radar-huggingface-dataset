# ashwmurt/resnet50_a1_in1k

## Resumen

ResNet50-A1-In1k es una implementación de la red ResNet-50 para clasificación de imágenes entrenada sobre ImageNet-1k con la receta "ResNet strikes back" A1. El modelo original procede de la librería `timm` (`timm/resnet50.a1_in1k`) y esta ficha corresponde a un empaquetado independiente publicado por el usuario `ashwmurt` dentro del ecosistema de Qualcomm AI Hub Models, preparado para compilarse y ejecutarse en dispositivos Snapdragon mediante Qualcomm AI Hub Workbench.

Se trata, por tanto, de un backbone convolucional clásico de 50 capas orientado a clasificación de imágenes y a ser reutilizado como extractor de características en modelos más complejos. Su interés actual reside en la disponibilidad de artefactos ya compilados (ONNX, QNN_DLC y TFLITE, todos en precisión float de 91 MB) con tiempos de inferencia medidos en torno a 1,2 ms y uso de NPU en chipsets como Snapdragon 8 Elite for Galaxy y Dragonwing Q-8750.

No es un modelo generativo ni un modelo de lenguaje: no tiene ventana de contexto, no soporta tool calling y no dispone de capacidades multilingües. El repositorio ocupa 0,3 GB y la licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet-50 (backbone convolucional) |
| Parametros totales | no disponible (no declarado en la informacion proporcionada) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | float (artefactos ONNX, QNN_DLC y TFLITE compilados en precision float) |
| Idiomas soportados | no aplica |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (libreria declarada) y artefactos exportados ONNX, QNN_DLC y TFLITE |
| Tarea | image-classification (clasificacion de imagenes sobre ImageNet-1k) |
| Tamano del repositorio | 0,3 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ResNet-50 de 50 capas con conexiones residuales, en su variante de backbone para visión por computador. Se ha entrenado sobre ImageNet-1k empleando la receta A1 descrita en el artículo "ResNet strikes back: An improved training procedure in timm" (arXiv:2110.00476), que introduce mejoras en el procedimiento de entrenamiento (aumentos de datos y ajustes de optimización) respecto a las recetas históricas de ResNet para acercar su rendimiento a arquitecturas más modernas.

La ficha no detalla el número exacto de tokens o épocas, la composición del dataset más allá de ImageNet-1k, ni si se aplicaron etapas de ajuste fino adicionales. Tampoco se documentan innovaciones técnicas específicas más allá de la propia receta de entrenamiento A1 y del proceso de compilación y perfilado con Qualcomm AI Hub Workbench para ejecución en NPU.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Extracción de características (backbone) para modelos posteriores: detección, segmentación, clasificación de dominio específico, búsqueda visual por similitud.
- Inferencia en dispositivo (edge) mediante artefactos precompilados para ONNX Runtime, Qualcomm AI Engine Direct (QNN_DLC) y TensorFlow Lite / LiteRT.
- Ejecución acelerada en NPU de chipsets Qualcomm Snapdragon, con tiempos medidos de aproximadamente 1,2 ms por inferencia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto ni capacidades multilingües.
- No dispone de modo de razonamiento extendido ni de capacidades de visión generativa; su salida es un vector de probabilidades por clase.

## Casos de uso

- Clasificación de imágenes en aplicaciones móviles Android: los artefactos TFLITE y QNN_DLC permiten integrar el clasificador directamente en la app y ejecutarlo en la NPU del dispositivo con unos 1,2 ms por inferencia y un pico de memoria de entre 50 y 69 MB.
- Etiquetado automático de catálogos de producto: el modelo clasifica fotografías de inventario en las clases de ImageNet como paso previo a una taxonomía propia o como filtro de calidad.
- Backbone para modelos de dominio específico: se puede congelar o ajustar finamente y sustituir la cabeza de clasificación por una propia para detección de defectos industriales, clasificación médica de imágenes o reconocimiento de especies.
- Búsqueda visual por similitud: las características de las capas finales antes de la cabeza permiten indexar imágenes y recuperar vecinos cercanos en aplicaciones de búsqueda por imagen.
- Filtrado y moderación previa de contenido: clasificación rápida de imágenes entrantes en un pipeline de subida para descartar categorías no permitidas antes de un análisis más costoso.
- Evaluación comparativa de despliegue en edge: el modelo sirve como referencia para medir latencia, consumo de memoria y precisión entre distintos runtimes (ONNX, QNN_DLC, TFLITE) sobre dispositivos Snapdragon reales mediante Qualcomm AI Hub Workbench.
- Procesamiento de vídeo en tiempo real: con inferencias del orden de 1 ms en NPU, es viable clasificar fotogramas a decenas o cientos de FPS en un dispositivo móvil.

## Benchmarks y rendimiento

Precisión Top-1 en `imagenet_resnet50_a1_in1k` (porcentaje de predicciones top-1 correctas, evaluado sobre 100 muestras de validación, mayor es mejor):

| Runtime | Precision | Dispositivo | Top-1 (%) | Delta vs. PyTorch |
|---|---|---|---|---|
| PyTorch (referencia) | float | — | 79,8 | 0 |
| ONNX | float | Snapdragon 8 Elite for Galaxy | 79,8 | 0 |
| QNN_DLC | float | Snapdragon 8 Elite for Galaxy | 79,8 | 0 |
| TFLITE | float | Snapdragon 8 Elite for Galaxy | 79,8 | 0 |

Rendimiento en dispositivo (Samsung Galaxy S25 con Snapdragon 8 Elite for Galaxy; idénticos valores en Dragonwing Q-8750):

| Runtime | Precision | Tiempo de inferencia | Memoria pico | Unidad de computo |
|---|---|---|---|---|
| ONNX | float | 1,19 ms | 0 - 51 MB | NPU |
| QNN_DLC | float | 1,25 ms | 0 - 50 MB | NPU |
| TFLITE | float | 1,22 ms | 0 - 69 MB | NPU |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), que además no aplican a un modelo de clasificación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los artefactos float ocupan 91 MB cada uno, por lo que el uso de memoria en GPU es del orden de unos cientos de MB incluyendo pesos y activaciones.
- GPU recomendadas: cualquier GPU con soporte de PyTorch, ONNX Runtime o TensorFlow Lite es suficiente; el modelo es pequeño frente a los backbones modernos.
- Cabe en GPU de consumo: sí, en cualquier GPU de gama media o superior (por ejemplo, RTX 3060 o superiores) sin restricciones relevantes de memoria.
- Opciones de despliegue: PyTorch, ONNX Runtime, Qualcomm AI Engine Direct (QNN_DLC), TensorFlow Lite / LiteRT, y Qualcomm AI Hub Workbench para compilación, perfilado y evaluación en dispositivos reales. No se documentan soportes específicos para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 1,19-1,25 ms por inferencia en NPU (Snapdragon 8 Elite for Galaxy y Dragonwing Q-8750), con memoria pico de 50-69 MB. No se informa de throughput agregado en lote ni de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Top-1 ImageNet | Licencia |
|---|---|---|---|---|---|
| ResNet50-A1-In1k (esta ficha) | ResNet-50 | no disponible | no aplica | 79,8 % | Apache-2.0 |
| timm/resnet50.a1_in1k | ResNet-50 | no disponible | no aplica | 79,8 % (referencia citada) | Apache-2.0 |
| Otros backbones en Qualcomm AI Hub Models | no disponible | no disponible | no aplica | no disponible | no disponible |

El modelo empaquetado es funcionalmente equivalente a `timm/resnet50.a1_in1k`; la diferencia principal es la disponibilidad de artefactos compilados para ONNX, QNN_DLC y TFLITE con métricas medidas en dispositivos Qualcomm. No se dispone en la información proporcionada de resultados de terceros comparables.

## Limitaciones y advertencias

- No es un modelo de lenguaje: carece de capacidad de generación de texto, razonamiento, tool calling o comprensión multilingüe.
- La precisión Top-1 de 79,8 % se ha evaluado sobre 1000 muestras de validación según el autor; no se detalla el subconjunto completo ni la metodología de selección de muestras.
- No se especifica el número de parámetros ni detalles del dataset de entrenamiento más allá de ImageNet-1k, lo que limita la reproducibilidad del entrenamiento.
- Riesgo de sesgo inherente a ImageNet-1k: las clases y la distribución de las imágenes condicionan el rendimiento en dominios distintos (imágenes médicas, industriales, no occidentales).
- No se documentan limitaciones específicas de idioma ni de contexto por no ser aplicables.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de Qualcomm AI Hub Workbench y de los runtimes asociados al desplegar los artefactos compilados.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-31: no hay evidencia de adopción ni de mantenimiento continuado.
- Los artefactos proporcionados son únicamente en precisión float; no se ofrecen variantes cuantizadas en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ashwmurt/resnet50_a1_in1k
- Implementación original en timm: https://huggingface.co/timm/resnet50.a1_in1k
- Artículo "ResNet strikes back: An improved training procedure in timm": https://arxiv.org/abs/2110.00476
- Qualcomm AI Hub Models (repositorio): https://github.com/quic/ai-hub-models
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Documentación de Workbench: https://workbench.aihub.qualcomm.com/docs/
- Registro e inicio de sesión en Qualcomm: https://myaccount.qualcomm.com/signup
- Comunidad en Slack: https://aihub.qualcomm.com/community/slack
- Contacto de soporte: mailto:ai-hub-support@qti.qualcomm.com
- Descarga ONNX (float): https://huggingface.co/ashwmurt/resnet50_a1_in1k/resolve/main/release_assets/resnet50_a1_in1k-float-onnx.zip
- Descarga QNN_DLC (float): https://huggingface.co/ashwmurt/resnet50_a1_in1k/resolve/main/release_assets/resnet50_a1_in1k-float-qnn_dlc.zip
- Descarga TFLITE (float): https://huggingface.co/ashwmurt/resnet50_a1_in1k/resolve/main/release_assets/resnet50_a1_in1k-float-tflite.zip
- ImageNet: https://www.image-net.org/
