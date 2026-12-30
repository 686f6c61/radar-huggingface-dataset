# iky1e/LibreYOLO26s-cls

## Resumen

LibreYOLO26s-cls es un clasificador de imágenes derivado de LibreYOLO26, una familia de modelos de visión por ordenador de código abierto publicada por LibreYOLO. Esta variante concreta, alojada por iky1e, es una conversión a Core ML en precisión FP16 del modelo original en PyTorch `LibreYOLO/LibreYOLO26s-cls`, pensada para ejecutarse en iOS 17+ y macOS 14+ con el paquete Swift `LibreYOLO26-Swift`. La versión "s" es la variante pequeña y clasifica una imagen completa en 1.000 categorías de ImageNet.

El modelo resuelve la tarea de clasificación de imagen completa (no detección), devolviendo probabilidades ordenadas sobre las 1.000 clases. La conversión fija la entrada a 224 × 224 píxeles y empaqueta los pesos en formato `.mlpackage` (que Xcode compila a `.mlmodelc`), con un peso total de 6,53 MB. La relevancia práctica está en el despliegue en dispositivos Apple: la conversión reduce la latencia de 3,44 ms en PyTorch FP32 sobre MPS a 0,88 ms en Core ML FP16 con el framework Swift, manteniendo un top-1 prácticamente idéntico (71,10 % frente a 71,00 %, medido sobre un subconjunto de 1.000 imágenes de validación de ImageNet).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de clasificación de imagen (familia LibreYOLO26, variante small); arquitectura interna detallada no disponible |
| Parametros totales | No disponible (el formato empaquetado Core ML FP16 ocupa 6,53 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen fija de 224 × 224 píxeles |
| Tipos de cuantizacion | FP16 (pesos convertidos a Core ML); el modelo base PyTorch se distribuye en FP32 |
| Idiomas soportados | No disponible (modelo de visión; etiquetas en inglés de las 1.000 clases de ImageNet) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML `.mlpackage` (compilado a `.mlmodelc`); modelo base en `.pt` (PyTorch) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base. Se trata de un modelo de clasificación de imágenes por clases y etiquetas de ImageNet (1.000 clases), desarrollo de la familia LibreYOLO26, una línea de modelos de visión de código abierto de LibreYOLO. El modelo base fue creado por Xuban Ceccon y esta versión fue convertida a Core ML FP16 por Kyle Howells. La conversión impone dimensiones de entrada fijas (224 × 224) y metadatos específicos para Swift; los pesos convertidos son solo para inferencia, y el entrenamiento o ajuste fino deben realizarse sobre el upstream LibreYOLO26.

No se ha publicado en la información disponible el número de tokens o imágenes de entrenamiento, la composición del dataset, ni si hubo etapas de ajuste (RLHF/DPO no aplican a clasificación de imagen). No se dispone de innovaciones técnicas destacables más allá de la propia conversión a Core ML FP16 y el envoltorio Swift que gestiona el preprocesado, el recorte central y la devolución de probabilidades ordenadas.

## Capacidades

- Clasificación de imagen completa: devuelve las 1.000 clases de ImageNet con confianza ordenada de mayor a menor.
- Salida configurable: por defecto las 5 etiquetas principales; con `topK: nil` se obtiene la distribución completa.
- Preprocesado integrado: la librería Swift recorta centrado al cuadrado y redimensiona a la entrada fija de 224 × 224.
- Inferencia en dispositivo: ejecución nativa en Core ML sobre iOS 17+ y macOS 14+.
- Reutilización entre fotogramas: el paquete está pensado para cargarse una sola vez fuera del hilo principal y reutilizarse en bucle.
- No incluye detección de objetos, segmentación, generación de texto, razonamiento, tool calling ni capacidades multilingües.
- No dispone de modo de pensamiento ni de salida multimodal más allá de la clasificación.

## Casos de uso

- Clasificación en tiempo real de fotogramas de cámara en iOS: con una latencia medida de 0,88 ms por imagen en Apple M4, el modelo puede clasificar fotogramas en directo sin bloquear la interfaz; la API Swift encaja directamente en un pipeline de captura.
- Etiquetado automático de fototeca en macOS: permite filtrar y agrupar bibliotecas grandes por categoría de ImageNet ejecutando la inferencia en local, sin enviar imágenes a la nube.
- Pre-filtro en aplicaciones de moderación de contenido: dada su baja latencia y tamaño (6,53 MB), puede actuar como primera pasa para descartar imágenes que no requieren análisis adicional con modelos mayores.
- Organización de archivos y medios: integración en utilidades de escritorio o apps Swift para clasificar automáticamente imágenes en carpetas temáticas a partir de las probabilidades ordenadas.
- Verificación visual en asistentes de accesibilidad: descripción breve del contenido de una escena a partir de las etiquetas de alto nivel, útil para narrar lo que ve la cámara en una app de iOS.
- Prototipado académico y pruebas A/B de modelos de visión en Apple Silicon: sirve como punto de referencia FP16 convertido frente al modelo PyTorch original en pruebas de rendimiento con MPS.
- Extracción de características de alto nivel en pipelines de investigación: por su reducido clip de cómputo, permite clasificar lotes de imágenes de conjuntos de validación para estudiar distribuciones de etiquetas.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre 1.000 imágenes etiquetadas del conjunto de validación de ImageNet. La latencia es la mediana de 30 llamadas en caliente de imagen única en un Apple M4 con 16 GB de memoria unificada, incluyendo preprocesado y postprocesado, excluyendo decodificación de archivo y carga.

| Pipeline | Latencia | top-1 % |
|---|---:|---:|
| Swift · Core ML FP16 | 0,88 ms | 71,10 |
| Python · PyTorch FP32 en MPS | 3,44 ms | 71,00 |

El autor advierte de que estos porcentajes sobre subconjunto y tiempos dependientes de hardware pueden diferir de los resultados de validación completa y del rendimiento en otros dispositivos. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; dichos benchmarks no son aplicables a un clasificador de imágenes.

## Requisitos de hardware

- VRAM/unified memory: no se especifica el requisito mínimo; el paquete Core ML FP16 ocupa 6,53 MB, por lo que la inferencia es apta para dispositivos con memoria muy limitada.
- Hardware objetivo: iOS 17+ y macOS 14+, con Apple Silicon o chip Neural Engine. Las mediciones publicadas se hicieron en un Apple M4 con 16 GB de memoria unificada.
- GPU de escritorio (A100, H100, RTX 4090): no aplica; el paquete distribuido es Core ML, orientado a dispositivos Apple. El modelo base PyTorch puede ejecutarse en GPU, pero no se publican requisitos concretos.
- Opciones de despliegue: Core ML (`.mlpackage` compilado a `.mlmodelc`) con el paquete Swift `LibreYOLO26-Swift` v0.1.0; para PyTorch, el modelo base `LibreYOLO/LibreYOLO26s-cls` en `.pt`. No hay conversiones GGUF, vLLM, Ollama ni TGI disponibles en la información.
- Latencia y throughput: 0,88 ms por imagen en Core ML FP16 y 3,44 ms en PyTorch FP32 sobre MPS, en Apple M4.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iky1e/LibreYOLO26s-cls | Clasificador Core ML FP16 | 224 × 224 fija | 1.000 (ImageNet) | Apache 2.0 | Hugging Face, Core ML + Swift |
| LibreYOLO/LibreYOLO26s-cls | Clasificador PyTorch (base) | No disponible | 1.000 (ImageNet) | Apache 2.0 | Hugging Face, `.pt` |
| Otras variantes LibreYOLO26 (30 modelos) | Clasificación/detección de la familia | No disponible | No disponible | No disponible en la información | Colección de Hugging Face |

La colección de iky1e incluye 30 modelos LibreYOLO26 en distintos formatos, pero la información disponible no detalla sus arquitecturas, tamaños ni resultados, por lo que no se puede construir una comparativa numérica con alternativas externas. No hay datos de modelos comparables (como ResNet o EfficientNet) en la información proporcionada.

## Limitaciones y advertencias

- Solo existe el paquete de inferencia: no se pueden entrenar ni ajustar los pesos convertidos; hay que usar el upstream LibreYOLO26.
- La entrada está fijada a 224 × 224 y la librería aplica un recorte central; imágenes con contenido relevante fuera del centro pueden clasificarse peor.
- Clasificación de imagen completa: no localiza objetos ni ofrece detección o segmentación.
- La métrica top-1 del 71,10 % se ha medido sobre un subconjunto de 1.000 imágenes, no sobre la validación completa de ImageNet, y puede no ser representativa.
- Riesgo de alucinación/clasificación errónea inherente a modelos de ImageNet de 1.000 clases: objetos fuera del vocabulario se asignarán a la clase más próxima con cierta confianza.
- Sesgos de ImageNet: desequilibrios de clases y sesgos demográficos y culturales del conjunto de entrenamiento base.
- La latencia depende del dispositivo; los 0,88 ms son específicos de Apple M4 y no se garantizan en otros chips.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo `NOTICE` del repositorio por los créditos de la conversión.
- No se han publicado datos sobre composición del dataset de entrenamiento, número de parámetros ni idiomas; no asumir un rendimiento concreto más allá de los números medidos.

## Enlaces

- Repositorio del modelo: https://huggingface.co/iky1e/LibreYOLO26s-cls
- Modelo base en PyTorch: https://huggingface.co/LibreYOLO/LibreYOLO26s-cls
- Repositorio de upstream LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Librería Swift LibreYOLO26: https://github.com/kylehowells/LibreYOLO26-Swift
- Aplicaciones de ejemplo: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Resultados y protocolo de benchmarks: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Colección con los 30 modelos: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
- Peso original `LibreYOLO26s-cls.pt`: https://huggingface.co/LibreYOLO/LibreYOLO26s-cls/blob/6bfb1006cce3f9e608bd2a7f2a2e4584d883249d/LibreYOLO26s-cls.pt
