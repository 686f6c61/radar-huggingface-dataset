# computational-cell-analytics/micro-sam

## Resumen

micro-sam es la colección de modelos de segmentación de imágenes de microscopía del grupo Computational Cell Analytics, diseñada para usarse con la librería y plugin de napari `micro-sam`. Incluye dos familias: μSAM2, basada en SAM2.1 de Meta y orientada a segmentación interactiva y automática en 2D y 3D, y μSAM, la generación anterior basada en SAM. El repositorio aloja variantes con backbone Hiera tiny, small, base-plus y large, además de ViT tiny, base y large, finetuneadas sobre datos de microscopía óptica y electrónica.

El problema que resuelve es la segmentación de instancias en bioimagen, donde los modelos genéricos de Segment Anything tienen un rendimiento inferior al reentrenarlos con dominios específicos. Cada modelo incorpora, además del encoder-decodificador SAM original, un decodificador Hiera-U adicional para segmentación automática de instancias (AIS y APG), lo que permite pasar de la anotación interactiva con prompts a la generación automática de máscaras.

Su relevancia ahora radica en que la versión 2 (μSAM2) actualiza la base a SAM2.1, mejora el soporte 3D y publica un preprint en bioRxiv en 2026, mientras que los modelos siguen bajo licencia MIT, lo que facilita su integración en pipelines de análisis de imagen y en herramientas de anotación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM2.1 (μSAM2) y SAM (μSAM), con backbones Hiera (tiny, small, base-plus, large) y ViT (tiny, base, large); decodificador adicional Hiera-U para segmentación automática |
| Parametros totales | No disponible de forma agregada; el repo ocupa 10.3 GB e incluye 5 modelos μSAM2 y 6 modelos μSAM con sus decodificadores |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch), un fichero por modelo más un `<model>_decoder.pt` |

## Arquitectura y entrenamiento

μSAM2 parte de SAM2.1 de Meta y añade un decodificador Hiera-U entrenado específicamente para segmentación automática de instancias. Los backbones disponibles son Hiera tiny (`hvit_t_cells`), small (`hvit_s_cells`), large (`hvit_l_cells`) y base-plus (`hvit_b_cells`, sin decodificador y por tanto sin soporte de AIS/APG). Hay además dos variantes small especializadas en microscopía electrónica: `hvit_s_em_mito` para mitocondrias y `hvit_s_em_nuclei` para núcleos. Los modelos μSAM de la generación anterior usan backbones ViT tiny, base y large con variantes para microscopía óptica (`lm`) y electrónica (`em_organelles`), y en el caso de `vit_b` y `vit_l` derivan de Segment Anything de Meta, mientras que `vit_t` se basa en MobileSAM.

El finetune se realizó sobre datos de microscopía cuyo detalle se describe en el preprint de μSAM2 (bioRxiv, 2026) y en el artículo de μSAM (Nature Methods, 2025); los modelos de microscopía óptica de la familia `micro_sam` son posteriores a la publicación de μSAM y se entrenaron con un conjunto de datos mayor. No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO, algo poco habitual en modelos de segmentación de imagen.

## Capacidades

- Segmentación de instancias interactiva en 2D y 3D mediante prompts (puntos, cajas y máscaras).
- Segmentación automática de instancias (AIS) y generación automática de prompts (APG) mediante el decodificador Hiera-U.
- Segmentación de células y núcleos en microscopía óptica con los modelos `*_cells`.
- Segmentación de mitocondrias y núcleos en microscopía electrónica con `hvit_s_em_mito`, `hvit_s_em_nuclei` y los modelos `*_em_organelles`.
- Segmentación de neuritas en microscopía electrónica con los modelos `*_cells`.
- Segmentación de objetos y clasificación de píxeles con `hvit_b_cells` (sin AIS/APG).
- Integración directa con la librería `micro-sam`, su plugin de napari y su interfaz de línea de comandos.
- Descarga automática por nombre de modelo a través de `micro-sam` (`model_type="hvit_t_cells"`).

## Casos de uso

