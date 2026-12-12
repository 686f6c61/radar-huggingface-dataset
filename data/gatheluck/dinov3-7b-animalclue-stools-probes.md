# gatheluck/dinov3-7b-animalclue-stools-probes

## Resumen

`gatheluck/dinov3-7b-animalclue-stools-probes` es un conjunto de sondas lineales (linear probes) entrenadas sobre el modelo de visión DINOv3 ViT-7B de Meta, concretamente sobre el checkpoint `facebook/dinov3-vit7b16-pretrain-lvd1689m`. Lo publica el usuario gatheluck dentro de la categoría `vision-model-baselines`, es decir, como línea base de evaluación para tareas de clasificación de imágenes, en este caso sobre el conjunto de datos AnimalClue orientado a heces de animales (stools).

No se trata de un modelo generativo ni de un modelo de lenguaje: es un artefacto de evaluación que congela las representaciones del backbone DINOv3 y entrena clasificadores lineales sobre ellas para medir la calidad de los embeddings en una tarea concreta. Su relevancia es metodológica: permite comparar de forma reproducible cómo se comportan los features de DINOv3 ViT-7B frente a otros backbones en una tarea de clasificación fina y potencialmente difícil.

El repositorio es de acceso restringido (gated), no tiene descargas ni likes registrados, y su tamaño es de 0.0 GB, lo que sugiere que los pesos de las sondas no están materializados en el repo o son de tamaño despreciable. La información pública disponible es muy limitada, por lo que muchos campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINOv3 ViT-7B (Vision Transformer) con sondas lineales de clasificación |
| Parametros totales | No disponible (el backbone DINOv3 ViT-7B tiene aproximadamente 7.000 millones; las sondas lineales son de tamaño despreciable) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; resolución de entrada no disponible) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | dinov3 (licencia específica de DINOv3; acceso gated) |
| Formato de pesos | No disponible (repo de 0.0 GB; probablemente safetensors o similar para las sondas) |

## Arquitectura y entrenamiento

El componente principal es el Vision Transformer DINOv3 ViT-7B de Meta, un transformer de visión de aproximadamente 7.000 millones de parámetros preentrenado con el método DINOv3 sobre el dataset LVD-1689M. DINOv3 es un método de aprendizaje autosupervisado que produce representaciones densas de alta calidad sin necesidad de etiquetas, y el checkpoint `vit7b16` corresponde a un ViT con parches de 16x16.

Sobre ese backbone congelado, este repositorio entrena sondas lineales (linear probes) para la tarea de clasificación de AnimalClue sobre heces de animales. El procedimiento estándar de probing consiste en extraer los embeddings del backbone y ajustar un clasificador lineal encima, sin actualizar los pesos del ViT. No se dispone de información sobre el número de imágenes de entrenamiento, la composición del dataset AnimalClue, hiperparámetros de las sondas ni si se aplicó alguna técnica de aumento de datos. Tampoco se documenta si se usaron múltiples capas del transformer para las sondas.

## Capacidades

- Extracción de características visuales mediante el backbone DINOv3 ViT-7B.
- Clasificación de imágenes restringida a las clases definidas en el conjunto AnimalClue (heces de animales).
- Evaluación de la calidad de los embeddings de DINOv3 en una tarea de clasificación fina.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües (modelo puramente visual).
- Sin modo thinking, visión generativa, audio ni otras capacidades especiales más allá de la clasificación.

## Casos de uso

- Evaluación de backbones: usar las sondas como línea base para comparar la calidad de los features de DINOv3 ViT-7B frente a otros modelos de visión en la tarea AnimalClue, midiendo accuracy o F1 de las sondas lineales.
- Investigación en aprendizaje autosupervisado: analizar qué información semántica capturan las representaciones de DINOv3 en dominios específicos (heces de animales) sin fine-tuning del backbone.
- Selección de modelo para pipelines de clasificación: si la tarea del usuario es similar a AnimalClue, las sondas permiten estimar rápidamente si DINOv3 ViT-7B es un backbone adecuado antes de invertir en fine-tuning completo.
- Benchmarking reproducible: servir como referencia fija para comparar nuevas versiones de DINOv3 u otros ViT en la misma tarea y con el mismo protocolo de probing.
- Docencia y divulgación: ilustrar el protocolo de linear probing sobre un backbone de gran escala con un ejemplo concreto y acotado.
- Validación de datos: detectar si un dataset propio de imágenes de heces de animales es separable linealmente con features de DINOv3, lo que informa sobre la dificultad de la tarea y la necesidad de arquitecturas o aumentos adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el backbone DINOv3 ViT-7B en precisión completa requiere del orden de decenas de GB de VRAM, y en cuantización reducida podría caber en GPUs de 24 GB, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible; por el tamaño del backbone se esperarían A100, H100 o GPUs de gama alta con suficiente VRAM.
- ¿Cabe en consumer GPU?: no confirmado; probablemente solo en configuraciones de cuantización agresiva y GPUs con 24 GB o más, sin datos oficiales.
- Opciones de despliegue: no disponible; al ser un artefacto de probing, el despliegue típico sería extracción de features con el backbone y aplicación de la sonda lineal en un script propio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni de otros artefactos de probing comparables en la información recibida.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar el repositorio.
- Licencia `dinov3`: conviene revisar los términos de la licencia de DINOv3 antes de cualquier uso comercial, ya que puede imponer restricciones.
- El repositorio tiene 0.0 GB, por lo que es posible que los pesos de las sondas no estén incluidos o sean triviales; verificar el contenido real antes de usarlo.
- Sin descargas ni likes: no hay evidencia de uso o validación por parte de la comunidad.
- Modelo de visión puramente clasificador: no sirve para generación, razonamiento ni tareas lingüísticas.
- Riesgo de sobreajuste de las sondas a la distribución de AnimalClue; los resultados no son necesariamente extrapolables a otros dominios.
- No se documentan sesgos del dataset AnimalClue ni de las clases utilizadas.
- Alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- No hay información sobre el protocolo de entrenamiento de las sondas, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-animalclue-stools-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
