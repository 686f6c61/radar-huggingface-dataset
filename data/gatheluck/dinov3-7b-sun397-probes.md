# gatheluck/dinov3-7b-sun397-probes

## Resumen

`gatheluck/dinov3-7b-sun397-probes` es un conjunto de sondas (probes) de clasificación de imágenes derivado del modelo base `facebook/dinov3-vit7b16-pretrain-lvd1689m`, un ViT de 7.000 millones de parámetros de la familia DINOv3 de Meta. El autor, gatheluck, publica estas sondas ajustadas sobre el conjunto de datos SUN397, orientado a clasificación de escenas (397 categorías de entornos como interiores, exteriores, paisajes urbanos, etc.).

El propósito de este repositorio no es servir como modelo generativo, sino como referencia de evaluación (*vision-model-baselines*) para medir la calidad de las representaciones del backbone DINOv3 en una tarea concreta de clasificación de imágenes. Es relevante en el contexto de la evaluación de modelos de visión auto-supervisados: las sondas lineales o ligeras sobre características congeladas permiten comparar backbones de forma controlada sin reentrenar el modelo completo.

El repositorio está restringido (gated), tiene un tamaño de 0,0 GB (lo que sugiere que solo contiene los pesos de las sondas o ficheros de configuración, no el backbone completo), y no registra descargas ni *likes* en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) de 7B parámetros, backbone DINOv3 (ViT-7B/16) con sondas de clasificación |
| Parámetros totales | 7.000 millones (backbone base; las sondas añadidas no se detallan) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | `dinov3` (licencia específica de DINOv3, etiquetada como "other" en Hugging Face) |
| Formato de pesos | No disponible (tamaño del repo 0,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov3-vit7b16-pretrain-lvd1689m`, un Vision Transformer de 7.000 millones de parámetros con parches de 16×16, preentrenado por Meta con el método DINOv3 (auto-supervisión con destilación de profesores y objetivos de tipo DINO/iBOT). El preentrenamiento se realizó sobre el conjunto LVD-1689M, una colección curada de 1.689 millones de imágenes.

Sobre ese backbone se añaden sondas de clasificación ajustadas para SUN397, un benchmark de reconocimiento de escenas con 397 clases. No se dispone de información sobre el número exacto de épocas, la estrategia de congelación del backbone, el optimizador ni si las sondas son lineales o multicapa. Tampoco se documenta si hubo aumento de datos o ajuste fino parcial del backbone.

## Capacidades

- Clasificación de imágenes de escenas en 397 categorías (SUN397).
- Extracción de características visuales de alta dimensión mediante el backbone DINOv3 ViT-7B/16.
- Evaluación comparativa de representaciones visuales (baseline para experimentos de visión).
- No soporta generación de texto, código, matemáticas ni razonamiento lingüístico.
- No soporta tool calling, function calling ni uso como agente.
- No dispone de capacidades multilingües (es un modelo puramente visual).
- No incluye modo de razonamiento (*thinking*) ni capacidades de audio.

## Casos de uso

- Evaluación de backbones de visión: usar las sondas como referencia para comparar la calidad de representaciones de DINOv3 frente a otros modelos (CLIP, SigLIP, ViT clásicos) en clasificación de escenas.
- Clasificación automática de imágenes en pipelines de datos: etiquetar grandes volúmenes de imágenes por tipo de escena (interior, exterior, urbano, natural) para organizar datasets o filtrar contenido.
- Investigación en aprendizaje auto-supervisado: reproducir experimentos de *linear probing* sobre SUN397 para validar resultados publicados de DINOv3.
- Selección de modelo para productos de visión: decidir si el coste computacional de un ViT-7B se justifica frente a alternativas más pequeñas en una tarea de clasificación de escenas concreta.
- Benchmark interno de infraestructura: medir throughput y latencia de inferencia de un ViT de 7B en el hardware disponible antes de desplegar modelos de visión mayores.
- Filtrado de datasets para entrenamiento: usar la clasificación de escenas como paso de curación en la construcción de corpus de imágenes para otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un ViT de 7.000 millones de parámetros en precisión FP16 requiere del orden de 14 GB solo para pesos, más activaciones; en cuantización de 8 bits rondaría los 7 GB, pero no se confirma en la ficha del repositorio.
- GPU recomendadas: no disponible. Por tamaño del backbone, cabría esperar A100 40/80 GB, H100 o GPUs consumer de gama alta (RTX 4090 con 24 GB) en FP16, aunque no hay datos oficiales.
- Cabe en GPU consumer: no confirmado; probablemente en RTX 4090 en FP16 y en GPUs de 12-16 GB con cuantización, pero es una estimación no verificada.
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de visión, el despliegue típico sería con PyTorch/TorchVision o frameworks de visión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/dinov3-7b-sun397-probes | 7B (backbone) | Clasificación de escenas (SUN397) | No aplica | dinov3 | Gated en Hugging Face |
| facebook/dinov3-vit7b16-pretrain-lvd1689m | 7B | Backbone visual auto-supervisado | No aplica | dinov3 | Público en Hugging Face |
| Otros backbones ViT de visión (p. ej. CLIP ViT-L/14) | ~300M | Clasificación zero-shot / representaciones | No aplica | MIT / otras | Público |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El repositorio está restringido (gated): es necesario aceptar condiciones en Hugging Face para acceder a los ficheros.
- El tamaño del repo es 0,0 GB, por lo que es probable que no incluya los pesos completos del backbone; habría que descargar `facebook/dinov3-vit7b16-pretrain-lvd1689m` por separado.
- Licencia `dinov3` (etiquetada como "other"): es necesario revisar las condiciones específicas de DINOv3 antes de cualquier uso comercial.
- Modelo puramente visual: no procesa texto ni tiene capacidades lingüísticas, por lo que no es adecuado para tareas de NLP.
- Riesgo de sesgo en la clasificación de escenas: SUN397 tiene una distribución de clases y dominios concreta; el rendimiento puede degradarse en imágenes fuera de esa distribución.
- No hay información sobre calibración, umbrales de confianza ni métricas de error por clase.
- No se documentan requisitos de hardware ni tiempos de inferencia, lo que dificulta la planificación de despliegues en producción.
- Al ser un baseline de investigación, no se garantiza mantenimiento ni soporte del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-sun397-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
