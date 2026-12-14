# gatheluck/dinov3-7b-cub200-probes

## Resumen

DINOv3-7B CUB200 probes es un conjunto de cabezas de clasificación (probes) entrenadas sobre el modelo base facebook/dinov3-vit7b16-pretrain-lvd1689m, un Vision Transformer de aproximadamente 7.000 millones de parámetros desarrollado por Meta (Facebook AI Research) dentro de la familia DINOv3. El repositorio lo publica el usuario gatheluck bajo la etiqueta vision-model-baselines y está orientado a establecer líneas base de clasificación de imágenes sobre el dataset CUB200 (Caltech-UCSD Birds-200-2011), un benchmark clásico de reconocimiento fine-grained de especies de aves con 200 clases.

El modelo no es un modelo generativo ni un LLM: es un backbone de visión congelado sobre el que se han entrenado sondas lineales o ligeras para evaluar la calidad de las representaciones aprendidas por DINOv3. Su relevancia radica en que DINOv3 se presenta como un avance en auto-supervisión visual a gran escala, y este tipo de probes permite medir de forma estandarizada cuánta información semántica contiene el espacio latente sin reentrenar el backbone completo.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con un tamaño de 0.0 GB, lo que sugiere que los pesos de las probes podrían no estar materializados o que el repo es fundamentalmente una tarjeta de modelo. El acceso es restringido (gated) y requiere aceptar condiciones en Hugging Face. La licencia indicada es "dinov3" (etiquetada como "other").

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con auto-supervisión DINOv3; probes de clasificación sobre backbone congelado |
| Parámetros totales | Aproximadamente 7.000 millones (backbone ViT-7B); parámetros de las probes no disponibles |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; resolución de entrada no disponible) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | dinov3 (etiquetada como "other"; requiere aceptar condiciones, acceso gated) |
| Formato de pesos | No disponible (tamaño del repo 0.0 GB) |

## Arquitectura y entrenamiento

El backbone es un Vision Transformer de la familia DINOv3, en su variante vit7b16, con parche de 16x16 y aproximadamente 7.000 millones de parámetros, preentrenado de forma auto-supervisada sobre el dataset LVD-1689M (1.689 millones de imágenes) según indica el identificador del modelo base. DINOv3 emplea técnicas de destilación auto-supervisada y entrenamiento a gran escala para producir representaciones visuales densas y transferibles.

Sobre este backbone, el repositorio aporta probes entrenadas para la tarea de clasificación de 200 clases de aves del dataset CUB200. El patrón habitual en esta categoría de baselines es congelar el backbone y entrenar una cabeza lineal o un MLP ligero sobre las características extraídas, de modo que el rendimiento refleje la calidad de las representaciones y no la capacidad de ajuste fino. No se dispone de información sobre el número exacto de épocas, el optimizador, la resolución de entrada ni si se usaron aumentos de datos; estos detalles no están disponibles en la información proporcionada.

## Capacidades

- Extracción de características visuales de alta dimensión mediante un ViT de aproximadamente 7.000 millones de parámetros.
- Clasificación de imágenes en 200 clases de aves (CUB200) mediante probes entrenadas sobre el backbone congelado.
- Evaluación de la calidad de representaciones auto-supervisadas (linear probing / fine-grained recognition).
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües (modelo puramente visual).
- Sin modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la codificación de imágenes.

## Casos de uso

- Evaluación de backbones DINOv3: usar las probes como línea base reproducible para comparar la calidad de representaciones de distintas variantes de DINOv3 sobre CUB200, midiendo accuracy de clasificación fine-grained.
- Investigación en reconocimiento fine-grained: analizar qué clases de aves confunde el modelo y qué regiones de la imagen discriminan mejor, aprovechando las 200 categorías de CUB200.
- Selección de backbone para pipelines de visión: comparar el coste/rendimiento del ViT-7B frente a variantes más pequeñas de DINOv3 antes de comprometerse con un backbone en producción.
- Transferencia a dominios similares: reutilizar las representaciones del backbone congelado como extractor de features para tareas de clasificación de fauna o biodiversidad con pocos datos etiquetados.
- Reproducibilidad de benchmarks: servir como referencia para validar implementaciones propias de linear probing sobre DINOv3, dado que el repo documenta la configuración exacta de las probes.
- Docencia e investigación académica: ilustrar el paradigma de evaluación por sondas congeladas en modelos auto-supervisados a gran escala sin necesidad de reentrenar el backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; un ViT de aproximadamente 7.000 millones de parámetros en fp16 requiere del orden de 14 GB solo para pesos, más activaciones, aunque este cálculo no está confirmado por la model card.
- GPU recomendadas: no disponible; por tamaño del backbone, cabría esperar A100/H100 para inferencia cómoda, pero no hay datos oficiales.
- Compatibilidad con GPU de consumo: no confirmada; un ViT-7B difícilmente cabe en GPUs de consumo de gama media sin cuantización, y no se documentan opciones de cuantización.
- Opciones de despliegue: no disponible (no se documentan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/dinov3-7b-cub200-probes | ~7B (backbone) | No disponible | Clasificación CUB200 | dinov3 (other, gated) | Hugging Face, acceso restringido |
| facebook/dinov3-vit7b16-pretrain-lvd1689m | ~7B | No disponible | Backbone visual auto-supervisado | dinov3 | Hugging Face |
| Otras variantes DINOv3 (tamaños menores) | No disponible | No disponible | Backbone visual | dinov3 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El repositorio está gated: es necesario aceptar condiciones en Hugging Face antes de descargar, lo que puede retrasar su uso en pipelines automatizados.
- El tamaño del repo es 0.0 GB, lo que sugiere que los pesos de las probes podrían no estar incluidos o no estar disponibles públicamente; conviene verificar antes de planificar su uso.
- Las probes están entrenadas específicamente para CUB200 (200 clases de aves); no generalizan a otras categorías sin reentrenamiento.
- Al ser un modelo de visión, no procesa texto ni mantiene conversaciones; no es adecuado para tareas de lenguaje.
- No hay información sobre sesgos del dataset CUB200 ni sobre el impacto de posibles desequilibrios de clases en las predicciones.
- Riesgo de sobreajuste a las condiciones de captura de CUB200 (fotos de aves en entornos controlados), con posible caída de rendimiento en imágenes del mundo real.
- Licencia "dinov3" etiquetada como "other": es imprescindible revisar los términos completos antes de cualquier uso comercial.
- No se documentan requisitos de hardware, cuantizaciones ni latencias, lo que dificulta la planificación de despliegues en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-cub200-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Dataset CUB200 (referencia habitual): no disponible en la información proporcionada
- Paper de DINOv3: no disponible en la información proporcionada
- Blog o demo oficial: no disponible en la información proporcionada
