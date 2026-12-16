# mobilint/YOLO26x-cls

## Resumen

YOLO26x-cls es la variante de clasificación de imágenes del modelo YOLO26 en su escala "x" (extra grande), publicada por Mobilint como un artefacto cuantizado y compilado para su plataforma de aceleración NPU Aries-RB. El modelo deriva del YOLO26 de Ultralytics (base_model: Ultralytics/YOLO26) y se distribuye en formato propietario MXQv7 (MXQ), no en pesos estándar de PyTorch ni ONNX, pese a que la etiqueta `onnx` figure en los metadatos del repositorio.

El propósito del artefacto es ofrecer una versión lista para despliegue en hardware Mobilint con modos de ejecución predefinidos (`single`, `multi`, `global4`, `global8`), acompañada de una verificación de release reproducible con hash de toolchain y de datos de evaluación. En ImageNet (50 000 muestras) reporta una top-1 accuracy de 0,79552, con una retención del 99,56 % respecto al modelo base, lo que indica una pérdida mínima de precisión tras la cuantización.

Su relevancia es acotada: no es un modelo de propósito general para desarrolladores que quieran ejecutarlo en GPU o CPU convencionales, sino un binario de inferencia específico para el stack de Mobilint, útil para evaluar el rendimiento de esa plataforma en tareas de clasificación de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de clasificación de imágenes derivada de YOLO26 (Ultralytics), escala x; detalles internos de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | Cuantización incluida en el artefacto MXQv7 (base_model_relation: quantized); esquemas concretos (INT8, etc.) no disponibles |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; etiquetas de clase de ImageNet en inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (MXQ, formato propietario de Mobilint); tamaño del artefacto 32 455 856 bytes; repo de 0,4 GB |
| Modos de ejecución soportados | single, multi, global4, global8 |
| Librería | mobilint |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

El modelo es una red convolucional de clasificación de imágenes derivada de Ultralytics YOLO26, en su variante de escala x. La model card no documenta la arquitectura interna (número de capas, canales, bloque de atención o cabezal de clasificación), ni el número de parámetros, ni el dataset o número de tokens/imágenes de entrenamiento. Tampoco se indica si hubo destilación, recorte de modelo o ajuste fino respecto al YOLO26 base.

La innovación destacable del artefacto no está en la arquitectura sino en el proceso de compilación y cuantización para la NPU Aries-RB de Mobilint: el modelo se empaqueta en formato MXQv7 con cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) y se acompaña de una verificación de release (release 1.5.1, run `20261205T091500Z-85c83cfd`, toolchain `2ce0bc8a4676`) con hashes SHA-256 del artefacto y de las anotaciones y listas de muestras de evaluación, lo que permite reproducibilidad de la medición. La retención de top-1 accuracy del 99,56 % respecto al modelo base sugiere que la cuantización introduce una degradación muy pequeña.

## Capacidades

- Clasificación de imágenes en clases de ImageNet (1 000 categorías estándar), con top-1 accuracy de 0,79552 sobre las 50 000 muestras de validación.
- Inferencia optimizada para la NPU Aries-RB de Mobilint mediante el runtime `mobilint` y el formato MXQv7.
- Ejecución en cuatro modos de compilación (`single`, `multi`, `global4`, `global8`), orientados a distintos esquemas de paralelización o agrupación de operaciones en el acelerador.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es exclusivamente un clasificador de imagen.
- No se documentan capacidades de detección, segmentación ni visión-lenguaje; la variante `-cls` se limita a clasificación.

## Casos de uso

