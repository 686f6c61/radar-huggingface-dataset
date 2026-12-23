# computational-cell-analytics/micro-sam

## Resumen
micro-sam (Segment Anything for Microscopy) es una familia de modelos de segmentación de imágenes para microscopía desarrollada por el grupo Computational Cell Analytics (Heidelberg). Incluye dos generaciones: los modelos μSAM2, basados en SAM2.1 de Meta y ajustados finamente sobre datos de microscopía, y los modelos previos μSAM, basados en SAM. Cada modelo consta de un checkpoint para segmentación interactiva y un decodificador Hiera-U adicional que habilita segmentación automática de instancias (AIS y APG).

Los modelos están especializados en segmentar células y núcleos en microscopía óptica, y mitocondrias, núcleos y neuritas en microscopía electrónica, tanto en 2D como en 3D. No son modelos de lenguaje ni multimodales generalistas: son modelos de visión pura orientados a bioanálisis, y su relevancia radica en que permiten flujos de trabajo de anotación y análisis automatizado en laboratorios de imagen celular sin depender de modelos genéricos poco ajustados al dominio.

La familia cubre backbones de distinto tamaño (Hiera tiny, small, large, base en μSAM2; ViT tiny, base, large en los modelos μSAM), lo que permite elegir entre velocidad y precisión. Se distribuyen bajo licencia MIT y se integran con la librería y el plugin de napari de micro-sam.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Basada en SAM2.1 (backbone Hiera, codificador con decodificador Hiera-U para segmentación automática) en μSAM2; basada en SAM (backbone ViT) en μSAM |
| Parámetros totales | No disponible (backbones disponibles: Hiera tiny, small, large, base; ViT tiny, base, large) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`); checkpoints separados para modelo interactivo y decodificador |
| Tarea (pipeline) | image-segmentation (segmentación de instancias interactiva y automática) |
| Modalidades | Microscopía óptica y microscopía electrónica, 2D y 3D |
| Librería | micro-sam (napari plugin, CLI y librería Python) |
| Tamaño del repo | 10,3 GB |

## Arquitectura y entrenamiento
Los modelos μSAM2 parten de SAM2.1 (Facebook Research) y se ajustan finamente sobre datos de microscopía. Emplean el backbone Hiera (jerárquico, tipo Vision Transformer) de SAM2.1 en cuatro escalas: tiny, small, large y base-plus. Sobre ese backbone se añade un decodificador Hiera-U que produce máscaras de instancia de forma automática, habilitando los modos AIS (Automatic Instance Segmentation) y APG. Los modelos μSAM de la primera generación están basados en SAM (ViT) y también incorporan un decodificador separado para segmentación automática.

Cada familia se especializa por dominio: los modelos `*_cells` segmentan células y núcleos en microscopía óptica y neuritas en microscopía electrónica; los `*_em_mito` y `*_em_nuclei` segmentan mitocondrias y núcleos en microscopía electrónica. En los modelos μSAM, `vit_*_lm` cubre microscopía óptica y `vit_*_em_organelles` cubre orgánulos en microscopía electrónica. No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si se empleó RLHF/DPO (no aplica en este tipo de modelo).

## Capacidades
- Segmentación interactiva por prompts (puntos, cajas o máscaras) en 2D y 3D.
- Segmentación automática de instancias (AIS) mediante decodificador Hiera-U.
- Modo APG (automated prompt generation) para generar propuestas de segmentación sin intervención manual.
- Especialización en células y núcleos (microscopía óptica) y mitocondrias, núcleos y neuritas (microscopía electrónica).
- Procesamiento de imágenes 2D y apilamientos 3D.
- Integración con napari (plugin), interfaz de línea de comandos y librería Python (`micro-sam`).
- Carga directa de checkpoints desde Hugging Face mediante `hf_hub_download`.
- No soporta tool calling, agentes, texto, audio ni visión generalista.

## Casos de uso
- Anotación asistida de células y núcleos en microscopía óptica: con el modelo `hvit_t_cells` y prompts de puntos o cajas se generan máscaras de instancia rápidamente, acelerando el etiquetado para entrenamiento de modelos propios.
- Análisis automatizado de mitocondrias en microscopía electrónica: usando `hvit_s_em_mito` en modo AIS se obtienen segmentaciones de instancia de mitocondrias en pilas 3D, adecuado para morfometría y cuantificación de volumen.
- Segmentación de neuritas en imágenes de microscopía electrónica: `hvit_t_cells` o `hvit_s_cells` permiten reconstruir trazados de neuritas con precisión, útil para estudios de conectividad.
- Segmentación de núcleos en microscopía electrónica: `hvit_s_em_nuclei` permite contar y medir núcleos en volúmenes de microscopía electrónica de forma automática para cribado de fenotipos.
- Generación de propuestas de segmentación para pipelines de anotación: el modo APG produce candidatos de máscara que un anotador humano revisa, reduciendo el tiempo de etiquetado en estudios de high-content screening.
- Integración en pipelines de análisis de bioimagen: la librería Python `micro-sam` permite ejecutar `automatic_instance_segmentation` desde scripts y notebooks sobre lotes de imágenes TIFF/PNG, encajando en flujos de análisis reproducibles.
- Selección por compromiso precisión/coste: los modelos Hiera tiny son los más rápidos para prototipado, mientras que Hiera small y large mejoran la precisión en segmentación automática cuando hay recursos de GPU disponibles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los papers citados (μSAM2 en bioRxiv 2026 y μSAM en Nature Methods 2025) reportan evaluaciones, pero los valores numéricos no están incluidos en la información proporcionada.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita. Como orientación, los backbones Hiera tiny/small/large y ViT tiny/base/large de SAM2.1/SAM caben en GPUs consumer para inferencia en 2D; los volúmenes 3D y los modelos large requieren más memoria.
- GPU recomendadas: no indicadas por el autor. Para modelos tiny/small, GPUs consumer (RTX 3060/4090) son suficientes en inferencia 2D; los modelos large y el procesamiento 3D se benefician de A100/H100.
- Cabe en GPU consumer: sí para los modelos tiny y small en 2D; no confirmado para los modelos large en 3D.
- Opciones de despliegue: librería Python `micro-sam`, plugin de napari y CLI. No se mencionan soporte de vLLM, llama.cpp ni TGI (son modelos de visión, no de lenguaje).
- Latencia y throughput: no disponibles; el autor indica que `hvit_t_cells` es el modelo más rápido y que los modelos mayores son más precisos pero consumen más recursos.

## Comparativa con modelos similares

| Modelo | Backbone | Tarea | Contexto/datos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| micro-sam (μSAM2) | SAM2.1 Hiera tiny/small/large/base | Segmentación de microscopía 2D/3D + decodificador AIS | no disponible | MIT | Hugging Face + GitHub + napari |
| micro-sam (μSAM v1) | SAM ViT tiny/base/large | Segmentación de microscopía 2D/3D + decodificador | no disponible | MIT | Hugging Face + GitHub + napari |
| patho-sam | no disponible | Segmentación en histopatología | no disponible | no disponible | Hugging Face (mismo autor) |
| medico-sam | no disponible | Segmentación en imagen médica | no disponible | no disponible | Hugging Face (mismo autor) |
| SAM2.1 (Meta) | Hiera | Segmentación generalista de imágenes | no disponible | no disponible | GitHub/Meta |

## Limitaciones y advertencias
- Es un modelo de segmentación de imágenes especializado en microscopía; no genera texto, no razona y no responde a preguntas.
- Los modelos están ajustados para dominios concretos (células, núcleos, mitocondrias, neuritas); fuera de esos dominios su rendimiento no está garantizado y requiere reentrenamiento.
- `hvit_b_cells` no dispone de decodificador, por lo que no soporta AIS ni APG y no se puede seleccionar por nombre en `micro-sam`; debe pasarse el checkpoint manualmente.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero los modelos derivan de SAM y SAM2.1, cuyas licencias deben respetarse al combinar o redistribuir.
- Los datos de idiomas no aplican; no hay capacidades multilingües.
- El tamaño del repositorio (10,3 GB) implica descargas pesadas si se obtienen todos los checkpoints.
- Riesgo de segmentaciones incorrectas en imágenes de baja relación señal/ruido, artefactos de microscopía o estructuras ambiguas; se recomienda revisión humana en flujos críticos.
- No se han publicado en la información disponible métricas de sesgo ni evaluaciones independientes de robustez.

## Enlaces
- Hugging Face: https://huggingface.co/computational-cell-analytics/micro-sam
- Repositorio GitHub: https://github.com/computational-cell-analytics/micro-sam
- Documentación: https://computational-cell-analytics.github.io/micro-sam/
- Parámetro `hvit_b_cells` (README): https://huggingface.co/computational-cell-analytics/micro-sam/blob/main/micro_sam2/hvit_b_cells.pt
- Paper μSAM2 (bioRxiv 2026): https://doi.org/10.64898/2026.11.12.766082
- Paper μSAM (Nature Methods 2025): https://www.nature.com/articles/s41592-024-02580-4
- Preprint μSAM (bioRxiv 2023): https://doi.org/10.1101/2023.08.21.554208
- SAM2 (Meta): https://github.com/facebookresearch/sam2
- Modelo relacionado patho-sam: https://huggingface.co/computational-cell-analytics/patho-sam
- Modelo relacionado medico-sam: https://huggingface.co/computational-cell-analytics/medico-sam
- Paper SAM (ICCV 2023): https://doi.org/10.1109/ICCV51070.2023.00371
