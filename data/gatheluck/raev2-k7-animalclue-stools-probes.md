# gatheluck/raev2-k7-animalclue-stools-probes

## Resumen

`gatheluck/raev2-k7-animalclue-stools-probes` es un conjunto de sondas lineales (linear probes) entrenadas sobre el extractor de características `facebook/dinov3-vitl16-pretrain-lvd1689m`, un Vision Transformer de DINOv3 con parche de 16x16 y variante L (large). El autor, gatheluck, lo publica dentro de la categoría de baselines para el benchmark AnimalClue, orientado a la clasificación de imágenes de heces de animales. No se trata de un modelo generativo ni de un clasificador de extremo a extremo, sino de cabezas de clasificación ligeras que se evalúan sobre las representaciones congeladas del backbone DINOv3.

El repositorio tiene un tamaño de 0.0 GB, lo que es coherente con un artefacto de sondas: los pesos del backbone no se redistribuyen aquí, solo las cabezas lineales y posiblemente los ficheros de configuración asociados. El pipeline declarado es `image-classification` y el modelo base es DINOv3 ViT-L/16 preentrenado con el dataset LVD-1689M.

La relevancia de esta ficha es acotada: sirve como referencia reproducible para quien quiera evaluar la calidad de las representaciones de DINOv3 en una tarea de clasificación fina (heces de animales) sin reentrenar el backbone. El acceso está restringido en Hugging Face y la licencia es la de DINOv3, lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Linear probes sobre backbone Vision Transformer DINOv3 ViT-L/16 |
| Parametros totales | no disponible (el artefacto contiene solo las sondas; el backbone ViT-L/16 tiene ~300M, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada no disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | dinov3 (etiquetada como `license:other` en Hugging Face) |
| Formato de pesos | no disponible (repo de 0.0 GB; presumiblemente safetensors o similar, no confirmado) |

## Arquitectura y entrenamiento

El componente central es `facebook/dinov3-vitl16-pretrain-lvd1689m`: un Vision Transformer de DINOv3 en variante L con parche de 16x16, preentrenado de forma autosupervisada sobre el dataset LVD-1689M. Sobre las representaciones que produce este backbone, el autor entrena sondas lineales (probablemente regresión logística o una capa lineal con softmax) para la tarea de clasificación de AnimalClue. Este esquema de evaluación —backbone congelado más sonda lineal— es el estándar para medir la calidad de las representaciones sin confundirla con la capacidad de ajuste fino.

No se dispone de información sobre el número de tokens de entrenamiento de las sondas, la composición exacta del dataset AnimalClue, ni si se aplicaron técnicas de aumento de datos, balanceo de clases o validación cruzada. Tampoco se documenta si las sondas se entrenaron sobre características del último bloque, de capas intermedias o de la salida CLS. La innovación técnica relevante recae en el backbone DINOv3, no en las sondas, que son un artefacto de evaluación ligero.

## Capacidades

- Clasificación de imágenes de heces de animales (tarea AnimalClue) mediante sondas lineales sobre características DINOv3.
- Extracción de representaciones visuales de propósito general a través del backbone DINOv3 ViT-L/16.
- Evaluación de la calidad de representaciones congeladas sin ajuste fino del backbone.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües (modelo puramente visual).
- Sin modo thinking, visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Baseline reproducible para AnimalClue: usar las sondas como referencia de rendimiento al comparar nuevos backbones o estrategias de ajuste fino en la misma tarea de clasificación de heces de animales.
- Evaluación de DINOv3 en dominios finos: medir cuánta información semántica retiene el backbone ViT-L/16 sobre categorías visualmente sutiles, comparando con otras sondas del mismo autor.
- Selección de backbone para pipelines de clasificación biológica: si las sondas lineales alcanzan métricas aceptables, el equipo puede justificar el uso de DINOv3 congelado en lugar de un ajuste fino costoso.
- Prototipado rápido de clasificadores: congelar el backbone y entrenar solo una capa lineal reduce el coste computacional y el riesgo de sobreajuste en datasets pequeños.
- Investigación en representaciones autosupervisadas: analizar la transferibilidad de DINOv3 a tareas de clasificación fina sin intervención humana en las etiquetas del preentrenamiento.
- Docencia y reproducibilidad: ejemplo mínimo de cómo construir y evaluar sondas lineales sobre un ViT moderno con acceso restringido y licencia específica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Las sondas lineales son minúsculas, pero requieren cargar el backbone DINOv3 ViT-L/16 (~300M parámetros, estimación no confirmada) para extraer características.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del backbone, una GPU con al menos 8-16 GB de VRAM sería suficiente en precisión reducida, pero este dato no está confirmado.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 8 GB o más, sujeto a la resolución de entrada, que no se especifica.
- Opciones de despliegue: no disponible. Al ser un artefacto de clasificación con backbone ViT, podría servirse con PyTorch/TorchServe o exportarse a ONNX, pero no se documenta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gatheluck/raev2-k7-animalclue-stools-probes | Linear probes sobre DINOv3 ViT-L/16 | no disponible | no aplica | Clasificación AnimalClue | dinov3 | Gated |
| facebook/dinov3-vitl16-pretrain-lvd1689m | ViT-L/16 DINOv3 | no disponible en la información | no aplica | Backbone visual general | dinov3 | Público en HF |
| Otros baselines AnimalClue de gatheluck | no disponible | no disponible | no aplica | Clasificación AnimalClue | no disponible | no disponible |

No se dispone de información suficiente para comparar métricas de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El artefacto contiene solo sondas lineales; no es un modelo autónomo y requiere el backbone DINOv3 ViT-L/16 para funcionar.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar.
- Licencia DINOv3 con posibles restricciones para uso comercial; conviene revisar los términos antes de integrarlo en producción.
- Sin información sobre sesgos del dataset AnimalClue ni sobre la distribución de clases, lo que impide evaluar riesgos de sesgo.
- Riesgo de sobreajuste de las sondas si el dataset es pequeño; no se documenta la estrategia de validación.
- Sin datos de benchmarks publicados, por lo que no se puede verificar su rendimiento relativo.
- Modelo puramente visual: no apto para tareas de lenguaje, agentes ni tool calling.
- Repositorio de 0.0 GB y sin descargas ni likes: artefacto de investigación sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/raev2-k7-animalclue-stools-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
