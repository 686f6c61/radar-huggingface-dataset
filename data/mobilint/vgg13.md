# mobilint/VGG13

## Resumen

VGG13 es una red neuronal convolucional clásica para clasificación de imágenes, originalmente publicada por el Visual Geometry Group de la Universidad de Oxford y reimplementada en `torchvision`. En este repositorio, el autor `mobilint` distribuye una versión cuantizada del checkpoint `timm/vgg13.tv_in1k` (entrenado sobre ImageNet-1K) en formato MXQv7, pensada para ejecutarse sobre la NPU Aries-RB de Mobilint.

El modelo resuelve el problema de clasificación de imágenes en 1.000 categorías de ImageNet y su interés actual radica en que es un ejemplo de despliegue de un backbone convolucional clásico sobre hardware de aceleración específico (NPU), con un proceso de cuantización y verificación reproducible documentado (release check 1.5.1, toolchain `2ce0bc8a4676`).

No es un modelo de lenguaje ni un transformer: es una CNN de 13 capas convolucionales con aproximadamente 133 millones de parámetros, evaluada sobre las 50.000 muestras de validación de ImageNet con una precisión top-1 de 0,69812.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (VGG13, 13 capas convolucionales) |
| Parametros totales | no disponible en la informacion proporcionada (el checkpoint cuantizado MXQv7 ocupa 133.570.871 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | variante `c0923-asym-gptaq` (cuantizacion asimetrica, formato MXQv7); modos de ejecucion soportados: `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, sin capacidades linguisticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | MXQv7 (directorio `aries-rb/`); modelo base en timm/torchvision |

## Arquitectura y entrenamiento

VGG13 es una red convolucional profunda compuesta por bloques de convoluciones 3x3 con activaciones ReLU y max-pooling, seguidos de capas totalmente conectadas para la clasificacion final. El checkpoint base `timm/vgg13.tv_in1k` proviene de la implementacion de `torchvision` y fue entrenado sobre ImageNet-1K (1.000 clases).

La version distribuida aqui ha sido cuantizada por Mobilint en formato MXQv7 con la variante `c0923-asym-gptaq`, orientada a la NPU Aries-RB. El proceso de release check (version 1.5.1, run `20261205T091501Z-a26627a2`) documenta una retencion de precision top-1 del 99,82 % respecto al modelo original, lo que indica que la cuantizacion introduce una perdida minima de exactitud. El repositorio incluye el hash SHA-256 del artefacto y los hashes de anotaciones y lista de muestras del conjunto de evaluacion, lo que permite reproducir la medicion.

## Capacidades

- Clasificacion de imagenes en 1.000 categorias de ImageNet (top-1 accuracy 0,69812 sobre 50.000 muestras de validacion).
- Inferencia sobre NPU Aries-RB en cuatro modos de ejecucion: `single`, `multi`, `global4` y `global8`.
- Ejecucion determinista y verificable gracias a los hashes publicados en el manifiesto JSON.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de vision generativo ni de salida textual: unicamente devuelve etiquetas de clase.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware Aries-RB: el modelo se carga en formato MXQv7 y se ejecuta en la NPU con los modos `single` o `multi` segun el lote, aprovechando la cuantizacion para reducir el consumo energetico.
- Etiquetado automatico de conjuntos de datos: util para pre-anotar imagenes de catalogo o archivos fotograficos en las 1.000 clases de ImageNet antes de una revision humana.
- Filtrado previo en pipelines de vision: como primera etapa para descartar o enrutar imagenes por categoria antes de modelos mas costosos (deteccion, segmentacion o modelos multimodales).
- Verificacion de cuantizacion en entornos de investigacion: el manifiesto JSON con hashes y metricas permite auditar la fidelidad del proceso de cuantizacion frente al checkpoint original de `torchvision`.
- Benchmark de referencia para NPUs: al ser una arquitectura conocida y ampliamente estudiada, sirve para medir el rendimiento de la toolchain de Mobilint en cargas convolucionales clasicas.
- Clasificacion en el borde (edge) con recursos limitados: el tamano del artefacto (unos 133,5 MB) y la naturaleza convolucional del modelo lo hacen adecuado para dispositivos con presupuesto de memoria reducido, siempre que se disponga de la NPU Aries-RB.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,69812 | ImageNet (validacion) | 50.000 |
| Retencion top-1 frente al modelo base | 99,8169859879897 % | ImageNet (validacion) | 50.000 |

Datos tomados del release check 1.5.1 (run `20261205T091501Z-a26627a2`, toolchain `2ce0bc8a4676`). No se han publicado en la informacion disponible resultados de top-5, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el artefacto MXQv7 ocupa 133.570.871 bytes (aproximadamente 127 MiB).
- GPU recomendadas: no aplica; el modelo esta empaquetado para la NPU Aries-RB de Mobilint y no se documenta ejecucion sobre GPU en la informacion disponible.
- Compatibilidad con GPU de consumo: no disponible; el formato MXQv7 es especifico de la toolchain de Mobilint.
- Opciones de despliegue: libreria `mobilint` con el runtime de Aries-RB; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de clasificacion de imagenes).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/VGG13 (este) | no disponible (artefacto de ~127 MiB) | imagen 224x224 (estandar VGG) | top-1 0,69812 en ImageNet val | BSD-3-Clause | Hugging Face, formato MXQv7 |
| timm/vgg13.tv_in1k | ~133 M (VGG13 estandar) | imagen 224x224 | top-1 ~0,70 en ImageNet-1K (referencia del modelo base) | BSD-3-Clause (torchvision) | timm / torchvision |
| VGG16 (torchvision) | ~138 M | imagen 224x224 | top-1 ~0,716 en ImageNet-1K | BSD-3-Clause | torchvision |
| ResNet-50 (torchvision) | ~25,6 M | imagen 224x224 | top-1 ~0,761 en ImageNet-1K | BSD-3-Clause | torchvision |

Los valores de VGG16 y ResNet-50 son referencias conocidas de la literatura y no provienen de la informacion proporcionada en este repositorio; se incluyen solo como contexto comparativo. No se dispone de datos de latencia ni de consumo energetico para comparar en hardware Aries-RB.

## Limitaciones y advertencias

- El modelo solo realiza clasificacion de imagenes en las 1.000 clases de ImageNet; no genera texto ni responde a instrucciones.
- La precision top-1 (0,69812) es inferior a la de arquitecturas mas modernas como ResNet-50 o ViT, por lo que puede no ser adecuado para tareas que requieran alta exactitud.
- La cuantizacion introduce una perdida de precision minima (retencion del 99,82 %), pero cualquier uso en produccion deberia validarse sobre el dominio concreto de imagenes.
- El formato MXQv7 y la libreria `mobilint` atan el modelo a la NPU Aries-RB; no es portable a GPU o CPU sin reconvertir el checkpoint.
- No se documentan sesgos especificos, pero al estar entrenado sobre ImageNet hereda los sesgos de ese conjunto (desequilibrio de clases, sesgos geograficos y culturales en las anotaciones).
- La licencia BSD-3-Clause permite uso comercial con atribucion y sin endoso; conviene revisar las condiciones del modelo base `timm/vgg13.tv_in1k` y de `torchvision`.
- El repositorio tiene un numero muy bajo de descargas (5) y likes (0), lo que sugiere un uso limitado y poca validacion comunitaria.
- No se proporcionan datos de latencia, throughput ni consumo energetico, imprescindibles para dimensionar un despliegue real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/VGG13
- Carpeta de archivo del modelo (mblt-model-arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/VGG13_IMAGENET1K_V1
- Codigo fuente del modelo base (torchvision): https://github.com/pytorch/vision
- Modelo base en timm: https://huggingface.co/timm/vgg13.tv_in1k
