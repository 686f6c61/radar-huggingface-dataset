# gatheluck/dinov3-7b-crowdpose-probes

## Resumen

`gatheluck/dinov3-7b-crowdpose-probes` es un conjunto de sondas (probes) de estimación de pose entrenadas sobre el modelo base `facebook/dinov3-vit7b16-pretrain-lvd1689m`, un ViT de 7.000 millones de parámetros de la familia DINOv3 de Meta. Lo publica el usuario gatheluck en Hugging Face y su propósito es servir como baseline de visión para la tarea de pose estimation sobre el conjunto de datos CrowdPose.

El repositorio no contiene un modelo generativo ni un checkpoint completo, sino sondas lineales o ligeras ajustadas sobre las representaciones congeladas del backbone DINOv3. Su interés radica en evaluar hasta qué punto las características autosupervisadas de un ViT de gran escala capturan estructura corporal en escenas con multitud de personas, un escenario difícil por las oclusiones y el solapamiento de instancias.

El acceso está restringido (gated) y el tamaño del repositorio figura como 0.0 GB, lo que sugiere que los artefactos pueden no estar materializados o requieren aceptar condiciones para su descarga. La información pública disponible es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) de DINOv3 como backbone congelado, con sondas de estimación de pose |
| Parametros totales | 7.000 millones en el backbone (facebook/dinov3-vit7b16-pretrain-lvd1689m); parámetros de las sondas no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; resolución de entrada no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | dinov3 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | No disponible (tamaño del repo: 0.0 GB) |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov3-vit7b16-pretrain-lvd1689m`, un Vision Transformer con parches de 16x16 y aproximadamente 7.000 millones de parámetros, preentrenado por Meta con el método DINOv3 sobre el dataset LVD-1689M (1.689 millones de imágenes). DINOv3 produce representaciones visuales densas de alta calidad mediante autosupervisión, sin etiquetas, lo que lo convierte en un extractor de características generalista para tareas downstream.

Sobre ese backbone, este repositorio añade sondas específicas para estimación de pose entrenadas con CrowdPose, un benchmark centrado en escenas con múltiples personas y oclusiones severas. No se dispone de información sobre el número de épocas, la composición exacta del conjunto de entrenamiento, la estrategia de congelación de capas ni si se emplearon técnicas de aumento de datos. Tampoco consta si las sondas son cabezas lineales, MLP o decodificadores más complejos.

## Capacidades

- Extracción de características visuales densas mediante el backbone DINOv3 ViT-7B.
- Estimación de pose humana (keypoints) en escenas con múltiples personas, orientada al benchmark CrowdPose.
- Evaluación de representaciones autosupervisadas como baseline de visión.
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso ni procesamiento de audio.
- No se documentan capacidades multilingües (modelo puramente visual).

## Casos de uso

- Investigación en estimación de pose en multitudes: usar las sondas como baseline para comparar representaciones de DINOv3 frente a otros backbones (ResNet, ViT clásicos) en escenas con oclusiones.
- Análisis de comportamiento en espacios públicos: detectar posturas y movimientos de peatones en imágenes de vigilancia o aforo, aprovechando la robustez de DINOv3 ante oclusiones.
- Deporte y biomecánica: extraer keypoints de varios atletas simultáneamente en una misma imagen para análisis de técnica.
- Interacción persona-robot en entornos concurridos: estimar poses de varias personas para planificación de navegación social.
- Análisis de vídeo para retail o seguridad: aplicar las sondas fotograma a fotograma para estudiar flujos y posturas de clientes.
- Benchmarking interno de modelos de visión: servir como referencia reproducible al evaluar nuevos backbones o estrategias de ajuste fino en CrowdPose.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, un backbone ViT de 7.000 millones de parámetros en precisión FP16 requiere del orden de 14 GB solo para pesos, más activaciones; en cuantización de 8 bits bajaría a unos 7 GB, pero estos cálculos son estimaciones generales y no datos publicados del repositorio.
- GPU recomendadas: no disponibles. Por tamaño del backbone, serían necesarias GPU de gama alta (A100 40/80 GB, H100) para inferencia cómoda en FP16; en consumer GPU solo cabría con cuantización agresiva.
- Cabe en consumer GPU: no disponible; previsiblemente no en FP16 en GPUs de 24 GB o menos sin cuantización.
- Opciones de despliegue: no disponibles. Al tratarse de un backbone ViT, podría servirse con frameworks de visión como PyTorch o ONNX Runtime, pero no hay documentación al respecto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/dinov3-7b-crowdpose-probes | 7B (backbone) | No disponible | Pose estimation (CrowdPose) | dinov3 | Gated |
| facebook/dinov3-vit7b16-pretrain-lvd1689m | 7B | No disponible | Backbone visual autosupervisado | dinov3 | Público en HF |
| Otros backbones para pose (p. ej. ViTpose, HRNet) | Menores (decenas de millones) | No disponible | Pose estimation | Variables | Públicos |

La comparativa detallada con alternativas concretas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar el repositorio.
- Tamaño del repositorio de 0.0 GB: los artefactos pueden no estar publicados o requerir descarga adicional; verificar antes de integrar.
- Licencia "dinov3" (etiquetada como "other"): es imprescindible revisar los términos exactos antes de cualquier uso comercial, ya que DINOv3 tiene condiciones específicas de Meta.
- Al ser sondas sobre un backbone congelado, el rendimiento depende fuertemente de la calidad del preentrenamiento de DINOv3 y de la distribución de CrowdPose; puede degradarse en dominios muy distintos.
- No hay información sobre sesgos, robustez ante dominios no vistos, ni métricas publicadas (AP, AR) que permitan valorar su calidad real.
- No se documenta el pipeline de preprocesado ni la resolución de entrada esperada, lo que dificulta la reproducción.
- Riesgo de alucinación no aplica (modelo no generativo), pero sí de falsos positivos o keypoints mal localizados en escenas muy densas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-crowdpose-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
