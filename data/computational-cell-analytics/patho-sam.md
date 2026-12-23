# computational-cell-analytics/patho-sam

## Resumen

PathoSAM es una familia de modelos de segmentación de imágenes obtenida al ajustar Segment Anything (SAM) para la segmentación de núcleos celulares en imágenes de histopatología. Lo desarrolla el grupo computational-cell-analytics y se publica en Hugging Face asociado al repositorio `micro-sam`, con licencia MIT.

El paquete ofrece tres variantes según el backbone del codificador de imagen (ViT-Base, ViT-Large y ViT-Huge) y, para cada una, dos ficheros: el modelo SAM completo para segmentación interactiva por puntos y un decodificador específico para segmentación automática de instancias. Además, incluye un decodificador semántico que clasifica los núcleos en los cinco tipos de la taxonomía PanNuke (neoplásico, inflamatorio, conectivo, muerto y epitelial).

Su relevancia actual radica en que traslada el paradigma de segmentación «promptable» de SAM al dominio histopatológico, donde los objetos son pequeños, densos y solapados, y donde la segmentación automática de instancias y la clasificación semántica de núcleos son tareas básicas para análisis cuantitativo de tejidos y para pipelines de patología digital.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Segment Anything (ViT-Base / ViT-Large / ViT-Huge como image encoder + decoder de máscaras); decodificador adicional tipo UNETR para segmentación semántica |
| Parametros totales | No disponible en concreto; el repositorio pesa 4,4 GB en total para las tres variantes y decodificadores |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; depende del tamaño de imagen procesado por `set_image`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión); etiquetas de clase en inglés (PanNuke) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (checkpoints separados para modelo y decodificador) |

Variantes incluidas en el repositorio:

| Fichero | Uso |
|---|---|
| `vit_b_histopathology.pt` | SAM ViT-Base para segmentación interactiva |
| `vit_l_histopathology.pt` | SAM ViT-Large para segmentación interactiva |
| `vit_h_histopathology.pt` | SAM ViT-Huge para segmentación interactiva |
| `<model>_decoder.pt` | Decodificador de segmentación automática de instancias |
| `vit_b_histopathology_semantic_segmentation_decoder.pt` | Decodificador semántico de tipos de núcleo (solo ViT-Base) |

## Arquitectura y entrenamiento

PathoSAM parte de la arquitectura original de Segment Anything: un codificador de imagen tipo Vision Transformer (en tamaños Base, Large y Huge) que produce representaciones de la imagen, y un decodificador ligero que genera máscaras a partir de prompts (puntos positivos y negativos). Sobre esta base se ha realizado un ajuste fino específico para histopatología, orientado a la segmentación de núcleos. Para la segmentación automática de instancias se añade un decodificador propio (`_decoder.pt`), y para la clasificación semántica de tipos de núcleo un decodificador UNETR que opera sobre las características extraídas por el codificador ViT-Base.

El modelo se documenta en el artículo «Segment Anything for Histopathology» (MIDL 2025, arXiv:2502.00408), y hereda metodología del trabajo de μSAM (Nature Methods). No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del conjunto de datos ni si hubo fases de RLHF/DPO (no serían directamente aplicables a un modelo de segmentación, pero tampoco se describe el esquema de supervisión más allá del ajuste fino).

## Capacidades

- Segmentación interactiva de núcleos mediante prompts de punto (positivos y negativos) sobre imágenes RGB de 8 bits.
- Segmentación automática de instancias (AIS) mediante un decodificador dedicado, sin prompts manuales.
- Segmentación semántica de tipos de núcleo con la taxonomía PanNuke (clases 0–5: fondo, neoplásico, inflamatorio, conectivo, muerto, epitelial), disponible solo con `vit_b_histopathology`.
- Generación de máscaras con puntuación de confianza (`scores`).
- Integración con la librería `micro-sam` y descarga automática por nombre de modelo (`get_sam_model(model_type="vit_b_histopathology")`).
- Soporte para procesamiento de imágenes 2D (`ndim=2`) y, a través de `patho-sam`, flujo de trabajo para imágenes de portaobjetos completas (whole-slide images).
- No se documentan capacidades de tool calling, agentes, texto, visión general fuera de histopatología, audio ni modo de razonamiento extendido.

## Casos de uso

