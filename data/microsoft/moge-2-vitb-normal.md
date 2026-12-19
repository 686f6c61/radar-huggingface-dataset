# microsoft/moge-2-vitb-normal

## Resumen

MoGe 2 (Monocular Geometry Estimation) en su variante ViT-B Normal es un modelo de estimación de profundidad y geometría monocular desarrollado por Microsoft Research. Toma una única imagen RGB y predice un mapa de profundidad métrico junto con la geometría 3D de la escena (nube de puntos, normales de superficie y campos de flujo), resolviendo el problema de recuperar estructura tridimensional a partir de una sola vista sin necesidad de calibración de cámara ni múltiples imágenes.

El modelo se construye sobre el backbone Vision Transformer `facebook/dinov2-base` (ViT-B/14), afinado específicamente para la tarea de estimación de profundidad. La variante "Normal" hace referencia a la configuración de resolución y precisión de la cabeza de predicción dentro de la familia MoGe 2, que incluye distintos tamaños de backbone (ViT-S, ViT-B, ViT-L).

Es relevante porque MoGe 2 aborda limitaciones clásicas de los modelos de profundidad monocular, como la ambigüedad de escala y la distorsión en escenas con geometría compleja, mediante una formulación que predice profundidad métrica directamente y maneja escenas de interior y exterior. El repositorio de pesos ocupa aproximadamente 0,4 GB y se distribuye bajo licencia CC BY-NC-SA 4.0, lo que restringe su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/14) basado en `facebook/dinov2-base` con cabeza de predicción de profundidad/geometría |
| Parametros totales | no disponible (backbone DINOv2 ViT-B, ~86 M en el backbone; total exacto no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada es una imagen RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | CC BY-NC-SA 4.0 (pesos); código MIT con módulos DINOv2 bajo Apache 2.0 |
| Formato de pesos | no disponible explícitamente; repositorio de ~0,4 GB (pesos PyTorch) |

## Arquitectura y entrenamiento

MoGe 2 emplea un backbone Vision Transformer DINOv2 (ViT-B/14) como extractor de características visuales, sobre el que se añade una cabeza de predicción que estima profundidad métrica y geometría 3D. La formulación de MoGe está diseñada para producir mapas de profundidad con escala métrica y para representar la geometría de la escena de forma que se mitiguen los artefactos habituales de los modelos de profundidad monocular (como la distorsión de perspectiva en escenas amplias).

Los pesos se entrenaron sobre una mezcla de conjuntos de datos públicos, según la model card: Waymo Open Dataset, Argoverse 2, ARKitScenes, Taskonomy, Structured3D, 3D Ken Burns, Mid-Air, SYNTHIA, ScanNet++ y Synscapes. Esta combinación cubre escenas de conducción (Waymo, Argoverse 2), interiores (ARKitScenes, ScanNet++, Structured3D), escenas sintéticas (SYNTHIA, Synscapes) y datos de movimiento de cámara (3D Ken Burns). No se detalla en la información disponible el número de tokens/imágenes de entrenamiento, la composición exacta por dataset ni si se empleó RLHF/DPO (no aplica habitualmente a modelos de visión). Tampoco se documentan innovaciones específicas como decodificación especulativa o attention linear en la información proporcionada.

## Capacidades

- Estimación de profundidad monocular métrica a partir de una única imagen RGB.
- Predicción de geometría 3D de la escena (nube de puntos y estructura tridimensional), según la descripción del proyecto MoGe.
- Procesamiento de escenas de interior y exterior, incluyendo entornos de conducción e interiores reconstruidos.
- Integración como modelo de `pipeline_tag: depth-estimation` en el ecosistema Hugging Face Transformers.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, código, matemáticas, tool calling, agentes ni multilingüismo: es un modelo puramente visual.
- No se documentan modos especiales (thinking, visión adicional, audio) en la información disponible.

## Casos de uso

- Reconstrucción 3D a partir de una sola imagen: usar MoGe 2 para generar nubes de puntos y mapas de profundidad de fotografías únicas, útil en pipelines de captura 3D sin escáner dedicado, gracias a su predicción de geometría métrica.
- Realidad aumentada y mixta: estimar la profundidad de la escena en tiempo real para colocar objetos virtuales de forma coherente con la geometría real, aprovechando el backbone ViT-B ligero (~0,4 GB de pesos).
- Robótica y navegación: obtener mapas de profundidad de una cámara monocular para percepción de obstáculos y planificación de trayectorias en robots con presupuesto de sensores limitado.
- Conducción autónoma y asistencia al conductor: estimar profundidad de la escena vial a partir de una cámara frontal; el entrenamiento incluye Waymo Open Dataset y Argoverse 2, relevantes para este dominio.
- Reconstrucción de interiores y diseño: generar modelos 3D aproximados de habitaciones a partir de fotos, apoyándose en los datos de ARKitScenes, ScanNet++ y Structured3D usados en el entrenamiento.
- Efectos visuales y postproducción: crear mapas de profundidad para desenfoque de fondo, parallax 2D y composición de capas en vídeo o imagen fija.
- Evaluación de investigación en geometría monocular: servir como baseline reproducible para comparar métodos de estimación de profundidad métrica, dado que el código es MIT y los pesos están publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio de pesos ocupa ~0,4 GB, por lo que la inferencia en FP32/FP16 debería caber holgadamente en GPUs consumer de 4-8 GB, aunque no se confirma en la información proporcionada.
- GPU recomendadas: no disponible. Por el tamaño del backbone (ViT-B/14, ~86 M de parámetros), es razonable esperar ejecución en GPUs consumer (RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100) para procesamiento por lotes, pero no hay datos oficiales en la información disponible.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo (~0,4 GB de pesos), aunque no se documenta oficialmente.
- Opciones de despliegue: integración vía Hugging Face Transformers (`pipeline_tag: depth-estimation`); el repositorio oficial `microsoft/MoGe` en GitHub incluye código de inferencia. No se documentan opciones como vLLM, llama.cpp u Ollama (no aplican a modelos de visión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoGe 2 ViT-B Normal (este modelo) | ~86 M en backbone DINOv2 ViT-B (total no disponible) | Imagen RGB única | Profundidad y geometría monocular | CC BY-NC-SA 4.0 (pesos) | Hugging Face + GitHub |
| Depth Anything (ViT-B) | ~97 M (ViT-B) | Imagen RGB única | Profundidad monocular relativa | Apache 2.0 / MIT (según variante) | Hugging Face |
| ZoeDepth | no disponible | Imagen RGB única | Profundidad métrica monocular | MIT (código) | GitHub / Hugging Face |
| MiDaS (DPT) | ~123 M (ViT-B) | Imagen RGB única | Profundidad monocular relativa | MIT | Hugging Face |

Nota: los datos de comparación de los modelos alternativos son aproximados y no provienen de la información proporcionada; verifíquense en sus respectivas model cards antes de usarlos en producción.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0 en los pesos: prohíbe el uso comercial y exige atribución y share-alike. El código MIT no se extiende a los pesos.
- Los datos de entrenamiento incluyen conjuntos con términos no comerciales o solo de investigación (Waymo Open Dataset, Argoverse 2, ARKitScenes, ScanNet++, entre otros); el usuario debe revisar y cumplir las condiciones de cada dataset upstream.
- El uso de Waymo Open Dataset impone la Waymo Dataset License Agreement for Non-Commercial Use.
- Riesgo de alucinación geométrica: como todo modelo de profundidad monocular, puede producir estimaciones plausibles pero incorrectas en escenas fuera de la distribución de entrenamiento (objetos reflectantes, transparencias, texturas repetitivas, iluminación extrema).
- Sin componente lingüístico ni multilingüe; no apto para tareas de texto.
- No se documentan sesgos específicos ni métricas de robustez en la información disponible.
- Para producción comercial sería necesario sustituir estos pesos por una variante con licencia permisiva o negociar una licencia distinta con Microsoft.
- No se dispone de información sobre cuantización, latencia ni requisitos de hardware oficiales; deben validarse empíricamente antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/microsoft/moge-2-vitb-normal
- Repositorio oficial MoGe (GitHub): https://github.com/microsoft/MoGe
- Licencia del código MoGe (MIT): https://github.com/microsoft/MoGe/blob/main/LICENSE
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Términos de Waymo Open Dataset: https://waymo.com/open/terms
- Modelo base DINOv2: https://huggingface.co/facebook/dinov2-base
