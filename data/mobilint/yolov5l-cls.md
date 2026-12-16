# mobilint/YOLOv5l-cls

## Resumen

YOLOv5l-cls es una versión cuantizada y empaquetada para el runtime de Mobilint (formato MXQv7) del modelo de clasificación de imágenes YOLOv5l-cls de Ultralytics. Lo publica la empresa surcoreana Mobilint dentro de su catálogo de modelos optimizados para su hardware ARIES-RB, con el objetivo de ofrecer una variante lista para desplegar en inferencia acelerada sin necesidad de recompilar el modelo original.

El modelo parte de la arquitectura YOLOv5 en su variante "large" configurada como clasificador de imágenes (cabeza `cls` en lugar de detección), y ha sido sometido a un proceso de cuantización asimétrica con GPTQ (variante `c0923-asym-gptq`) para reducir el peso y adaptarlo a los modos de ejecución del acelerador ARIES-RB (`single`, `multi`, `global4`, `global8`). El artefacto final ocupa aproximadamente 27,6 MB (el repositorio completo, 0,3 GB).

Su relevancia es acotada pero práctica: permite evaluar y desplegar un clasificador de imágenes con precisión top-1 del 77,494 % en ImageNet (50.000 muestras) sobre hardware Mobilint, con una retención de precisión del 99,97 % respecto al modelo de referencia, lo que indica que la cuantización introduce una pérdida mínima. No es un modelo de propósito general ni un LLM, sino un componente de visión por computador para pipelines de clasificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv5 (variante large) con cabeza de clasificación de imágenes |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | Cuantización asimétrica GPTQ (variante `c0923-asym-gptq`); formato MXQv7 |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (runtime Mobilint); modelo base en formato Ultralytics/YOLOv5 |
| Tamano del artefacto | 27.642.363 bytes (~27,6 MB) |
| Repositorio | 0,3 GB |
| Modos de ejecución soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 | `88728e4239d2c55ade548295108c0c44965e244b321e84be2ab4fd2616f52c98` |

## Arquitectura y entrenamiento

El modelo deriva de Ultralytics/YOLOv5, una red neuronal convolucional (CNN) de una sola etapa diseñada originalmente para detección de objetos. En esta variante `cls`, la red se emplea como clasificador de imágenes: la cabeza de detección se sustituye por una cabeza de clasificación, manteniendo el backbone y el cuello de la arquitectura YOLOv5 en su escala "large". La información disponible no detalla el número exacto de capas, canales ni parámetros del backbone.

El proceso de adaptación realizado por Mobilint consiste en cuantizar los pesos mediante GPTQ asimétrico y empaquetarlos en el formato MXQv7 para su ejecución en el acelerador ARIES-RB. La model card indica que la evaluación se realizó con la release check 1.5.1 (run `20261205T102621Z-babdf1c7`, toolchain `2ce0bc8a4676`) sobre el conjunto de validación completo de ImageNet (50.000 muestras), obteniendo una precisión top-1 de 0,77494. La retención de precisión respecto al modelo de referencia es del 99,966 %, lo que sugiere que la cuantización apenas degrada el rendimiento. No se proporcionan detalles sobre el dataset de entrenamiento original, el número de épocas, técnicas de aumento de datos ni si hubo ajuste fino tras la cuantización.

## Capacidades

- Clasificación de imágenes en 1.000 categorías de ImageNet (top-1 de 77,494 % en validación).
- Inferencia optimizada para el acelerador ARIES-RB de Mobilint en cuatro modos: `single`, `multi`, `global4` y `global8`.
- Ejecución mediante el runtime `mobilint` (librería declarada en el repositorio).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües, al ser un modelo puramente de visión.
- No dispone de modo "thinking", visión generativa ni audio.

## Casos de uso

