# fastforks/starnet-s2-in1k-fp16

## Resumen

`fastforks/starnet-s2-in1k-fp16` es una conversión a precisión mixta (FP16) del checkpoint `timm/starnet_s2.in1k`, una red neuronal convolucional de la familia StarNet (arquitectura presentada en el trabajo "Rewrite the Stars", de ma-xu) entrenada sobre ImageNet-1k y distribuida por la librería `timm`. El modelo original ha sido convertido por el usuario `fastforks` sin reentrenamiento, manteniendo en FP32 los vectores y los tensores sensibles a la precisión, y plegando 27 capas BatchNorm en capas adyacentes para reducir el tamaño del fichero.

El propósito de esta ficha es documentar una variante de inferencia optimizada para CUDA en FP16: el checkpoint pasa de 14,78 MB a 7,40 MB, lo que reduce el coste de descarga y almacenamiento. No es un modelo de lenguaje ni un modelo multimodal generativo, sino un backbone de visión por computador para tareas de clasificación de imágenes.

La relevancia de esta publicación es limitada: se trata de un artefacto derivado de un modelo ya existente, con validación numérica documentada por el autor de la conversión, pero sin métricas de precisión propias publicadas en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN StarNet (familia StarNet, trabajo "Rewrite the Stars"); número exacto de capas y bloques no disponible |
| Parametros totales | no disponible (tamaño del checkpoint original: 14,78 MB; versión FP16: 7,40 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin ventana de contexto textual) |
| Tipos de cuantizacion | FP16 con vectores y tensores sensibles a la precisión en FP32; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de visión; sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con metadatos BatchNorm específicos de FastForks) |

## Arquitectura y entrenamiento

El modelo base `timm/starnet_s2.in1k` es una red convolucional de la familia StarNet, propuesta en el trabajo "Rewrite the Stars" (repositorio `ma-xu/Rewrite-the-Stars`). StarNet se caracteriza por un diseño de bloque con conexiones residuales de tipo "star operation" que combinan elementos de forma multiplicativa, lo que permite reducir el coste computacional frente a bloques convolucionales convencionales. El sufijo `s2` indica el tamaño/variante dentro de la familia, e `in1k` indica que fue entrenado sobre ImageNet-1k. Los detalles concretos de profundidad, canales por etapa, número de parámetros y receta de entrenamiento (épocas, aumentos de datos, optimizador) no están disponibles en la información proporcionada.

La conversión realizada por `fastforks` no implica reentrenamiento: se aplica un script (`tools/fp16_autokeep.py`) que convierte pesos a FP16 manteniendo en FP32 los tensores sensibles, pliega 27 capas BatchNorm en capas adyacentes usando la misma aritmética que el cargador de inferencia y conserva el checkpoint exacto más pequeño entre los modos CUDA comprobados. La validación se realizó en una RTX 5060 Ti comparando el checkpoint original cargado en CUDA FP16 con esta copia: se obtuvieron tensores de runner y salidas golden idénticas en cada modo (129 tensores y 1 llamada golden en modo portable; 154 tensores y 2 llamadas golden en modo kernels). La reproducibilidad se verificó dos veces con PyTorch 2.14.1+cu130, con un SHA-256 esperado del fichero de salida.

## Capacidades

- Clasificación de imágenes: el modelo base está entrenado sobre ImageNet-1k, por lo que su tarea principal es asignar una de las 1.000 clases de ImageNet a una imagen de entrada.
- Extracción de características visuales: al ser un backbone convolucional, puede usarse como extractor de embeddings para tareas downstream (detección, segmentación, recuperación de imágenes) si se adapta la cabeza.
- Inferencia en FP16 sobre CUDA: la conversión está pensada para ejecutarse en GPU con precisión mixta, con vectores y tensores sensibles mantenidos en FP32.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, soporte de agentes ni capacidades multilingües: no es un modelo de lenguaje.
- No se documenta modo de razonamiento (etiquetas think) ni capacidades de audio.

## Casos de uso

