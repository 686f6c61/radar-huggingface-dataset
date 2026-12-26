# computational-cell-analytics/micro-sam

## Resumen

micro-sam es una familia de modelos de segmentación de imágenes de microscopía desarrollada por el grupo Computational Cell Analytics (Universidad de Gottinga, junto con socios academicos). Recoge dos generaciones: μSAM (basada en Segment Anything de Meta, publicada en Nature Methods en 2025) y μSAM2 (basada en SAM2.1, con preprint en bioRxiv en 2026). El modelo resuelve la segmentacion interactiva y automatica de instancias celulares y subcelulares en imagenes de microscopia optica y electronica, tanto en 2D como en 3D.

La relevancia actual estriba en que los modelos fundacionales de segmentacion genericos (SAM, SAM2) tienen un rendimiento pobre sobre imagenes biologicas de alta densidad, ruido y modalidades especiales (fluorescencia, electronica, tejidos). micro-sam los ajusta finamente sobre datos de microscopia y anade un decodificador Hiera-U para segmentacion automatica de instancias (AIS y APG), algo que los SAM originales no ofrecen. El repositorio agrupa multiples variantes de backbone (ViT tiny/base/large y SAM2.1 Hiera tiny/small/base-plus/large) en unos 10,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ViT (SAM) y Hiera (SAM2.1) con decodificador de mascaras y decodificador adicional Hiera-U para segmentacion automatica de instancias |
| Parametros totales | No disponible de forma individual; repositorio de 10,3 GB con 6 backbones distintos (ViT tiny/base/large; Hiera tiny/small/base-plus/large) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision); resolucion de imagen dependiente del backbone |
| Tipos de cuantizacion | No disponible (checkpoints en precision completa `.pt`) |
| Idiomas soportados | No aplica (modelo de imagen); documentacion en ingles |
| Licencia | MIT (modelos); Apache 2.0 para los modelos base SAM/SAM2.1 de Meta; ver LICENSE-SAM.txt |
| Formato de pesos | PyTorch `.pt` (dos ficheros por modelo: `<model>.pt` y `<model>_decoder.pt`) |

## Arquitectura y entrenamiento

μSAM2 parte de SAM2.1 de Meta (backbones Hiera tiny, small, base-plus y large) y se ajusta finamente sobre conjuntos de datos de microscopia. Cada modelo consta de dos piezas: el checkpoint SAM2 ajustado para segmentacion interactiva (prompts de puntos, cajas o mascaras) y un decodificador Hiera-U adicional entrenado para segmentacion automatica de instancias (AIS y APG). μSAM, la generacion anterior, se basa en Segment Anything (ViT-B/ViT-L) y en MobileSAM para el backbone tiny (ViT-T). En ambos casos el modo de uso es el mismo: el modelo interactivo responde a prompts del usuario y el decodificador produce mascaras de instancia sin prompts.

El entrenamiento se realizo sobre datos de microscopia descritos en el preprint de μSAM2 (bioRxiv, 2026) y en la publicacion de μSAM (Nature Methods, 2025). Los modelos de microscopia optica de μSAM se reentrenaron sobre un conjunto mayor que el descrito en la publicacion original. No se ha publicado en la informacion disponible el numero exacto de imagenes, tokens/pixeles ni la composicion detallada del dataset. No consta el uso de RLHF/DPO, algo esperable en un modelo de segmentacion. Los modelos de histopatologia y de imagen medica se distribuyen por separado en los repositorios `patho-sam` y `medico-sam`.

## Capacidades

