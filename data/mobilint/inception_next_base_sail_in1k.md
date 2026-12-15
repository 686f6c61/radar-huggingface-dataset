# mobilint/inception_next_base_sail_in1k

## Resumen

`mobilint/inception_next_base_sail_in1k` es una conversión del checkpoint `timm/inception_next_base.sail_in1k` de la librería `pytorch-image-models` (timm), publicada por Mobilint en formato MXQv7 para su uso en su toolchain y en el acelerador Aries-RB. Se trata de un modelo de clasificación de imágenes de la familia InceptionNeXt (arquitectura híbrida basada en convoluciones Inception y bloques tipo ConvNeXt con kernel grande), entrenado sobre ImageNet-1k y distribuido con licencia Apache-2.0.

El modelo no es de propósito general ni generativo: es un clasificador de imágenes de 1.000 clases, pensado para inferencia de visión por computador. Su relevancia radica en que Mobilint lo publica como artefacto ya compilado y verificado (release check 1.5.1), con métricas reproducibles sobre el conjunto de validación de ImageNet (50.000 muestras) y un SHA-256 documentado, lo que facilita su integración en pipelines de despliegue sobre hardware Aries-RB.

El repositorio ocupa aproximadamente 0,1 GB y el artefacto MXQ principal pesa 90.701.987 bytes. No se proporcionan datos de parámetros totales, longitud de contexto (no aplica a un clasificador) ni idiomas, ya que la tarea es puramente visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | InceptionNeXt (hibrida Inception + ConvNeXt, variante base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7; modos soportados: single, multi, global4, global8) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (ONNX/MXQ compilado para toolchain Mobilint); checkpoint original en timm |
| Tamano del artefacto | 90.701.987 bytes (~0,1 GB) |
| SHA-256 | f318e31d151e2a5f40c62b11e0dd0f02cde823736448e88011620a7574239601 |
| Dataset de entrenamiento | ImageNet-1k |
| Top-1 accuracy (ImageNet, 50.000 muestras) | 0,8393 |
| Retencion top-1 | 99,81 % |
| Release check | 1.5.1, run 20261205T111608Z-8a593c40, toolchain 2ce0bc8a4676 |
| Esquema de inferencia | all |

## Arquitectura y entrenamiento

InceptionNeXt es una arquitectura de clasificación de imágenes que combina la descomposición de convoluciones de Inception con el diseño de bloques de ConvNeXt. La idea central es sustituir las convoluciones de kernel grande (7x7) de ConvNeXt por convoluciones descompuestas en una rama 1x7 y otra 7x1, lo que reduce el coste computacional manteniendo el campo receptivo efectivo. La variante `base` corresponde al tamaño intermedio de la familia.

El checkpoint original (`timm/inception_next_base.sail_in1k`) fue entrenado por el equipo de timm sobre ImageNet-1k con la receta `sail_in1k` (procedimiento de entrenamiento con aumentos de datos y regularización propios de timm). No se dispone en la información proporcionada de detalles sobre número de épocas, tokens de entrenamiento (no aplica), composición exacta del dataset más allá de ImageNet-1k, ni de si se empleó RLHF/DPO (no aplica a un clasificador).

La publicación de Mobilint añade una capa de compilación y verificación: el artefacto MXQv7 se genera con su toolchain y se valida mediante un release check que reporta la precisión top-1 sobre las 50.000 muestras de validación de ImageNet y el porcentaje de retención respecto al modelo de referencia. Los modos de ejecución soportados (`single`, `multi`, `global4`, `global8`) indican distintas configuraciones de paralelismo o agregación en el acelerador Aries-RB.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Inferencia de visión por computador de propósito general para tareas de reconocimiento de objetos y escenas.
- Ejecución sobre el acelerador Aries-RB de Mobilint mediante el toolchain propietario.
- Modos de ejecución configurables: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo "thinking", visión generativa, audio ni otras modalidades más allá de la clasificación de imagen.

## Casos de uso

