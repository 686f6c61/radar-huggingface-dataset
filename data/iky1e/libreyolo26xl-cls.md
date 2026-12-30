# iky1e/LibreYOLO26xl-cls

## Resumen

LibreYOLO26xl-cls es la variante "extra large" del clasificador de imágenes de la familia LibreYOLO26, orientada a clasificación de imagen completa sobre las 1.000 clases de ImageNet. El repositorio analizado no contiene los pesos originales en PyTorch, sino una conversión a Core ML en precisión FP16 realizada por Kyle Howells a partir del modelo base `LibreYOLO/LibreYOLO26xl-cls` de Xuban Ceccon, pensada para ejecutarse en iOS 17+ y macOS 14+ mediante el paquete Swift `LibreYOLO26-Swift`.

La relevancia de esta ficha radica en que documenta un artefacto de despliegue en el ecosistema Apple: un paquete Core ML de 70,91 MB con entrada fija de 224 × 224 píxeles que, según las mediciones del autor de la conversión, alcanza un 81,30 % de top-1 sobre un subconjunto de 1.000 imágenes de validación de ImageNet con una latencia mediana de 2,47 ms en un Apple M4 con 16 GB de memoria unificada. Frente a la ejecución en PyTorch FP32 sobre MPS (10,56 ms y 81,20 % de top-1 en el mismo protocolo), la conversión reduce la latencia aproximadamente un 77 %.