- Segmentacion interactiva de instancias en microscopia optica (celulas, nucleos, neuritas) y electronica (mitocondrias, nucleos).
- Segmentacion automatica de instancias (AIS) y generacion automatica de prompts (APG) mediante el decodificador Hiera-U (salvo en `hvit_b_cells`, que no tiene decodificador).
- Segmentacion en 2D y 3D (el backbone y el pipeline admiten imagenes volumetricas).
- Segmentacion guiada por prompts: puntos positivos/negativos, cajas delimitadoras y mascaras.
- Integracion con napari como plugin interactivo.
- Interfaz de linea de comandos y biblioteca Python `micro-sam` (subpaquetes `micro_sam.v1` y `micro_sam.v2`).
- Descarga automatica de los modelos por nombre (`model_type`) a traves de Hugging Face Hub.
- No dispone de generacion de texto, razonamiento linguistico, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Segmentacion interactiva en napari para anotacion de celulas y nucleos: el usuario coloca puntos o cajas sobre la imagen y el modelo (por ejemplo `hvit_s_cells` o `vit_b_lm`) devuelve la mascara de instancia, acelerando la creacion de anotaciones de entrenamiento para modelos supervisados.
- Segmentacion automatica de instancias en grandes lotes de imagenes de fluorescencia: usando `automatic_instance_segmentation` con el decodificador Hiera-U (modo `ais`), se pueden procesar stacks de imagenes sin intervencion manual, algo adecuado para pipelines de cribado de alto contenido.
- Analisis de mitocondrias en microscopia electronica: `hvit_s_em_mito` y `vit_b_em_organelles` estan ajustados especificamente para ese organulo, evitando el pobre rendimiento de SAM generico sobre imagenes de electrones.
- Segmentacion 3D de volumenes de microscopia: el pipeline admite imagenes con `ndim=3`, util en reconstrucciones de tejidos y cultivos volumetricos.
- Integracion en linea de comandos para reproducibilidad: el CLI de micro-sam permite ejecutar segmentaciones automaticas desde scripts, lo que encaja en flujos de analisis reproducibles (Nextflow, Snakemake).
- Extraccion de rasgos morfologicos para analisis cuantitativo: las mascaras generadas se pueden pasar a librerias como scikit-image o ilastik para medir area, intensidad y forma por objeto.
- Generacion de prompts automaticos (APG) para inicializar segmentaciones interactivas en datasets nuevos: el decodificador Hiera-U propone puntos de partida que el usuario solo tiene que aceptar o corregir.
- Preprocesado en pipelines de clasificacion de objetos: como explica la model card, `hvit_b_cells` sin decodificador se ofrece para tareas de clasificacion de objetos y pixeles dentro de las herramientas de anotacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion. Como orientacion general para backbones SAM/SAM2, los modelos tiny caben en GPUs de consumo de 6-8 GB, los small/base en 8-12 GB y los large requieren 16-24 GB; estas cifras son estimaciones no confirmadas por la model card.
- GPUs recomendadas: la model card no las lista. Los backbones tiny y small son los indicados si se dispone de recursos limitados; los large ofrecen mas exactitud a mayor coste.
- Uso en GPU de consumo: los backbones tiny (SAM2.1 Hiera tiny, MobileSAM ViT-T) son los candidatos razonables para GPUs de consumo; los demas no se confirman.
- Despliegue: la biblioteca `micro-sam` (Python) con integracion napari; CLI; descarga via `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vision de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica que `hvit_t_cells` es el modelo mas rapido.

## Comparativa con modelos similares

| Modelo | Familia base | Licencia | Uso principal | Segmentacion automatica | Disponibilidad |
|---|---|---|---|---|---|
| micro-sam (este) | SAM + SAM2.1 ajustados | MIT | Microscopia optica y electronica | Si (decodificador Hiera-U) | Hugging Face, biblioteca micro-sam |
| SAM2.1 (Meta) | Hiera | Apache 2.0 | Segmentacion generica de video e imagen | No (requiere prompts) | GitHub / weights publicos |
| Segment Anything (Meta) | ViT | Apache 2.0 | Segmentacion generica de imagen | No (requiere prompts) | GitHub / weights publicos |
| patho-sam (mismo autor) | SAM/SAM2.1 ajustados | MIT | Histopatologia | Si (mismo esquema) | Hugging Face |
| medico-sam (mismo autor) | SAM/SAM2.1 ajustados | MIT | Imagen medica | Si (mismo esquema) | Hugging Face |

No se dispone de datos numericos de comparacion publicados en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo de segmentacion especializado en microscopia; no es un modelo de lenguaje y no responde a tareas generativas.
- La exactitud depende en gran medida del dominio: los modelos `*_cells` estan entrenados para celulas y nucleos en microscopia optica y neuritas en electronica, y los `*_em_*` para mitocondrias y nucleos en electronica. Usarlos fuera de su dominio reduce el rendimiento.
- `hvit_b_cells` carece de decodificador, por lo que no soporta segmentacion automatica (AIS ni APG).
- No se detalla la composicion del dataset de entrenamiento, lo que impide evaluar sesgos por modalidad, resolucion o tipo de muestra.
- La comparativa con SAM/SAM2 generica no se aporta con cifras en la informacion disponible.
- Licencia MIT para los modelos finetuneados, pero los modelos base son Apache 2.0 y su licencia original se incluye en LICENSE-SAM.txt; conviene revisarla antes de redistribuir pesos.
- No se documenta el comportamiento sobre imagenes fuera de distribucion, con ruido extremo o resoluciones muy distintas del entrenamiento.
- Requiere instalar la biblioteca `micro-sam` (y napari para el flujo interactivo); no hay soporte directo en vLLM ni herramientas de inferencia generica.
- No se detalla el idioma de las interfaces; la documentacion esta en ingles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/computational-cell-analytics/micro-sam
- Repositorio GitHub de micro-sam: https://github.com/computational-cell-analytics/micro-sam
- Documentacion: https://computational-cell-analytics.github.io/micro-sam/
- Documentacion de modelos ajustados: https://computational-cell-analytics.github.io/micro-sam/micro_sam.html#finetuned-models
- Preprint μSAM2 (bioRxiv, 2026): https://doi.org/10.64898/2026.11.12.766082
- Publicacion μSAM (Nature Methods, 2025): https://www.nature.com/articles/s41592-024-02580-4
- Preprint μSAM (bioRxiv, 2023): https://doi.org/10.1101/2023.08.21.554208
- SAM2 (Meta): https://github.com/facebookresearch/sam2
- Segment Anything (Meta): https://github.com/facebookresearch/segment-anything
- MobileSAM: https://github.com/ChaoningZhang/MobileSAM
- Repositorio patho-sam: https://huggingface.co/computational-cell-analytics/patho-sam
- Repositorio medico-sam: https://huggingface.co/computational-cell-analytics/medico-sam
