# anrihaglund/hayai-ocr-v2.7-supernova

## Resumen

Hayai OCR v2.7 Supernova es un modelo de OCR a nivel de recorte (crop-level) de aproximadamente 157 millones de parámetros, desarrollado por el usuario anrihaglund y publicado en Hugging Face bajo licencia Apache 2.0. Está especializado en la transcripción de texto japonés, chino, coreano e inglés en imágenes de cómic manga, incluyendo texto vertical, horizontal, curvo y estilizado, sin necesidad de un detector de líneas independiente.

El modelo combina un codificador visual SigLIP2 NaFlex con un decodificador causal GQA de 12 capas, lo que le permite transcribir regiones de texto densas en una sola pasada. La versión v2.7 Supernova añade un ajuste fino de 8.000 pasos sobre el split `edgecases` del dataset `hayai-synth-multilingual`, fusionado con los pesos base de la etapa 3 mediante WiSE-FT (weight-space ensembling), lo que mejora el reconocimiento de texto largo y recortes densos sin degradar la precisión en diálogo estándar y efectos de sonido.

Su relevancia actual radica en que supera a los principales modelos de la categoría en los benchmarks JMangaBench_Read v1.3.3 y JMangaBench_Hard v1.0, con una puntuación compuesta de 98,84 y un CER del 0,81 % en el primero, manteniendo un rendimiento de hasta 148,78 imágenes por segundo en el nivel de parches p128.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP2 NaFlex (codificador visual) + decodificador causal GQA de 12 capas |
| Parámetros totales | 158.379.408 (~157M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, ja, zh, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura visión-lenguaje (VLM) compuesta por un codificador visual SigLIP2 NaFlex y un decodificador causal con atención de consulta agrupada (GQA) de 12 capas. El codificador NaFlex permite escalado adaptativo de la imagen de entrada con `max_scale=4.0`, lo que habilita el enrutamiento adaptativo de parches (`max_patches="auto"`): cada recorte se asigna a un nivel de parches en `{128, 192, 256, 384}` directamente a partir de la geometría de escalado, ordenando y agrupando por número de parches sin re-ejecuciones de segunda pasada.

El entrenamiento se realizó sobre tres datasets: `JustANormalTinkerer/animetext-ocr-jp-only-v2`, `JustANormalTinkerer/hayai-synth-dataset-v2` y `JustANormalTinkerer/hayai-synth-multilingual`. La versión v2.7 Supernova incorpora un ajuste fino adicional de 8.000 pasos sobre el split `edgecases` del dataset multilingüe, cuyos pesos se fusionaron con los pesos base de la etapa 3 mediante WiSE-FT en lugar de reemplazarlos, lo que mejora el reconocimiento de texto largo y recortes densos. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Transcripción OCR de texto japonés, chino, coreano e inglés en una sola pasada.
- Reconocimiento de texto vertical, horizontal, curvo y estilizado en recortes de manga (burbujas de diálogo, cajas de narración, efectos de sonido).
- Enrutamiento adaptativo de parches (`max_patches="auto"`) para optimizar el equilibrio entre precisión y rendimiento.
- Procesamiento de texto largo y recortes densos, con mejoras específicas en la categoría `len_>32`.
- Soporte multilingüe (en, ja, zh, ko).
- No se menciona soporte de tool calling, function calling, agentes ni modo de razonamiento (thinking).
- No se mencionan capacidades de visión general más allá del OCR de texto en recortes.

## Casos de uso

- Digitalización de manga: el modelo transcribe directamente recortes de burbujas de diálogo y cajas de narración con un CER del 0,81 % en JMangaBench_Read, lo que permite alimentar pipelines de traducción automática o de archivado de cómics con texto fiable.
- Traducción automática de cómics: al transcribir texto japonés, chino y coreano con alta precisión (1-NED de 99,21 en JMangaBench_Read), el modelo sirve como etapa previa a un sistema de traducción, reduciendo errores propagados por OCR deficiente.
- Procesamiento de efectos de sonido (SFX): el modelo reconoce texto estilizado y curvo típico de SFX en manga, una categoría donde los OCR convencionales suelen fallar.
- Extracción de texto en documentos con orientación mixta: su capacidad para manejar texto vertical (7.158 recortes evaluados con 96,17 % de EM) y horizontal (439 recortes con 90,21 % de EM) lo hace adecuado para documentos asiáticos con disposición mixta.
- Procesamiento de alto rendimiento en producción: con `max_patches="auto"` alcanza 92,01 imágenes/s y con `p128` hasta 148,78 imágenes/s, lo que permite procesar grandes volúmenes de recortes en pipelines de servidor.
- Integración en pipelines de visión por computador: al ser un modelo crop-level, se combina con un detector de burbujas o líneas de texto previo para procesar páginas completas de cómic de forma modular.
- Análisis de texto en imágenes multilingües: soporta inglés, japonés, chino y coreano, útil en aplicaciones de extracción de texto en entornos con mezcla de idiomas asiáticos y anglosajones.

## Benchmarks y rendimiento

### JMangaBench_Read v1.3.3 (diálogo, narración y apartes; 7.789 recortes de 1.847 páginas)

| Modelo | Composite | 1-NED (All) | EM (%) | CER (%) | EM NFKC (%) |
|---|---|---|---|---|---|
| Hayai OCR v2.7 Supernova (`auto`) | 98,84 | 99,21 | 95,70 | 0,81 | 83,85 |
| Hayai OCR v2.7 Supernova (`p256`) | 98,82 | 99,21 | 95,78 | 0,88 | 83,84 |
| Hayai OCR v2.7 Supernova (`p384`) | 98,81 | 99,17 | 95,65 | 1,00 | 83,77 |
| Hayai OCR v2.7 Supernova (`p512`) | 98,78 | 99,16 | 95,56 | 0,86 | 83,71 |
| Hayai OCR v2.7 Supernova (`p128`) | 98,61 | 98,94 | 94,18 | 2,61 | 82,66 |
| nar-small-R16 (experimental) | 98,12 | — | 93,86 | 1,08 | 82,23 |
| manga-ocr-base-CPT-flex (#1 ranked) | 97,48 | — | 91,71 | 1,50 | 80,60 |
| Hayai v2.5 Nova (`p384`) | 96,63 | — | 88,20 | 2,38 | 75,59 |
| Hayai v2.5 Nova (`p256`) | 96,60 | — | 87,19 | 2,95 | 74,84 |

### JMangaBench_Hard v1.0

| Modelo | Score | CER (%) | EM (%) | Throughput (img/s) |
|---|---|---|---|---|
| Hayai OCR v2.7 Supernova (`auto`) | 96,36 | 3,98 | 89,19 | 112,07 |
| Hayai OCR v2.7 Supernova (`p256`) | 96,36 | no disponible | no disponible | no disponible |
| Entrada previa #1 del leaderboard | 95,98 | no disponible | no disponible | no disponible |

### Mejoras en texto largo (WiSE-FT) en JMangaBench_Read, categoría `len_>32`

| Nivel de parches | 1-NED | EM (%) | CER (%) |
|---|---|---|---|
| `auto` | 98,28 | 83,43 | 3,53 |
| `p256` | no disponible | 81,66 | 4,67 |
| `p512` | no disponible | 84,62 | 3,56 |

### Rendimiento en JMangaBench_Read v1.3.3 por nivel de parches

| Nivel | Throughput (img/s) | Composite |
|---|---|---|
| `auto` | 92,01 | 98,84 |
| `p256` | 99,06 | 98,82 |
| `p128` | 148,78 | 98,61 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con ~157M de parámetros, el modelo es pequeño y cabe holgadamente en GPUs de consumo, aunque no se especifican cifras oficiales.
- GPU recomendadas: no disponible. Por tamaño, es compatible con GPUs de consumo (por ejemplo, RTX 4090) y con GPUs de servidor (A100, H100), pero no hay datos oficiales.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (~158M de parámetros y repo de 0,7 GB), aunque no se detallan modelos concretos.
- Opciones de despliegue: biblioteca transformers (el modelo usa `custom_code`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en JMangaBench_Read, 92,01 imágenes/s con `auto`, 99,06 imágenes/s con `p256` y 148,78 imágenes/s con `p128`; en JMangaBench_Hard, 112,07 imágenes/s con `auto`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | JMangaBench_Read Composite | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hayai OCR v2.7 Supernova | ~157M | no disponible | 98,84 (`auto`) | Apache 2.0 | Hugging Face |
| manga-ocr-base-CPT-flex | no disponible | no disponible | 97,48 | no disponible | no disponible |
| nar-small-R16 (experimental) | no disponible | no disponible | 98,12 | no disponible | no disponible |
| Hayai v2.5 Nova | no disponible | no disponible | 96,63 (`p384`) | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está diseñado para regiones de texto recortadas (burbujas de diálogo, cajas de narración, recortes de SFX). Para páginas completas es necesario ejecutar antes un detector de texto o de burbujas.
- En la categoría `role_sfx` de JMangaBench_Read solo se evaluaron 6 recortes, con un EM del 66,67 % y un CER del 6,25 %, por lo que el rendimiento en efectos de sonido tiene una base de evaluación muy limitada.
- En la categoría `len_>32` el EM baja al 83,43 % (CER del 3,53 %), lo que indica una precisión notablemente inferior en textos largos frente al resto de categorías.
- En la categoría `hard` de JMangaBench_Read el EM es del 81,76 % y el CER del 4,37 %, con una precisión menor que en texto impreso estándar.
- En orientación horizontal el EM es del 90,21 % y el CER del 3,79 %, inferior al texto vertical (96,17 % de EM).
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación, limitaciones de contexto ni restricciones adicionales de licencia más allá de la licencia Apache 2.0.
- El modelo requiere `custom_code` y la biblioteca transformers, lo que puede complicar su despliegue en entornos que no soporten código personalizado.
- No se han publicado datos sobre cuantización ni sobre despliegue en motores de inferencia optimizados.

## Enlaces

- Hugging Face: https://huggingface.co/anrihaglund/hayai-ocr-v2.7-supernova
- JMangaBench_Read: https://github.com/muscgab/JMangaBench_Read
