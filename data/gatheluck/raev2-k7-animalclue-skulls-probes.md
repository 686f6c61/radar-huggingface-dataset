# gatheluck/raev2-k7-animalclue-skulls-probes

## Resumen

`gatheluck/raev2-k7-animalclue-skulls-probes` es un conjunto de sondas de clasificación de imágenes (probes) construido sobre el modelo base `facebook/dinov3-vitl16-pretrain-lvd1689m`, el Vision Transformer de Meta (DINOv3, variante ViT-L/16 preentrenada con el dataset LVD-1689M). Lo publica el usuario gatheluck dentro de la categoría `vision-model-baselines` y del proyecto AnimalClue, orientado a la clasificación de imágenes de cráneos de animales.

No se trata de un modelo generativo ni de un LLM: es un artefacto de evaluación de representaciones visuales. La idea subyacente es reutilizar los embeddings congelados de DINOv3 ViT-L/16 y entrenar cabezas lineales (probes) para medir cuánta información semántica sobre clases de cráneos animales contiene el espacio latente del backbone. El sufijo `k7` sugiere una configuración con 7 clases o 7 pliegues de validación, aunque este detalle no se documenta en la información disponible.

Es relevante para investigadores que trabajan en evaluación de modelos de visión (linear probing, transferencia de representaciones) y en datasets de morfología animal. Su utilidad práctica es acotada: sirve como referencia de baseline, no como modelo listo para producción. El repositorio está vacío (0.0 GB), con 0 descargas y 0 likes, y el acceso es restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de poder descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/16) como backbone DINOv3, con cabezas de clasificación (probes) superpuestas |
| Parametros totales | no disponible (el backbone DINOv3 ViT-L/16 ronda los 300 M, pero no se confirma en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución de entrada no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de clasificación de imágenes, sin componente lingüístico) |
| Licencia | dinov3 (licencia específica de DINOv3; acceso restringido en HF) |
| Formato de pesos | no disponible (repo de 0.0 GB, sin pesos publicados visibles) |

## Arquitectura y entrenamiento

El backbone es DINOv3 ViT-L/16, un transformer de visión con parches de 16x16 y preentrenamiento auto-supervisado sobre el dataset LVD-1689M (1.689 millones de imágenes). DINOv3 emplea destilación auto-supervisada con profesores grandes y estrategias de regularización tipo Gram anchoring para producir representaciones densas de alta calidad que funcionan bien congeladas en tareas downstream. Sobre ese backbone, este repositorio añade probes: cabezas de clasificación ligeras (habitualmente lineales o MLP de una capa) entrenadas sobre las características extraídas, presumiblemente con el backbone congelado.

No se dispone de información sobre el número de tokens de entrenamiento de las probes, la composición exacta del dataset AnimalClue, si hubo aumento de datos, ni la estrategia de validación. El nombre `k7` apunta a una configuración de 7 clases o 7 folds, pero es una inferencia no confirmada. Tampoco se documenta si se aplicó congelación total del backbone o fine-tuning parcial. No hay innovaciones técnicas propias más allá del uso de DINOv3 como extractor.

## Capacidades

- Clasificación de imágenes de cráneos de animales en las clases definidas por el dataset AnimalClue (número exacto no disponible).
- Extracción de embeddings visuales densos mediante el backbone DINOv3 ViT-L/16, reutilizables para similitud, clustering o recuperación.
- Evaluación de la calidad de representaciones (linear probing) sobre un dominio morfológico específico.
- No soporta generación de texto, tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de audio.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Baseline de evaluación de representaciones: medir la accuracy de un probe lineal sobre DINOv3 congelado para comparar con otros backbones (CLIP, SigLIP, ViT preentrenados en ImageNet) en la misma tarea de clasificación de cráneos.
- Investigación en morfología animal: clasificar imágenes de cráneos por especie o taxón como paso previo a estudios morfométricos automatizados, usando los embeddings del backbone.
- Recuperación de imágenes por similitud: indexar los embeddings DINOv3 de un catálogo de cráneos y recuperar los más parecidos visualmente para revisión manual por un experto.
- Docencia y reproducción de experimentos: servir como ejemplo reproducible de linear probing sobre un ViT de Meta en un dominio acotado.
- Detección de dominio fuera de distribución: usar la confianza del probe para marcar imágenes que no encajan en las clases entrenadas y derivarlas a revisión humana.
- Punto de partida para fine-tuning: inicializar un clasificador específico de especies a partir del backbone DINOv3 y ajustar con un dataset propio mayor, aprovechando la calidad de las features congeladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un ViT-L/16 en fp16 requiere aproximadamente 1-2 GB de VRAM para lotes pequeños; en fp32, alrededor de 2-4 GB. Cifra orientativa, no confirmada para este repositorio.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente para inferencia del backbone ViT-L/16; para entrenar probes sobre features preextraídas basta CPU o una GPU modesta.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: PyTorch/TorchVision o Hugging Face Transformers con el checkpoint DINOv3; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de clasificación).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| raev2-k7-animalclue-skulls-probes | no disponible (backbone ViT-L/16) | resolución no especificada | Clasificación de cráneos (probes) | dinov3 | Gated en HF, repo 0.0 GB |
| facebook/dinov3-vitl16-pretrain-lvd1689m | ~300 M (ViT-L/16) | resolución variable | Backbone auto-supervisado | dinov3 | Público en HF |
| CLIP ViT-L/14 (OpenAI) | ~428 M | 224 px | Visión-lenguaje, zero-shot | MIT | Público en HF |
| SigLIP ViT-L/16 | ~400 M | 224-384 px | Visión-lenguaje, clasificación | Apache 2.0 | Público en HF |

La comparación directa no es posible porque este repositorio no publica métricas propias; los datos de parámetros de los alternativos son orientativos y corresponden a sus backbones.

## Limitaciones y advertencias

- Repositorio sin pesos visibles (0.0 GB) y con 0 descargas: no hay evidencia de que el artefacto sea funcional o reproducible.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso automatizado en pipelines.
- Licencia `dinov3` con posibles restricciones de uso comercial; conviene revisar los términos de DINOv3 antes de cualquier despliegue en producción.
- Al ser probes sobre un backbone congelado, la precisión depende enteramente de la calidad y el tamaño del dataset AnimalClue, no documentados.
- Riesgo de sobreajuste a las clases concretas del dataset; no generaliza a especies no incluidas.
- Sin información sobre sesgos del dataset (posible sobrerrepresentación de ciertas especies o condiciones de captura).
- No apto para generación de texto, razonamiento, agentes ni tareas multimodales más allá de clasificación de imágenes.
- No se documentan limitaciones de resolución de entrada ni preprocesado, lo que puede provocar resultados inconsistentes si se usa fuera del pipeline previsto.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/raev2-k7-animalclue-skulls-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Repositorio DINOv3 (Meta): https://github.com/facebookresearch/dinov3
- Paper DINOv3: no disponible en la información proporcionada
- Dataset AnimalClue: no disponible en la información proporcionada
