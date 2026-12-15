# mobilint/resnet152s_gluon_in1k

## Resumen

`mobilint/resnet152s_gluon_in1k` es una conversión y empaquetado del checkpoint `timm/resnet152s.gluon_in1k`, una red neuronal convolucional ResNet-152 con configuración "s" (canales reducidos respecto a la ResNet-152 estándar) entrenada sobre ImageNet-1k. Lo publica mobilint dentro de su catálogo de modelos precompilados para su runtime `mblt`, orientado a aceleradores de inferencia propios (etiqueta `aries-rb`).

El modelo no es un modelo generativo ni un transformer: es un clasificador de imágenes de un solo paso, pensado para ser desplegado en hardware de borde o aceleradores dedicados. Su interés práctico radica en que se distribuye ya compilado en formato MXQv7 (no en safetensors ni GGUF), con modos de ejecución predefinidos (`single`, `multi`, `global4`, `global8`) y una verificación de precisión reproducible: top-1 de 0,80896 sobre las 50.000 imágenes de validación de ImageNet.

La relevancia es acotada y muy específica: es útil para quien integre el runtime de mobilint y necesite un backbone convolucional clásico de clasificación con licencia Apache-2.0, pero no aporta novedades arquitectónicas ni datos de entrenamiento propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet-152 variante "s" (familia Gluon, origen timm) |
| Parametros totales | no disponible (el repositorio ocupa 0,1 GB; el artefacto MXQ pesa 62.735.361 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye precompilado en MXQv7; no se documentan niveles de cuantización) |
| Idiomas soportados | no disponible (tarea de visión, sin componente de texto) |
| Licencia | Apache-2.0 (código timm Apache-2.0; la model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (formato propietario de mobilint); no se publican safetensors ni GGUF |
| Entrada / salida | Imagen -> vector de 1.000 clases ImageNet-1k (inferido de la tarea `image-classification`) |
| Modos de ejecución | `single`, `multi`, `global4`, `global8` |
| SHA-256 del artefacto | `26c44eb8cc703eb32d81db5ba5281b575e0c49da6a07a65f0582114dac0f145e` |
| Librería | `mobilint` |

## Arquitectura y entrenamiento

Se trata de una ResNet-152 en su variante "s" de la familia Gluon, es decir, una red convolucional residual profunda con bloques bottleneck y conexiones de atajo, pero con un ancho de canal reducido respecto a la ResNet-152 canónica. El checkpoint original proviene de `timm/resnet152s.gluon_in1k`, dentro del repositorio `huggingface/pytorch-image-models`. No se documenta en la información disponible el número exacto de parámetros, la estrategia de aumento de datos, el optimizador, el número de épocas ni si hubo fases de ajuste fino.

El entrenamiento se realizó sobre ImageNet-1k, según indica la model card. No hay datos sobre composición del dataset más allá de esa referencia, ni sobre técnicas de regularización (mixup, cutmix, label smoothing) o destilación. La innovación técnica de esta publicación no está en el modelo sino en el pipeline de despliegue: mobilint compila el checkpoint a MXQv7 y lo valida con su release check 1.5.1 (run `20261205T111608Z-ace6ca73`, toolchain `2ce0bc8a4676`), reportando además una métrica de retención de precisión tras la compilación del 99,84448668262941 % en top-1, lo que indica que la conversión apenas degrada la exactitud del checkpoint original.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k (top-1 de 0,80896 sobre 50.000 muestras de validación).
- Extracción de características visuales si se accede a capas intermedias, aunque no está documentado como uso soportado.
- Ejecución en los modos `single`, `multi`, `global4` y `global8`, que permiten distintas configuraciones de paralelismo o reparto de trabajo en el acelerador.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes, modo thinking, audio ni capacidades multilingües: es un clasificador puro.
- No hay soporte documentado de fine-tuning dentro de este repositorio; el artefacto es de solo inferencia.

## Casos de uso

- Clasificación de imágenes en producción sobre aceleradores mobilint: el artefacto MXQv7 se carga directamente en el runtime `mblt` y devuelve la etiqueta ImageNet más probable, sin necesidad de convertir pesos ni de gestionar un framework de deep learning en el dispositivo.
- Filtrado previo en pipelines de visión: usar el modelo como primera etapa para descartar o etiquetar imágenes por categoría antes de pasar a un modelo más costoso (detección, segmentación o un VLM).
- Moderación y triaje de contenido visual: con 1.000 clases genéricas se pueden construir reglas sobre clases sensibles (armas, animales, vehículos, personas) para enrutar casos a revisión humana.
- Indexación y búsqueda de imágenes: emplear las predicciones como etiquetas débiles para organizar catálogos, archivos fotográficos o datasets internos de forma automática.
- Validación de pipelines de cuantización y compilación: al publicarse con métrica de retención de precisión y SHA-256 del artefacto, sirve como referencia reproducible para comprobar que una nueva versión del toolchain no degrada la exactitud.
- Benchmark de hardware de borde: al ser una CNN densa y bien conocida, es un candidato razonable para medir latencia y throughput de un acelerador con una carga de referencia estándar.
- Prototipado académico de clasificación: para experimentos que necesiten un backbone convolucional clásico con licencia permisiva y resultados conocidos en ImageNet, aunque en ese caso conviene usar directamente el checkpoint de timm en PyTorch.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,80896 | ImageNet (validación) | 50.000 |
| Retención de top-1 tras compilación | 99,84448668262941 % | ImageNet (validación) | 50.000 |

Protocolo declarado: `imagenet/imagenet-top1@1`, conjunto `imagenet/val/all-50000`. No se publican resultados de top-5 ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto pesa 62.735.361 bytes (aproximadamente 60 MiB) en formato MXQv7, por lo que la huella de memoria es pequeña, pero no se documenta el consumo real del runtime.
- GPU recomendadas: no disponible. El modelo está orientado a aceleradores mobilint (etiqueta `aries-rb`), no a GPU convencionales.
- Compatibilidad con GPU de consumo: no documentada. Al no publicarse pesos en safetensors ni GGUF, no se puede ejecutar directamente con PyTorch, llama.cpp ni Ollama.
- Opciones de despliegue: runtime `mobilint` con el formato MXQv7 y los modos `single`, `multi`, `global4`, `global8`. vLLM, TGI y llama.cpp no son aplicables (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|---|
| mobilint/resnet152s_gluon_in1k | ResNet-152s (CNN) | no disponible | no aplica | 0,80896 | Apache-2.0 | MXQv7 |
| timm/resnet152s.gluon_in1k | ResNet-152s (CNN) | no disponible | no aplica | no disponible en la información | Apache-2.0 (checkpoint) | PyTorch (safetensors) |
| ResNet-152 estándar (referencia de la familia) | ResNet-152 (CNN) | no disponible en la información | no aplica | no disponible en la información | variable según implementación | variable |

La comparación relevante es con el checkpoint original de timm: misma arquitectura y mismos pesos de partida, pero distinto formato y runtime. Frente a la ResNet-152 canónica, la variante "s" reduce el ancho de canales a cambio de menor coste computacional, lo que explica un top-1 en torno al 80,9 % en lugar de valores superiores. No hay datos suficientes en la información proporcionada para comparar con EfficientNet, ConvNeXt u otras familias.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1.000 clases de ImageNet-1k: no detecta objetos fuera de ese vocabulario ni localiza su posición en la imagen.
- Riesgo de sesgo heredado de ImageNet-1k: el dataset tiene una distribución demográfica y geográfica sesgada, y las clases están desbalanceadas. No se documenta ningún análisis de sesgo ni mitigación.
- Riesgo de error en dominios alejados del entrenamiento (imágenes médicas, industriales, satelitales, baja iluminación); la precisión reportada corresponde únicamente a la validación de ImageNet.
- El formato MXQv7 es propietario de mobilint: el modelo no es portable a otros runtimes sin reconvertir desde el checkpoint original de timm.
- No se documentan términos del dataset de entrenamiento más allá de la referencia a ImageNet-1k; la model card indica que no se registró un hallazgo de términos de dataset en el onboarding.
- La licencia Apache-2.0 permite uso comercial, pero la publicación no otorga derechos adicionales sobre el checkpoint upstream; aplican las condiciones del repositorio timm.
- No hay información sobre cuantización, por lo que no se puede planificar el despliegue en función de un compromiso precisión/memoria conocido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado resultados de terceros que validen el rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/resnet152s_gluon_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/resnet152s.gluon_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el archivo de mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnet152s_gluon_in1k
