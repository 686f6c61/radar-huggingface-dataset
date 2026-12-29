# muscgab/manga-ocr-charspot-v2-tiny

## Resumen

manga-ocr-charspot-v2-tiny es un modelo de OCR (reconocimiento óptico de caracteres) especializado en bocadillos de texto de manga japonés, desarrollado por el usuario muscgab. A diferencia de los OCR basados en decodificación de secuencia, este modelo detecta y clasifica cada carácter individualmente dentro de un recorte de un solo bocadillo, prediciendo además el orden de lectura, y devuelve para cada carácter su cuadro delimitador (box) y una puntuación de confianza.

Con 5,3 millones de parámetros, es la variante "tiny" de la serie v2 de manga-ocr-charspot y está pensada para ejecutarse en CPU con ONNX Runtime, sin necesidad de GPU. Según los benchmarks del autor obtiene un 95,40 % de coincidencia exacta (EM) en JMangaBench_Read y un 90,81 % en JMangaBench_Hard, resultados cercanos a los de la serie base anterior, aproximadamente 8 veces más grande (44,2 M de parámetros).

Su relevancia radica en la combinación de tamaño reducido, velocidad en CPU (7,4 ms por recorte en modo rápido en un M1 Pro) y una salida estructurada por carácter, lo que facilita pipelines de traducción de manga con trazabilidad de posiciones y confianza.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de detección y clasificación de caracteres, sin decodificador de texto; inferencia en PyTorch y ONNX) |
| Parámetros totales | 5.305.633 (5,3 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: imagen de un recorte de bocadillo, no secuencia de texto) |
| Tipos de cuantización | no disponible (se distribuyen pesos ONNX y safetensors; el autor no documenta cuantizaciones adicionales) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx, model_fast.onnx) y safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo adopta un enfoque de "character spotting": dado un recorte de un bocadillo de texto, localiza cada carácter, lo clasifica y predice el orden de lectura, sin ningún decodificador de texto generativo. La salida incluye, por cada carácter, el carácter reconocido, su cuadro delimitador y una puntuación. El modelo se distribuye en PyTorch (safetensors) y ONNX, y el repositorio ocupa 0,1 GB en total.

Los datos de entrenamiento provienen del dataset JustANormalTinkerer/animetext-ocr. Según la model card, se eliminaron los recortes de entrenamiento de 8 o más caracteres cuyo texto coincidiera con una etiqueta de JMangaBench_Read, y no se realizó desduplicación a nivel de página, por lo que no se puede descartar una pequeña superposición de páginas. El conjunto de desarrollo usado para parar el entrenamiento y seleccionar checkpoints fue Read v1.2 (3.142 recortes) y un subconjunto fijo de 500 recortes de Hard. No se documenta información sobre RLHF, DPO ni detalles de la arquitectura interna más allá de la interfaz de entrada (`img [1, 3, H, W]`, float32, RGB).

## Capacidades

- Reconocimiento de texto japonés en recortes de bocadillos de manga, carácter a carácter.
- Detección de posición: devuelve un cuadro delimitador (box) por cada carácter.
- Ordenación de lectura: predice el orden en que deben leerse los caracteres del bocadillo.
- Puntuación de confianza por carácter, útil para filtrar o marcar resultados dudosos.
- Salida estructurada mediante `ocr.read()`, que devuelve texto y lista de caracteres con `char`, `box` y `score`.
- Procesamiento por lotes de imágenes (`ocr(["a.png", "b.png"])`).
- Variante rápida (`variant="fast"`): procesa primero una imagen reducida y solo recurre a la imagen completa si no está seguro, 1,8-2,6 veces más rápida en CPU con una pérdida de EM inferior a 0,34 puntos.
- Ejecución en CPU mediante ONNX Runtime, sin requisito de GPU.
- No dispone de decodificador de texto, tool calling, capacidad de agentes ni otras modalidades (visión general, audio).

## Casos de uso

