# galilai-group/platonic-search-photo

## Resumen

Platonic-search-photo es un sistema de recuperación texto-a-imagen (photo search) desarrollado por galilai-group, asociado al trabajo *Platonic Reasoning: Open-World Multimodal Reasoning Without Training on Paired Data* de Randall Balestriero y Yann LeCun (2026). Su particularidad es que ningún codificador de texto fue entrenado sobre pares imagen-texto ni leyó descripciones generadas por un modelo de captioning: los codificadores visuales (DINOv2 y DINOv3) están congelados y los tres codificadores de texto son JEPAs entrenados únicamente con texto. La única pieza que ve pares imagen-texto son tres mapas lineales ajustados sobre los 82.783 pares de entrenamiento de COCO 2014.

El sistema combina tres miembros (coco-imagine, web-imagine-detail y wiki), cada uno con su propio JEPA de texto y su mapa lineal, y fusiona sus puntuaciones tras corregir el sesgo de hubness mediante CSLS. El repositorio ocupa 0,8 GB y se distribuye con licencia MIT, aunque las características DINOv3 que consumen los mapas están sujetas a la DINOv3 License.

Es relevante como pieza de investigación sobre alineamiento visión-lenguaje sin entrenamiento pareado, y como demostración de que es posible un photo search razonable sin los cientos de millones de pares que usan los modelos de recuperación convencionales. No obstante, sus propios autores advierten de que no sustituye a dichos modelos: el rendimiento es notablemente inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: anclas visuales DINOv2 ViT-g/14, DINOv3 ViT-L/16 y DINOv3 ViT-7B/16 (congeladas) + tres JEPAs de texto tipo BERT (una por miembro) + mapas lineales por miembro + fusión de puntuaciones con CSLS |
| Parametros totales | no disponible (el repo de 0,8 GB contiene tres JEPAs BERT, mapas y direcciones de corpus; las anclas DINO no se distribuyen) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del tokenizador y la configuración de cada JEPA BERT) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT para el repositorio (JEPAs, mapas, corpus, código); DINOv3 License para el uso de las características DINOv3 |
| Formato de pesos | safetensors; JEPAs como carpetas `BertModel` de `transformers` con sus tokenizadores |

## Arquitectura y entrenamiento

El lado visual utiliza tres anclas congeladas que no se distribuyen en el repositorio: DINOv2 ViT-g/14, DINOv3 ViT-L/16 y DINOv3 ViT-7B/16 (pesos de timm). Cada una se lee en sus tokens CLS y en la media de sus tokens de parche, y las representaciones se concatenan. Ninguna de estas anclas se entrenó con texto. El lado textual son tres JEPAs de texto basados en BERT, entrenados exclusivamente con texto: `coco-imagine` (captions de entrenamiento de COCO, Karpathy train y restval, con reescrituras imaginadas), `web-imagine-detail` (alt-texts de Recap-DataComp-1B con reescrituras en las que un modelo de lenguaje imagina la imagen a partir del alt-text, sin usar las recaptions de LLaVA) y `wiki` (frases de Wikipedia en inglés con dos fotografías imaginadas cada una). Las vistas aumentadas se generan con Qwen2.5-7B-Instruct a partir solo del texto.

La conexión entre ambos mundos son tres mapas lineales, uno por miembro, ajustados sobre los 82.783 pares de entrenamiento de COCO 2014: `photo -> (photo - mu_a) @ W`. Para `coco-imagine` y `web-imagine-detail` se usa una ridge en el espacio de características; para `wiki`, una rotación ortogonal (cada elección validada sobre 300 fotos de validación). La puntuación por miembro aplica CSLS: `2 cos(query, photo) - hub(photo)`, donde `hub` es el coseno medio de la foto con los 10 textos del corpus más cercanos. Las puntuaciones de los tres miembros se estandarizan sobre la colección y se suman.

## Capacidades

- Recuperación texto-a-fotografía: dada una consulta en inglés, devuelve los índices de foto y su puntuación ordenados por relevancia (`s.search("a black dog on the grass", k=5)`).
- Indexación de colecciones de imágenes en GPU mediante la clase `PhotoSearch` (`index([...])`).
- Extracción de características visuales con anclas DINO congeladas (CLS más media de parches).
- Extracción de características de texto con tres JEPAs BERT independientes.
- Fusión multi-miembro con corrección de hubness (CSLS) y estandarización de puntuaciones.
- Capacidad de captioning auxiliar: el repositorio incluye `platonic_captioner.py` con el ancla DINO.
- Sin soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión generativa, audio ni modo thinking: es un sistema de recuperación, no un modelo generativo.
- Multilingüe: no; solo inglés.

## Casos de uso