- Clasificación automática de imágenes en producción sobre hardware Mobilint: el artefacto MXQv7 está compilado para la NPU Aries-RB, por lo que se integra directamente en el runtime `mobilint` sin conversión adicional, con una precisión top-1 de 0,79552 en ImageNet.
- Filtrado y enrutado de imágenes en pipelines de datos: usar el clasificador para etiquetar o descartar imágenes por categoría antes de etapas más costosas (detección, OCR, modelos generativos), aprovechando su bajo coste de inferencia en NPU.
- Moderación y control de contenido por categoría: clasificar imágenes entrantes en las clases de ImageNet para aplicar reglas de negocio o disparar revisiones humanas en categorías sensibles.
- Verificación de releases y regresión de modelos: el repositorio incluye hashes de artefacto, anotaciones y listas de muestras, lo que permite reproducir la evaluación y detectar degradaciones entre versiones del toolchain.
- Benchmarking de la plataforma Aries-RB: emplear el modelo como carga de referencia de clasificación para medir latencia y throughput de la NPU en los cuatro modos soportados (`single`, `multi`, `global4`, `global8`).
- Clasificación en dispositivos de borde con acelerador Mobilint: escenarios de cámara o sensor donde se requiere clasificación local sin depender de GPU de servidor, siempre que el hardware sea compatible con Aries-RB.
- Etiquetado asistido para conjuntos de datos propios: preetiquetar imágenes con las clases de ImageNet y revisar manualmente solo las predicciones de baja confianza, reduciendo el coste de anotación.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,79552 | ImageNet (val) | 50 000 |
| Retención de top-1 respecto al base | 99,56 % | ImageNet (val) | 50 000 |

Datos de la verificación de release 1.5.1 (run `20261205T091500Z-85c83cfd`, toolchain `2ce0bc8a4676`). No se han publicado resultados de benchmarks adicionales (top-5, latencia, throughput) en la información disponible.

## Requisitos de hardware

- El artefacto está compilado para la NPU Aries-RB de Mobilint; no se documenta soporte para GPU NVIDIA, CPU genérica ni otros aceleradores.
- VRAM y memoria del acelerador: no disponibles. El tamaño del artefacto MXQ es de 32 455 856 bytes (unos 31 MB), lo que da una cota inferior de memoria para los pesos, pero no se especifica el consumo total en ejecución.
- GPU recomendadas: no aplica; el despliegue previsto es sobre hardware Mobilint con runtime `mobilint`.
- No se indica compatibilidad con GPU de consumo (RTX 4090, etc.) ni con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26x-cls (Mobilint) | no disponible | no aplica | Top-1 ImageNet 0,79552 | AGPL-3.0 | Hugging Face, formato MXQv7 para Aries-RB |
| Ultralytics YOLO26 (base) | no disponible | no aplica | no disponible en la información | AGPL-3.0 | Ultralytics / GitHub |
| Otras variantes cls de YOLO (n/s/m/l) | no disponible | no aplica | no disponible en la información | AGPL-3.0 | Ultralytics |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- El artefacto está atado a la NPU Aries-RB y al runtime `mobilint`; no es portable a GPU, CPU u otros aceleradores sin reconversión desde el modelo base.
- El formato MXQv7 es propietario y no estándar; las herramientas habituales (PyTorch, ONNX Runtime, TensorRT) no lo consumen directamente.
- La licencia AGPL-3.0 impone obligaciones copyleft fuertes: el uso en servicios en red puede exigir la publicación del código fuente de la aplicación que lo integra. Es un caveat crítico para uso comercial cerrado.
- No se documentan sesgos, composición del dataset de entrenamiento ni evaluación fuera de ImageNet; el rendimiento en dominios distintos (imágenes médicas, industriales, satelitales) es desconocido.
- Riesgo de alucinación de etiquetas: como todo clasificador cerrado, asignará siempre una de las 1 000 clases de ImageNet aunque la imagen no pertenezca a ninguna, sin mecanismo de rechazo documentado.
- No hay información sobre parámetros, arquitectura interna ni requisitos de memoria en ejecución, lo que dificulta la planificación de capacidad.
- El repositorio tiene 12 descargas y 0 likes en el momento de la consulta; el ecosistema y el soporte de la comunidad son muy limitados.
- La etiqueta `onnx` aparece en los metadatos, pero el formato real del artefacto es MXQv7; conviene no asumir compatibilidad ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLO26x-cls
- Repositorio de artefactos Mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/YOLO26x_cls
- Ultralytics (modelo base): https://github.com/ultralytics/ultralytics