- Anotación asistida de datos de microscopía: el modelo ofrece segmentación interactiva con prompts para que un biólogo acelere el etiquetado de células y núcleos, reduciendo el tiempo frente a la anotación manual.
- Segmentación automática en pipelines de análisis: `hvit_t_cells` con AIS permite procesar lotes de imágenes 2D o 3D sin intervención humana, integrándose en librerías Python o en la CLI de `micro-sam`.
- Análisis de cultivos celulares en alta densidad: los modelos `*_cells` con backbones más grandes (small y large) mejoran la precisión en segmentación automática cuando las células están muy juntas, a costa de más recursos.
- Cuantificación de mitocondrias en microscopía electrónica: `hvit_s_em_mito` segmenta mitocondrias para estudiar morfología y distribución, usando 2D o 3D según el volumen adquirido.
- Análisis de núcleos en EM: `hvit_s_em_nuclei` permite contar y medir núcleos en volúmenes de microscopía electrónica, útil en estudios de ultraestructura.
- Trazado de neuritas en EM: los modelos `*_cells` cubren neuritas, facilitando la reconstrucción de circuitos neuronales con ayuda de prompts interactivos.
- Herramientas de anotación en napari: el plugin de `micro-sam` expone los modelos dentro de un flujo visual de anotación con segmentación interactiva y automática.
- Segmentación de objetos y clasificación de píxeles con `hvit_b_cells`: útil cuando se necesita un backbone SAM2.1 base-plus para tareas de clasificación sin los modos AIS/APG.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, la familia SAM2.1 con backbones Hiera va de tiny a large, por lo que las variantes `hvit_t` son las más ligeras y las `hvit_l` las más exigentes; el repositorio completo ocupa 10.3 GB, aunque solo se necesita descargar el modelo y el decodificador elegidos.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño de backbone, las variantes tiny y small son aptas para GPU de consumo; las variantes large requerirán GPU profesionales (A100, H100 o similares) para volúmenes 3D grandes.
- Cabe en GPU de consumo: previsiblemente sí para `hvit_t_cells` y `hvit_s_cells` (Hiera tiny y small), aunque no hay datos oficiales de VRAM en la información proporcionada.
- Opciones de despliegue: librería Python `micro-sam` (`micro_sam.v2` y `micro_sam.v1`), plugin de napari, CLI de `micro-sam` y descarga desde Hugging Face Hub con `hf_hub_download`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone base | Contexto / modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| μSAM2 (`micro-sam`) | SAM2.1 de Meta (Hiera tiny a large) | Segmentación 2D y 3D de microscopía, con decodificador Hiera-U para AIS/APG | MIT (pesos); Apache 2.0 (base SAM2.1) | Hugging Face, librería `micro-sam`, napari |
| μSAM (generación anterior) | SAM de Meta (ViT tiny, base, large) y MobileSAM (`vit_t`) | Segmentación 2D de microscopía óptica y electrónica | MIT (pesos); Apache 2.0 y licencias base | Mismo repositorio, subpaquete `micro_sam.v1` |
| SAM2.1 (Meta) | Hiera tiny, small, base-plus, large | Segmentación genérica de imágenes y vídeo, sin finetune en microscopía | Apache 2.0 | Facebook Research / Hugging Face |
| `patho-sam` y `medico-sam` | — | Segmentación de histopatología y imagen médica | No disponible en la información proporcionada | Repositorios separados del mismo autor |
| Segment Anything (SAM v1) | ViT base, large, huge | Segmentación genérica de imágenes | Apache 2.0 | Facebook Research |

Los modelos especializados en microscopía (μSAM2 y μSAM) están finetuneados para su dominio y añaden decodificadores para segmentación automática, algo que SAM2.1 genérico no incluye de serie.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos específicos en la información disponible; al estar entrenados con datos de microscopía, el rendimiento fuera de ese dominio no está garantizado.
- Riesgo de alucinación: en segmentación se traduce en máscaras incorrectas o fragmentadas en imágenes con poco contraste, artefactos o dominios distintos a los del entrenamiento; se recomienda revisión humana en flujos críticos.
- Limitaciones de contexto o idioma: no aplica en el sentido lingüístico; el modelo es puramente visual. El rendimiento depende de la modalidad (óptica frente a electrónica) y de la resolución de la imagen.
- Restricciones de licencia: los modelos se distribuyen bajo MIT; los modelos base (SAM2.1 y SAM) están bajo Apache 2.0, por lo que se deben respetar las condiciones de ambas licencias al redistribuir. `vit_t` en `micro_sam` se basa en MobileSAM, cuya licencia no se detalla en la información disponible.
- Caveats para producción: `hvit_b_cells` no incluye decodificador, por lo que no soporta segmentación automática (AIS/APG); solo se ofrece para clasificación de objetos y píxeles. Los modelos grandes (`large`) aumentan la precisión en segmentación automática pero requieren más recursos. Para imágenes 3D y backbones grandes la VRAM puede ser limitante en GPU de consumo.
- Los modelos `micro_sam` de microscopía óptica son más recientes que la publicación de μSAM y se entrenaron con más datos, pero la documentación avisa de que el detalle de los datos está en el preprint y el artículo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/computational-cell-analytics/micro-sam
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/computational-cell-analytics/micro-sam
- Librería y documentación: https://github.com/computational-cell-analytics/micro-sam
- Documentación de modelos finetuneados: https://computational-cell-analytics.github.io/micro-sam/micro_sam.html#finetuned-models
- Preprint μSAM2 (bioRxiv, 2026): https://doi.org/10.64898/2026.11.12.766082
- Artículo μSAM (Nature Methods, 2025): https://www.nature.com/articles/s41592-024-02580-4
- Preprint μSAM (bioRxiv, 2023): https://doi.org/10.1101/2023.08.21.554208
- Repositorio patho-sam: https://huggingface.co/computational-cell-analytics/patho-sam
- Repositorio medico-sam: https://huggingface.co/computational-cell-analytics/medico-sam
- SAM2 (Meta): https://github.com/facebookresearch/sam2
- Segment Anything (Meta): https://github.com/facebookresearch/segment-anything
- MobileSAM: https://github.com/ChaoningZhang
