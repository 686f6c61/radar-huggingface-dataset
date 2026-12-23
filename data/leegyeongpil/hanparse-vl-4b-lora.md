# LeeGyeongPil/hanparse-vl-4b-lora

## Resumen

hanparse-vl-4b-lora es un adaptador LoRA sobre el modelo multimodal Qwen/Qwen3.5-4B, desarrollado por LeeGyeongPil, especializado en digitalizacion de documentos coreanos. Convierte imagenes de paginas de documentos en texto estructurado: Markdown con tablas HTML (preservando celdas combinadas mediante `rowspan`/`colspan`), orden de lectura correcto en documentos a dos y tres columnas, graficos representados como `<figure>` con tabla de valores y descripciones `<desc>`.

El adaptador se distribuye como pesos PEFT (safetensors, 0,1 GB) y requiere cargar el modelo base Qwen3.5-4B en bfloat16. Se entrena con QLoRA (4 bits NF4, rank 16, alpha 32) sobre aproximadamente 13.500 paginas coreanas de boletines gubernamentales (HWPX/PDF), actas parlamentarias a dos columnas y datos sinteticos (tablas, graficos, escritura manuscrita, notas). Todo el entrenamiento se realizo en una unica GPU RTX 5060 de 8 GB.

Su relevancia radica en que aborda un nicho escasamente cubierto (OCR de documentos coreanos con estructura compleja, incluido el formato HWP) con un modelo de 4B parametros desplegable en hardware de consumo, alcanzando un 0,862 en el benchmark publico KoOCR-Bench v2.0c, cerca de modelos especializados mas grandes como PaddleOCR-VL-1.8 (0,864) o chandra-ocr-2 (0,860).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen3.5-4B (transformer multimodal vision-lenguaje; el adaptador modifica las capas lineales del modelo de lenguaje, el encoder de imagen permanece congelado) |
| Parametros totales | No disponible (adaptador LoRA de 0,1 GB; el modelo base Qwen3.5-4B tiene 4B parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; la generacion se limita a 8.192 tokens nuevos en la configuracion de evaluacion |
| Tipos de cuantizacion | Entrenamiento en QLoRA 4 bits NF4; evaluacion con el adaptador fusionado en bf16 y ejecucion en vLLM con FP8 |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache-2.0 (tanto el adaptador como el modelo base Qwen/Qwen3.5-4B) |
| Formato de pesos | safetensors (formato PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un modelo multimodal de tipo image-text-to-text. El LoRA tiene rank 16 y alpha 32, y afecta a todas las capas lineales del modelo de lenguaje: atencion (q/k/v/o), atencion lineal (`in_proj_qkv`, `in_proj_z`, `out_proj`) y MLP. El encoder de imagen no se modifica. La perdida se calcula unicamente sobre los tokens de respuesta. El entrenamiento se realizo con QLoRA en 4 bits NF4 sobre una unica NVIDIA RTX 5060 de 8 GB, con batch de 1.

El entrenamiento consta de cinco fases encadenadas (E-020 a E-027) que suman aproximadamente 24.000 pasos y unas 27 horas de computo: 3.000 pasos iniciales con lr 1e-4, 6.000 pasos sobre paginas nuevas, 5.101 pasos con paginas restantes y notas subrayadas, y dos fases finales de 5.027 pasos centradas en paginas con tablas y graficos (lr 3e-5 y 2e-5). El corpus de entrenamiento comprende unas 13.500 paginas: 1.295 documentos HWPX+PDF del Ministerio del Interior y Seguridad (con estructura HWPX alineada como verdad de referencia), 205 sesiones de actas parlamentarias a dos columnas, graficos generados a partir de tablas reales y sinteticas, tablas sinteticas con cabeceras multinivel y tablas largas, examenes a dos columnas, fotos de documentos impresos, escritura manuscrita sintetica con fuentes OFL y notas subrayadas sinteticas. No se emplearon datos de AI Hub. La inferencia exige un prompt concreto (`prompt_v4.txt` incluido en el repositorio), imagen primero, thinking desactivado y decodificacion voraz.

## Capacidades

- Conversion de imagenes de paginas de documento coreano a Markdown estructurado.
- Reconocimiento de tablas como HTML con celdas combinadas preservadas mediante `rowspan` y `colspan`.
- Orden de lectura correcto en documentos a dos y tres columnas (columna izquierda completa antes que la derecha).
- Extraccion de graficos: representacion como `<figure>` con titulo y tabla de valores numericos.
- Generacion de descripciones `<desc>` de una o dos frases tras tablas numericas y graficos, limitadas a valores visibles.
- Deteccion de regiones de fotografias e ilustraciones como bloques `<figure>` (el texto dentro de estas regiones queda mayoritariamente vacio).
- Reconocimiento de escritura manuscrita sintetica (entrenada con fuentes OFL; rendimiento limitado en manuscritos reales).
- Modo thinking desactivable (`enable_thinking=False`), obligatorio para reproducir la configuracion de entrenamiento.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso agentico.

## Casos de uso

- Digitalizacion de boletines y comunicados oficiales coreanos: el modelo convierte paginas de documentos HWPX/PDF exportados como imagen en Markdown con tablas HTML, con un 0,989 de precision de caracteres en el conjunto de evaluacion de 272 paginas de boletines del Ministerio del Interior.
- Extraccion de actas parlamentarias a dos columnas: el orden de lectura alcanza 1,000 en el conjunto de evaluacion, lo que permite reconstruir el flujo textual correcto de documentos de diseno multicolumna sin postprocesado heuristico.
- Procesamiento de informes estadisticos con graficos: el modelo extrae los valores de los graficos (0,966 de precision numerica) y genera descripciones factuales, util para pipelines de analisis de informes publicos.
- Archivado y busqueda de documentos historicos coreanos: la salida Markdown con tablas HTML es indexable directamente en motores de busqueda o bases vectoriales.
- Pipelines de OCR en produccion sobre hardware modesto: al ser un adaptador sobre un modelo de 4B ejecutable en una GPU de 8 GB con vLLM en FP8, permite desplegar OCR estructurado en servidores de gama media.
- Conversion de formularios y tablas multinivel: aunque con limitaciones en tablas estadisticas densas (TEDS 0,825 en tablas estadisticas de KoOCR-Bench), es adecuado para tablas de complejidad moderada con cabeceras combinadas.
- Procesamiento de notas y apuntes manuscritos sinteticos: util en escenarios donde las notas se generan digitalmente con fuentes manuscritas (0,992 de precision de caracteres en el conjunto sintetico de 60 paginas).

## Benchmarks y rendimiento

| Conjunto | Metrica | Qwen3.5-4B original | Adaptador E-027 | Objetivo |
|---|---|---|---|---|
| Boletines del Ministerio del Interior, evaluacion (272 paginas) | Caracteres (1-CER) / TEDS de tablas (127) / orden de lectura | No disponible | 0,989 / 0,9496 / 1,000 | 0,95 |
| Mismo origen, dev (60 paginas) | Caracteres / TEDS de tablas | 0,706 / 0,424 | 0,992 / 0,949 | 0,95 |
| Actas parlamentarias a 2 columnas (39 paginas) | Caracteres / orden de lectura | 0,596 / 0,817 | 0,989 / 0,995 | 0,95 |
| Manuscrito sintetico (60 paginas) | Caracteres | 0,828 | 0,992 | 0,95 |
| Graficos (116 imagenes) | Valores numericos / hechos de descripcion | 0,563 / 0,985 | 0,966 / 0,970 | 0,95 |
| KoOCR-Bench v2.0c publico (877 paginas) | Puntuacion oficial global | No disponible | 0,862 | |
| KoOCR-Bench (excluyendo paginas de origen AI Hub) | Global | No disponible | 0,868 | 0,90 |
| KoOCR-Bench | Tablas / caracteres / manuscrito / orden | No disponible | 0,869 / 0,856 / 0,794 / 0,979 | |

Notas del autor: los valores del modelo original corresponden a una configuracion de ejecucion anterior (limite de 2.097.152 pixeles, sin regeneracion). En el conjunto de evaluacion de 272 paginas, una pagina solapa texto con el conjunto de entrenamiento; excluyendola, la precision de caracteres se mantiene en 0,988. En la metrica de hechos de descripcion de graficos, los numeros no visibles se puntuan al 5% y los calculados (diferencias, porcentajes) al 0,5%; con todos los numeros al 0,5% la puntuacion es 0,928. La clasificacion publica de KoOCR-Bench usa 1.070 paginas (877 publicas + 193 privadas), por lo que la cifra no es directamente comparable con el 0,862 obtenido sobre las 877 publicas. Como referencia, en esa clasificacion PaddleOCR-VL-1.8 obtiene 0,864, chandra-ocr-2 obtiene 0,860 y OCRia-1 (ajustado sobre el mismo origen) obtiene 0,841.

## Requisitos de hardware

- VRAM estimada: el adaptador requiere cargar el modelo base Qwen3.5-4B en bfloat16; el autor indica que la evaluacion se ejecuto en una unica GPU de 8 GB con el adaptador fusionado y vLLM en FP8. El entrenamiento (QLoRA 4 bits NF4) cabe en una RTX 5060 de 8 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia en FP8/4 bits; GPUs de gama alta (A100, H100) no son necesarias.
- Compatibilidad con GPU de consumo: si, cabe en GPUs de consumo de 8 GB como la RTX 5060 o superiores.
- Opciones de despliegue: vLLM (configuracion usada en la evaluacion, con el adaptador fusionado mediante `python -m hanparse_vl.merge_lora`), transformers + peft (ejemplo de codigo en la model card).
- Parametros de inferencia recomendados: limite de imagen de 4.000.000 pixeles (tamano de una pagina A4 a 200 dpi sin reduccion), maximo de 8.192 tokens de respuesta, decodificacion voraz (`do_sample=False`), `repetition_penalty` de 1,05 con un reintento en caso de bucles repetitivos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KoOCR-Bench (global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hanparse-vl-4b-lora (este) | 4B (base) + LoRA | No disponible | 0,862 (877 paginas publicas) | Apache-2.0 | Hugging Face (adaptador PEFT) |
| PaddleOCR-VL-1.8 | No disponible | No disponible | 0,864 (clasificacion de 1.070 paginas) | No disponible | No disponible |
| chandra-ocr-2 | No disponible | No disponible | 0,860 (clasificacion de 1.070 paginas) | No disponible | No disponible |
| OCRia-1 | No disponible | No disponible | 0,841 (ajustado sobre el mismo origen) | No disponible | No disponible |

Los datos de los modelos comparables proceden de la referencia del autor a la clasificacion publica de KoOCR-Bench; no se dispone de sus especificaciones completas en la informacion proporcionada.

## Limitaciones y advertencias

- Escritura manuscrita real: el rendimiento es debil (error de caracteres de 0,15 a 0,21 en la parte de manuscrito de KoOCR-Bench); el entrenamiento solo cubrio escritura sintetica generada con fuentes OFL.
- Tablas estadisticas densas: frecuentes errores en el alcance de celdas combinadas de cabeceras multinivel en tablas anchas de informes estadisticos (0,825) y tablas genericas (0,795).
- Texto dentro de fotografias e ilustraciones: los bloques de foto/imagen se dejan mayoritariamente vacios.
- Descripciones de graficos: las etiquetas `<desc>` siguen una plantilla fija (valor mayor/menor, primera y ultima variacion) y los numeros de graficos sin etiquetas visibles son estimaciones por escala.
- Dominio limitado: el entrenamiento cubre boletines de organismos publicos coreanos, actas parlamentarias y datos sinteticos; no se ha validado en dominios como medicina, formularios legales, recibos o capturas de pantalla.
- Riesgo de alucinacion: al ser un modelo generativo puede inventar caracteres inexistentes; en documentos criticos debe contrastarse con el original.
- Dependencia estricta del prompt: requiere el prompt de entrenamiento (`prompt_v4.txt`), orden imagen-primero, thinking desactivado y decodificacion voraz; desviarse de esta configuracion puede degradar el rendimiento.
- Licencia: Apache-2.0 para adaptador y modelo base, sin restricciones de uso comercial conocidas; los datos de entrenamiento provienen de fuentes con licencias publicas de tipo Gonggongnuri (tipos 0 y 1) y los documentos originales no se distribuyen.
- Solo coreano: el modelo esta entrenado y etiquetado unicamente para el idioma coreano.

## Enlaces

- Hugging Face: https://huggingface.co/LeeGyeongPil/hanparse-vl-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio GitHub (codigo, datos de investigacion y scripts de reproduccion): https://github.com/LeeGyeongPil/hanparse-vl
- Herramienta de parseo HWP/HWPX: https://github.com/LeeGyeongPil/hwpdown
- Benchmark KoOCR-Bench v2.0c: https://huggingface.co/datasets/schift-io/koocr-bench-v2
