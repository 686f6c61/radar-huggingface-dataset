# mobilint/swin_large_patch4_window7_224_ms_in22k_ft_in1k

## Resumen

`mobilint/swin_large_patch4_window7_224_ms_in22k_ft_in1k` es una exportación del modelo de clasificación de imágenes Swin-Large (variante `patch4_window7_224`, preentrenada en ImageNet-22k y ajustada en ImageNet-1k) publicada por Mobilint a partir del checkpoint original de la librería `timm` de Hugging Face. El modelo se distribuye en formato propietario MXQv7, pensado para ejecutarse sobre el acelerador de inferencia Aries-RB de Mobilint, e incluye una verificación de release con una exactitud top-1 de 0,86284 sobre las 50.000 imágenes de validación de ImageNet.

Swin-Large es una red neuronal de tipo Vision Transformer jerárquica con ventanas desplazadas (*shifted windows*), con aproximadamente 197 millones de parámetros y una resolución de entrada fija de 224×224 píxeles. La relevancia de esta ficha radica en que no se trata de un modelo de lenguaje, sino de un *backbone* de visión empaquetado para despliegue en hardware específico: la información disponible es la del *release check* de Mobilint, no una *model card* completa con detalles de entrenamiento o hiperparámetros.

El repositorio ocupa 0,3 GB y el archivo MXQ principal pesa 286.497.972 bytes. La licencia declarada en la *model card* es MIT, aunque el código de `timm` del que procede se distribuye bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer (Vision Transformer jerarquico con shifted windows), variante large, patch 4, window 7, resolucion 224 |
| Parametros totales | no disponible en la informacion proporcionada (el nombre "swin_large" corresponde historicamente a ~197 M, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato propietario MXQv7 con modos de ejecucion `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT declarada en la model card; el codigo de timm es Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto propietario de Mobilint, 286.497.972 bytes, SHA-256 `4af0be13...59321c3f`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Swin Transformer en su configuración *large* con parches de 4×4 y ventanas de atención de 7×7 sobre entradas de 224×224 píxeles. Swin introduce una jerarquía de mapas de características mediante *patch merging* y limita la autoatención a ventanas locales que se desplazan entre bloques consecutivos, lo que reduce el coste cuadrático respecto a un ViT estándar y permite procesar resoluciones mayores con un coste manejable. El checkpoint procede de `timm/swin_large_patch4_window7_224.ms_in22k_ft_in1k`, es decir, preentrenamiento en ImageNet-22k seguido de ajuste fino en ImageNet-1k.

La información disponible no detalla el número de tokens, la composición del dataset ni si se aplicaron técnicas de regularización adicionales como *mixup*, *cutmix* o *stochastic depth*. Tampoco se documenta el proceso de conversión a MXQv7 ni los detalles del compilador de Mobilint (toolchain hash `2ce0bc8a4676`, release 1.5.1). El artefacto se publica con `inference_scheme: "all"` y soporte para cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`), lo que sugiere distintas estrategias de reparto de la carga entre núcleos o *cores* del acelerador Aries-RB.

## Capacidades

- Clasificación de imágenes a resolución fija 224×224 en el conjunto de 1.000 clases de ImageNet-1k.
- Extracción de características visuales jerárquicas (útil como *backbone* para detección, segmentación o *retrieval*, aunque no se documenta explícitamente en la ficha).
- Inferencia optimizada para el acelerador Aries-RB de Mobilint mediante el formato MXQv7 y la librería `mobilint`.
- Soporte de cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) que permiten ajustar el reparto de la inferencia según el hardware disponible.
- No dispone de soporte de *tool calling*, agentes, razonamiento multi-paso, capacidades multilingües ni visión generativa: es un clasificador de imágenes puro.
- No se documentan capacidades de *thinking mode*, audio, vídeo ni generación de texto.

## Casos de uso

- Clasificación automática de imágenes en producción: el modelo puede etiquetar imágenes de 224×224 en una de las 1.000 clases de ImageNet con una exactitud top-1 de 0,86284, suficiente para tareas de filtrado, moderación o etiquetado preliminar en pipelines de visión.
- Backbone para fine-tuning en dominios específicos: al proceder de un checkpoint preentrenado en ImageNet-22k y ajustado en ImageNet-1k, es un punto de partida habitual para transferir a datasets propios de inspección industrial, imágenes médicas o reconocimiento de productos.
- Despliegue en el acelerador Aries-RB de Mobilint: el formato MXQv7 y los modos `single`/`multi`/`global4`/`global8` están pensados para ejecutar el modelo en ese hardware, por lo que encaja en dispositivos de borde o servidores con esa aceleración.
- Sistemas de búsqueda visual y recuperación de imágenes: las características del último bloque pueden usarse como embedding para indexar y recuperar imágenes similares en catálogos o archivos fotográficos.
- Preetiquetado en pipelines de anotación: el modelo puede generar etiquetas automáticas sobre grandes volúmenes de imágenes para reducir el trabajo manual antes de una revisión humana.
- Clasificación de contenido en plataformas: como filtro de primera pasada para detectar categorías de ImageNet (por ejemplo, objetos, animales o escenas) antes de aplicar modelos más específicos o costosos.
- Benchmarking de hardware de inferencia: el *release check* con exactitud top-1 y porcentaje de retención (99,965 %) permite comparar el rendimiento del acelerador Aries-RB frente a otras plataformas con el mismo checkpoint.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Top-1 accuracy | 0,86284 | ImageNet, 50.000 muestras de validacion | Release check 1.5.1, run `20261205T111608Z-5b1a1da1` |
| Retencion top-1 | 99,96524318187085 % | ImageNet | Respecto al checkpoint de referencia |
| Top-5 accuracy | no disponible | no disponible | No publicado en la informacion disponible |

