# muscgab/manga-ocr-charspot-v2-base

## Resumen

`manga-ocr-charspot-v2-base` es un modelo de OCR especializado en bocadillos de texto de manga japones, desarrollado por el usuario `muscgab` y publicado en Hugging Face bajo licencia Apache 2.0. Con 47,2 millones de parametros, es el modelo mas preciso de la serie v2 del proyecto `manga-ocr-charspot`, orientado a localizar, clasificar y ordenar cada caracter de un recorte de bocadillo. A diferencia de los OCR basados en decodificadores de secuencia, este modelo no emplea decoder de texto: devuelve directamente la lista de caracteres con su caja delimitadora y una puntuacion de confianza.

El modelo resuelve un problema concreto del procesado de manga: la lectura fiable de texto japones en tipografias irregulares, con furigana, diseno vertical y ruido de fondo. La aproximacion por deteccion y clasificacion de caracteres resulta especialmente adecuada para japones, donde los errores de un decoder autoregresivo sobre glifos pequenos son frecuentes.

Su relevancia actual radica en que supera a alternativas de mayor tamano en los benchmarks propios del autor: obtiene un 96,69 % de exact match en `JMangaBench_Read` con solo 47,2 M de parametros, frente a modelos de 131 M a 959 M. La distribucion incluye pesos en safetensors (PyTorch) y ONNX, con una variante `fast` optimizada para CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo sin decoder de texto; detecta, clasifica y ordena caracteres) |
| Parametros totales | 47.196.183 (47,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada: imagen de un unico recorte de bocadillo, no pagina completa) |
| Tipos de cuantizacion | ONNX (`model.onnx` 192,9 MB, variante `fast`), PyTorch fp16; no se detallan otras cuantizaciones |
| Idiomas soportados | Japones (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

La ficha publicada no detalla la arquitectura interna del backbone. Si se especifica el paradigma de salida: el modelo trabaja sobre un recorte de caja de texto, detecta todos los caracteres presentes, los clasifica y predice el orden de lectura. No existe decoder de texto ni generacion autoregresiva; la salida es estructurada, con un caracter, una caja y una puntuacion por cada elemento. Esta diseno explica la eficiencia en parametros (47,2 M) y la velocidad de inferencia.

Los datos de entrenamiento proceden del dataset `JustANormalTinkerer/animetext-ocr`. Segun la model card, se eliminaron los recortes de entrenamiento de 8 o mas caracteres cuyo texto coincidia con una etiqueta de `JMangaBench_Read`; no hubo deduplicacion a nivel de pagina, por lo que no puede excluirse un pequeno solapamiento. No se indica el numero de tokens ni la composicion exacta del dataset, ni si se empleo RLHF o DPO. Se menciona el uso de un conjunto de desarrollo (`JMangaBench_Read v1.2`, 3.142 cajas, y un subconjunto fijo de 500 cajas de `Hard`) para parar el entrenamiento y elegir checkpoints. La variante `fast` lee primero una imagen reducida y recurre a la imagen completa solo cuando no esta segura, con una velocidad de 1,8 a 2,6 veces superior y una variacion de exact match inferior a 0,34 puntos.

## Capacidades

- OCR de texto japones en recortes de bocadillos de manga, con segmentacion a nivel de caracter.
- Clasificacion de cada caracter y prediccion del orden de lectura.
- Salida estructurada con texto completo, cajas delimitadoras (`box`) y puntuacion (`score`) por caracter via `ocr.read()`.
- Procesamiento por lotes de imagenes (`ocr(["a.png", "b.png"])`).
- Inferencia en CPU mediante ONNX Runtime y en GPU NVIDIA mediante PyTorch (CUDA) u ONNX Runtime contigo `CUDAExecutionProvider`.
- Modo `fast` para CPU, con lectura en dos etapas (imagen reducida y, si hay duda, imagen completa).
- No dispone de tool calling, modo agente ni capacidades multimodales mas alla de la lectura de imagenes.

## Casos de uso

- Digitalizacion de colecciones de manga: procesar paginas troceadas en recortes de bocadillo para extraer el texto japones de forma estructurada, con coordenadas por caracter que permiten reconstruir la posicion del texto en la pagina.
- Traduccion automatica de manga: obtener el texto japones con orden de lectura correcto como entrada para un sistema de traduccion, algo critico en manga vertical donde el orden de lectura se invierte.
- Localizacion de videojuegos o novelas visuales con estetica de manga: lectura de dialogos renderizados sobre fondos complejos, donde el modelo mantiene un CER del 2,42 % en el conjunto Hard.
- Indexacion y busqueda de texto en archivos escaneados: generar texto buscable con confianza por caracter (`score`), de modo que los caracteres con baja puntuacion puedan revisarse manualmente.
- Datos de entrenamiento para modelos de inspeccion tipografica: usar las cajas y etiquetas por caracter para construir datasets de tipografias japonesas o para anotacion asistida.
- Despliegue en entornos sin GPU: los 47,2 M de parametros y el backend ONNX permiten ejecutar el OCR en CPUs (36,0 ms por recorte con el modo `fast` en un M1 Pro), adecuado para Raspberry Pi o servidores modestos.
- Revision de calidad en pipelines editoriales: comprobar si el texto transcrito coincide con el original antes de publicar una edicion digital, gracias a la puntuacion por caracter.

## Benchmarks y rendimiento

Resultados publicados en la model card (JMangaBench_Read v1.3.4, 7.745 cajas; JMangaBench_Hard v1.2, 2.939 cajas; script `eval/score.py`, RIN v1.2):

| Modelo | Parametros | Read EM % ↑ | Read CER % ↓ | Hard EM % ↑ | Hard CER % ↓ |
|---|---:|---:|---:|---:|---:|
| **v2-base** | **47,2 M** | **96,69** | **0,45** | **93,77** | **2,42** |
| v2-small | 10,3 M | 95,88 | 0,60 | 91,83 | 3,13 |
| v2-tiny | 5,3 M | 95,40 | 0,68 | 90,81 | 3,55 |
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

Advertencia del autor: los benchmarks y los modelos proceden del mismo autor (conflicto de interes); las versiones del 26-12-2026 corrigieron y eliminaron cajas en parte seleccionadas segun donde los modelos, incluido `v2-base`, diferian de las etiquetas, por lo que favorecen ligeramente a estos modelos. Los resultados de otros modelos proceden de los leaderboards publicos. Las puntuaciones de versiones distintas de los benchmarks no son comparables.

Velocidad (ms por recorte, media sobre 100 recortes, un recorte cada vez, sin redimensionado, 4 hilos de CPU):

| Modelo | M1 Pro | M1 Pro, fast | Xeon 6148 | Xeon 6148, fast | RTX 2080 Ti, ONNX | RTX 2080 Ti, PyTorch |
|---|---:|---:|---:|---:|---:|---:|
| v2-base | 89,4 | 36,0 | 83,0 | 38,6 | 15,5 | 34,4 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 47,2 M de parametros en fp16 el modelo ocupa aproximadamente 95 MB en pesos, mas el overhead del runtime (el fichero ONNX por defecto pesa 192,9 MB).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el autor reporta 15,5 ms por recorte en una RTX 2080 Ti con ONNX Runtime CUDA y 34,4 ms con PyTorch fp16.
- GPU de consumo: cabe ampliamente en cualquier GPU de consumo moderna (RTX 3060, 4090, etc.); tambien funciona en CPU sin GPU.
- CPU: 83,0 ms por recorte en un Xeon Gold 6148 y 89,4 ms en un Apple M1 Pro con el fichero por defecto; con la variante `fast`, 38,6 ms y 36,0 ms respectivamente.
- Opciones de despliegue: ONNX Runtime (CPU y CUDA), PyTorch con CUDA, y la CLI y libreria `manga-ocr-charspot` instalables via pip desde GitHub (`manga-ocr-charspot[cpu]`).
- Latencia y throughput: los tiempos citados son por recorte individual sin batching; el autor no publica throughput agregado con lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Read EM % | Hard EM % | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| **manga-ocr-charspot-v2-base** | 47,2 M | 96,69 | 93,77 | Apache 2.0 | Hugging Face y GitHub |
| ns3-98k | 131 M | 96,58 | 93,16 | No disponible | No indicada en la ficha |
| Hayai v2.7 Supernova (auto) | 158 M | 96,20 | 91,90 | No disponible | No indicada en la ficha |
| manga-ocr-base-CPT-flex | 111 M | 92,21 | 76,45 | No disponible | No indicada en la ficha |
| PaddleOCR-VL-1.6 manga LoRA v6 | 959 M | 90,06 | 80,40 | No disponible | No indicada en la ficha |
| mangaOCR | 111 M | 79,08 | 31,71 | No disponible | No indicada en la ficha |

El modelo logra la mejor puntuacion de la comparativa con menos de la mitad de parametros que `ns3-98k` y casi 20 veces menos que las variantes de PaddleOCR-VL. Los datos de licencia y disponibilidad de los modelos de terceros no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- Entrada limitada a un recorte de un unico bocadillo: no procesa paginas completas; la deteccion de bocadillos debe hacerse aparte.
- Solo japones; no se han evaluado otros idiomas.
- Conflicto de interes en la evaluacion: benchmarks y modelos son del mismo autor, con correcciones de etiquetas que favorecen ligeramente a la serie v2.
- Parte de los conjuntos de desarrollo (`Read v1.2` y 500 cajas de `Hard`) se uso para parar el entrenamiento y elegir checkpoints, por lo que los resultados en esas cajas son ligeramente optimistas.
- Posible solapamiento no detectado entre paginas de entrenamiento y benchmark porque no hubo deduplicacion a nivel de pagina.
- Riesgo de confusion en tipografias muy estilizadas, furigana pequeno o texto superpuesto; el modelo expone puntuaciones por caracter para detectar casos dudosos, pero no se documentan tasas de error especificas por tipo de glifo.
- No dispone de decoder de texto, por lo que no corrige errores contextuales de idioma; los errores son de clasificacion de caracter.
- Licencia Apache 2.0: permite uso comercial con atribucion y mantencion de avisos; no se documentan restricciones adicionales.
- En produccion conviene fijar la version del benchmark y de los pesos, ya que las puntuaciones no son comparables entre versiones y los leaderboards pueden referirse a pesos distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muscgab/manga-ocr-charspot-v2-base
- Repositorio GitHub: https://github.com/muscgab/manga-ocr-charspot
- Variante v2-small: https://huggingface.co/muscgab/manga-ocr-charspot-v2-small
- Variante v2-tiny: https://huggingface.co/muscgab/manga-ocr-charspot-v2-tiny
- Variante v2-nano: https://huggingface.co/muscgab/manga-ocr-charspot-v2-nano
- Serie anterior (base): https://huggingface.co/muscgab/manga-ocr-charspot-base
- Serie anterior (small): https://huggingface.co/muscgab/manga-ocr-charspot-small
- Serie anterior (nano): https://huggingface.co/muscgab/manga-ocr-charspot-nano
- Documentacion de la primera serie: https://github.com/muscgab/manga-ocr-charspot/blob/main/FIRST_SERIES.md
- Benchmark JMangaBench_Read: https://github.com/muscgab/JMangaBench_Read
- Benchmark JMangaBench_Hard: https://github.com/muscgab/JMangaBench_Hard
- Dataset de entrenamiento: https://huggingface.co/datasets/JustANormalTinkerer/animetext-ocr
- README en chino: https://huggingface.co/muscgab/manga-ocr-charspot-v2-base/blob/main/README_zh.md
