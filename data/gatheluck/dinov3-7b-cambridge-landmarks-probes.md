# gatheluck/dinov3-7b-cambridge-landmarks-probes

## Resumen

DINOv3 7B Cambridge Landmarks probes es un conjunto de sondas lineales (linear probes) entrenadas sobre el modelo de visión auto-supervisado facebook/dinov3-vit7b16-pretrain-lvd1689m, publicado por el usuario gatheluck en Hugging Face. No se trata de un modelo generativo ni de un modelo de lenguaje, sino de artefactos de evaluación que permiten medir la calidad de las representaciones internas del backbone DINOv3 ViT-7B sobre el conjunto de datos Cambridge Landmarks, un benchmark clásico de localización visual y estimación de pose de cámara.

El interés de esta publicación es acotado pero técnico: sirve como línea base (baseline) reproducible para investigadores que trabajan en localización visual y quieren comprobar cómo se comportan las features de DINOv3 de escala 7B frente a versiones más pequeñas del mismo backbone. El modelo base es un Vision Transformer de aproximadamente 7.000 millones de parámetros preentrenado con el objetivo auto-supervisado DINOv3 sobre el corpus LVD-1689M.

Es relevante ahora porque DINOv3 representa la última generación de encoders visuales auto-supervisados de Meta y su variante de 7B es de las más grandes disponibles; disponer de sondas sobre benchmarks de localización como Cambridge Landmarks facilita comparaciones cuantitativas sin necesidad de reentrenar desde cero. La licencia es la específica de DINOv3 (etiquetada como "other"/"dinov3"), y el repositorio está sujeto a acceso restringido (gated).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-7B/16) preentrenado con DINOv3; las sondas son cabezas lineales sobre las features extraídas |
| Parametros totales | Aproximadamente 7.000 millones en el backbone base (facebook/dinov3-vit7b16-pretrain-lvd1689m); parámetros de las sondas no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; resolución de entrada 16 px por parche, tamaño de imagen no disponible) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | DINOv3 (etiquetada como "other", acceso restringido/gated) |
| Formato de pesos | No disponible (tamaño del repo 0.0 GB en la información proporcionada) |

## Arquitectura y entrenamiento

El componente central es el backbone DINOv3 ViT-7B/16 de Meta, un Vision Transformer con parches de 16x16 píxeles y aproximadamente 7.000 millones de parámetros, preentrenado de forma auto-supervisada con el método DINOv3 sobre el dataset LVD-1689M (1.689 millones de imágenes). DINOv3 combina destilación de un teacher EMA, regularización tipo Gram anchoring y objetivos auto-supervisados para producir representaciones densas de alta calidad sin necesidad de etiquetas. No se dispone de detalles sobre el número exacto de tokens de entrenamiento ni sobre la composición pormenorizada del dataset más allá de la referencia LVD-1689M.

Sobre ese backbone, el autor gatheluck ha entrenado sondas lineales específicas para Cambridge Landmarks, un benchmark de localización visual que consiste en secuencias de edificios de la Universidad de Cambridge con poses de cámara conocidas. Las sondas se ajustan sobre features congeladas del backbone y se evalúan para tareas de regresión de pose (posición y orientación). No se dispone de información sobre hiperparámetros de entrenamiento, número de imágenes usadas ni protocolo exacto de evaluación en la información proporcionada.

## Capacidades

- Extracción de features visuales densas mediante el backbone DINOv3 ViT-7B/16.
- Evaluación de representaciones para localización visual y estimación de pose de cámara sobre Cambridge Landmarks.
- Servir como baseline reproducible para comparar backbones de distinto tamaño en tareas de visión geométrica.
- No es un modelo generativo: no produce texto, código ni respuestas conversacionales.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de audio.
- No dispone de modo thinking ni de decodificación especulativa.

## Casos de uso

- Investigación en localización visual: usar las sondas como referencia para medir cuánta información de pose capturan las features de DINOv3 7B frente a variantes ViT-S/B/L, sin reentrenar el backbone.
- Selección de backbone para SLAM visual: comparar el rendimiento de DINOv3 7B en Cambridge Landmarks para decidir si merece la pena el coste computacional frente a encoders más pequeños en un pipeline de odometría visual.
- Reproducibilidad de benchmarks: emplear las sondas publicadas para verificar resultados de terceros sobre Cambridge Landmarks con el mismo protocolo.
- Estudio de escalado en visión auto-supervisada: analizar empíricamente la relación entre tamaño del encoder y precisión en regresión de pose.
- Docencia y formación: ilustrar cómo se evalúan representaciones congeladas mediante sondas lineales en tareas geométricas.
- Base para fine-tuning posterior: partir de las features del backbone para tareas de relocalización en entornos de gran escala con datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del backbone ViT-7B/16 en fp16: en torno a 14 GB solo para pesos, más activaciones; en fp32 se duplica.
- GPU recomendadas para el backbone: A100 40/80 GB, H100, o GPUs consumer con 24 GB o más (RTX 3090, RTX 4090) en precisión reducida.
- No cabe con holgura en GPUs consumer de menos de 16 GB sin cuantización o descarga parcial a CPU.
- Las sondas lineales en sí son ligeras y pueden ejecutarse en CPU una vez extraídas las features.
- Opciones de despliegue: PyTorch/TorchVision, Hugging Face Transformers (si el backbone está integrado), extracción offline de features y evaluación posterior.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3 ViT-7B/16 (este backbone) | ~7.000 M | Imágenes, parches 16x16 | Features visuales auto-supervisadas | DINOv3 (gated) | Hugging Face, acceso restringido |
| DINOv3 ViT-L/16 | ~300 M | Imágenes, parches 16x16 | Features visuales auto-supervisadas | DINOv3 | Hugging Face |
| DINOv2 ViT-g/14 | ~1.100 M | Imágenes, parches 14x14 | Features visuales auto-supervisadas | Apache 2.0 (DINOv2) | Hugging Face |
| CLIP ViT-L/14 | ~428 M | Imágenes + texto | Visión-lenguaje contrastivo | MIT (variantes OpenAI) | Hugging Face |

La comparación se centra en el backbone, ya que las sondas de Cambridge Landmarks son específicas de este repositorio y no tienen equivalentes públicos directos en la información disponible.

## Limitaciones y advertencias

- El repositorio está sujeto a acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo.
- La licencia DINOv3 ("other") impone condiciones específicas; conviene revisar los términos antes de cualquier uso comercial.
- Las sondas están entrenadas exclusivamente para Cambridge Landmarks; no generalizan necesariamente a otros datasets de localización.
- El tamaño del repositorio figura como 0.0 GB, lo que sugiere que los pesos pueden no estar alojados o que la información está incompleta.
- No es un modelo de lenguaje: no debe evaluarse con métricas tipo MMLU, HumanEval o GSM8K.
- Riesgo de sobreajuste de las sondas al protocolo concreto de Cambridge Landmarks empleado por el autor; los resultados pueden no ser directamente comparables con otros papers.
- No se dispone de información sobre sesgos del backbone más allá de los inherentes al dataset LVD-1689M.
- El coste computacional del backbone 7B limita su uso en entornos con recursos modestos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-cambridge-landmarks-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
