# mobilint/VGG16

## Resumen

VGG16 de mobilint es una version cuantizada y compilada del clasico VGG16 de torchvision (ImageNet-1K, variante `timm/vgg16.tv_in1k`), distribuida en formato MXQv7 para su despliegue en el acelerador ARIES-RB de Mobilint. No es un modelo de lenguaje ni un modelo generativo: es un backbone convolucional de clasificacion de imagenes de 16 capas con pesos, compilado para inferencia en hardware especifico con modos de ejecucion `single`, `multi`, `global4` y `global8`.

El paquete tiene un peso de 138.949.302 bytes (aproximadamente 132,5 MiB) para el artefacto MXQ, dentro de un repositorio de 2,1 GB. La evaluacion de release (release check 1.5.1, run `20261205T091501Z-d144dff3`, toolchain `2ce0bc8a4676`) sobre las 50.000 imagenes de validacion de ImageNet reporta una top-1 accuracy de 0,71478, con una retencion del 99,85 % respecto al modelo de referencia.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de cuantizacion con perdida minima de precision para despliegue en el NPU ARIES-RB, y como punto de partida para quien necesite un clasificador ImageNet estandar ya compilado para ese runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (VGG16, 16 capas con pesos; backbone de torchvision/timm) |
| Parametros totales | No disponible en la informacion proporcionada (VGG16 clasico: ~138 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | Variante `asym` (cuantizacion asimetrica) en formato MXQv7; no se detallan esquemas por capa |
| Idiomas soportados | No aplica (clasificacion de imagenes; etiquetas de ImageNet en ingles) |
| Licencia | BSD-3-Clause |
| Formato de pesos | MXQv7 (artefacto compilado de mobilint); el modelo base es `timm/vgg16.tv_in1k` |
| Tamano del artefacto | 138.949.302 bytes (SHA-256 `d1a257f5ddcfc50065027f2b518ccc949149b37a58aaff0efc45f501de3c7dee`) |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Esquema de inferencia | `all` |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

La arquitectura subyacente es VGG16, una red neuronal convolucional feed-forward de 16 capas con parametros (13 convolucionales de 3x3 y 3 totalmente conectadas), con pooling maximo entre bloques y una cabeza de clasificacion de 1.000 clases para ImageNet-1K. El modelo base declarado es `timm/vgg16.tv_in1k`, derivado del original de `pytorch/vision` (VGG16_IMAGENET1K_V1).

No se proporcionan datos sobre el proceso de entrenamiento original (numero de imagenes, epocas, aumentos de datos, receta de optimizacion) ni sobre el procedimiento de cuantizacion aplicado, salvo que la variante es `asym` y que el artefacto se compila con la toolchain de mobilint (hash `2ce0bc8a4676`) para el acelerador ARIES-RB. La unica innovacion tecnica documentada es la propia compilacion a MXQv7 con cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`), que permiten distintos esquemas de paralelismo o reparto de carga en el hardware, y la verificacion de retencion de precision (99,85 % en top-1) tras la cuantizacion.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1K (top-1 de 0,71478 sobre el conjunto de validacion completo).
- Inferencia compilada para el acelerador ARIES-RB de Mobilint en cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`).
- Extraccion de caracteristicas visuales intermedias mediante el backbone convolucional, si el runtime lo permite (no documentado en la model card).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, modo thinking, audio ni vision multimodal.
- No tiene capacidades multilingues: la salida es un indice de clase de ImageNet.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware ARIES-RB: el artefacto MXQv7 esta compilado y verificado para ese acelerador, por lo que se puede desplegar sin pasar por un pipeline de conversion propio, con una top-1 de 0,71478 como referencia de calidad.
- Verificacion de pipelines de cuantizacion: al publicarse la retencion exacta (99,85 %) y el SHA-256 del artefacto, sirve como caso de control para validar que una toolchain de compilacion no degrada la precision mas alla de un umbral dado.
- Clasificacion de imagenes en entornos de borde con NPU dedicado: el tamano del artefacto (132,5 MiB) y la ausencia de dependencias de framework de alto nivel facilitan su integracion en dispositivos con memoria limitada.
- Etiquetado automatico de conjuntos de datos: para lotes de imagenes que deban anotarse con clases de ImageNet antes de un entrenamiento posterior o de un filtrado de calidad.
- Moderacion y triaje visual de bajo nivel: clasificacion rapida de categorias genericas (animales, vehiculos, objetos) en flujos donde no se requiere un modelo multimodal ni descripciones textuales.
- Benchmark de referencia en evaluaciones de hardware: al estar fijados el run de release, la toolchain y el conjunto de evaluacion (50.000 muestras de ImageNet val), permite comparar el rendimiento del ARIES-RB frente a otras plataformas con una linea base estable.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Top-1 accuracy | 0,71478 | ImageNet val, 50.000 muestras | Release check 1.5.1, run `20261205T091501Z-d144dff3`, toolchain `2ce0bc8a4676` |
| Retencion de top-1 | 99,8547 % | ImageNet val | Respecto al modelo de referencia antes de cuantizar |
| Protocolo | `imagenet/imagenet-top1@1` | `imagenet/val/all-50000` | Identidad de datos verificada por SHA-256 de anotaciones y lista de muestras |

