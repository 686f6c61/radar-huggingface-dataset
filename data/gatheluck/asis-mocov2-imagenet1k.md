# gatheluck/asis-mocov2-imagenet1k

## Resumen

MoCo v2 · ImageNet-1K encoder es un codificador visual ResNet-50 entrenado con aprendizaje autosupervisado mediante el método MoCo v2 (Momentum Contrast, versión 2) sobre ImageNet-1K. Lo publica el equipo Vision Model Baselines de gatheluck como parte del trabajo "Revisiting Vision Model Baselines in the Deep Learning Era". El checkpoint contiene únicamente el codificador, sin cabeza de clasificación ni estado del optimizador, y produce representaciones de 2.048 dimensiones.

El modelo resuelve el problema de obtener features visuales genéricas reutilizables sin etiquetas: se entrena con pares de vistas aumentadas de la misma imagen y una cola de ejemplos negativos con codificador momentum, de modo que las representaciones sirven para extracción de características, clasificación lineal con sondas, recuperación de imágenes y otras tareas de transferencia. Su relevancia actual es como referencia reproducible de baseline: el paper del que forma parte revisa los baselines visuales de la era del deep learning y publica checkpoints con identidades verificables (hashes SHA-256) y conversión a safetensors.

El repositorio ocupa aproximadamente 0,1 GB, lo que es coherente con un ResNet-50 (unos 25 millones de parámetros). La licencia es MIT. No se publican datos de idiomas porque es un modelo puramente visual. La model card advierte de que se trata de un artefacto de investigación y que su rendimiento en otros datos y entornos de despliegue no se ha evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN) entrenada con MoCo v2, codificador de features |
| Parametros totales | no disponible (no declarado; ResNet-50 tiene del orden de 25 M, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 224 × 224 tras resize a 256 en el lado corto y center crop) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`encoder.safetensors`) |
| Dimension de features | 2048 |
| Preprocesado | resize bilineal lado corto a 256, center crop 224 × 224, normalizacion con media [0.485, 0.456, 0.406] y desviacion [0.229, 0.224, 0.225] |
| Pipeline | image-feature-extraction |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 estándar utilizada como codificador de consulta (encoder_q) dentro del esquema MoCo v2. MoCo v2 combina una cola de memoria de características negativas con un codificador momentum actualizado de forma suave, y añade sobre MoCo v1 un perceptrón multicapa de proyección y aumentos de datos más agresivos. El checkpoint exportado contiene solo los pesos del backbone del codificador de consulta, bajo el prefijo `encoder_q.backbone.`, y no incluye cabeza de clasificación ni estado del optimizador.

El entrenamiento es autosupervisado sobre ImageNet-1K, sin etiquetas. La model card no detalla el número de tokens, épocas, tamaño de lote ni composición exacta del dataset más allá de ImageNet-1K, por lo que esos datos no están disponibles. Como innovación destacable, la publicación incluye una verificación de la conversión: se compararon el checkpoint original y el codificador exportado sobre tres imágenes de validación con el mismo preprocesado, y la diferencia absoluta máxima de features fue cero. Esa comprobación valida la conversión en tres entradas, no la precisión completa de validación.

## Capacidades

- Extracción de características visuales: genera un vector de 2.048 dimensiones por imagen a partir de una entrada 224 × 224.
- Representaciones genéricas para transferencia: pensadas para clasificación lineal con sondas, ajuste fino y otras tareas visuales.
- Recuperación de imágenes y similitud: las features pueden usarse para búsqueda por similitud y clustering.
- Sin cabeza de clasificación: no produce logits de clase por sí mismo; requiere una sonda o cabecera entrenada encima.
- Sin tool calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- Sin capacidades multilingües ni de generación de texto.
- Sin modo thinking ni visión generativa: es un codificador discriminativo.

## Casos de uso