No se han publicado resultados de benchmarks adicionales (por ejemplo, en tareas de detección o segmentación) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El artefacto MXQv7 ocupa 286.497.972 bytes (~273 MiB) en disco, pero no se especifica el consumo de memoria en ejecución.
- GPU recomendadas: no disponible. El modelo está empaquetado para el acelerador Aries-RB de Mobilint, no para GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible. Al no distribuirse en formatos estándar (safetensors, GGUF, ONNX) en esta ficha, no se puede confirmar su ejecución en RTX 4090 u otras GPU de consumo sin una conversión previa.
- Opciones de despliegue: librería `mobilint` sobre hardware Aries-RB. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni otros *runtimes* estándar.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/swin_large_patch4_window7_224_ms_in22k_ft_in1k | no disponible en la ficha (Swin-Large, ~197 M segun la arquitectura de referencia) | Imagen 224x224 | Top-1 0,86284 en ImageNet (release check) | MIT (checkpoint); Apache-2.0 (codigo timm) | Formato MXQv7 para Aries-RB |
| timm/swin_large_patch4_window7_224.ms_in22k_ft_in1k | ~197 M (arquitectura de referencia) | Imagen 224x224 | no disponible en la informacion proporcionada | MIT (checkpoint); Apache-2.0 (codigo) | Pesos timm/PyTorch en Hugging Face |
| ViT-Large/16 (por ejemplo, google/vit-large-patch16-224-in21k) | ~307 M (arquitectura de referencia) | Imagen 224x224 | no disponible en la informacion proporcionada | Apache-2.0 (segun el modelo de referencia) | Pesos PyTorch en Hugging Face |
| ConvNeXt-Large | ~198 M (arquitectura de referencia) | Imagen 224x224 | no disponible en la informacion proporcionada | MIT/CC-BY (segun variante) | Pesos PyTorch en Hugging Face |

Nota: los datos de parámetros y licencias de los modelos comparables proceden del conocimiento general de la arquitectura y no están confirmados en la información proporcionada; se indican como referencia orientativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible. Al entrenarse sobre ImageNet-22k e ImageNet-1k, es esperable que herede los sesgos de esas bases de datos (predominancia de clases occidentales, sesgo geográfico y de representación), aunque la ficha no lo detalla.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos generativos, pero sí existe riesgo de clasificación errónea en clases ambiguas o poco representadas; la exactitud top-1 de 0,86284 implica un 13,7 % de errores en ImageNet.
- Limitaciones de contexto o idioma: no aplica (modelo de visión). La entrada está restringida a 224×224 píxeles; resoluciones distintas requerirán redimensionado previo.
- Restricciones de licencia: la *model card* declara MIT, pero el código de `timm` del que procede se distribuye bajo Apache-2.0 y la publicación "no otorga derechos adicionales". Conviene revisar ambas licencias antes de uso comercial. No se registraron términos de dataset en el *onboarding*, por lo que el uso de los datos de entrenamiento (ImageNet-22k, ImageNet-1k) debe verificarse por separado.
- Formato propietario: el artefacto MXQv7 solo es utilizable con la librería `mobilint` y el hardware Aries-RB; no hay pesos en safetensors, GGUF u ONNX en este repositorio, lo que limita la portabilidad.
- Caveat para producción: el modelo se publica con 0 descargas y 0 *likes* en el momento de la consulta, y la información de la ficha es escasa (sin detalles de entrenamiento, cuantización ni latencia). Se recomienda validar el rendimiento en el hardware objetivo antes de desplegarlo.
- El repositorio tiene un tamaño de 0,3 GB, coherente con el archivo MXQ de ~273 MiB, pero no se documenta si incluye otros artefactos auxiliares.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/swin_large_patch4_window7_224_ms_in22k_ft_in1k
- Checkpoint original en timm: https://huggingface.co/timm/swin_large_patch4_window7_224.ms_in22k_ft_in1k
- Repositorio de código timm: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/swin_large_patch4_window7_224_ms_in22k_ft_in1k