No se han publicado en la informacion disponible resultados de latencia, throughput ni comparativas con otros modelos.

## Requisitos de hardware

- El artefacto esta compilado especificamente para el acelerador ARIES-RB de Mobilint; no se documenta ejecucion en GPU convencional ni en CPU.
- Tamano del artefacto MXQ: 138.949.302 bytes (aproximadamente 132,5 MiB), lo que da una cota inferior de memoria para los pesos.
- VRAM o memoria del dispositivo: no disponible en la informacion proporcionada.
- GPU recomendadas: no aplica; el formato MXQv7 no es un formato estandar de GPU (no es safetensors ni GGUF).
- Opciones de despliegue: runtime de mobilint (libreria `mobilint`) sobre ARIES-RB; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| mobilint/VGG16 (este) | No disponible (VGG16 clasico ~138 M) | Imagen 224x224 (estandar VGG) | 0,71478 (val, 50.000) | BSD-3-Clause | MXQv7 para ARIES-RB |
| timm/vgg16.tv_in1k (modelo base) | No disponible (~138 M) | Imagen 224x224 | No disponible en la informacion | BSD-3-Clause (heredada de torchvision) | Pesos PyTorch via timm |
| Otras variantes VGG16 de torchvision | No disponible (~138 M) | Imagen 224x224 | No disponible en la informacion | BSD-3-Clause | Pesos PyTorch |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa mas alla del propio resultado de este artefacto.

## Limitaciones y advertencias

- El modelo solo realiza clasificacion en las 1.000 clases de ImageNet; no genera texto ni descripciones, y no debe usarse como modelo de lenguaje.
- La top-1 de 0,71478 es la de un VGG16 estandar en ImageNet; queda por debajo de arquitecturas modernas (ConvNeXt, ViT, EfficientNet) en la misma tarea.
- El artefacto esta acoplado al hardware ARIES-RB y a la toolchain de mobilint (hash `2ce0bc8a4676`); no es portable a GPU o CPU sin reconversion.
- La cuantizacion es asimetrica (`asym`) y no se documentan los esquemas por capa ni el impacto en clases concretas; la retencion global del 99,85 % no garantiza el mismo comportamiento en todas las categorias.
- Sesgos conocidos: los heredados de ImageNet-1K (sesgo hacia categorias occidentales, objetos presentes en el dataset, ausencia de clases fuera de las 1.000 etiquetas).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si hay riesgo de clasificaciones erroneas con alta confianza en imagenes fuera de dominio.
- La licencia BSD-3-Clause permite uso comercial con atribucion y sin endoso; conviene revisar los terminos del runtime de mobilint, que no se detallan en la model card.
- El repositorio tiene 2,1 GB frente a un artefacto MXQ de 132,5 MiB, lo que sugiere contenido adicional no descrito; conviene inspeccionar el repo antes de integrarlo en produccion.
- El modelo se publica con 2 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre el artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/VGG16
- Repositorio de artefactos de mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/VGG16_IMAGENET1K_V1
- Codigo fuente del modelo original: https://github.com/pytorch/vision
- Modelo base en timm: https://huggingface.co/timm/vgg16.tv_in1k
