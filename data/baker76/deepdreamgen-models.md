# baker76/deepdreamgen-models

## Resumen

`baker76/deepdreamgen-models` es un repositorio de pesos de redes neuronales convolucionales convertidos al formato ONNX, pensado para su uso en las herramientas deepdreamgen y Deep Dream Maker. No contiene ningún modelo entrenado por su autor: cada archivo es la conversión directa de los pesos originales de terceros (Inception 5h de Google, VGG16 de Oxford y ResNet-50 Places365 del MIT) a ONNX, con el clasificador final eliminado y las capas expuestas como salidas con nombre. El objetivo es facilitar la generación de imágenes oníricas tipo Deep Dream en distintos entornos de ejecución que consumen ONNX.

El repositorio es, por tanto, una utilidad de empaquetado más que un modelo generativo: no hay pesos nuevos, ni entrenamiento, ni ajuste fino. Su relevancia es práctica para quien quiera reproducir Deep Dream con ONNX Runtime u otros motores compatibles sin depender de TensorFlow o de los ficheros originales de cada autor.

El tamaño total del repositorio es de 0,2 GB, la licencia es por archivo (cada peso conserva la de su autor original) y no se declaran idiomas ni pipeline de Hugging Face. La información pública disponible es muy limitada: no hay descargas, ni likes, ni benchmarks, ni model card más allá de la tabla de licencias y la descripción de la entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (Inception 5h, VGG16 configuración D y ResNet-50), convertidas a ONNX |
| Parametros totales | no disponible (no se desglosa por archivo en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (los archivos se distribuyen en ONNX, presumiblemente float32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | per-file: Apache 2.0 (inception5h), CC BY 4.0 (VGG16), CC BY sin version indicada (ResNet-50 Places365) |
| Formato de pesos | ONNX |
| Entrada | `image`: float32 `[1, 3, H, W]`, RGB escalado a 0-1 y normalizado con media y desviacion tipica de ImageNet |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

Los tres archivos son redes convolucionales clasicas de vision por computador. `inception5h.onnx` corresponde a Inception 5h, la red de Google distribuida en `inception5h.zip` y habitual en implementaciones de Deep Dream. `vgg16_oxford.onnx` es VGG16 en su configuración D (Simonyan y Zisserman, 2014), con 13 capas convolucionales y 3 capas totalmente conectadas en su forma original. `resnet50_places365.onnx` es una ResNet-50 entrenada sobre el dataset Places365 (Zhou et al.), orientada a escenas en lugar de objetos.

Las modificaciones aplicadas por el autor son exclusivamente de empaquetado: conversión a ONNX, eliminación de los clasificadores, incorporación al grafo del escalado de entrada, la resta de media y (en VGG16) el orden de canales, y plegado de la normalización por lotes en las convoluciones de ResNet-50. No se documenta ningún entrenamiento adicional, ajuste fino ni destilación. Los pesos originales proceden de ImageNet (Inception 5h y VGG16) y de Places365 (ResNet-50).

## Capacidades

- Extracción de características visuales de nivel bajo, medio y alto mediante las salidas intermedias expuestas por capa.
- Generación de imágenes Deep Dream: las activaciones de capas concretas se usan como objetivo para optimizar una imagen de entrada.
- Visualización de filtros y mapas de activación por capa.
- Soporte de inferencia en motores compatibles con ONNX (ONNX Runtime, etc.).
- No incluye cabecera de clasificación: no produce etiquetas ni probabilidades de clase.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de audio.

## Casos de uso

- Generación artística de Deep Dream: se carga `inception5h.onnx` o `vgg16_oxford.onnx`, se selecciona una capa intermedia como objetivo y se optimiza la imagen de entrada para maximizar sus activaciones, produciendo el efecto onírico característico.
- Visualización de filtros de una CNN: las salidas con nombre permiten inspeccionar qué patrones detecta cada capa, útil en docencia y divulgación sobre visión por computador.
- Prototipado de pipelines de visión en ONNX Runtime: sirve para validar flujos de preprocesado (normalización ImageNet, orden de canales) sin depender de TensorFlow.
- Extracción de descriptores para recuperación de imágenes o clustering: las activaciones intermedias de VGG16 o ResNet-50 Places365 pueden actuar como embeddings visuales en tareas exploratorias.
- Análisis de escenas con ResNet-50 Places365: aunque se ha eliminado el clasificador, las características de sus capas profundas están entrenadas sobre Places365 y son útiles para tareas relacionadas con entornos y paisajes.
- Integración en aplicaciones de escritorio o web que ya usan ONNX: al no requerir TensorFlow, simplifica el despliegue en entornos con restricciones de dependencias.
- Reproducción de resultados de Deep Dream Maker y deepdreamgen: permite ejecutar las mismas redes que usan esas herramientas en otros motores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de precisión, latencia ni throughput, y al haberse eliminado los clasificadores no es posible evaluar directamente la precisión de clasificación sin reentrenar cabeceras.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; con un repositorio de 0,2 GB para tres redes, cada archivo individual ocupa una fracción de ese total y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos unos pocos GB de VRAM; para VGG16 conviene disponer de 4 GB o más si se procesan imágenes de resolución alta.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), así como cualquier motor compatible con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inception 5h (este repo) | no disponible | no aplica | Deep Dream / características | Apache 2.0 | ONNX en este repo |
| VGG16 (este repo) | no disponible | no aplica | Deep Dream / características | CC BY 4.0 | ONNX en este repo |
| ResNet-50 Places365 (este repo) | no disponible | no aplica | Características de escenas | CC BY (versión no indicada) | ONNX en este repo |
| Pesos originales de TensorFlow / Caffe | no disponible | no aplica | Igual que los anteriores | Las de cada autor | Descarga desde las fuentes originales |

No se dispone de datos de rendimiento que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo generativo entrenado: es un conjunto de pesos convertidos; no debe presentarse como un modelo nuevo.
- Los clasificadores han sido eliminados, por lo que no sirve para clasificación directa sin añadir una cabecera.
- Los pesos de Inception 5h y VGG16 se entrenaron sobre ImageNet, cuyos términos limitan el dataset a investigación no comercial; el autor advierte que cada usuario debe decidir si eso afecta a su uso de los pesos.
- La licencia es por archivo y no uniforme: Apache 2.0, CC BY 4.0 y CC BY sin versión declarada; conviene revisar cada una antes de uso comercial.
- No hay información sobre sesgos, alucinación (no aplica al no ser un modelo de lenguaje) ni limitaciones idiomáticas.
- El repositorio tiene cero descargas y cero likes, sin validación comunitaria documentada.
- No se especifican versiones de opset de ONNX ni requisitos mínimos de ONNX Runtime.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/baker76/deepdreamgen-models
- Licencias del repositorio: https://huggingface.co/baker76/deepdreamgen-models#licenses
- Pesos originales de Inception 5h: https://storage.googleapis.com/download.tensorflow.org/models/inception5h.zip
- Paper de VGG: https://arxiv.org/abs/1409.1556
- VGG16 en Visual Geometry Group, Oxford: https://www.robots.ox.ac.uk/~vgg/research/very_deep/
- Paper de Places: http://places2.csail.mit.edu/PAMI_places.pdf
- ResNet-50 Places365 en GitHub: https://github.com/CSAILVision/places365
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
