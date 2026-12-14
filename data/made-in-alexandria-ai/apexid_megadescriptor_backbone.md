# Made-In-Alexandria-AI/ApexID_MegaDescriptor_Backbone

## Resumen

ApexID_MegaDescriptor_Backbone es un codificador de imágenes (image encoder) especializado en reidentificación de animales, desarrollado por Made-In-Alexandria-AI. Se trata de un fine-tuning del checkpoint BVRA/MegaDescriptor-L-384, un Swin Transformer de 195,20 millones de parámetros que transforma una imagen de un animal segmentado en un embedding de 1536 dimensiones normalizado en L2, de forma que individuos de cualquier especie pueden compararse mediante similitud coseno.

El modelo se entrena con la denominada ApexID Hierarchical Loss, presentada en el artículo "ApexID: Hierarchical Learning for Multi-Species Animal Re-Identification" (arXiv:2611.29723). Según la model card, esta función de pérdida aporta +7,17 puntos de Rank-1 sobre el checkpoint original de MegaDescriptor-L y +2,98 sobre la mejor pérdida baseline con el mismo backbone, lo que lo convierte en una alternativa relevante para pipelines de reidentificación de fauna salvaje.

Su relevancia actual reside en que aborda el problema de la reidentificación multi-especie con un único codificador: en lugar de entrenar un modelo por especie, el encoder generaliza a categorías no vistas durante el entrenamiento (por ejemplo, elefantes en ELPephants), aunque con puntuaciones absolutas todavía modestas. El modelo tiene licencia CC BY-NC 4.0, por lo que su uso comercial está restringido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MegaDescriptor-L (Swin Transformer, según tags del repo) |
| Parámetros totales | 195,20 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 384 × 384 RGB) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | CC BY-NC 4.0 (solo uso no comercial, con atribución) |
| Formato de pesos | PyTorch state dict (`best_backbone.pt`) |
| Dimensión del embedding | 1536-d, normalizado en L2 |
| Resolución de entrada | 384 × 384 RGB, normalización media (0,5, 0,5, 0,5) y desviación (0,5, 0,5, 0,5) |
| Modelo base | BVRA/MegaDescriptor-L-384 (revisión `33b3c6f4ee0c386a4126cc3dcd23843920613fa1`) |
| Tamaño del repo | 0,8 GB |
| Pipeline | image-feature-extraction |

## Arquitectura y entrenamiento

El modelo es un codificador de imágenes basado en MegaDescriptor-L, que internamente corresponde a un Swin Transformer (así etiquetado en el repositorio) con 195,20 M de parámetros. Toma imágenes RGB de 384 × 384 píxeles y produce un vector de 1536 dimensiones normalizado en L2, apto para búsqueda por similitud coseno. El checkpoint se inicializa desde BVRA/MegaDescriptor-L-384 y se afina con la ApexID Hierarchical Loss, una función de aprendizaje métrico jerárquico diseñada para reidentificación multi-especie.

El entrenamiento se realizó sobre el corpus ApexID: 132.533 imágenes curadas de 13.348 identidades procedentes de 19 conjuntos de datos públicos de reidentificación animal. La model card no detalla el número total de tokens ni la composición exacta del dataset, pero sí indica que las imágenes se segmentan para que el modelo trabaje con el primer plano del animal. No se menciona el uso de RLHF ni DPO, algo esperable en un modelo de visión puro. La innovación técnica principal es la propia pérdida jerárquica, que supera a alternativas como ArcFace, Dynamic ArcFace y SphereFace2 sobre el mismo backbone en los experimentos del artículo.

## Capacidades

- Extracción de características visuales: genera embeddings de 1536 dimensiones a partir de imágenes de animales.
- Reidentificación de individuos: permite emparejar una imagen de consulta contra una galería de individuos conocidos mediante similitud coseno.
- Clustering de individuos desconocidos: los embeddings pueden agruparse para descubrir identidades nuevas.
- Generalización multi-especie: entrenado sobre 19 datasets de fauna, cubre numerosas especies en un único codificador.
- Transferencia a categorías no vistas: los experimentos muestran cierta capacidad de transferencia a especies ausentes del entrenamiento (ELPephants).
- Funcionamiento con primer plano segmentado: rinde mejor cuando la imagen de entrada contiene el animal segmentado.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica.
- Capacidades especiales: no disponibles más allá de la extracción de embeddings.

## Casos de uso

- Monitorización de fauna con cámaras trampa: el encoder permite comparar las imágenes capturadas por cámaras de campo contra una galería de individuos conocidos, facilitando el seguimiento de poblaciones sin identificación manual.
- Conservación de especies amenazadas: en proyectos con elefantes, gorilas o jaguares, el modelo puede priorizar candidatos para revisión experta, reduciendo el volumen de imágenes que un biólogo debe inspeccionar.
- Estudios de dinámica poblacional: agrupando los embeddings de individuos no etiquetados se pueden estimar recuentos y patrones de reaparición, útil para censos aproximados.
- Reidentificación en programas de reintroducción: permite verificar si un animal avistado corresponde a un individuo liberado previamente, comparando la consulta con la base de datos del programa.
- Investigación en aprendizaje métrico: sirve como baseline o componente para experimentos sobre pérdidas jerárquicas y reidentificación multi-especie, dado que el código y la configuración están publicados.
- Preprocesado para anotación asistida: los embeddings pueden alimentar herramientas de etiquetado semiautomático que propongan candidatos a un anotador humano, acelerando la curación de nuevos datasets.
- Filtrado de imágenes en pipelines de ciencia ciudadana: integrado en una plataforma de imágenes aportadas por voluntarios, el modelo puede agrupar avistamientos del mismo individuo para su revisión posterior.

