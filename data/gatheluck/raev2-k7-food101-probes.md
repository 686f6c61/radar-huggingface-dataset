# gatheluck/raev2-k7-food101-probes

## Resumen

`gatheluck/raev2-k7-food101-probes` es un conjunto de sondas (probes) de clasificación de imágenes publicado por el usuario gatheluck en Hugging Face, derivado mediante fine-tuning del modelo base `facebook/dinov3-vitl16-pretrain-lvd1689m` (DINOv3 ViT-L/16). El pipeline declarado es `image-classification` y el conjunto de datos de referencia es Food-101, un benchmark estándar de clasificación de 101 categorías de platos de comida.

El repositorio tiene un tamaño de 0,0 GB, lo que sugiere que contiene artefactos ligeros (cabezales de clasificación o sondas lineales) en lugar de pesos completos del backbone. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face. No se dispone de información sobre idiomas soportados ni de resultados de benchmarks publicados en la información proporcionada.

Dado que el modelo base es un ViT-L/16 preentrenado con DINOv3, la relevancia de estas sondas radica en evaluar la calidad de las representaciones aprendidas por DINOv3 en una tarea downstream concreta (Food-101) sin necesidad de reentrenar el backbone completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/16) como backbone DINOv3, con sondas de clasificación |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución de entrada no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | dinov3 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El modelo se basa en `facebook/dinov3-vitl16-pretrain-lvd1689m`, un Vision Transformer de tamaño Large con parches de 16x16 preentrenado con el método DINOv3 (self-supervised learning) sobre el dataset LVD-1689M. Sobre este backbone se han añadido sondas de clasificación entrenadas específicamente para Food-101, un dataset de 101 clases de alimentos con aproximadamente 101.000 imágenes etiquetadas.

No se dispone de información detallada sobre el procedimiento de entrenamiento de las sondas (número de épocas, hiperparámetros, si se congeló el backbone o se hizo fine-tuning parcial, ni si se aplicaron técnicas de aumento de datos). El nombre del repositorio ("k7" y "probes") sugiere una configuración experimental concreta, pero no se especifica en la información disponible.

## Capacidades

- Clasificación de imágenes en 101 categorías de alimentos (Food-101).
- Extracción de representaciones visuales mediante el backbone DINOv3 ViT-L/16.
- Evaluación de la calidad de representaciones self-supervised en tareas downstream.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se ha documentado soporte de visión más allá de la clasificación de imágenes.

## Casos de uso

- Clasificación automática de platos en aplicaciones de nutrición: el modelo puede etiquetar imágenes de comida en una de las 101 categorías de Food-101, útil para registro dietético automatizado.
- Evaluación de backbones self-supervised: investigadores pueden usar estas sondas como referencia para comparar la calidad de representaciones de DINOv3 frente a otros modelos en tareas de clasificación fina.
- Prototipado de sistemas de reconocimiento de alimentos en entornos de investigación: al ser sondas ligeras, permiten iterar rápidamente sobre el pipeline de clasificación sin reentrenar el backbone.
- Benchmarking de modelos de visión en dominio alimentario: sirve como punto de comparación para medir la transferibilidad de representaciones preentrenadas a Food-101.
- Filtrado y organización de datasets de imágenes de comida: puede usarse para etiquetar automáticamente grandes colecciones de imágenes en las 101 clases.
- Investigación en self-supervised learning: las sondas permiten analizar qué características del backbone DINOv3 son más informativas para la discriminación de clases finas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es 0,0 GB, lo que sugiere artefactos ligeros; el backbone DINOv3 ViT-L/16 completo requeriría varios GB, pero no se especifica).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de visión, las opciones habituales serían PyTorch/TorchVision o transformers, pero no se confirma).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/raev2-k7-food101-probes | no disponible | no disponible | no disponible | dinov3 (other) | Gated en Hugging Face |
| facebook/dinov3-vitl16-pretrain-lvd1689m | no disponible | no disponible | no disponible | dinov3 | Público en Hugging Face |
| Otros clasificadores Food-101 basados en ViT | no disponible | no disponible | no disponible | variable | variable |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar el modelo.
- Licencia "dinov3" (etiquetada como "other"): es necesario revisar los términos específicos de DINOv3 antes de cualquier uso comercial.
- El repositorio tiene tamaño 0,0 GB, lo que sugiere que no contiene el backbone completo; su uso requerirá cargar el modelo base por separado.
- Dominio limitado a Food-101 (101 clases de alimentos); no es un clasificador general de imágenes.
- No se dispone de información sobre sesgos, riesgo de alucinación (en clasificación, errores de etiqueta) ni limitaciones de idioma.
- No se han publicado métricas de rendimiento (accuracy, F1) en la información disponible, por lo que no se puede evaluar su calidad frente a alternativas.
- El nombre "raev2-k7" sugiere una configuración experimental; no se documenta su significado ni si es reproducible.
- No se especifica el formato de pesos ni los requisitos de hardware, lo que dificulta la planificación de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/raev2-k7-food101-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