- Clasificación lineal con sondas: congelar el codificador y entrenar una regresión logística sobre las features de 2.048 dimensiones para medir la calidad de las representaciones en un dataset propio, tal como se hace en la evaluación de referencia.
- Recuperación de imágenes por similitud: indexar las features de un catálogo y buscar vecinos más cercanos para motores de búsqueda visual o duplicados.
- Preentrenamiento para ajuste fino: usar el checkpoint como inicialización de una ResNet-50 en tareas con pocas etiquetas, aprovechando las representaciones autosupervisadas.
- Detección y segmentación como backbone: integrar el codificador en arquitecturas tipo Faster R-CNN o Mask R-CNN que necesitan un backbone convolucional preentrenado.
- Clustering y exploración de datasets: agrupar imágenes no etiquetadas por similitud de features para curación y análisis de datos.
- Baseline reproducible en investigación: comparar métodos autosupervisados contra este MoCo v2 con identidades verificables (hashes) y preprocesado documentado.
- Verificación de pipelines de exportación: usar los hashes SHA-256 del código y de los pesos para validar conversiones y despliegues reproducibles.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ImageNet-1K top-1 | 65,030 % | Precisión de la evaluación original registrada en la Figura 2 (v45); no remedida durante la exportación |

No se han publicado en la información disponible resultados adicionales de benchmarks (por ejemplo, sondas lineales en otros datasets, detección o segmentación) ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del repositorio (0,1 GB) y tratarse de un ResNet-50, la inferencia en FP32 cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas en la model card; cualquier GPU con soporte PyTorch y suficiente memoria para un ResNet-50 es apta.
- GPU de consumo: sí, previsiblemente en tarjetas consumer actuales, aunque el autor no lo confirma.
- Opciones de despliegue: el ejemplo oficial usa PyTorch, torchvision y safetensors con la implementación fijada del repositorio VisionModelBaselines. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un codificador visual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gatheluck/asis-mocov2-imagenet1k | ResNet-50 + MoCo v2 | no disponible | 224 × 224 | ImageNet-1K top-1 65,030 % | MIT | Hugging Face |
| MoCo v2 original (Facebook AI) | ResNet-50 + MoCo v2 | no disponible | 224 × 224 | no disponible en esta información | no disponible | no disponible |
| Otros baselines del mismo proyecto | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa numérica fiable con alternativas concretas.

## Limitaciones y advertencias

- Es un artefacto de investigación: el autor declara que su rendimiento en otros datos y entornos de despliegue no se ha evaluado.
- No incluye cabeza de clasificación: no puede clasificar directamente sin entrenar una sonda o cabecera.
- Sesgos: no documentados; al entrenarse sobre ImageNet-1K puede heredar los sesgos de ese dataset, pero la model card no los analiza.
- Riesgo de alucinación: no aplica como tal, pero las features pueden no ser fiables fuera de la distribución de ImageNet-1K.
- Limitaciones de contexto e idioma: no aplica contexto textual; es un modelo exclusivamente visual y no procesa texto.
- Restricciones de licencia: MIT permite uso comercial, pero el aviso de artefacto de investigación traslada al usuario la responsabilidad de validar el modelo en producción.
- La verificación de la conversión se hizo sobre tres imágenes, no sobre la validación completa; la precisión de 65,030 % procede de la evaluación original y no se ha remedido.
- El ejemplo de uso exige la implementación fijada del repositorio y comprueba hashes SHA-256 concretos; cambios en el código o los pesos romperán la verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/asis-mocov2-imagenet1k
- Proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Implementación fijada de MoCo v2: https://github.com/gatheluck/VisionModelBaselines/tree/77fb5e0f8fab9f8bc3f86091bd4cc9b965f985cc/methods/mocov2
- Configuración del codificador: https://huggingface.co/gatheluck/asis-mocov2-imagenet1k/blob/main/encoder_config.json
- Licencia: https://huggingface.co/gatheluck/asis-mocov2-imagenet1k/blob/main/LICENSE
- Aviso: https://huggingface.co/gatheluck/asis-mocov2-imagenet1k/blob/main/NOTICE