## Benchmarks y rendimiento

Recuperación closed-set, promediada sobre cuatro datasets externos (ELPephants, GCN-ID, Bristol Gorillas y datos privados de jaguares) y cinco semillas de partición disjunta por observación, en porcentaje. Todas las filas usan el backbone MegaDescriptor-L.

| Modelo | Rank-1 | mAP | mINP |
|---|---:|---:|---:|
| MegaDescriptor-L preentrenado | 54,01 | 23,62 | 10,66 |
| ArcFace | 58,20 | 27,13 | 13,05 |
| Dynamic ArcFace | 55,44 | 25,51 | 11,75 |
| SphereFace2 | 57,13 | 26,61 | 12,47 |
| ApexID Hierarchical (este modelo) | 61,18 | 29,07 | 14,69 |

Transferencia a ELPephants, categoría ausente de todo el entrenamiento de reidentificación animal, en porcentaje:

| Modelo | Rank-1 | mAP |
|---|---:|---:|
| Checkpoint original MegaDescriptor-L | 8,63 | 3,34 |
| ApexID Hierarchical (este modelo) | 13,79 | 4,94 |

La página del proyecto incluye la comparación completa de catorce configuraciones, la evaluación open-set y mapas ScoreCAM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 195,20 M de parámetros en precisión FP32 se requieren aproximadamente 0,8 GB solo para los pesos, más memoria para activaciones y lote.
- GPU recomendadas: no especificadas en la model card; por tamaño, cualquier GPU con al menos 4-6 GB de VRAM debería ser suficiente para inferencia en FP32 con lotes pequeños.
- GPU de consumo: sí, cabe en tarjetas consumer modernas (por ejemplo, RTX 3060 en adelante), aunque el dato no está confirmado por el autor.
- Opciones de despliegue: el modelo se distribuye como state dict de PyTorch y requiere el repositorio ApexID (adaptador `ApexIDModelAdapter`, transformaciones `build_eval_transforms`) para cargarse; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rank-1 (media 4 datasets) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| ApexID MegaDescriptor-L (este modelo) | 195,20 M | 384 × 384 RGB | 61,18 | CC BY-NC 4.0 | Hugging Face + código MIT |
| MegaDescriptor-L original (BVRA) | 195,20 M | 384 × 384 RGB | 54,01 | CC BY-NC 4.0 | Hugging Face |
| ApexID ConvNeXt | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| ApexID MiewID | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face |

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: uso exclusivamente no comercial y con atribución; el código ApexID es MIT, pero los pesos no.
- Sesgos: el entrenamiento se apoya en 19 datasets públicos de fauna, por lo que la cobertura de especies y condiciones de captura está limitada a esas fuentes.
- Alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos en el emparejamiento; el autor recomienda verificar los resultados con un experto antes de actuar sobre ellos.
- Rendimiento absoluto bajo en especies no vistas: en ELPephants el Rank-1 es de 13,79 %, insuficiente para automatización sin supervisión.
- Dependencia del segmentado: el modelo rinde mejor con el primer plano del animal segmentado; imágenes sin segmentar pueden degradar los resultados.
- Resultados open-set variables según el dataset, según la propia model card.
- Sin soporte documentado para cuantización ni para despliegue en runtimes de inferencia estándar (vLLM, llama.cpp, etc.).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Made-In-Alexandria-AI/ApexID_MegaDescriptor_Backbone
- Modelo base: https://huggingface.co/BVRA/MegaDescriptor-L-384
- Dataset ApexID: https://huggingface.co/datasets/Made-In-Alexandria-AI/ApexID-Dataset
- Paper (arXiv): https://arxiv.org/abs/2611.29723
- HF Papers: https://huggingface.co/papers/2611.29723
- Página del proyecto: https://mia-ai-team.github.io/ApexID-Hierarchical-Learning-for-Multi-Species-Animal-Re-Identification-Official-Repo/
- Código: https://github.com/MIA-AI-Team/ApexID-Hierarchical-Learning-for-Multi-Species-Animal-Re-Identification-Official-Repo
- Configuración de matching: https://github.com/MIA-AI-Team/ApexID-Hierarchical-Learning-for-Multi-Species-Animal-Re-Identification-Official-Repo/blob/main/configs/megadescriptor_l/apexid_hierarchical.yaml
- Otros encoders ApexID: https://huggingface.co/Made-In-Alexandria-AI/ApexID_ConvNext_Backbone y https://huggingface.co/Made-In-Alexandria-AI/ApexID_MiewID_Backbone
