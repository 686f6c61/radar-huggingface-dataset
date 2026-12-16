# mobilint/YOLOv5x-cls

## Resumen

YOLOv5x-cls es una versión cuantizada y compilada del modelo de clasificación de imágenes YOLOv5x de Ultralytics, publicada por Mobilint en su formato propietario MXQv7 para su plataforma de aceleración Aries-RB. No es un modelo de lenguaje: se trata de un clasificador de imágenes derivado de la rama de clasificación de la familia YOLOv5, con pesos adaptados para ejecutarse sobre el hardware de Mobilint mediante su librería `mobilint`.

El modelo está pensado para despliegue en producción sobre aceleradores Aries-RB, con modos de ejecución `single`, `multi`, `global4` y `global8`. En el conjunto de validación completo de ImageNet (50 000 muestras) alcanza una precisión top-1 de 0,78222, con una retención del 99,86 % respecto al modelo base en precisión top-1. El repositorio ocupa aproximadamente 0,6 GB y contiene un artefacto MXQ de 51 367 722 bytes.

Su relevancia radica en que permite ejecutar clasificación de imágenes con un modelo YOLOv5x ya entrenado sobre hardware específico de Mobilint, manteniendo prácticamente intacta la precisión del modelo original tras la cuantización. La licencia GPL-3.0 heredada de Ultralytics condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional YOLOv5x en modo clasificación (derivada de Ultralytics/YOLOv5) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | Cuantización asimétrica GPTAQ (variante `c0923-asym-gptaq`); modos de ejecución `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin componente textual) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el repositorio incluye también referencia a ONNX en las etiquetas |

## Arquitectura y entrenamiento

El modelo es una adaptación cuantizada de YOLOv5x en su variante de clasificación de imágenes, tomando como base el repositorio oficial `Ultralytics/YOLOv5`. La arquitectura subyacente es una CNN con bloques CSP y conexiones residuales, típica de la familia YOLOv5, configurada aquí para producir una predicción de clase sobre la imagen de entrada en lugar de detecciones.

No se dispone de información sobre el procedimiento de entrenamiento original (número de épocas, composición del dataset, aumentos de datos) en la documentación proporcionada. Sí se documenta el proceso de cuantización posterior: la variante `c0923-asym-gptaq` indica cuantización asimétrica con GPTAQ, compilada con la toolchain de Mobilint (hash `2ce0bc8a4676`) y validada en la release check 1.5.1 (run `20261205T102852Z-fcd71ab9`). El artefacto final es un fichero MXQv7 de 51 367 722 bytes con SHA-256 `e451c87fc4821a175a45020c2c04695dd73eaee9807ba03ddd405fd5fcacdb20`.

## Capacidades

- Clasificación de imágenes en un conjunto de clases tipo ImageNet (top-1 sobre 50 000 muestras de validación).
- Ejecución sobre aceleradores Mobilint Aries-RB en cuatro modos: `single`, `multi`, `global4` y `global8`.
- Inferencia con esquema `all` según la configuración de compilación (`inference_scheme: "all"`).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión para clasificación.
- No dispone de modo de visión generativa ni de salida textual; la salida es una distribución de clases.

## Casos de uso

- Clasificación automática de imágenes en pipelines de visión por computador sobre hardware Aries-RB: el modelo se integra mediante la librería `mobilint` y el artefacto MXQ, ofreciendo una precisión top-1 de 0,78222 en ImageNet sin necesidad de reentrenar.
- Moderación y filtrado de contenido visual en entornos con aceleradores Mobilint: la baja huella del artefacto (unos 51 MB en MXQ) permite desplegarlo en dispositivos con recursos limitados.
- Etiquetado asistido de datasets de imágenes: el modelo puede preclasificar lotes de imágenes antes de una revisión humana, acelerando la anotación.
- Sistemas de organización y búsqueda de imágenes por categoría en aplicaciones de archivo o catálogo, aprovechando los modos `multi` y `global4`/`global8` para procesar lotes.
- Clasificación en el borde (edge) en cámaras o dispositivos industriales que incorporen aceleradores Aries-RB, donde se requiere inferencia local sin dependencia de la nube.
- Validación de pipelines de cuantización: el modelo sirve como referencia para comparar la retención de precisión (99,86 % top-1) frente al YOLOv5x original en tareas de clasificación.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Detalles |
|---|---|---|---|
| ImageNet (val, 50 000 muestras) | Top-1 accuracy | 0,78222 | Release check 1.5.1, run `20261205T102852Z-fcd71ab9`, toolchain `2ce0bc8a4676` |
| ImageNet (val, 50 000 muestras) | Retención top-1 | 99,8647 % | Respecto al modelo base |

No se han publicado resultados de benchmarks adicionales (top-5, latencia, throughput) en la información disponible.

## Requisitos de hardware

- El modelo está compilado en formato MXQv7 para aceleradores Mobilint Aries-RB; no se indica soporte para GPU convencionales (NVIDIA, AMD) en la documentación disponible.
- Tamaño del artefacto MXQ: 51 367 722 bytes (aproximadamente 49 MB), lo que reduce los requisitos de memoria frente al modelo original en precisión completa.
- No se dispone de datos de VRAM, GPU recomendadas ni si cabe en GPU de consumo, dado que el destino es hardware Aries-RB.
- Opciones de despliegue: librería `mobilint` con los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLOv5x-cls | no disponible | no aplica | Top-1 ImageNet: 0,78222 | GPL-3.0 | Hugging Face (artefacto MXQv7) |
| Ultralytics/YOLOv5 (base) | no disponible | no aplica | No disponible en la información proporcionada | GPL-3.0 | GitHub / Ultralytics |
| Otras variantes YOLOv5x-cls | no disponible | no aplica | No disponible | GPL-3.0 | Repositorios Ultralytics |

La comparativa se limita al modelo base del que deriva, ya que no se han proporcionado datos de otros clasificadores comparables en la información disponible.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft que pueden afectar al uso comercial y a la distribución de productos derivados; es necesario revisar las condiciones antes de integrarlo en productos propietarios.
- El modelo está atado al hardware y toolchain de Mobilint (Aries-RB, MXQv7); no es portable a otras plataformas sin reconversión.
- La precisión top-1 de 0,78222 en ImageNet implica un margen de error considerable en clasificación fine-grained; no es adecuado para tareas que requieran alta fiabilidad sin verificación adicional.
- No se documentan sesgos del modelo ni evaluación fuera de ImageNet; el rendimiento en dominios distintos (imágenes médicas, industriales, etc.) es desconocido.
- Riesgo de alucinación no aplica en el sentido de modelos generativos, pero sí existe riesgo de clasificaciones erróneas con alta confianza.
- No hay información sobre el dataset de entrenamiento original ni sobre posibles sesgos heredados de ImageNet.
- El modelo no procesa texto ni idiomas; cualquier expectativa multilingüe o de razonamiento es inaplicable.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv5x-cls
- Repositorio de modelos Mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/YOLOv5x_cls
- Repositorio base Ultralytics YOLOv5: https://github.com/ultralytics/yolov5
