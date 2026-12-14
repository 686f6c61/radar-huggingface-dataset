# gatheluck/raev2-k7-mnist-probes

## Resumen

`gatheluck/raev2-k7-mnist-probes` es un conjunto de sondas (probes) de clasificación de imágenes publicado en Hugging Face por el usuario `gatheluck`. No se trata de un modelo generativo de lenguaje, sino de un artefacto derivado de un backbone de visión: el modelo base declarado es `facebook/dinov3-vitl16-pretrain-lvd1689m`, un Vision Transformer de DINOv3 con parche de 16 y variante L. El nombre sugiere un experimento de evaluación de representaciones (probes lineales o similares) sobre MNIST, probablemente dentro de una familia de experimentos "raev2" con configuraciones k7.

El repositorio tiene un tamaño de 0.0 GB, lo que indica que no contiene pesos completos del backbone, sino artefactos ligeros (cabezas de clasificación, configuraciones o resultados). Está etiquetado como `vision-model-baselines`, `mnist` e `image-classification`, y su acceso es restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de descargarlo.

Su relevancia es acotada: sirve como referencia reproducible para comparar la calidad de las representaciones de DINOv3 en una tarea sencilla como MNIST, no como modelo desplegable en producción. La información pública disponible es mínima y no se han publicado métricas ni detalles de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (derivado de DINOv3 ViT-L/16) como backbone; el artefacto es un conjunto de probes de clasificación |
| Parametros totales | no disponible (el repo ocupa 0.0 GB; no contiene pesos completos del backbone) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; el backbone base usa resolución de imagen, no contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | dinov3 (etiquetada como `license:other` en Hugging Face) |
| Formato de pesos | no disponible (repo de 0.0 GB; probablemente configuraciones y cabezas ligeras, no safetensors/GGUF completos) |

## Arquitectura y entrenamiento

El modelo base es `facebook/dinov3-vitl16-pretrain-lvd1689m`, un Vision Transformer de la familia DINOv3 con tamaño L y parche de 16, preentrenado por Meta con el dataset LVD-1689M. DINOv3 se entrena con objetivos de autosupervisión (destilación de representaciones y self-distillation con teacher), orientados a producir embeddings visuales densos y transferibles. El artefacto `raev2-k7-mnist-probes` se apoya en ese backbone y añade sondas de clasificación para MNIST, presumiblemente entrenadas sobre representaciones congeladas.

No se dispone de información sobre el número de tokens de entrenamiento de las probes, la composición del dataset más allá de MNIST, ni si hubo ajuste fino del backbone. El sufijo "k7" y "raev2" no está documentado en la información proporcionada; podría referirse a una configuración experimental (por ejemplo, número de clases, semilla o variante de regularización), pero no se puede confirmar. Tampoco se documentan innovaciones técnicas específicas de este repositorio.

## Capacidades

- Clasificación de imágenes de dígitos manuscritos (MNIST) mediante sondas sobre representaciones de DINOv3.
- Extracción de embeddings visuales si se reutiliza el backbone base (ViT-L/16 de DINOv3).
- Evaluación de calidad de representaciones: útil para comparar la transferibilidad del backbone en tareas de baja complejidad.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales más allá de la clasificación.

## Casos de uso

- Evaluación de backbones de visión: usar las probes como referencia para medir cuánta información semántica conserva DINOv3 ViT-L/16 en una tarea trivial como MNIST, comparando con otras cabezas lineales.
- Reproducibilidad de baselines: servir como punto de comparación fijo en experimentos de representación visual dentro de un pipeline de investigación.
- Docencia y experimentación: ejemplo mínimo de cómo adaptar un ViT preentrenado a una tarea de clasificación con pocos recursos.
- Análisis de sesgo de representación: estudiar qué dígitos se confunden más al usar embeddings de DINOv3, lo que informa sobre la geometría del espacio latente.
- Prototipado rápido de clasificadores: si el artefacto incluye una cabeza entrenada, puede integrarse en demos de clasificación de dígitos sin reentrenar.
- Verificación de pipelines de Hugging Face: probar flujos de descarga con acceso gated, carga de modelos de visión y evaluación con `transformers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para las probes (repo de 0.0 GB). Si se usa el backbone DINOv3 ViT-L/16 completo, se requiere aproximadamente 1.2 GB en fp16 solo para pesos, más memoria para activaciones según resolución de imagen.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el backbone en fp16 a resoluciones moderadas; A100/H100 no son necesarias para MNIST.
- Cabe en GPU de consumo: sí, en GTX 1660, RTX 3060, RTX 4090 y similares, siempre que se cargue el backbone base.
- Opciones de despliegue: `transformers` con `AutoModelForImageClassification`, `timm` para el backbone, y exportación a ONNX si se requiere. No aplica vLLM, llama.cpp ni Ollama (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/resolución | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gatheluck/raev2-k7-mnist-probes` | no disponible (repo 0.0 GB) | MNIST (28x28) | Clasificación de dígitos | dinov3 | Gated en HF |
| `facebook/dinov3-vitl16-pretrain-lvd1689m` | ~300M (ViT-L) | Imagen, parche 16 | Backbone visual autosupervisado | DINOv3 | Público en HF |
| `google/vit-base-patch16-224` | ~86M | Imagen 224x224 | Clasificación/backbone | Apache 2.0 | Público en HF |
| `openai/clip-vit-large-patch14` | ~428M | Imagen 224x224 + texto | Multimodal | MIT | Público en HF |

La comparación directa es limitada porque el artefacto no es un modelo completo, sino un conjunto de sondas sobre un backbone concreto. Frente a ViT-B/16 o CLIP, DINOv3 ViT-L/16 ofrece representaciones densas de mayor calidad, pero a coste de más parámetros y una licencia más restrictiva.

## Limitaciones y advertencias

- El repositorio no contiene pesos completos del backbone (0.0 GB), por lo que no es un modelo autónomo listo para inferencia sin cargar `facebook/dinov3-vitl16-pretrain-lvd1689m`.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar.
- Licencia DINOv3: conviene revisar los términos exactos antes de uso comercial, ya que no es una licencia permisiva tipo Apache o MIT.
- Tarea muy específica (MNIST): el rendimiento en otros dominios visuales no está garantizado ni documentado.
- Sin información sobre sesgos: no se han publicado análisis de sesgo ni de robustez.
- Riesgo de alucinación no aplica (no es generativo), pero sí riesgo de sobreajuste a la tarea de dígitos si se reutilizan las probes fuera de contexto.
- Sin datos de benchmarks: no se puede afirmar su calidad relativa frente a otras sondas o clasificadores de MNIST.
- Fecha de creación futura (2026-12-14) en los metadatos: conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/raev2-k7-mnist-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
