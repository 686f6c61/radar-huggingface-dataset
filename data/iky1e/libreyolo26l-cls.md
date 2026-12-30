# iky1e/LibreYOLO26l-cls

## Resumen

LibreYOLO26l-cls es un clasificador de imágenes de la familia LibreYOLO26 en su variante "large" (l), convertido a Core ML en precisión FP16 por el usuario iky1e a partir del modelo original en PyTorch de LibreYOLO/LibreYOLO26l-cls, atribuido a Xuban Ceccon. Clasifica una imagen completa entre 1.000 clases de ImageNet, con entrada fija de 224 × 224 píxeles y salida de probabilidades ordenadas.

La relevancia de esta conversión es práctica: empaqueta los pesos en formato `.mlpackage` para ejecutarse en iOS 17+ y macOS 14+ mediante la librería Swift de LibreYOLO26 (versión 0.1.0), con preprocesado y postprocesado gestionados por la API. Según las mediciones del autor, el pipeline Swift + Core ML FP16 alcanza 1,26 ms de latencia mediana por imagen en un Apple M4 con 16 GB de memoria unificada, frente a 6,08 ms del pipeline Python + PyTorch FP32 sobre MPS, con un top-1 del 77,80 % frente al 77,70 % en un subconjunto de 1.000 imágenes de validación de ImageNet.