- Digitalización de manga para traducción automática: el pipeline recorta cada bocadillo, el modelo devuelve el texto y las cajas de cada carácter, y un sistema posterior puede traducir y recolocar el texto respetando las posiciones originales.
- Escaneo y archivado de colecciones de manga en CPU: al ejecutarse en ONNX Runtime sobre CPU a 7,4-17,3 ms por recorte (según hardware y modo), permite procesar páginas completas en equipos sin GPU.
- Herramientas de lectura accesible: la salida con orden de lectura y coordenadas por carácter permite generar transcripciones alineadas espacialmente para lectores de pantalla o interfaces de zoom.
- Verificación de calidad y corrección asistida: las puntuaciones por carácter permiten destacar automáticamente los caracteres dudosos para revisión humana en flujos de curación de datasets.
- Extracción de texto en aplicaciones móviles o de escritorio: el tamaño del modelo (21,5 MB en ONNX) y la ejecución en CPU lo hacen adecuado para apps locales sin conexión.
- Investigación en OCR de japonés: sirve como línea base ligera (5,3 M de parámetros) para comparar técnicas de detección de caracteres frente a modelos de decodificación de secuencia en los benchmarks JMangaBench.

## Benchmarks y rendimiento

| Modelo | Params | Read EM % ↑ | Read CER % ↓ | Hard EM % ↑ | Hard CER % ↓ |
|---|---:|---:|---:|---:|---:|
| v2-base | 47,2 M | 96,69 | 0,45 | 93,77 | 2,42 |
| v2-small | 10,3 M | 95,88 | 0,60 | 91,83 | 3,13 |
| **v2-tiny** | **5,3 M** | **95,40** | **0,68** | **90,81** | **3,55** |
| v2-nano | 1,9 M | 93,09 | 0,99 | 87,14 | 5,28 |
| base (primera serie) | 44,2 M | 95,44 | 0,84 | 90,23 | 4,05 |
| small (primera serie) | 11,0 M | 93,01 | 1,28 | 75,77 | 10,68 |
| nano (primera serie) | 1,7 M | 90,10 | 2,01 | 66,59 | 17,15 |
| ns3-98k | 131 M | 96,58 | 0,65 | 93,16 | 2,78 |
| Hayai v2.7 Supernova (auto) | 158 M | 96,20 | 0,73 | 91,90 | 3,10 |
| manga-ocr-base-CPT-flex | 111 M | 92,21 | 1,44 | 76,45 | 10,39 |
| PaddleOCR-VL-1.6 manga LoRA v6 | 959 M | 90,06 | 1,93 | 80,40 | 8,56 |
| PaddleOCR-VL-1.6 manga LoRA v8_preview | 906 M | — | — | 86,83 | 5,76 |
| PaddleOCR-VL-For-Manga | 959 M | 88,52 | 1,88 | — | — |
| mangaOCR | 111 M | 79,08 | 4,68 | 31,71 | 47,96 |

Notas de la model card: benchmarks JMangaBench_Read v1.3.4 (7.745 recortes) y JMangaBench_Hard v1.2 (2.939 recortes), con `eval/score.py` oficial (RIN v1.2). EM es la proporción de recortes leídos sin ningún error; CER es la tasa de error por carácter. Existe conflicto de interés: benchmarks y modelos son del mismo autor; las versiones del 26-12-2026 corrigieron y eliminaron recortes elegidos en parte según dónde los OCR, incluido v2-base, diferían de las etiquetas, lo que favorece ligeramente a estos modelos. En los recortes añadidos en v1.3 (4.638), el EM de v2-tiny es 95,45.

Velocidad (ms por recorte, media de 100 recortes, 4 hilos de CPU, sin redimensionado):

| | M1 Pro | M1 Pro, fast | Xeon 6148 | Xeon 6148, fast |
|---|---:|---:|---:|---:|
| v2-tiny | 16,3 | 7,4 | 17,3 | 9,4 |

Ficheros del repositorio:

| Fichero | Tamaño | Read / Hard EM % | Propósito |
|---|---:|---:|---|
| model.onnx | 21,5 MB | 95,40 / 90,81 | Por defecto |
| model_fast.onnx | 21,5 MB | 95,35 / 91,15 | Más rápido en CPU |
| model.safetensors | 21,3 MB | 95,38 / 90,85 | Pesos PyTorch |

## Requisitos de hardware