- Clasificación automática de imágenes en pipelines de visión: el modelo asigna una de las 1.000 clases de ImageNet a cada imagen, con una precisión top-1 de 0,8393 sobre validación, adecuado para tareas de etiquetado genérico.
- Filtrado y moderación de contenido visual: como clasificador previo en un pipeline de moderación, permite descartar o etiquetar imágenes por categoría antes de pasar a modelos más costosos.
- Sistemas de búsqueda y organización de imágenes: generar etiquetas de clase para indexar grandes volúmenes de imágenes en bases de datos o catálogos.
- Validación de calidad en producción: integrar el modelo en un servicio de inferencia sobre Aries-RB para comprobar que las imágenes recibidas cumplen con las categorías esperadas en un flujo de control de calidad industrial.
- Benchmarking de hardware: al incluir métricas reproducibles (top-1 accuracy, retención del 99,81 %, SHA-256 y release check), sirve como referencia para validar el rendimiento del acelerador Aries-RB y del toolchain de Mobilint frente al checkpoint original de timm.
- Prototipado de aplicaciones de visión en entornos Mobilint: al estar ya compilado en MXQv7, permite desplegar un clasificador funcional sin necesidad de recompilar desde PyTorch.
- Investigación en eficiencia de modelos: la arquitectura InceptionNeXt base es un punto de partida para estudios comparativos de convoluciones descompuestas frente a ConvNeXt y ViT en tareas de clasificación.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,8393 | ImageNet (val) | 50.000 |
| Retencion top-1 | 99,81 % | ImageNet (val) | 50.000 |

Los datos provienen del release check 1.5.1 (run `20261205T111608Z-8a593c40`, toolchain `2ce0bc8a4676`). No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el artefacto MXQv7 ocupa 90.701.987 bytes (~90 MB), lo que sugiere un requisito de memoria moderado, pero no se especifica el consumo real en el acelerador.
- GPU recomendadas: el modelo está compilado para el acelerador Aries-RB de Mobilint; no se indican GPU convencionales (A100, H100, RTX 4090) compatibles con el artefacto MXQv7.
- Cabe en GPU consumer: no disponible; el formato MXQv7 está orientado al hardware de Mobilint, no a GPU estándar.
- Opciones de despliegue: toolchain de Mobilint sobre Aries-RB con los modos `single`, `multi`, `global4` y `global8`. El checkpoint original de timm puede ejecutarse en PyTorch, pero no se documenta en esta ficha su despliegue con vLLM, llama.cpp, Ollama o TGI (no aplicables a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/inception_next_base_sail_in1k | no disponible | no aplica | 0,8393 (release check) | Apache-2.0 | Hugging Face (formato MXQv7) |
| timm/inception_next_base.sail_in1k | no disponible | no aplica | no disponible en la informacion | Apache-2.0 | Hugging Face (checkpoint timm) |
| Otras variantes InceptionNeXt (tiny, small) | no disponible | no aplica | no disponible en la informacion | Apache-2.0 | Hugging Face (timm) |

La comparativa se limita a la familia InceptionNeXt porque no se proporcionan datos de modelos alternativos (ConvNeXt, ViT, EfficientNet) en la información disponible. El modelo de Mobilint es una conversión del checkpoint de timm, por lo que su precisión debe ser equivalente o muy cercana (retención del 99,81 %).

## Limitaciones y advertencias

- Es un clasificador de imágenes de 1.000 clases de ImageNet-1k; no puede realizar tareas generativas, de razonamiento, código ni conversación.
- La precisión top-1 de 0,8393 implica un 16,07 % de errores top-1 sobre ImageNet; en dominios fuera de la distribución de ImageNet el rendimiento puede degradarse de forma significativa.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada, pero los modelos entrenados en ImageNet heredan los sesgos de dicha base de datos (sesgo geográfico, de representación de clases y de anotación).
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea con alta confianza en imágenes ambiguas o fuera de dominio.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y conservación del aviso de licencia; el código de timm es Apache-2.0 y el checkpoint declara Apache-2.0. No se registraron términos específicos del dataset ImageNet-1k en el onboarding, lo que conviene verificar antes de un uso comercial.
- El artefacto MXQv7 está ligado al toolchain y al acelerador Aries-RB de Mobilint; no es portable a GPU convencional sin reconversión.
- No se dispone de información sobre cuantización, latencia, throughput ni requisitos de memoria en el acelerador, lo que limita la planificación de capacidad en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/inception_next_base_sail_in1k
- Checkpoint original en timm: https://huggingface.co/timm/inception_next_base.sail_in1k/blob/15144732ae32ebb1b14a9b6fcce392ddfd403422/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/inception_next_base_sail_in1k