El modelo está publicado bajo licencia Apache 2.0 y su uso previsto es exclusivamente inferencia; para entrenamiento o ajuste fino el autor remite al repositorio upstream de LibreYOLO26. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño total del repo es de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de clasificación de imágenes de la familia LibreYOLO26 (variante extra large); arquitectura interna detallada no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen fija de 224 × 224 píxeles) |
| Tipos de cuantizacion | FP16 (Core ML); el modelo base en PyTorch se distribuye en FP32 |
| Idiomas soportados | no disponible (clasificación de imágenes con etiquetas de ImageNet en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlpackage`, compilado a `.mlmodelc` por Xcode); el modelo base está en PyTorch (`.pt`) |

## Arquitectura y entrenamiento

Se trata de un clasificador de imágenes de la familia LibreYOLO26 en su variante extra large, entrenado sobre ImageNet con 1.000 clases. La model card no detalla el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o épocas, ni si se aplicaron técnicas de ajuste como RLHF o DPO (no aplicables en un clasificador de visión). Tampoco se describe la arquitectura interna (backbone, número de capas, mecanismos de atención) más allá de su pertenencia a la familia LibreYOLO26.

La innovación técnica destacable de este artefacto concreto es la conversión a Core ML en FP16 con dimensiones de imagen fijas y metadatos de modelo para Swift. La conversión fue realizada por Kyle Howells a partir de `LibreYOLO26xl-cls.pt` de Xuban Ceccon. El paquete Core ML ocupa 70,91 MB en total y la API Swift se encarga del preprocesado (incluido un recorte central de la imagen para clasificación) y devuelve probabilidades ordenadas por clase, con un valor por defecto de cinco etiquetas y la opción `topK: nil` para obtener la distribución completa.

## Capacidades

- Clasificación de imágenes completa: asigna una de las 1.000 clases de ImageNet a la imagen de entrada.
- Salida de probabilidades ordenadas por clase, configurable en número de etiquetas (`topK`).
- Preprocesado integrado en la API Swift: recorte central de la imagen y redimensionado a 224 × 224.
- Ejecución nativa en Apple Silicon mediante Core ML, con aceleración por Neural Engine y GPU.
- Inferencia en iOS 17+ y macOS 14+ a través del paquete Swift `LibreYOLO26-Swift` versión 0.1.0.
- Reutilización del modelo cargado entre fotogramas o imágenes sucesivas (carga única fuera del hilo principal).
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni soporte multilingüe más allá de las etiquetas de clase de ImageNet.

## Casos de uso

- Clasificación de fotos en aplicaciones iOS: integrar el `.mlpackage` en un target de Xcode y clasificar imágenes capturadas por la cámara con la API `YOLO26Classification`, aprovechando la latencia de 2,47 ms en M4 para procesar en tiempo real.
- Etiquetado automático de bibliotecas fotográficas en macOS: procesar lotes de imágenes y generar etiquetas top-K para indexación o búsqueda, reutilizando el modelo cargado entre imágenes para evitar el coste de carga.
- Filtrado y moderación de contenido en el dispositivo: clasificar imágenes subidas por el usuario localmente antes de enviarlas a un servidor, lo que reduce el tráfico y preserva la privacidad.
- Preprocesado para pipelines de visión mayores: usar la clasificación como etapa previa para enrutar imágenes hacia modelos especializados (por ejemplo, detectores de objetos o modelos de segmentación) según la clase predicha.
- Prototipado de aplicaciones de visión en Swift: emplear los ejemplos oficiales de `LibreYOLO26-Swift-Examples` como base para validar la integración de Core ML en un proyecto Xcode antes de pasar a producción.
- Evaluación comparativa de rendimiento en dispositivo: reproducir el protocolo de medición del autor (30 llamadas en caliente sobre 1.000 imágenes de validación) para comparar la latencia de Core ML FP16 frente a PyTorch en MPS en hardware Apple concreto.
- Clasificación offline en dispositivos sin conectividad: al ejecutarse íntegramente en local sobre Core ML, el modelo funciona sin acceso a red, adecuado para entornos industriales o de campo.

## Benchmarks y rendimiento

El autor de la conversión publica mediciones sobre un subconjunto de 1.000 imágenes etiquetadas de validación de ImageNet. La latencia es la mediana de 30 llamadas en caliente con una sola imagen en un Apple M4 con 16 GB de memoria unificada, incluyendo preprocesado y postprocesado, y excluyendo la decodificación de ficheros y la carga del modelo.

| Pipeline | Latencia | top-1 % |
|---|---:|---:|
| Swift · Core ML FP16 | 2,47 ms | 81,30 |
| Python · PyTorch FP32 en MPS | 10,56 ms | 81,20 |

El propio autor advierte de que estas puntuaciones sobre subconjunto y los tiempos dependientes del hardware pueden diferir de los resultados de validación completa y del rendimiento en otros dispositivos. No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, top-5, MMLU, HumanEval o GSM8K, que no aplican a un clasificador de imágenes).

## Requisitos de hardware

- Tamaño del paquete Core ML: 70,91 MB en FP16, lo que permite incluirlo en el bundle de una aplicación móvil sin un impacto significativo en el tamaño de la app.
- Entrada fija de 224 × 224 píxeles, lo que acota la memoria de activaciones durante la inferencia.
- Hardware objetivo: Apple Silicon (M4 con 16 GB de memoria unificada en las mediciones publicadas); compatible con iOS 17+ y macOS 14+.
- No se dispone de datos de VRAM ni de requisitos para GPU NVIDIA (A100, H100, RTX 4090); el artefacto está orientado exclusivamente al ecosistema Apple.
- Opciones de despliegue: Core ML mediante el paquete Swift `LibreYOLO26-Swift` 0.1.0, integrado en Xcode como `.mlpackage` compilado a `.mlmodelc`. Para el modelo base en PyTorch se puede usar el repositorio upstream de LibreYOLO26.
- Latencia medida: 2,47 ms por imagen en Apple M4 con Core ML FP16; 10,56 ms en PyTorch FP32 sobre MPS. El throughput no se publica de forma explícita, aunque la latencia por llamada permite estimar varias centenas de imágenes por segundo en el hardware medido.
- No cabe en GPU de consumo NVIDIA mediante este artefacto, ya que el formato Core ML es específico de Apple; el modelo base en PyTorch podría ejecutarse en dichas GPU, pero no se dispone de requisitos de VRAM publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreYOLO26xl-cls (Core ML FP16) | no disponible | Imagen 224 × 224 | 81,30 % top-1 (subconjunto de 1.000 imágenes) | Apache 2.0 | Hugging Face, formato Core ML |
| LibreYOLO26xl-cls (PyTorch FP32) | no disponible | Imagen 224 × 224 | 81,20 % top-1 (mismo subconjunto) | Apache 2.0 | Hugging Face, formato PyTorch |
| Otras variantes de LibreYOLO26 | no disponible | no disponible | no disponible | Apache 2.0 | Colección de 30 modelos en Hugging Face |

No se dispone en la información proporcionada de datos de modelos comparables de otras familias (por ejemplo, ResNet, EfficientNet o ViT) para establecer una comparativa cuantitativa. La única comparación documentada es entre la conversión Core ML FP16 y el modelo base PyTorch FP32 del mismo autor, con la mejora de latencia y la diferencia mínima de top-1 descritas en la sección de benchmarks.

## Limitaciones y advertencias

- El artefacto es solo para inferencia; no debe usarse para entrenamiento ni ajuste fino. Para esas tareas el autor remite al repositorio upstream de LibreYOLO26.
- La entrada está fija a 224 × 224 píxeles y la API Swift aplica un recorte central, lo que puede descartar información relevante en imágenes con sujetos descentrados o relaciones de aspecto extremas.
- Las puntuaciones de top-1 (81,30 %) proceden de un subconjunto de 1.000 imágenes de validación, no de la validación completa de ImageNet, por lo que pueden no ser representativas del rendimiento global.
- Las latencias publicadas corresponden a un Apple M4 con 16 GB de memoria unificada y pueden variar en otros dispositivos Apple.
- El modelo clasifica únicamente entre las 1.000 clases de ImageNet; cualquier objeto fuera de ese vocabulario se asignará a la clase más parecida, con el consiguiente riesgo de etiquetas incorrectas.
- No se han documentado sesgos específicos del modelo en la información disponible, aunque al estar entrenado sobre ImageNet hereda los sesgos de dicho dataset.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el 30 de diciembre de 2026; se trata de un artefacto reciente sin validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de licencia y el fichero NOTICE con los créditos.
- El paquete requiere iOS 17+ o macOS 14+, lo que excluye dispositivos con versiones anteriores del sistema operativo.
- Al integrarlo en Xcode debe mantenerse la estructura de directorios del `.mlpackage` y configurar Core ML Model Class Generation Language como None.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iky1e/LibreYOLO26xl-cls
- Modelo base en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26xl-cls
- Pesos originales en PyTorch: https://huggingface.co/LibreYOLO/LibreYOLO26xl-cls/blob/1102c27bb9be3d27a662d5e2a79361763b6e00e5/LibreYOLO26xl-cls.pt
- Librería Swift: https://github.com/kylehowells/LibreYOLO26-Swift
- Aplicaciones de ejemplo: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Protocolo y resultados completos de benchmarks: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Repositorio upstream de LibreYOLO26: https://github.com/LibreYOLO/libreyolo26/tree/47873d71d1b95d3c06532a5bb1ac725984bb1e7c
- Colección de los 30 modelos: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
