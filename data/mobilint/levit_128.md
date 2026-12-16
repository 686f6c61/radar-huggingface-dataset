# mobilint/LeViT_128

## Resumen

LeViT_128 es una versión cuantizada y empaquetada en formato MXQ del modelo de clasificación de imágenes LeViT-128, publicado por Mobilint bajo el identificador `mobilint/LeViT_128`. El modelo base es `timm/levit_128.fb_dist_in1k`, una red LeViT (Vision Transformer híbrido con convoluciones en las primeras etapas) preentrenada en ImageNet-1k con destilación de un profesor y disponible originalmente en la librería `timm`.

Mobilint distribuye este artefacto como parte de su catálogo de modelos compilados para su toolchain de inferencia (mencionada en la model card como release check 1.5.1, con hash de toolchain `2ce0bc8a4676`), orientado a aceleradores ARIES-RB. El paquete incluye un fichero MXQ de 16.070.532 bytes (aproximadamente 15,3 MiB) con SHA-256 `564c945e4c746430ee788616edf9296d25c446540498cb9df2e3b11d5915d96a` y soporta los modos de núcleo `single`, `multi`, `global4` y `global8`.

Su relevancia es práctica: permite desplegar un clasificador de imágenes ligeros (LeViT-128 tiene del orden de 9 millones de parámetros en su variante original) con precisión top-1 de 0,7811 sobre las 50.000 muestras de validación de ImageNet, manteniendo un 99,53 % de la precisión del modelo de referencia tras la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LeViT (Vision Transformer híbrido con etapas convolucionales), variante 128 |
| Parametros totales | no disponible en la informacion proporcionada (la variante LeViT-128 de timm ronda los 9,2 M, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); no se detallan esquemas de cuantizacion concretos |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | MXQ (MXQv7); el modelo base esta en timm/ONNX segun los tags |
| Tamano del artefacto | 16.070.532 bytes (MXQ) |
| Modos de nucleo soportados | single, multi, global4, global8 |
| Modelo base | timm/levit_128.fb_dist_in1k |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

LeViT (Light Vision Transformer) es una arquitectura de clasificación de imágenes que combina convoluciones en las primeras etapas con mecanismos de atención tipo transformer en las etapas posteriores, con el objetivo de reducir el coste computacional frente a ViT puros manteniendo la capacidad representacional. La variante 128 hace referencia a la dimensión de los canales en la etapa inicial del modelo.

El modelo base `timm/levit_128.fb_dist_in1k` fue entrenado en ImageNet-1k con destilación de conocimiento desde un profesor más grande (de ahí el sufijo `fb_dist`). La model card de Mobilint no detalla el número de tokens ni la composición del dataset de entrenamiento, ni si hubo fases de ajuste adicionales. La innovación destacable de esta publicación es el proceso de compilación y cuantizacion al formato MXQv7 mediante el toolchain de Mobilint, que preserva el 99,53 % de la precisión top-1 del modelo original (0,7811 frente al valor de referencia de timm).

## Capacidades

- Clasificación de imágenes en ImageNet-1k (1.000 clases) con precisión top-1 de 0,7811 sobre el conjunto de validación completo (50.000 muestras).
- Inferencia optimizada para aceleradores ARIES-RB mediante el runtime de Mobilint, con cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) que permiten ajustar el paralelismo o el reparto de trabajo.
- Modelo exclusivamente de visión: no soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de pensamiento (thinking), visión generativa, audio ni otras capacidades multimodales más allá de la clasificación de imágenes.

## Casos de uso

