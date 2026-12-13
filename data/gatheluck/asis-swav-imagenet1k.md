# gatheluck/asis-swav-imagenet1k

## Resumen

El modelo `gatheluck/asis-swav-imagenet1k` es un codificador ResNet-50 entrenado con el método de aprendizaje autosupervisado SwAV (Swapping Assignments between Views) sobre ImageNet-1K. Lo publica el equipo Vision Model Baselines en el contexto del trabajo "Revisiting Vision Model Baselines in the Deep Learning Era", cuyo objetivo es ofrecer checkpoints de referencia reproducibles y comparables entre métodos de visión. El checkpoint se distribuye como artefacto de investigación para extracción de características, no como clasificador listo para producción.

La relevancia de este modelo radica en su función como baseline: permite obtener representaciones de imagen de 2.048 dimensiones a partir de un backbone ResNet-50 estándar, con una precisión top-1 reportada del 73,734 % en ImageNet-1K. Al no incluir cabeza de clasificación ni estado del optimizador, el repositorio está pensado para servir como extractor de features congelado en pipelines de evaluación, fine-tuning lineal o prototipado de sistemas de recuperación visual.

El tamaño del repositorio es de 0,1 GB y la licencia es MIT, lo que facilita su uso tanto en investigación como en desarrollos comerciales. No se especifican idiomas ni datos de contexto textual, al tratarse de un modelo puramente visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN) entrenada con SwAV (aprendizaje autosupervisado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 × 224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`encoder.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 convolucional estándar adaptada al paradigma SwAV. SwAV combina el clustering en línea de representaciones con un mecanismo de "swapped prediction": dos aumentaciones distintas de la misma imagen se codifican y cada una debe predecir las asignaciones (códigos) generadas por la otra, sin necesidad de pares negativos ni de una memoria grande de comparaciones. Este enfoque produce representaciones densas útiles para transferencia.

El entrenamiento se realizó sobre ImageNet-1K con el protocolo del método SwAV, y el checkpoint exportado contiene únicamente los pesos del codificador (prefijo `encoder.`), sin cabeza de clasificación ni estado del optimizador. La model card documenta una verificación de exportación: compararon el checkpoint original y el exportado sobre tres imágenes de validación con preprocesado compartido (redimensionado bilineal del lado corto a 256 px, recorte central a 224 × 224 y normalización con media [0,485, 0,456, 0,406] y desviación [0,228, 0,224, 0,225]) y obtuvieron una diferencia máxima absoluta de features de cero. No se detalla el número de tokens ni la composición exacta del dataset más allá de ImageNet-1K, ni si hubo etapas de RLHF/DPO (no aplicables en visión autosupervisada).

## Capacidades

- Extracción de características de imagen: genera un vector de 2.048 dimensiones por imagen a partir del codificador ResNet-50.
- Representaciones autosupervisadas: entrenado sin etiquetas, útil para transferencia a tareas downstream.
- Clasificación mediante fine-tuning: aunque el checkpoint no incluye cabeza, la precisión top-1 reportada (73,734 %) indica la calidad de las features para clasificación lineal o ajuste fino.
- Recuperación visual: los embeddings de 2.048 dimensiones son adecuados para búsqueda por similitud y clustering.
- Preprocesado documentado: la model card especifica la normalización y el recorte exactos para reproducir la evaluación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, texto, audio ni modo thinking.
- Capacidades multilingües: no aplica.

## Casos de uso

- Extracción de features para clasificación downstream: usar el codificador congelado para generar embeddings de 2.048 dimensiones y entrenar un clasificador lineal sobre ellos, aprovechando el 73,734 % top-1 reportado en ImageNet-1K como referencia de calidad.
- Recuperación de imágenes por similitud: indexar los embeddings en una base vectorial (FAISS, Qdrant) para búsqueda visual en catálogos de producto o archivos fotográficos.
- Clustering y deduplicación de imágenes: agrupar colecciones no etiquetadas mediante k-means sobre los vectores de 2.048 dimensiones, útil en curaduría de datasets.
- Baseline en investigación de representación visual: comparar nuevos métodos autosupervisados contra este checkpoint con protocolo fijo (preprocesado y evaluación documentados).
- Detección de duplicados y near-duplicates en pipelines de datos: calcular similitud coseno entre embeddings para filtrar imágenes repetidas antes del entrenamiento.
- Preentrenamiento para tareas de visión específicas: inicializar un backbone ResNet-50 con estos pesos y hacer fine-tuning en dominios como imágenes médicas o industriales cuando el dataset etiquetado es pequeño.
- Verificación de integridad de modelos: el repositorio incluye hashes SHA-256 de los pesos y del código fuente, lo que permite validar artefactos en pipelines de MLOps.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ImageNet-1K top-1 | 73,734 % | Reportado en la Figura 2 (v45) del trabajo; no remedido durante la exportación |

No se han publicado otros resultados de benchmarks en la información disponible. La comparación de exportación se limitó a tres imágenes de validación y midió diferencia de features (máximo absoluto: cero), no precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un ResNet-50 en fp32 ocupa del orden de cientos de MB de pesos, por lo que la inferencia cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia por lotes; para entrenamiento o fine-tuning se recomiendan A100, H100 o RTX 4090.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: el repositorio está pensado para PyTorch + torchvision + safetensors con la implementación fijada en el repositorio VisionModelBaselines; no se documentan exportaciones a ONNX, TensorRT, vLLM ni llama.cpp (este último no aplica a un modelo de visión).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gatheluck/asis-swav-imagenet1k | ResNet-50 + SwAV | no disponible | 224 × 224 px | 73,734 % top-1 ImageNet-1K | MIT | Hugging Face |
| SimCLR (ResNet-50) | ResNet-50 + contraste | no disponible en esta ficha | 224 × 224 px | no disponible | varía | ampliamente disponible |
| MoCo v2 (ResNet-50) | ResNet-50 + momentum | no disponible en esta ficha | 224 × 224 px | no disponible | varía | ampliamente disponible |
| DINO (ViT-S/16) | Vision Transformer | no disponible en esta ficha | 224 × 224 px | no disponible | varía | ampliamente disponible |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Es un artefacto de investigación: la model card indica explícitamente que su rendimiento en otros datos y entornos de despliegue no ha sido evaluado.
- No incluye cabeza de clasificación ni estado del optimizador, por lo que no es un clasificador listo para usar sin añadir una capa downstream.
- La evaluación de exportación se limitó a tres imágenes; no constituye una validación completa de precisión.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse en ImageNet-1K, puede heredar sesgos de representación de ese dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las features pueden producir clasificaciones erróneas en dominios alejados de ImageNet.
- Limitaciones de idioma: no aplica (modelo de visión).
- Restricciones de licencia: MIT permite uso comercial, pero el autor lo describe como artefacto de investigación y no garantiza idoneidad para producción.
- Dependencia de una implementación fijada por hash: el código de carga requiere el repositorio VisionModelBaselines en un commit concreto, lo que añade complejidad operativa.
- No hay variantes cuantizadas publicadas (GGUF, ONNX) que faciliten despliegues ligeros.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/asis-swav-imagenet1k
- Repositorio del proyecto: https://gatheluck.github.io/VisionModelBaselines/
- Implementación fijada de SwAV: https://github.com/gatheluck/VisionModelBaselines/tree/77fb5e0f8fab9f8bc3f86091bd4cc9b965f985cc/methods/swav
- Configuración del codificador: https://huggingface.co/gatheluck/asis-swav-imagenet1k/blob/main/encoder_config.json
- Licencia: https://huggingface.co/gatheluck/asis-swav-imagenet1k/blob/main/LICENSE
- Aviso: https://huggingface.co/gatheluck/asis-swav-imagenet1k/blob/main/NOTICE
