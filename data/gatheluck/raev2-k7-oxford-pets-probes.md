# gatheluck/raev2-k7-oxford-pets-probes

## Resumen

`raev2-k7-oxford-pets-probes` es un conjunto de sondas (probes) de clasificación de imágenes publicadas por el usuario gatheluck sobre el modelo base `facebook/dinov3-vitl16-pretrain-lvd1689m`, un Vision Transformer de Meta (DINOv3) con parche de 16x16 y variante "L" (large). No se trata de un modelo generativo ni de un LLM, sino de un artefacto de evaluación: sondas lineales o ligeras entrenadas sobre las representaciones congeladas de DINOv3 para la tarea de clasificación del dataset Oxford-IIIT Pets.

El nombre sugiere que forma parte de una familia de baselines de visión ("raev2", "k7", "probes") orientada a medir la calidad de las representaciones del backbone en tareas de clasificación fina (razas de mascotas: 37 clases de perros y gatos). Es relevante para investigadores que comparan backbones de visión congelados y quieren reproducir métricas de linear probing sobre DINOv3 sin reentrenar el extractor de características.

El repositorio tiene 0 descargas, 0 likes y un tamaño de 0.0 GB (probablemente solo contiene pesos de las cabezas de clasificación, no el backbone completo), y el acceso está restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de descargarlo. La información pública disponible es muy escasa: no hay model card detallada, ni resultados de benchmarks, ni detalles de entrenamiento más allá de los tags.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/16) como backbone congelado + sondas de clasificación (probes) |
| Parametros totales | no disponible (el backbone DINOv3 ViT-L/16 tiene ~300M, pero el repo no especifica el tamaño de las sondas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada no especificada, DINOv3 ViT-L/16 suele operar a 224x224 o resoluciones superiores) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | dinov3 (licencia específica de DINOv3; acceso gated con condiciones adicionales) |
| Formato de pesos | no disponible (repo de 0.0 GB; presumiblemente safetensors o similar para las cabezas) |

## Arquitectura y entrenamiento

El artefacto se construye sobre `facebook/dinov3-vitl16-pretrain-lvd1689m`, un Vision Transformer de tipo DINOv3 con parche de 16x16 y escala "large". DINOv3 es la tercera iteración de la familia de auto-supervisión de Meta, entrenada con destilación de características y objetivos de auto-supervisión sobre grandes corpus de imágenes (el sufijo "lvd1689m" hace referencia al dataset de preentrenamiento, LVD-1689M). El backbone se usa presumiblemente congelado y las "probes" son cabezas de clasificación entrenadas sobre las representaciones extraídas.

No se dispone de información sobre el número de épocas, el optimizador, la composición exacta del dataset de sondas ni si se aplicó data augmentation. El tag `vision-model-baselines` y el nombre `raev2-k7` sugieren que forma parte de una batería de experimentos (posiblemente variantes k=7) para comparar backbones en linear probing. No hay evidencia de RLHF, DPO ni fine-tuning completo del backbone; se trata de un artefacto de evaluación, no de un modelo entrenado de extremo a extremo para producción.

## Capacidades

- Clasificación de imágenes en 37 clases del dataset Oxford-IIIT Pets (razas de perros y gatos).
- Extracción de características visuales mediante el backbone DINOv3 ViT-L/16 (representaciones densas de alta calidad).
- Evaluación de linear probing / few-shot sobre representaciones congeladas.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No soporta visión generativa, audio ni modalidades distintas de la imagen.
- Capacidades multilingües: no aplica (no procesa texto).
- Capacidad especial: sirve como baseline reproducible para comparar backbones de visión en tareas de clasificación fina.

## Casos de uso

- Evaluación de backbones de visión: usar las sondas para medir la calidad de las representaciones de DINOv3 ViT-L/16 frente a otros backbones (CLIP, SigLIP, ViT clásicos) en Oxford-IIIT Pets, con protocolo de linear probing congelado.
- Reproducción de baselines en investigación: comparar resultados publicados de DINOv3 con las métricas obtenidas por estas sondas para validar pipelines de extracción de características.
- Selección de backbone para clasificación fina: si el modelo rinde bien en razas de mascotas (clases visualmente similares), es un indicio de que sus features son útiles para dominios con clases próximas (productos, especies, defectos industriales).
- Prototipado rápido de clasificadores: congelar DINOv3 y entrenar solo una cabeza lineal sobre un dataset propio, usando este repo como referencia de implementación y de expectativas de rendimiento.
- Docencia y experimentación: ejemplo didáctico de linear probing sobre ViT auto-supervisado, con un dataset pequeño y bien conocido (Oxford-Pets).
- Auditoría de artefactos gated: estudiar el flujo de acceso restringido y las condiciones de licencia DINOv3 en un caso real de publicación de sondas derivadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone DINOv3 ViT-L/16 ronda los 300M de parámetros; en fp16 requiere aproximadamente 0.6-1 GB solo para pesos, más activaciones según resolución y batch. Las sondas añaden un coste despreciable.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia en batch pequeño; A100/H100 solo necesarias para extracción de features a gran escala o fine-tuning del backbone.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, incluso con batches moderados.
- Opciones de despliegue: PyTorch + Hugging Face Transformers (AutoModel), TorchScript/ONNX para exportación, o integración en pipelines con `timm` si el backbone está disponible allí. No aplica vLLM, llama.cpp ni Ollama (no es un LLM).
- Latencia y throughput estimados: no disponibles; dependen de la GPU y de la resolución de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| raev2-k7-oxford-pets-probes (este) | no disponible (backbone ~300M) | imagen (resolución no especificada) | Clasificación Oxford-Pets (37 clases) | dinov3, gated | Hugging Face, acceso restringido |
| facebook/dinov3-vitl16-pretrain-lvd1689m | ~300M | imagen | Backbone auto-supervisado (features) | dinov3 | Hugging Face, gated |
| openai/clip-vit-large-patch14 | ~428M | imagen + texto | Clasificación zero-shot / retrieval | MIT (según variante) | Hugging Face, abierto |
| google/siglip-so400m-patch14-384 | ~878M | imagen + texto | Clasificación zero-shot / retrieval | Apache 2.0 | Hugging Face, abierto |

La comparación directa con CLIP o SigLIP no es del todo equivalente: este repo es un artefacto de evaluación sobre un backbone concreto, no un modelo multimodal. Para tareas de clasificación supervisada fina, DINOv3 suele ser competitivo frente a CLIP en linear probing, pero no se dispone de métricas en este repo para confirmarlo.

## Limitaciones y advertencias

- Información pública muy escasa: no hay model card, ni detalles de entrenamiento, ni métricas; el uso en producción requeriría validación propia.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face; no es descargable de forma anónima.
- Licencia `dinov3`: no es una licencia open source estándar; conviene revisar las condiciones de uso comercial del backbone DINOv3 antes de desplegar derivados.
- Sesgos: el dataset Oxford-IIIT Pets está sesgado hacia razas comunes en entornos occidentales; el modelo hereda los sesgos del backbone y del dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí puede producir clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Limitaciones de idioma: no aplica (modelo de visión).
- Restricciones de producción: al ser un artefacto de evaluación con 0 descargas y sin documentación, no se recomienda como componente crítico sin auditoría previa.
- Tamaño del repo de 0.0 GB: es posible que solo contenga las cabezas de clasificación y no el backbone, lo que obliga a descargar DINOv3 por separado.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/raev2-k7-oxford-pets-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Dataset Oxford-IIIT Pets: https://www.robots.ox.ac.uk/~vgg/data/pets/
- Repositorio DINOv3 (Meta): https://github.com/facebookresearch/dinov3
