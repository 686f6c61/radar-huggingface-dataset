# gatheluck/raev2-k7-animalclue-footprint-probes

## Resumen

`raev2-k7-animalclue-footprint-probes` es un conjunto de sondas lineales (linear probes) entrenadas sobre las representaciones internas del modelo de visión `facebook/dinov3-vitl16-pretrain-lvd1689m`. Lo publica el usuario `gatheluck` bajo el paraguas del proyecto AnimalClue y la serie de baselines de modelos de visión (vision-model-baselines). No es un modelo generativo ni un clasificador end-to-end: es un artefacto de evaluación que permite medir qué información contiene el backbone DINOv3 en cada capa y cabeza de atención para la tarea de identificación de huellas de animales.

El propósito es diagnóstico y de investigación: en lugar de afinar el modelo completo, se entrenan clasificadores lineales sobre activaciones congeladas para cuantificar la calidad de las representaciones. El sufijo "k7" hace referencia a la variante o configuración concreta dentro de la familia de sondas publicadas por el autor, y "footprint" indica que la tarea objetivo es la clasificación de huellas (footprints) de animales.

Su relevancia es acotada pero específica: sirve como referencia reproducible para quien quiera comparar representaciones de DINOv3 frente a otros backbones en tareas de clasificación fina de imágenes biológicas, y como ejemplo de metodología de probing. El acceso está restringido (gated) y requiere aceptar las condiciones en Hugging Face; la licencia declarada es la de DINOv3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas lineales sobre backbone ViT (DINOv3 ViT-L/16); el backbone es un transformer de visión |
| Parametros totales | No disponible (depende de la dimensión de activaciones y del número de clases; no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; resolución de entrada no especificada, el backbone base usa parches de 16x16) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de visión, sin procesamiento de lenguaje) |
| Licencia | DINOv3 (etiquetada como "other" en Hugging Face; hereda la del modelo base) |
| Formato de pesos | No disponible (no se listan archivos en la información proporcionada) |

## Arquitectura y entrenamiento

El artefacto se apoya en `facebook/dinov3-vitl16-pretrain-lvd1689m`, un Vision Transformer grande (ViT-L) con parches de 16x16, preentrenado por Meta con el método DINOv3 sobre el corpus LVD-1689M. Sobre las representaciones congeladas de ese backbone, el autor entrena sondas lineales: clasificadores de una o pocas capas que se ajustan sobre las activaciones extraídas para la tarea de clasificación de huellas de animales del conjunto AnimalClue.

No se dispone de información sobre el número de tokens de entrenamiento de las sondas, la composición exacta del dataset AnimalClue, el número de clases ni si se aplicó aumento de datos o regularización. Tampoco se documenta si las sondas se entrenan por capa, por cabeza de atención o sobre el token CLS, ni si se emplea alguna técnica de agregación de características. La innovación metodológica, en todo caso, es el propio enfoque de probing sobre un backbone congelado, que aísla la calidad de las representaciones de cualquier efecto de fine-tuning.

## Capacidades

- Clasificación de imágenes restringida al dominio de huellas de animales (footprints) del benchmark AnimalClue.
- Extracción de características visuales mediante el backbone DINOv3 ViT-L/16 subyacente.
- Evaluación diagnóstica de representaciones: permite medir la lineal separabilidad de las activaciones en distintas capas.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües (no procesa lenguaje).
- Sin modo thinking, visión generativa ni audio.

## Casos de uso

- Evaluación de backbones para visión biológica: usar las sondas como referencia para comparar la calidad de las representaciones de DINOv3 frente a otros modelos (CLIP, SigLIP, ViT clásicos) en la misma tarea de clasificación de huellas.
- Análisis de capas: extraer activaciones de distintas profundidades del ViT-L y entrenar sondas equivalentes para identificar en qué capa la información discriminativa de huellas es más linealmente accesible.
- Reproducibilidad de baselines: servir como punto de partida congelado en experimentos de investigación donde se quiera aislar el efecto del backbone sin reentrenar.
- Selección de modelo para pipelines de cámaras de trampeo: si las sondas muestran buena separabilidad, el backbone DINOv3 puede justificar su uso en clasificación de fauna a partir de imágenes de campo.
- Docencia y metodología: ejemplo práctico de linear probing sobre modelos de visión congelados para cursos de representación del aprendizaje.
- Auditoría de sesgos del backbone: analizar qué clases de huellas se confunden sistemáticamente para detectar limitaciones del preentrenamiento de DINOv3 en dominios alejados de imágenes naturales genéricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para las sondas; el backbone DINOv3 ViT-L/16 requiere del orden de varios GB en precisión completa, pero no se especifican cifras en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: no documentadas (no se listan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de visión, el despliegue típico sería vía PyTorch/TorchVision o transformers, pero no se confirma).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Tarea | Licencia | Acceso |
|---|---|---|---|---|---|
| raev2-k7-animalclue-footprint-probes | Sondas lineales | DINOv3 ViT-L/16 | Clasificación de huellas | DINOv3 | Restringido (gated) |
| Backbone DINOv3 ViT-L/16 (facebook) | Modelo de visión | ViT-L/16 | Representaciones generales | DINOv3 | Público |
| Sondas lineales sobre CLIP ViT-L/14 | Sondas lineales | CLIP ViT-L/14 | Clasificación de imágenes | MIT (CLIP) | Público |
| Fine-tuning completo de ViT-L en AnimalClue | Modelo ajustado | ViT-L/16 | Clasificación de huellas | Variable | No disponible |

La comparación con alternativas concretas de la misma serie de sondas (otras variantes k del autor) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de propósito general: solo clasifica las clases de huellas definidas en AnimalClue; fuera de ese dominio su salida carece de sentido.
- Las sondas lineales heredan los sesgos del backbone DINOv3 y del dataset AnimalClue; no se documentan análisis de sesgo.
- Riesgo de sobreinterpretación: una sonda lineal con buena accuracy no implica que el backbone sea adecuado para otras tareas de fauna.
- Licencia DINOv3: restringe ciertos usos comerciales; es necesario revisar los términos antes de cualquier despliegue en producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatización de pipelines.
- No se documentan limitaciones de contexto ni de idioma porque el artefacto no procesa lenguaje.
- Ausencia de información sobre el número de clases, el splits de evaluación y las métricas obtenidas impide validar su rendimiento de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/raev2-k7-animalclue-footprint-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