- Segmentación automática de núcleos en biopsias digitales: aplicar `automatic_instance_segmentation` con el decodificador para obtener máscaras de instancia por núcleo, lo que permite recuentos celulares y métricas morfométricas en un pipeline batch sin intervención manual.
- Anotación asistida en laboratorio de patología digital: con segmentación interactiva, el patólogo coloca un punto positivo sobre un núcleo y obtiene la máscara; útil para acelerar la creación de datasets etiquetados sobre nuevas muestras.
- Clasificación de tipos celulares PanNuke: el decodificador semántico de `vit_b_histopathology` produce una etiqueta por píxel entre las cinco clases de núcleo, permitiendo caracterizar la composición del tejido (proporción de células neoplásicas, inflamatorias, etc.).
- Análisis de heterogeneidad tumoral: combinar instancias segmentadas y etiquetas semánticas para medir densidad y distribución de núcleos neoplásicos frente a estromales en un campo visual.
- Investigación en biomarcadores morfológicos: extraer características de forma y tamaño de cada núcleo segmentado para correlacionarlas con variables clínicas en estudios retrospectivos.
- Integración en pipelines de `micro-sam`: los checkpoints `vit_b_histopathology`, `vit_l_histopathology` y `vit_h_histopathology` son intercambiables por tipo de modelo, lo que permite comparar calidad/precisión y tiempo de cómputo en una misma tubería.
- Procesamiento de portaobjetos completos con `patho-sam`: la documentación remite a ese repositorio para aplicar los modelos a whole-slide images, cubriendo escenarios de alto volumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio y la model card no incluyen tablas de métricas (Dice, AJI, PQ, IoU, etc.) comparativas; el artículo en MIDL 2025 (arXiv:2502.00408) es la referencia donde figurarían dichos resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa según el tamaño del backbone: ViT-Base (cientos de MB de pesos del modelo y bajo consumo de VRAM para decodificador), ViT-Large (varios GB) y ViT-Huge (puede requerir >10 GB de VRAM según el tamaño de la imagen). Debe considerarse que el repositorio completo ocupa 4,4 GB en disco para todas las variantes.
- GPU recomendadas: no disponibles en la información proporcionada. Por arquitectura (ViT-B/L/H de SAM), cabría esperar ejecución razonable en GPU consumer de gama alta (por ejemplo, RTX 4090) para ViT-Base y ViT-Large, y GPU de datacenter (A100, H100) para ViT-Huge y para procesamiento por lotes de imágenes grandes.
- Encaje en GPU consumer: no confirmado en la información disponible; depende de la variante (ViT-Base es la más probable de caber en GPU consumer).
- Opciones de despliegue: librería `micro-sam` (PyTorch) con descarga vía `huggingface_hub`; inferencia mediante `automatic_instance_segmentation`, `get_sam_model` + `predictor.predict` y `DecoderAdapter` para segmentación semántica. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se proporcionan resultados comparativos en la información disponible. Como alternativa de la misma categoría (segmentación promptable de propósito general) cabría citar SAM y SAM 2 de Meta, pero no hay datos en el material suministrado para comparar parámetros, contexto, rendimiento o licencia de forma fiable.

| Modelo | Categoria | Licencia | Contexto / entrada | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| PathoSAM (`vit_b/l/h_histopathology`) | Segmentación de núcleos en histopatología | MIT | Imágenes RGB 8-bit; WSI vía `patho-sam` | No disponible | Hugging Face + `micro-sam` |
| SAM (Meta) | Segmentación promptable general | Apache 2.0 (según versión original) | Imágenes RGB | No disponible en esta ficha | GitHub / pesos públicos |
| μSAM | Segmentación de microscopía | No disponible en la información | Imágenes 2D | No disponible | `micro-sam` |

## Limitaciones y advertencias

- Dominio restringido: los modelos están ajustados para histopatología y segmentación de núcleos; no deben esperarse buenos resultados fuera de ese dominio.
- Sesgos: no se documentan sesgos conocidos en la model card; al entrenarse probablemente con datasets de patología, puede heredar su distribución y sesgos demográficos o de preparación de tejido (no documentado).
- Riesgo de alucinación visual: como cualquier segmentador, puede producir máscaras espurias o unir núcleos adyacentes en regiones densas; no se acompaña de un mecanismo de calibración documentado.
- El decodificador semántico solo está disponible para `vit_b_histopathology`; con ViT-Large o ViT-Huge no se ofrece segmentación semántica de tipos de núcleo.
- La taxonomía semántica es fija (PanNuke, 6 clases incluido el fondo), lo que limita su uso en otros esquemas de clasificación celular.
- Las máscaras interactivas requieren `multimask_output=False` en el ejemplo dado; con prompts ambiguos puede requerir iteraciones adicionales.
- Licencia MIT: permisiva para uso comercial, pero conviene citar correctamente las publicaciones (PathoSAM, μSAM y SAM) según indica la model card.
- No se documenta soporte multilingüe ni aplicaciones fuera de imagen; las etiquetas de clase están en inglés.
- Las imágenes de entrada del ejemplo deben ser RGB de 8 bits; no se describe manejo de otros formatos o profundidades.
- No hay garantía explícita sobre variabilidad de color, tinciones o escáneres distintos a los de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/computational-cell-analytics/patho-sam
- Repositorio de código `patho-sam`: https://github.com/computational-cell-analytics/patho-sam
- Artículo MIDL 2025 (PMLR): https://proceedings.mlr.press/v301/griebel26a.html
- Preprint arXiv: https://arxiv.org/abs/2502.00408
- Documentación de `micro-sam`: https://computational-cell-analytics.github.io/micro-sam/
- Artículo μSAM (Nature Methods): https://www.nature.com/articles/s41592-024-02580-4
- Artículo SAM (ICCV 2023): https://doi.org/10.1109/ICCV51070.2023.00371
- Repositorio de Segment Anything: https://github.com/facebookresearch/segment-anything
