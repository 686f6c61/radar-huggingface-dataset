# mobilint/YOLOv8x-cls

## Resumen

`mobilint/YOLOv8x-cls` es una versión cuantizada y compilada del modelo de clasificación de imágenes YOLOv8x-cls de Ultralytics, publicada por Mobilint para su plataforma de aceleración ARIES-RB. No se distribuye como pesos estándar de PyTorch, sino como un artefacto MXQv7 (formato propietario de Mobilint) generado por su toolchain de compilación, con modos de ejecución `single`, `multi`, `global4` y `global8`.

El modelo resuelve clasificación de imágenes a nivel de imagen completa (pipeline `image-classification`), con una precisión top-1 de 0,78864 sobre el conjunto de validación de ImageNet (50 000 muestras), según el release check 1.5.1. La retención de precisión respecto al modelo base es del 99,805 %, lo que indica una pérdida mínima por la cuantización aplicada.

Es relevante para desarrolladores que despliegan cargas de trabajo de visión en hardware específico de Mobilint, ya que el artefacto está listo para ejecutarse en el runtime `mobilint` sin necesidad de recompilar. Para uso en GPU convencional, en cambio, conviene acudir directamente al modelo base de Ultralytics.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN tipo YOLOv8 (variante de clasificación, YOLOv8x-cls) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | Cuantización propietaria de Mobilint (variante `c0923-asym`), formato MXQv7 |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (artefacto propietario de Mobilint); el modelo base está en formato Ultralytics/PyTorch |
| Tamaño del artefacto | 61 015 055 bytes (aproximadamente 61 MB) en el archivo MXQ |
| Tamaño del repositorio | 0,7 GB |
| Modos de ejecución soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 del artefacto | `56418f0388b7273773562d264a47ce00015b8087146a511c82d04a8421f7c1c7` |

## Arquitectura y entrenamiento

El modelo base es YOLOv8x-cls de Ultralytics, la variante de mayor tamaño de la familia YOLOv8 dedicada a clasificación de imágenes. YOLOv8 emplea una red neuronal convolucional con bloques CSP y un cabezal de clasificación, entrenada por Ultralytics sobre ImageNet y otros conjuntos de visión. No se dispone en la información proporcionada de detalles sobre el número de tokens, composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un modelo de visión).

La innovación técnica relevante de esta publicación es el proceso de cuantización y compilación de Mobilint: el modelo se transforma a la variante `c0923-asym` y se compila con el toolchain `2ce0bc8a4676` al formato MXQv7, con soporte para cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) sobre el acelerador ARIES-RB. El release check 1.5.1 reporta una retención de precisión top-1 del 99,805 % respecto al modelo de referencia, lo que sugiere que la cuantización introduce una degradación muy pequeña.

## Capacidades

- Clasificación de imágenes a nivel de imagen completa (pipeline `image-classification`).
- Inferencia en cuatro modos de ejecución sobre hardware ARIES-RB: `single`, `multi`, `global4` y `global8`.
- Ejecución mediante la librería `mobilint` y el runtime asociado al formato MXQv7.
- No dispone de generación de texto, razonamiento, código, matemáticas ni capacidades multilingües.
- No soporta tool calling, function calling ni agentes multi-paso.
- No dispone de modo de razonamiento (thinking), visión generativa, audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes en producción sobre aceleradores Mobilint ARIES-RB: el artefacto MXQv7 está compilado y verificado para ejecutarse directamente en el runtime `mobilint`, sin recompilación, lo que simplifica el despliegue en entornos con ese hardware.
- Filtrado y moderación de contenido visual: el modelo asigna una clase ImageNet a cada imagen, útil para preclasificar grandes volúmenes de imágenes antes de un análisis más profundo.
- Organización automática de bibliotecas de imágenes: clasificación de fotografías en categorías para etiquetado, búsqueda y archivado.
- Control de calidad en líneas de inspección visual: clasificación de productos o piezas en categorías predefinidas cuando las clases de interés coinciden con las de ImageNet o se ha reentrenado el modelo base.
- Evaluación comparativa de cuantización: el artefacto incluye métricas de retención de precisión (99,805 %) que permiten auditar el impacto de la cuantización frente al modelo base de Ultralytics.
- Prototipado de pipelines de visión en el ecosistema Mobilint: validación de la cadena de compilación y ejecución (toolchain, modos `single`/`multi`/`global4`/`global8`) antes de pasar a modelos propios.
- Investigación en eficiencia de inferencia: comparación de los cuatro modos de ejecución sobre el mismo modelo para medir compromisos entre latencia y precisión.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet | top-1 accuracy | 0,78864 | ImageNet val, 50 000 muestras | Release check 1.5.1, run `20261205T091501Z-ff1f9f03`, toolchain `2ce0bc8a4676` |
| Retención de precisión | top-1 retention | 99,805 % | — | Respecto al modelo de referencia |

No se han publicado resultados de benchmarks adicionales (top-5, latencia, throughput) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el artefacto MXQ ocupa aproximadamente 61 MB, pero el consumo de memoria en ejecución depende del runtime y del modo (`single`, `multi`, `global4`, `global8`).
- GPU recomendadas: el artefacto está compilado para el acelerador Mobilint ARIES-RB; no se indica compatibilidad con GPU convencionales (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: no disponible; el formato MXQv7 no es ejecutable directamente en CUDA sin el runtime de Mobilint.
- Opciones de despliegue: librería `mobilint` con el runtime asociado al formato MXQv7. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLOv8x-cls | no disponible | no aplica | top-1 0,78864 en ImageNet (50 000 muestras) | AGPL-3.0 | Hugging Face, formato MXQv7 para ARIES-RB |
| Ultralytics/YOLOv8x-cls (modelo base) | no disponible | no aplica | no disponible en la información proporcionada | AGPL-3.0 | Ultralytics / GitHub |
| Otras variantes YOLOv8-cls (n/s/m/l) | no disponible | no aplica | no disponible en la información proporcionada | AGPL-3.0 | Ultralytics / GitHub |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas de clasificación de imágenes como ResNet, EfficientNet o ViT.

## Limitaciones y advertencias

- El artefacto está compilado específicamente para el acelerador Mobilint ARIES-RB; no es portable a GPU convencionales sin el runtime propietario.
- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso en servicios en red puede requerir la publicación del código fuente modificado. Es una restricción relevante para uso comercial cerrado.
- El modelo está limitado a clasificación de imágenes; no ofrece generación de texto, razonamiento ni capacidades multimodales.
- La precisión top-1 de 0,78864 sobre ImageNet implica un margen de error considerable (aproximadamente 21 % de clasificaciones incorrectas en top-1); no es adecuado para tareas de alta criticidad sin validación adicional.
- No se dispone de información sobre sesgos del modelo base ni sobre el conjunto de entrenamiento de YOLOv8x-cls en la documentación proporcionada.
- El repositorio tiene un tamaño de 0,7 GB, considerablemente mayor que el artefacto MXQ (61 MB), lo que sugiere la presencia de archivos adicionales no detallados en la información disponible.
- No se han publicado datos de latencia, throughput ni consumo de memoria en ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv8x-cls
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/YOLOv8x_cls
- Código fuente de Ultralytics: https://github.com/ultralytics/ultralytics