- Búsqueda de fotografías en archivos personales o corporativos: indexar la colección con `PhotoSearch.index()` y consultar en lenguaje natural; adecuado para corpus de fotos de estilo similar a COCO (escenas cotidianas, objetos, animales, personas).
- Organización y etiquetado de bibliotecas de imágenes: recuperar candidatas por consulta textual para revisión humana antes de asignar metadatos.
- Investigación en alineamiento visión-lenguaje sin pares: reproducir el experimento de Balestriero y LeCun, sustituir miembros o mapas y medir el efecto sobre R@1 y R@10 en COCO Karpathy test.
- Prototipado de interfaces de búsqueda visual: el demo de Hugging Face Spaces y la API `PhotoSearch` permiten montar una búsqueda texto-foto funcional con pocas líneas de código.
- Filtrado previo en pipelines de anotación: usar la recuperación para preseleccionar fotos candidatas antes de un etiquetado más costoso con modelos mayores.
- Docencia y divulgación: ejemplo ejecutable de la hipótesis de representación platónica y de JEPA aplicado a recuperación multimodal.
- Evaluación comparativa de anclas visuales: al estar las anclas desacopladas y ser los mapas lineales, permite medir qué aporta cada DINO al resultado final.

## Benchmarks y rendimiento

Evaluación sobre las 4.700 fotos de test de COCO Karpathy (300 adicionales usadas para elegir miembros, mapas y puntuaciones), con el primer caption humano de cada foto como consulta y midiendo el recall de esa foto:

| Lado textual | ¿Entrenado con texto de un modelo de captioning? | R@1 | R@10 |
|---|---|---|---|
| Este repositorio (tres miembros, fusionados) | no | 23,1 | 61,3 |
| Mejor miembro individual (`coco-imagine`, ridge, CSLS) | no | 18,7 | 56,5 |
| `wiki` solo, rotación, coseno simple | no | 13,3 | 42,2 |
| JEPA entrenado con Recap-DataComp y sus recaptions de LLaVA (mapa ridge) | sí | 22,5 | 58,5 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio pesa 0,8 GB (tres JEPAs BERT, mapas y direcciones de corpus), pero la indexación requiere cargar además las anclas DINOv2 ViT-g/14, DINOv3 ViT-L/16 y DINOv3 ViT-7B/16, que dominan el consumo de memoria; la ViT-7B/16 sola exige una GPU de gran capacidad.
- GPU recomendadas: la model card indica "GPU recommended" para la indexación; por el tamaño de las anclas, se requiere una GPU de datacenter (A100, H100) para la configuración completa con ViT-7B/16.
- GPU de consumo: no disponible; no se confirma que la configuración completa quepa en una RTX 4090, y con las tres anclas cargadas simultáneamente es poco probable.
- Opciones de despliegue: uso directo con PyTorch, torchvision, timm, transformers, safetensors, huggingface_hub y pillow; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un sistema de recuperación).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrenamiento con pares imagen-texto | Contexto | R@1 (COCO Karpathy test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| platonic-search-photo | Recuperación texto-foto con JEPAs de texto y mapas lineales | Solo en los mapas lineales (82.783 pares COCO) | no disponible | 23,1 | MIT (repo) + DINOv3 License (características) | Hugging Face, 33 descargas |
| JEPA con recaptions de LLaVA (variante del paper) | Recuperación texto-foto | Sí (texto generado por captioner) | no disponible | 22,5 | no disponible | no disponible |
| Modelos de recuperación entrenados con cientos de millones de pares (p. ej. CLIP, SigLIP) | Recuperación texto-imagen | Sí | no disponible | Los autores indican que recuperan "mucho mejor" | no disponible | Amplia |

La comparación cuantitativa con CLIP o SigLIP no está en la información proporcionada; la model card solo afirma cualitativamente que los modelos entrenados con cientos de millones de pares superan a este repositorio y que este no es un sustituto de ellos.

## Limitaciones y advertencias

- Rendimiento limitado: R@1 de 23,1 frente a modelos entrenados con cientos de millones de pares, que según los autores recuperan mucho mejor.
- Sesgo de dominio: los mapas usan los 82.783 pares de entrenamiento de COCO y la búsqueda funciona mejor en fotografías similares a las de COCO; el rendimiento en otros dominios no está caracterizado.
- Solo inglés: el campo `language` es `en` y los corpus textuales son captions de COCO, alt-texts web y Wikipedia en inglés.
- Dependencia de las anclas DINO: las anclas no se redistribuyen; el usuario debe obtener DINOv2 (Apache 2.0) y DINOv3 ViT-L/16 y ViT-7B/16 (DINOv3 License), y esta última gobierna el uso de las características, incluidos los mapas ajustados sobre ellas.
- Restricciones de licencia: el repositorio es MIT, pero el uso comercial debe revisarse contra la DINOv3 License; además, los textos de entrenamiento incluyen COCO captions (CC BY 4.0), alt-texts de Recap-DataComp-1B y Wikipedia (CC BY-SA 4.0).
- Riesgo de alucinación en el sentido de recuperación irrelevante: al no ser generativo, no produce texto, pero puede devolver fotos poco relacionadas con la consulta, especialmente fuera del dominio COCO.
- Naturaleza de investigación: la model card lo orienta a investigación sobre alineamiento sin pares y al demo, no a producción.
- Trazabilidad del paper: la referencia arXiv:2611.41696 y el año 2026 deben verificarse antes de citarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/galilai-group/platonic-search-photo
- Código: https://github.com/galilai-group/platonic-reasoning
- Demo: https://huggingface.co/spaces/galilai-group/platonic-reasoning
- Colección de modelos: https://huggingface.co/collections/galilai-group/platonic-reasoning-6b0b044858bd6cabd5247b07
- Paper: https://arxiv.org/abs/2611.41696