- Clasificación automática de imágenes en pipelines de producción: el modelo puede etiquetar imágenes en 1.000 categorías de ImageNet con una precisión top-1 del 78,11 %, adecuado para tareas de filtrado y organización de catálogos visuales.
- Moderación de contenido basada en categorías visuales: como clasificador ligero (artefacto de ~15 MiB) puede ejecutarse en el borde o en servidores de bajo coste para prefiltrar imágenes antes de modelos más pesados.
- Etiquetado previo para conjuntos de datos: útil para anotar automáticamente grandes volúmenes de imágenes y reducir el trabajo manual de revisión.
- Sistemas de recomendación visual: extraer la clase predominante de una imagen para alimentar motores de búsqueda o recomendación por categoría.
- Clasificación en dispositivos con aceleradores ARIES-RB: el formato MXQ y los modos de núcleo `single`, `multi`, `global4` y `global8` permiten desplegar el modelo en el hardware objetivo de Mobilint con distintos niveles de paralelismo.
- Validación de pipelines de cuantizacion: el artefacto incluye métricas de retención de precisión (99,53 %) y hashes verificables, lo que lo convierte en un caso de referencia para comprobar la fidelidad de una cadena de compilación MXQ.
- Prototipado de clasificadores con `timm`: al derivar de `timm/levit_128.fb_dist_in1k`, permite comparar el rendimiento del modelo original frente a la versión cuantizada en el mismo conjunto de evaluación.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,7811 | ImageNet (validacion) | 50.000 |
| Retencion de top-1 accuracy | 99,53 % | ImageNet (validacion) | 50.000 |

Datos procedentes del release check 1.5.1, run `20261205T102003Z-6820c896`, toolchain `2ce0bc8a4676`. No se han publicado en la informacion disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQ ocupa 16.070.532 bytes (~15,3 MiB), por lo que el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el modelo está compilado para aceleradores ARIES-RB de Mobilint; para ejecución en GPU convencional sería necesario usar el modelo base `timm/levit_128.fb_dist_in1k` en lugar del MXQ.
- Cabe en GPU consumer: sí, por tamaño (un LeViT-128 original ronda los 9 M de parámetros), aunque el formato MXQ requiere el runtime de Mobilint.
- Opciones de despliegue: runtime de Mobilint (librería `mobilint`) con los modos `single`, `multi`, `global4` y `global8`; para el modelo base, `timm` o exportación a ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/LeViT_128 (MXQ) | no disponible (base ~9 M) | imagen 224x224 (estandar timm) | 0,7811 | apache-2.0 | Hugging Face (mobilint) |
| timm/levit_128.fb_dist_in1k | ~9 M (dato no confirmado en la ficha) | imagen 224x224 | no disponible en la informacion | apache-2.0 | Hugging Face (timm) |
| Otras variantes LeViT (p. ej. LeViT-256) | no disponible | imagen 224x224 | no disponible | apache-2.0 | Hugging Face (timm) |

No se dispone en la informacion proporcionada de datos de benchmarks de los modelos comparables, por lo que la comparativa se limita a aspectos de licencia, formato y disponibilidad.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes en las 1.000 clases de ImageNet-1k; no generaliza a categorías fuera de ese conjunto sin reentrenamiento o ajuste fino.
- El artefacto distribuido está en formato MXQv7 y depende del runtime de Mobilint; no es directamente cargable con librerías estándar como `transformers`, `timm` o `onnxruntime` sin el toolchain correspondiente.
- La model card no documenta sesgos específicos del dataset de entrenamiento (ImageNet-1k tiene sesgos conocidos de representación y etiquetado), ni riesgos de alucinación (no aplica a un clasificador, pero sí existe riesgo de clasificación errónea en clases ambiguas).
- La cuantizacion introduce una pérdida de precisión del 0,47 % en top-1 respecto al modelo de referencia; en dominios distintos de ImageNet la degradación podría ser mayor.
- No se especifican restricciones adicionales de uso comercial más allá de la licencia Apache 2.0 del modelo base.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y ausencia de validación comunitaria.
- El tamaño del repositorio se indica como 0.0 GB en los metadatos de Hugging Face, aunque el artefacto MXQ declarado ocupa ~15,3 MiB; conviene verificar la integridad mediante el SHA-256 proporcionado.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/LeViT_128
- Modelo base en timm: https://huggingface.co/timm/levit_128.fb_dist_in1k
- Repositorio de pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/LeViT_128