- Inferencia diseñada para CPU: ONNX Runtime en CPU es el modo recomendado; 16,3 ms por recorte en un Apple M1 Pro y 17,3 ms en un Xeon Gold 6148 (modo por defecto, 4 hilos).
- Con el fichero `fast`, 7,4 ms por recorte en M1 Pro y 9,4 ms en Xeon 6148, más rápido que una RTX 2080 Ti (13,4 ms).
- No requiere GPU ni VRAM significativa: el modelo completo ocupa 21,5 MB en ONNX; cabe con holgura en cualquier equipo.
- Problema conocido en GPU: en una RTX 4070 con cuDNN 9.10 (instalado con PyTorch 2.10), la inferencia ONNX tarda unos 0,4 s cuando el tamaño del recorte difiere del anterior; con cuDNN 9.1 tarda unos 0,03 s. El texto no se ve afectado y v2-base no presenta este problema.
- Despliegue: paquete `manga-ocr-charspot` (instalación vía pip desde GitHub, extra `[cpu]`) con backend ONNX Runtime; también se distribuyen pesos PyTorch en safetensors.
- Opciones como vLLM, llama.cpp, Ollama o TGI no son aplicables: no es un modelo de lenguaje generativo.

## Comparativa con modelos similares

| Modelo | Params | Read EM % | Hard EM % | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| v2-tiny (este modelo) | 5,3 M | 95,40 | 90,81 | Apache 2.0 | Hugging Face (muscgab/manga-ocr-charspot-v2-tiny) |
| base (primera serie) | 44,2 M | 95,44 | 90,23 | no disponible en la información | Hugging Face (muscgab/manga-ocr-charspot-base) |
| ns3-98k | 131 M | 96,58 | 93,16 | no disponible en la información | leaderboard JMangaBench |
| Hayai v2.7 Supernova (auto) | 158 M | 96,20 | 91,90 | no disponible en la información | leaderboard JMangaBench |

La comparativa muestra que v2-tiny iguala prácticamente al base de la primera serie (44,2 M) con un tamaño 8 veces menor y supera a ns3-98k y Hayai v2.7 en eficiencia de parámetros, aunque estos últimos obtienen EM ligeramente superior a cambio de 25-30 veces más parámetros y, presumiblemente, mayores requisitos de cómputo. Los datos de licencia y disponibilidad de los modelos de terceros no constan en la información proporcionada.

## Limitaciones y advertencias

- Entrada restringida: espera un recorte de un solo bocadillo de texto, no una página completa; no realiza detección de bocadillos ni de paneles.
- Especializado exclusivamente en japonés; no cubre otros idiomas.
- Conflicto de interés en la evaluación: los benchmarks JMangaBench y los modelos v2 son del mismo autor, y las versiones del 26-12-2026 se ajustaron en parte según dónde los OCR diferían de las etiquetas, lo que favorece ligeramente a estos modelos.
- Los resultados en el conjunto de desarrollo (Read v1.2 y 500 recortes de Hard) son ligeramente optimistas, ya que se usaron para parar el entrenamiento y seleccionar checkpoints.
- Posible solapamiento de páginas entre entrenamiento y benchmarks: no hubo desduplicación a nivel de página.
- Problema de rendimiento en GPU con cuDNN 9.10 (0,4 s por recorte con tamaños variables); se recomienda CPU o cuDNN 9.1.
- No dispone de decodificador de texto ni de mecanismos de generación, por lo que no puede corregir contexto lingüístico más allá de la clasificación por carácter; los errores se manifiestan como caracteres individuales mal clasificados.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus términos; el dataset de entrenamiento (JustANormalTinkerer/animetext-ocr) tiene condiciones propias no detalladas en la información disponible.
- Solo se ha probado la inferencia ONNX del fichero de este modelo concreto; el resto de variantes no está validado con el mismo hardware.

## Enlaces

- Hugging Face: https://huggingface.co/muscgab/manga-ocr-charspot-v2-tiny
- Repositorio GitHub: https://github.com/muscgab/manga-ocr-charspot
- Benchmark JMangaBench_Read: https://github.com/muscgab/JMangaBench_Read
- Benchmark JMangaBench_Hard: https://github.com/muscgab/JMangaBench_Hard
- Variante v2-base: https://huggingface.co/muscgab/manga-ocr-charspot-v2-base
- Variante v2-small: https://huggingface.co/muscgab/manga-ocr-charspot-v2-small
- Variante v2-nano: https://huggingface.co/muscgab/manga-ocr-charspot-v2-nano
- Dataset de entrenamiento: JustANormalTinkerer/animetext-ocr (referenciado en la model card)