El paquete pesa 31,33 MB y se distribuye bajo licencia Apache 2.0. Los pesos convertidos están pensados solo para inferencia; para entrenamiento o ajuste fino debe usarse el repositorio upstream de LibreYOLO26.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de clasificación de imágenes derivada de LibreYOLO26 (familia YOLO); detalles internos de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen fija de 224 × 224 píxeles) |
| Tipos de cuantizacion | FP16 (Core ML); el modelo base en PyTorch se distribuye en FP32 |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas de ImageNet en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlpackage`, compilado a `.mlmodelc` por Xcode); el modelo base upstream está en PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna (número de capas, bloques, atención o convoluciones) ni el procedimiento de entrenamiento del modelo base LibreYOLO26l-cls. Se sabe que pertenece a la familia LibreYOLO26, que el modelo base es un clasificador de imágenes de ImageNet con 1.000 clases y que la variante "l" corresponde al tamaño large de la familia. El modelo original fue creado por Xuban Ceccon en PyTorch y Kyle Howells realizó la conversión a Core ML FP16 con dimensiones de imagen fijas y metadatos de modelo para Swift.

La conversión a Core ML fija la entrada en 224 × 224 píxeles y la librería Swift aplica un recorte central (center-crop) antes de la clasificación, devolviendo por defecto las cinco etiquetas más probables o la distribución completa con `topK: nil`. No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset (más allá de ImageNet), ni sobre si hubo técnicas de ajuste como RLHF o DPO (no aplicables en un clasificador de imágenes).

## Capacidades

- Clasificación de imágenes completas entre 1.000 clases de ImageNet.
- Salida de probabilidades por clase, ordenadas; top-5 por defecto y distribución completa opcional.
- Inferencia en dispositivo en iOS 17+ y macOS 14+ mediante Core ML y la librería Swift LibreYOLO26 (versión 0.1.0).
- Preprocesado y postprocesado integrados en la API Swift (recorte central, normalización y ranking de etiquetas).
- Ejecución en FP16 con latencia de milisegundos en hardware Apple (medido en Apple M4).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imágenes puro.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Clasificación de fotos en apps iOS: integrar el `.mlpackage` en un target de Xcode y clasificar imágenes capturadas por la cámara en tiempo real con 1,26 ms de latencia en M4, adecuado para previsualización en directo.
- Etiquetado automático de bibliotecas fotográficas en macOS: procesar lotes de imágenes con la API Swift reutilizando el modelo cargado una sola vez, obteniendo las cinco etiquetas principales por imagen.
- Filtrado previo en pipelines de visión: usar el clasificador como primera etapa para descartar o enrutar imágenes antes de modelos más costosos (detección, segmentación o modelos generativos).
- Moderación básica de contenido en dispositivo: clasificar imágenes localmente sin enviar datos a la nube, aprovechando la inferencia on-device de Core ML y la licencia Apache 2.0 para uso comercial.
- Accesibilidad en apps: generar descripciones breves de imágenes a partir de las etiquetas top-K para lectores de pantalla en iOS y macOS.
- Organización y búsqueda de imágenes en apps de notas o archivos: indexar imágenes por etiqueta de ImageNet en el dispositivo y habilitar búsqueda por categoría sin conexión.
- Prototipado de modelos de visión en Apple Silicon: comparar el rendimiento FP16 en Core ML frente a PyTorch FP32 en MPS (6,08 ms) para decidir la ruta de despliegue.

## Benchmarks y rendimiento

Mediciones publicadas por el autor de la conversión sobre un subconjunto de 1.000 imágenes etiquetadas de validación de ImageNet. La latencia es la mediana de 30 llamadas en caliente con una sola imagen en un Apple M4 con 16 GB de memoria unificada, incluyendo preprocesado y postprocesado, excluyendo decodificación de archivo y carga del modelo.

| Pipeline | Latencia | Top-1 % |
|---|---:|---:|
| Swift · Core ML FP16 | 1,26 ms | 77,80 |
| Python · PyTorch FP32 en MPS | 6,08 ms | 77,70 |

El autor advierte de que estas puntuaciones sobre subconjunto y los tiempos dependientes del hardware pueden diferir de los resultados de validación completa y del rendimiento en otros dispositivos.

## Requisitos de hardware

- Almacenamiento: los paquetes Core ML suman 31,33 MB; el modelo cabe holgadamente en cualquier dispositivo Apple moderno.
- Memoria: no se indica VRAM ni memoria unificada mínima; las mediciones se realizaron en un Apple M4 con 16 GB de memoria unificada.
- GPU recomendadas: hardware Apple con soporte Core ML (Apple Silicon M4 medido); no se proporcionan datos para GPU NVIDIA ni AMD.
- Compatibilidad: requiere iOS 17+ o macOS 14+ para ejecutar el paquete Core ML con la librería Swift LibreYOLO26 0.1.0.
- Despliegue: Core ML (`.mlpackage` integrado en Xcode, compilado a `.mlmodelc`) con la librería Swift; el modelo base PyTorch puede ejecutarse con PyTorch sobre MPS o CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput: 1,26 ms por imagen (mediana, 30 llamadas en caliente) en Apple M4 con Core ML FP16; 6,08 ms con PyTorch FP32 en MPS. No se publica throughput por lote.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. La única comparación interna es entre la propia conversión Core ML FP16 y el modelo base PyTorch FP32 (tabla de benchmarks). Como referencia de categoría, el modelo compite con clasificadores de ImageNet como ResNet o EfficientNet, pero no se dispone de datos de parámetros, contexto ni rendimiento de esos modelos en esta ficha para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Solo inferencia: los pesos convertidos no sirven para entrenamiento ni ajuste fino; para ello debe usarse el repositorio upstream de LibreYOLO26.
- Entrada fija de 224 × 224 con recorte central: imágenes con el objeto de interés fuera del centro pueden clasificarse peor.
- Clasificación de imagen completa: no localiza objetos ni devuelve cajas delimitadoras; para detección hay que usar otras variantes de la familia.
- Etiquetas limitadas a las 1.000 clases de ImageNet: cualquier contenido fuera de ese vocabulario se asignará a la clase más parecida, con riesgo de etiquetas engañosas.
- Riesgo de alucinación de etiquetas: al devolver siempre una distribución sobre clases conocidas, puede asignar alta confianza a categorías incorrectas en imágenes ambiguas o fuera de dominio.
- Sesgos del dataset ImageNet: posibles sesgos de representación y etiquetado heredados del conjunto de entrenamiento original; no se detallan en la información disponible.
- Métricas sobre subconjunto: el top-1 del 77,80 % corresponde a 1.000 imágenes, no a la validación completa de ImageNet.
- Dependencia de plataforma: el paquete Core ML solo se ejecuta en iOS 17+ y macOS 14+; no es portable a otros sistemas sin reconvertir.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de licencia y el archivo NOTICE con las atribuciones.
- Repositorio sin descargas ni likes en el momento de la consulta y con tamaño de repo de 0,0 GB según la API de Hugging Face, lo que puede indicar que los archivos se gestionan fuera del árbol estándar o que la métrica no está actualizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iky1e/LibreYOLO26l-cls
- Modelo base en PyTorch: https://huggingface.co/LibreYOLO/LibreYOLO26l-cls
- Pesos originales: https://huggingface.co/LibreYOLO/LibreYOLO26l-cls/blob/e1078145ba400300974bc38019fbe75502bd0686/LibreYOLO26l-cls.pt
- Librería Swift: https://github.com/kylehowells/LibreYOLO26-Swift
- Aplicaciones de ejemplo: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Protocolo y resultados completos de benchmarks: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Repositorio upstream LibreYOLO26: https://github.com/LibreYOLO/libreyolo26/tree/47873d71d1b95d3c06532a5bb1ac725984bb1e7c
- Colección con los 30 modelos: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
- Licencia: https://huggingface.co/iky1e/LibreYOLO26l-cls/blob/main/LICENSE
- Avisos y créditos: https://huggingface.co/iky1e/LibreYOLO26l-cls/blob/main/NOTICE
