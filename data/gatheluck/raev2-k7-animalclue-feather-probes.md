# gatheluck/raev2-k7-animalclue-feather-probes

## Resumen

Este repositorio, publicado por el usuario gatheluck bajo el identificador `raev2-k7-animalclue-feather-probes`, contiene un conjunto de sondas (probes) de clasificación de imágenes construidas sobre el modelo base `facebook/dinov3-vitl16-pretrain-lvd1689m`, un Vision Transformer de DINOv3 con parche de 16 y variante L. El pipeline declarado en Hugging Face es `image-classification` y la tarea aparente es la clasificación de plumas (feather) dentro del conjunto de datos AnimalClue, un benchmark de reconocimiento de partes de animales.

No se trata de un modelo generativo ni de un LLM: es un artefacto de evaluación o baseline de visión por computador, probablemente sondas lineales o ligeras entrenadas sobre las representaciones congeladas de DINOv3. El tamaño del repositorio es de 0,0 GB, lo que sugiere que los pesos publicados son mínimos (sondas o cabeceras), no el backbone completo. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.

La relevancia es acotada: sirve como referencia reproducible para tareas de clasificación fina de atributos animales (plumas) usando embeddings de DINOv3, útil para investigadores que comparen baselines de visión o estudien la transferibilidad de representaciones autosupervisadas. No hay información pública sobre el proceso de entrenamiento, los datos exactos ni los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv3 ViT-L/16) como backbone; sondas de clasificación sobre representaciones |
| Parametros totales | no disponible (el backbone DINOv3 ViT-L/16 ronda los 300 M; las sondas no se detallan) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada no disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de visión, sin componente lingüístico) |
| Licencia | dinov3 (licencia del modelo base; condiciones específicas en Hugging Face) |
| Formato de pesos | no disponible (tamaño de repo 0,0 GB; probablemente safetensors o binarios de sondas) |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov3-vitl16-pretrain-lvd1689m`, un Vision Transformer de la familia DINOv3 con parche de 16 píxeles y escala L, preentrenado de forma autosupervisada sobre el dataset LVD-1689M. Sobre este backbone, el repositorio añade sondas de clasificación para la tarea de plumas de AnimalClue. No se dispone de información sobre el número de tokens de entrenamiento de las sondas, la composición del dataset, el régimen de congelación de capas ni si se aplicó aumento de datos.

No hay datos públicos sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.), ya que no es un modelo generativo. El interés técnico reside en la evaluación de la calidad de las representaciones de DINOv3 para clasificación de partes finas de animales mediante sondas ligeras.

## Capacidades

- Clasificación de imágenes orientada a la categoría "feather" del benchmark AnimalClue.
- Extracción de representaciones visuales mediante el backbone DINOv3 ViT-L/16.
- Evaluación de baselines de visión autosupervisada (sondas sobre features congeladas).
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües (no procesa lenguaje).
- Sin modo thinking, visión generativa, audio ni otras capacidades especiales más allá de la clasificación.

## Casos de uso

- Evaluación de baselines de visión: usar las sondas como referencia para medir cuánto aporta DINOv3 frente a otros backbones en clasificación de plumas de AnimalClue.
- Investigación en representaciones autosupervisadas: analizar la linealidad y separabilidad de los embeddings de DINOv3 para atributos finos de animales.
- Reproducibilidad de experimentos: comparar resultados propios con este artefacto publicado, siempre que se acepte el acceso restringido.
- Construcción de pipelines de clasificación de partes animales: integrar el backbone y las sondas en un sistema de anotación o filtrado de imágenes de fauna.
- Docencia y prototipado: ejemplo práctico de cómo adaptar un ViT preentrenado a una tarea de clasificación concreta con pocos recursos.
- Auditoría de datasets: detectar y clasificar imágenes con plumas en conjuntos de datos biológicos para control de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; un ViT-L/16 en FP16 requiere del orden de 1-2 GB, pero las sondas y la resolución de entrada no se detallan.
- GPU recomendadas: no disponible; por el tamaño del backbone, una GPU consumer moderna (RTX 3060 o superior) sería suficiente en teoría, pero no hay confirmación.
- Cabe en consumer GPU: probablemente sí, dado el tamaño del backbone, aunque no hay datos oficiales.
- Opciones de despliegue: no disponible; al ser un artefacto de clasificación, podría servirse con PyTorch o TorchServe, pero no se documenta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| raev2-k7-animalclue-feather-probes | no disponible | no aplica | no disponible | dinov3 | Gated |
| facebook/dinov3-vitl16-pretrain-lvd1689m | ~300 M | no aplica | no disponible en esta ficha | DINOv3 | Público |
| Otros baselines AnimalClue | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos comparativos suficientes para una comparativa rigurosa.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Licencia "dinov3": conviene revisar las condiciones del modelo base para uso comercial, ya que puede imponer restricciones.
- Sin información sobre sesgos: al ser un clasificador de plumas, puede heredar sesgos del dataset AnimalClue y de DINOv3.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos/negativos en clasificación.
- Limitaciones de idioma no aplican; limitaciones de contexto no aplican.
- Tamaño de repo 0,0 GB: los pesos pueden ser solo sondas; no se garantiza que el artefacto sea autónomo sin el backbone.
- Sin documentación de entrenamiento ni métricas: no apto para producción sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/raev2-k7-animalclue-feather-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