- Clasificación automática de imágenes en producción sobre hardware Mobilint: el modelo se integra en el runtime ARIES-RB y clasifica imágenes en las 1.000 clases de ImageNet con una precisión top-1 del 77,5 %, adecuado para tareas de etiquetado automático en entornos con aceleradores Mobilint.
- Filtrado y moderación de contenido visual: como clasificador previo en pipelines de subida de imágenes, permite descartar o etiquetar categorías concretas antes de un análisis más costoso.
- Organización de bibliotecas de imágenes: clasificación masiva de fotografías por categoría en aplicaciones de gestión documental o archivos fotográficos.
- Preetiquetado en flujos de anotación: generar etiquetas iniciales para que anotadores humanos las revisen, acelerando la creación de datasets propios.
- Control de calidad en líneas de inspección visual: clasificación de productos o defectos en categorías predefinidas cuando la tarea se ajusta a las clases de ImageNet o a un conjunto similar.
- Benchmarking de cuantización: servir como referencia para medir la pérdida de precisión introducida por GPTQ asimétrico frente al modelo YOLOv5l-cls original en un entorno ARIES-RB.
- Investigación en eficiencia de inferencia: comparar los modos `single`, `multi`, `global4` y `global8` del acelerador con un modelo de visión estandarizado.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ImageNet (val, 50.000 muestras) | Top-1 accuracy | 0,77494 |
| ImageNet (val, 50.000 muestras) | Retención de top-1 respecto al modelo de referencia | 99,966 % |

No se han publicado resultados de benchmarks adicionales (top-5, latencia, throughput) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 ocupa ~27,6 MB, por lo que el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el modelo está empaquetado para el acelerador ARIES-RB de Mobilint; no se indica compatibilidad con GPUs NVIDIA genéricas en la información disponible.
- Cabe en GPU consumer: sí por tamaño (27,6 MB), aunque la ejecución requiere el runtime `mobilint` y, presumiblemente, hardware ARIES-RB.
- Opciones de despliegue: runtime `mobilint` (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mobilint/YOLOv5l-cls | Clasificador de imágenes (YOLOv5l cuantizado) | no disponible | no aplica | Top-1 ImageNet 77,494 % | GPL-3.0 | Hugging Face (34 descargas) |
| Ultralytics/YOLOv5 (base) | Detección/clasificación de imágenes | no disponible en la información | no aplica | no disponible | GPL-3.0 | GitHub Ultralytics |
| Otros clasificadores ImageNet (p. ej. ResNet-50, EfficientNet) | CNN de clasificación | no disponible en la información | no aplica | no disponible en la información | variable | Hugging Face / torchvision |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; el único dato contrastable es la precisión top-1 del 77,494 % en ImageNet y su retención del 99,97 % frente al modelo de referencia.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft; el uso comercial en productos propietarios requiere revisión legal, ya que GPL-3.0 exige distribuir el código fuente bajo la misma licencia.
- El modelo está empaquetado en formato MXQv7 y depende del runtime `mobilint` y del acelerador ARIES-RB; no es directamente portable a otros frameworks sin reconversión.
- Al ser un clasificador de 1.000 clases de ImageNet, su utilidad fuera de ese dominio es limitada; no detecta objetos ni segmenta, solo asigna una clase global a la imagen.
- La cuantización GPTQ asimétrica, aunque con retención del 99,97 %, puede degradar el rendimiento en clases poco representadas o en imágenes fuera de distribución.
- No se dispone de información sobre sesgos del dataset de entrenamiento original ni sobre su comportamiento en dominios específicos (médico, industrial, satelital).
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí existe riesgo de clasificación errónea con alta confianza en imágenes ambiguas.
- No se documentan requisitos de memoria, latencia ni throughput, lo que dificulta planificar despliegues en producción.
- El repositorio tiene muy poca tracción (34 descargas, 0 likes), lo que reduce la probabilidad de soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv5l-cls
- Repositorio de modelos Mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/YOLOv5l_cls
- YOLOv5 original (Ultralytics): https://github.com/ultralytics/yolov5
