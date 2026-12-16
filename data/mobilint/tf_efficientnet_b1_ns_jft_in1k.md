# mobilint/tf_efficientnet_b1_ns_jft_in1k

## Resumen

`mobilint/tf_efficientnet_b1_ns_jft_in1k` es una conversión y empaquetado del modelo de clasificación de imágenes EfficientNet-B1 de la familia Noisy Student (NS), originalmente publicado por Google y reempaquetado por el proyecto timm (Hugging Face). Mobilint lo distribuye en su formato propietario MXQv7, orientado a la aceleradora Aries-RB, con una precisión top-1 de 0,80622 sobre el conjunto de validación completo de ImageNet (50 000 muestras).

El modelo resuelve la tarea de clasificación de imágenes en 1 000 clases (ImageNet-1k) con un coste computacional reducido: EfficientNet-B1 tiene aproximadamente 7,8 millones de parámetros y una resolución de entrada típica de 240×240 píxeles. Su relevancia aquí no está en la arquitectura (bien conocida desde 2019), sino en que Mobilint publica un artefacto ya compilado y verificado para su hardware, con métricas reproducibles y hashes de integridad, lo que facilita su despliegue en inferencia de borde.

No es un modelo de lenguaje ni un modelo multimodal generativo: es un clasificador de imágenes puro, sin capacidades de texto, tool calling ni razonamiento. La ficha se adapta a esa naturaleza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B1 (red convolucional con compound scaling, variante Noisy Student) |
| Parametros totales | Aproximadamente 7,8 millones (cifra estándar de EfficientNet-B1; no confirmada en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible; el artefacto se distribuye en formato MXQv7 con modos `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | Apache-2.0 (declarada en la model card del checkpoint; el código de timm es Apache-2.0) |
| Formato de pesos | MXQv7 (formato propietario de Mobilint para Aries-RB); el checkpoint original de timm está en formato PyTorch/safetensors |
| Tamano del artefacto | 11 121 413 bytes (aproximadamente 11,1 MB) |
| SHA-256 | `1be2ee5f0cde53c0c9e2938268b085a66663639f217ed47026d2e59d576c2df5` |
| Tarea | Image classification (ImageNet-1k, 1 000 clases) |
| Resolución de entrada típica | 240×240 (estándar de EfficientNet-B1; no confirmada en la información proporcionada) |

## Arquitectura y entrenamiento

EfficientNet-B1 es una red neuronal convolucional diseñada mediante *compound scaling*, que escala de forma balanceada profundidad, anchura y resolución de entrada. La variante Noisy Student (NS) se entrenó con un esquema de destilación auto-supervisada en dos fases: primero se entrena un modelo profesor con datos etiquetados de ImageNet-1k, y después se entrena un modelo alumno con datos etiquetados más predicciones pseudo-etiquetadas sobre JFT-300M (conjunto interno de Google, no público), añadiendo ruido (dropout, data augmentation, etc.) durante el entrenamiento del alumno. Este procedimiento elevó la precisión top-1 de EfficientNet-B1 en ImageNet por encima del 80 %, frente al ~78,8 % de la versión estándar.

La información proporcionada no detalla hiperparámetros de entrenamiento (épocas, tamaño de batch, optimizador, número exacto de tokens o imágenes vistas) ni si hubo ajuste fino posterior. El artefacto de Mobilint es una conversión del checkpoint de timm al formato MXQv7, compilado con la toolchain `2ce0bc8a4676` y verificado en la release check 1.5.1 (run `20261205T111608Z-1e6ad85e`). No se documentan innovaciones técnicas adicionales más allá de la propia arquitectura EfficientNet y el esquema Noisy Student.

## Capacidades

- Clasificación de imágenes en 1 000 clases de ImageNet-1k.
- Inferencia en el acelerador Aries-RB de Mobilint en cuatro modos: `single`, `multi`, `global4` y `global8`.
- Extracción de características visuales (representaciones intermedias) si se usa el backbone de forma directa, aunque la model card solo documenta la cabeza de clasificación.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, audio ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa lenguaje).
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde con acelerador Aries-RB: el artefacto MXQv7 está compilado y verificado para ese hardware, con modos `single`/`multi`/`global4`/`global8` que permiten ajustar el compromiso entre latencia y throughput según el número de núcleos o particiones disponibles.
- Filtrado previo en pipelines de visión por computador: usar el modelo como primera etapa para descartar imágenes irrelevantes (por ejemplo, detectar si una imagen contiene una categoría concreta) antes de pasar a modelos más costosos.
- Moderación de contenido basada en categorías visuales: clasificar imágenes subidas por usuarios en categorías de ImageNet y aplicar reglas de negocio sobre las clases detectadas.
- Indexación y etiquetado automático de catálogos de imágenes: generar etiquetas top-k para grandes volúmenes de imágenes en servidores con aceleradores Mobilint, reduciendo el coste frente a modelos de mayor tamaño.
- Control de calidad en líneas de producción industrial: clasificar piezas o productos en categorías predefinidas (si las clases de interés están cubiertas por ImageNet o tras un ajuste fino) con un modelo de 7,8 M de parámetros y 11 MB de artefacto.
- Benchmarking y validación de la toolchain de Mobilint: el modelo sirve como referencia reproducible (top-1 0,80622 sobre 50 000 muestras) para verificar que el compilador MXQv7 y el runtime de Aries-RB funcionan correctamente tras actualizaciones.
- Prototipado de clasificadores personalizados: partir del checkpoint de timm y ajustar fino (fine-tuning) en un conjunto propio antes de recompilar a MXQv7, aprovechando que la licencia Apache-2.0 permite uso comercial y modificación.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,80622 | Val, 50 000 muestras | Release check 1.5.1, run `20261205T111608Z-1e6ad85e`, toolchain `2ce0bc8a4676` |
| ImageNet-1k | Retención top-1 | 99,0637 % | Val, 50 000 muestras | Respecto al checkpoint original de timm |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con modelos alternativos en el hardware Aries-RB.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 7,8 M de parámetros, el checkpoint en precisión completa ocuparía del orden de 30 MB en memoria, pero el artefacto MXQv7 de 11,1 MB está pensado para el acelerador Aries-RB, no para GPU convencional.
- GPU recomendadas: el artefacto distribuido está compilado para Aries-RB (acelerador de Mobilint). Para ejecutar el checkpoint original de timm en GPU convencional se necesitaría el repositorio `timm/tf_efficientnet_b1.ns_jft_in1k` y un runtime PyTorch/ONNX; no se documenta compatibilidad directa del MXQv7 con CUDA.
- ¿Cabe en GPU de consumo? El checkpoint original de timm sí cabe holgadamente en cualquier GPU de consumo (por ejemplo, RTX 3060 o superior), pero el artefacto MXQv7 publicado no está destinado a ese uso.
- Opciones de despliegue: runtime de Mobilint para Aries-RB (modos `single`, `multi`, `global4`, `global8`); para el checkpoint original, `timm` con PyTorch, exportación a ONNX (la model card incluye la etiqueta `onnx`) o TensorFlow (el prefijo `tf_` indica que el checkpoint original proviene de TensorFlow).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientNet-B1 Noisy Student (este, vía Mobilint) | ~7,8 M | 240×240 | 0,80622 (medido en el artefacto MXQv7) | Apache-2.0 | Hugging Face (mobilint), artefacto MXQv7 para Aries-RB |
| EfficientNet-B1 estándar (timm) | ~7,8 M | 240×240 | ~0,788 (referencia pública; no verificado en la información proporcionada) | Apache-2.0 | Hugging Face (timm) |
| EfficientNet-B0 Noisy Student | ~5,3 M | 224×224 | ~0,775 (referencia pública; no verificado en la información proporcionada) | Apache-2.0 | Hugging Face (timm) |
| EfficientNet-B2 Noisy Student | ~9,1 M | 260×260 | ~0,812 (referencia pública; no verificado en la información proporcionada) | Apache-2.0 | Hugging Face (timm) |

Las cifras de los modelos alternativos son referencias públicas de la literatura de EfficientNet y no están verificadas en la información proporcionada; se incluyen solo como orientación de escala. La comparativa directa en el hardware Aries-RB no está disponible.

## Limitaciones y advertencias

- Es un clasificador de imágenes de 1 000 clases de ImageNet; no genera texto ni responde preguntas. Cualquier uso fuera de clasificación requiere ajuste fino o extracción de características.
- Riesgo de sesgo heredado de ImageNet-1k y de JFT-300M (conjunto interno de Google no público): las clases y la distribución de datos pueden infrarepresentar categorías o dominios concretos.
- El conjunto de entrenamiento JFT-300M no es público, por lo que la reproducibilidad completa del entrenamiento no es posible; solo se puede reproducir la inferencia y el ajuste fino.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que la publicación del artefacto por parte de Mobilint no concede derechos adicionales sobre el checkpoint original de timm.
- El artefacto MXQv7 está compilado para Aries-RB; no se documenta su portabilidad a otras plataformas. Para GPU convencional hay que usar el checkpoint original de timm.
- No se documentan términos de uso del dataset de entrenamiento (dataset_terms finding no registrado en el onboarding), lo que puede ser relevante para auditorías de cumplimiento.
- El modelo no tiene modo de pensamiento, tool calling ni capacidades de agente; no debe evaluarse con los criterios habituales de los modelos de lenguaje.
- El tamaño del repositorio es de 0,0 GB según la información de Hugging Face, lo que sugiere que el artefacto puede no estar completamente subido o que el campo no se ha actualizado; conviene verificar la integridad con el SHA-256 publicado antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/tf_efficientnet_b1_ns_jft_in1k
- Checkpoint original de timm: https://huggingface.co/timm/tf_efficientnet_b1.ns_jft_in1k
- Repositorio timm (pytorch-image-models): https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Repositorio de artefactos de Mobilint (mblt-model-arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tf_efficientnet_b1_ns_jft_in1k