- Clasificación de imágenes en producción: el modelo puede desplegarse como clasificador de 1.000 clases de ImageNet en pipelines de visión, con la ventaja de un checkpoint de 7,40 MB que reduce el tiempo de descarga y el espacio en disco frente al original de 14,78 MB.
- Extracción de características para búsqueda visual: usando el backbone como extractor de embeddings, se pueden indexar imágenes y realizar recuperación por similitud en un motor vectorial; el tamaño reducido del checkpoint facilita el despliegue en muchos nodos.
- Preprocesado en dispositivos con VRAM limitada: al caber en cualquier GPU consumer con CUDA FP16, es adecuado para prototipos en portátiles o estaciones con RTX de gama media como la RTX 5060 Ti usada en la validación.
- Componente de un pipeline de visión más amplio: puede servir como backbone congelado o fine-tuneado para tareas de clasificación específicas de dominio, sustituyendo la cabeza final.
- Inferencia en el borde con CUDA: en dispositivos embebidos con GPU NVIDIA (Jetson, por ejemplo), el formato FP16 reduce el ancho de banda de memoria necesario para cargar los pesos.
- Validación de conversiones numéricas: el propio artefacto sirve como referencia para comprobar que una conversión FP16 con plegado de BatchNorm produce salidas idénticas al checkpoint original en CUDA, gracias a los datos de validación publicados (129/154 tensores y 1/2 llamadas golden).
- Reproducción de experimentos: el script de conversión y el SHA-256 documentados permiten reproducir el artefacto de forma determinista en un entorno con PyTorch 2.14.1+cu130.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una validación de equivalencia numérica entre el checkpoint original cargado en CUDA FP16 y esta copia (tensores de runner y salidas golden idénticos en los modos portable y kernels), sin métricas de precisión (top-1, top-5) sobre ImageNet ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint FP16 ocupa 7,40 MB en disco, por lo que el peso en memoria es del orden de decenas de MB incluyendo activaciones, muy por debajo de cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA FP16; la validación se realizó en una RTX 5060 Ti.
- Cabe en GPU consumer: sí, en cualquier RTX con CUDA; el tamaño del modelo no es un cuello de botella.
- Opciones de despliegue: el cargador FastForks (librería `fastforks`) es el entorno previsto, ya que el fichero usa metadatos BatchNorm específicos de FastForks y requiere un cargador compatible. Para uso general-purpose se recomienda el checkpoint original de `timm`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/starnet-s2-in1k-fp16 | no disponible (checkpoint 7,40 MB) | no aplica | sin métricas publicadas; equivalencia numérica con el original en CUDA FP16 | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| timm/starnet_s2.in1k | no disponible (checkpoint 14,78 MB) | no aplica | métricas de ImageNet no disponibles en la información proporcionada | Apache-2.0 | Hugging Face (timm) |
| Otras variantes StarNet de timm (p. ej. s0, s1, s3, s4) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (timm) |

La comparativa se limita a la familia StarNet porque no se dispone de datos de rendimiento de alternativas de otras familias (ResNet, MobileNet, EfficientNet) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier uso en esos escenarios es incorrecto.
- Sin métricas de precisión publicadas: no se documentan resultados de top-1/top-5 en ImageNet para esta conversión ni para el checkpoint base en la información disponible, por lo que no se puede evaluar su rendimiento real frente a alternativas.
- Dependencia de FastForks: el fichero usa metadatos BatchNorm específicos de FastForks y requiere un cargador compatible; para uso general-purpose el autor recomienda el checkpoint original de `timm`.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificaciones erróneas en imágenes fuera de la distribución de ImageNet-1k.
- Sesgos: no documentados en la información disponible; al estar entrenado sobre ImageNet-1k, hereda los sesgos de etiquetado y distribución de ese dataset.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y conservación del aviso de licencia; el autor incluye un fichero NOTICE que debe respetarse.
- Caveat de producción: la validación de equivalencia se hizo en una única GPU (RTX 5060 Ti) y con una versión concreta de PyTorch (2.14.1+cu130); no se garantiza equivalencia bit a bit en otras configuraciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que sugiere que el artefacto puede no estar completamente subido o indexado; conviene verificar la integridad del fichero antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/starnet-s2-in1k-fp16
- Modelo base en timm: https://huggingface.co/timm/starnet_s2.in1k
- Repositorio del trabajo "Rewrite the Stars": https://github.com/ma-xu/Rewrite-the-Stars
- Repositorio FastForks: https://github.com/kleinicke/fastforks
- Script de conversión (pinned): https://github.com/kleinicke/fastforks/blob/270dd2f67a985fb11bb6f6a06f825529b64bab80/tools/fp16_autokeep.py
- Checkpoint original (safetensors): https://huggingface.co/timm/starnet_s2.in1k/resolve/7d4c84c067b9fea3fb81df22ea2cbb929dda37a0/model.safetensors
