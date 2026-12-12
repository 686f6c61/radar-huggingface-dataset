# gatheluck/dinov3-7b-animalclue-skulls-probes

## Resumen

`gatheluck/dinov3-7b-animalclue-skulls-probes` es un conjunto de cabezas de clasificación (probes) entrenadas sobre el modelo base `facebook/dinov3-vit7b16-pretrain-lvd1689m`, un Vision Transformer de DINOv3 con aproximadamente 7.000 millones de parámetros y parches de 16x16 píxeles. Lo publica el usuario `gatheluck` bajo el paraguas de los "vision-model-baselines" para la tarea AnimalCLUE, centrada en la clasificación de cráneos de animales. No se trata de un modelo generativo ni de un LLM, sino de un artefacto de evaluación: un backbone congelado o parcialmente ajustado al que se le acoplan clasificadores ligeros para medir la calidad de las representaciones visuales de DINOv3 en un dominio biológico especializado.

El interés práctico es doble. Por un lado, sirve como referencia para quien quiera reproducir o comparar baselines de clasificación de imágenes con DINOv3 en el dominio AnimalCLUE. Por otro lado, ilustra el patrón habitual de uso de DINOv3: extraer características densas de un ViT grande y entrenar encima cabezas de clasificación, sin necesidad de reentrenar el backbone completo. El repositorio es de tamaño 0.0 GB, lo que sugiere que los pesos de las probes pueden no estar materializados o que el artefacto es mínimo, y el acceso está restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de descargarlo.

La relevancia ahora mismo viene de DINOv3 como familia de modelos de visión auto-supervisados de referencia, y de AnimalCLUE como benchmark de clasificación fina en morfología animal. Esta ficha documenta el artefacto con la información disponible, marcando explícitamente los datos que no se han publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) DINOv3, parches 16x16, con cabezas de clasificación (probes) superpuestas |
| Parametros totales | Aproximadamente 7.000 millones (backbone DINOv3 ViT-7B/16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; resolución de entrada no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión); no disponible |
| Licencia | `dinov3` (licencia propia de DINOv3, etiquetada como `other`) |
| Formato de pesos | No disponible (repo de 0.0 GB; probablemente safetensors si se materializa) |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov3-vit7b16-pretrain-lvd1689m`: un Vision Transformer de DINOv3 con 7.000 millones de parámetros y parches de 16x16, preentrenado de forma auto-supervisada por Meta sobre el corpus LVD-1689M. DINOv3 produce representaciones visuales densas de alta calidad que se usan habitualmente como extractor de características congelado para tareas downstream. Sobre ese backbone, este repositorio añade probes de clasificación para la tarea AnimalCLUE de cráneos de animales, presumiblemente mediante entrenamiento supervisado de una cabeza lineal o MLP sobre las características extraídas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset AnimalCLUE, ni si hubo aumentos de datos, congelación total del backbone o fine-tuning parcial. Tampoco se documentan innovaciones técnicas adicionales más allá de las propias de DINOv3 (preentrenamiento auto-supervisado a gran escala, representaciones densas). Cualquier afirmación sobre el régimen de entrenamiento de las probes sería especulativa y no se incluye.

## Capacidades

- Clasificación de imágenes de cráneos de animales dentro del benchmark AnimalCLUE.
- Extracción de características visuales densas mediante el backbone DINOv3 ViT-7B/16.
- Evaluación de baselines de visión: sirve para comparar la calidad de representaciones de DINOv3 frente a otros backbones en la misma tarea.
- No soporta generación de texto, razonamiento lingüístico, código ni matemáticas.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidades multilingües no aplicables (modelo de visión).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales más allá de la clasificación.

## Casos de uso

- Baseline de clasificación en AnimalCLUE: usar el modelo para obtener una referencia de precisión en la tarea de cráneos de animales y comparar futuros fine-tunings contra ella.
- Extracción de embeddings visuales: emplear el backbone DINOv3 ViT-7B/16 congelado para generar características y entrenar clasificadores propios en dominios biológicos similares.
- Investigación en morfología animal: clasificar imágenes de cráneos para estudios comparativos de especies, apoyándose en las representaciones densas del ViT.
- Validación de pipelines de visión: integrar el modelo como caso de prueba en pipelines de clasificación de imágenes antes de desplegar modelos propios.
- Docencia y reproducción de experimentos: utilizar el artefacto para ilustrar el patrón backbone congelado más probe en un benchmark público.
- Evaluación comparativa de backbones: medir la diferencia de rendimiento entre DINOv3 ViT-7B/16 y alternativas más pequeñas en la misma tarea de clasificación fina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; un ViT de 7.000 millones de parámetros en fp16 requiere del orden de 14 GB solo para pesos, más activaciones, por lo que en la práctica se necesitan GPUs de 24 GB o superiores.
- GPU recomendadas: A100 (40/80 GB), H100, o GPUs consumer de gama alta con 24 GB o más para el backbone en precisión reducida.
- Cabe en consumer GPU: probablemente en RTX 3090/4090 (24 GB) en fp16 con batch pequeño, aunque no está confirmado por el autor.
- Opciones de despliegue: no documentadas; al ser un modelo de visión, el despliegue típico sería con PyTorch/TorchVision o transformers, no con vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/dinov3-7b-animalclue-skulls-probes | ~7.000 M (backbone) | No disponible | Clasificación de cráneos (AnimalCLUE) | dinov3 (`other`) | Gated en Hugging Face |
| facebook/dinov3-vit7b16-pretrain-lvd1689m | ~7.000 M | No disponible | Backbone visual general | dinov3 | Público en Hugging Face |
| Otros baselines AnimalCLUE | No disponible | No disponible | Clasificación de cráneos | No disponible | No disponible |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio es de acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- El tamaño del repo es 0.0 GB, lo que sugiere que los pesos pueden no estar materializados o que el artefacto es mínimo; conviene verificar antes de integrarlo en producción.
- Licencia `dinov3` etiquetada como `other`: hay que revisar los términos exactos para uso comercial, ya que no es una licencia permisiva estándar.
- Al ser un artefacto de investigación sobre un benchmark concreto, no hay garantías de generalización fuera del dominio AnimalCLUE.
- No se documentan sesgos, tasas de error ni limitaciones de resolución de entrada.
- Riesgo de alucinación no aplicable en el sentido lingüístico, pero sí de clasificaciones erróneas fuera de la distribución de entrenamiento.
- No apto para tareas de texto, agentes ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-animalclue-skulls-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
