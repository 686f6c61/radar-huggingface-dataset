# anrihaglund/manga-ocr-charspot-v2-base

## Resumen

manga-ocr-charspot-v2-base es un modelo de OCR especializado en la deteccion y clasificacion de caracteres en bocadillos de texto de manga japones. Lo desarrolla anrihaglund (repositorio asociado a muscgab) y forma parte de la serie v2 de un proyecto de reconocimiento optico de caracteres para manga. Con 47,2 millones de parametros, es la variante mas grande y precisa de la serie.

A diferencia de los sistemas OCR clasicos basados en un decodificador de texto, este modelo localiza cada caracter en una imagen recortada, lo clasifica y predice el orden de lectura, devolviendo ademas la caja delimitadora y una puntuacion de confianza por caracter. No incorpora decodificador de texto, lo que simplifica la arquitectura y permite ofrecer salida estructurada por caracter.

Es relevante porque aborda un caso especialmente dificil dentro del OCR: texto vertical japones en tipografias de manga, con caracteres de distinto tamano y disposicion irregular. Su tamano reducido (47,2M) y su disponibilidad en ONNX y PyTorch permiten desplegarlo en CPU y en GPUs de consumo con latencias de decenas de milisegundos por recorte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector-clasificador de caracteres sin decodificador de texto) |
| Parametros totales | 47.196.183 (47,2M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y PyTorch; variante fast) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors (PyTorch) |
| Tarea | image-to-text / OCR |
| Entrada | recorte de un unico bocadillo de texto (no pagina completa) |
| Dataset de entrenamiento | JustANormalTinkerer/animetext-ocr |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo sigue un enfoque de deteccion de caracteres con prediccion de orden de lectura, sin decodificador de texto. Dada una imagen recortada de un bocadillo, localiza todos los caracteres presentes, los clasifica individualmente y determina el orden de lectura correcto, devolviendo para cada caracter su caja delimitadora, su etiqueta y una puntuacion de confianza. La arquitectura concreta (backbone, cabezales) no se detalla en la informacion disponible.

El entrenamiento se realizo sobre el dataset JustANormalTinkerer/animetext-ocr. Segun la model card, se eliminaron los recortes de entrenamiento de 8 o mas caracteres cuyo texto coincidia con una etiqueta del benchmark Read. No hubo deduplicacion a nivel de pagina, por lo que no se excluye un pequeno solapamiento de paginas. El conjunto de desarrollo (Read v1.2 y un subconjunto fijo de 500 cajas de Hard) se uso para detener el entrenamiento y seleccionar checkpoints, lo que puede ligeramente sobreestimar los resultados en esas cajas. No se menciona el uso de RLHF, DPO ni tecnicas de aprendizaje por refuerzo.

## Capacidades

- Deteccion y clasificacion de caracteres japoneses en recortes de bocadillos de manga.
- Prediccion del orden de lectura del texto dentro del recorte.
- Salida estructurada por caracter: texto, caja delimitadora y puntuacion de confianza.
- Salida de texto plano concatenado (metodo `ocr`) o estructura detallada (metodo `read`).
- Procesamiento por lotes de varias imagenes en una sola llamada.
- Ejecucion en CPU (ONNX Runtime) y en GPU (PyTorch con CUDA u ONNX Runtime con CUDAExecutionProvider).
- Variante `fast` que reduce la imagen primero y solo usa la imagen completa cuando hay incertidumbre, con 1,8-2,6 veces mas velocidad y una caida de exact match inferior a 0,34 puntos.
- No incorpora capacidades de generacion de texto, razonamiento, tool calling ni agentes: es un modelo puramente de vision para OCR.

## Casos de uso

- Digitalizacion de manga para traduccion automatica: el modelo extrae el texto de cada bocadillo y su orden de lectura, lo que permite alimentar despues un traductor japones-castellano manteniendo la correspondencia entre cada bocadillo y su traduccion.
- Traduccion asistida de paginas completas: combinado con un detector de bocadillos y un traductor, se puede construir un pipeline de traduccion de manga de extremo a extremo; el modelo se encarga del reconocimiento por recorte.
- Archivado y busqueda de texto en colecciones de manga: indexar el texto reconocido de cada bocadillo para permitir busquedas por contenido dentro de una biblioteca de manga digitalizado.
- Accesibilidad: generar transcripciones de texto para lectores de pantalla o personas con discapacidad visual que consumen manga en formato digital.
- Revision de calidad en pipelines editoriales: verificar automaticamente que el texto de un bocadillo coincide con el guion antes de la publicacion, con salida por caracter y puntuacion de confianza para detectar errores.
- Extraccion de dialogos para analisis linguistico o de personajes: obtener el texto y la posicion de cada caracter permite estudiar patrones de dialogo, frecuencia de terminos o distribucion de personajes en una obra.
- Despliegue en dispositivos modestos: con 47,2M de parametros y backend ONNX, puede ejecutarse en CPU (por ejemplo, 89,4 ms por recorte en un M1 Pro o 83,0 ms en un Xeon Gold 6148), lo que lo hace viable para aplicaciones de escritorio o servidores sin GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre JMangaBench_Read v1.3.4 (7.745 cajas) y JMangaBench_Hard v1.2 (2.939 cajas). EM es el porcentaje de cajas leidas sin ningun error; CER es la tasa de error por caracter.

| Modelo | Parametros | Read EM % | Read CER % | Hard EM % | Hard CER % |
|---|---:|---:|---:|---:|---:|
| v2-base | 47,2M | 96,69 | 0,45 | 93,77 | 2,42 |
| v2-small | 10,3M | 95,88 | 0,60 | 91,83 | 3,13 |
| v2-tiny | 5,3M | 95,40 | 0,68 | 90,81 | 3,55 |
| v2-nano | 1,9M | 93,09 | 0,99 | 87,14 | 5,28 |
| base (primera serie) | 44,2M | 95,44 | 0,84 | 90,23 | 4,05 |
| small (primera serie) | 11,0M | 93,01 | 1,28 | 75,77 | 10,68 |
| nano (primera serie) | 1,7M | 90,10 | 2,01 | 66,59 | 17,15 |
| ns3-98k | 131M | 96,58 | 0,65 | 93,16 | 2,78 |
| Hayai v2.7 Supernova (auto) | 158M | 96,20 | 0,73 | 91,90 | 3,10 |
| manga-ocr-base-CPT-flex | 111M | 92,21 | 1,44 | 76,45 | 10,39 |
| PaddleOCR-VL-1.6 manga LoRA v6 | 959M | 90,06 | 1,93 | 80,40 | 8,56 |
| PaddleOCR-VL-1.6 manga LoRA v8_preview | 906M | no medido | no medido | 86,83 | 5,76 |
| PaddleOCR-VL-For-Manga | 959M | 88,52 | 1,88 | no medido | no medido |
| mangaOCR | 111M | 79,08 | 4,68 | 31,71 | 47,96 |

Notas de la model card: los benchmarks y estos modelos comparten autor (conflicto de interes); las versiones de 2026-12-26 corrigieron y eliminaron algunas cajas, en parte seleccionadas por donde los modelos OCR, incluido v2-base, difieren de las etiquetas, por lo que favorecen ligeramente a estos modelos. Las puntuaciones de otros modelos proceden de las tablas publicas de los benchmarks. Las puntuaciones de versiones distintas del benchmark no son comparables. En las cajas anadidas en Read v1.3 (4.638) no usadas para seleccion, el EM de v2-base es 96,81.

Rendimiento (ms por recorte, media de 100 recortes, un recorte a la vez, sin redimensionar, 4 hilos de CPU):

| Backend / Hardware | ms por recorte |
|---|---:|
| M1 Pro (ONNX Runtime) | 89,4 |
| M1 Pro, fast | 36,0 |
| Xeon Gold 6148 (ONNX Runtime) | 83,0 |
| Xeon Gold 6148, fast | 38,6 |
| RTX 2080 Ti, ONNX Runtime CUDA | 15,5 |
| RTX 2080 Ti, PyTorch fp16 | 34,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 47,2M de parametros, el modelo cabe holgadamente en cualquier GPU de consumo (del orden de cientos de MB en fp16, mas el overhead de runtime).
- GPU recomendadas: RTX 2080 Ti (15,5 ms por recorte con ONNX Runtime CUDA, 34,4 ms con PyTorch fp16). Cualquier GPU NVIDIA con CUDA es adecuada; no se requieren GPU de datacenter.
- Cabe en GPU de consumo: si, con margen amplio.
- Opciones de despliegue: ONNX Runtime (CPU y CUDA, backend por defecto en CPU), PyTorch (CUDA), y la variante `fast` para CPU. El paquete se instala con `pip install "manga-ocr-charspot[cpu] @ git+https://github.com/muscgab/manga-ocr-charspot"`.
- Latencia y throughput estimados: 89,4 ms por recorte en M1 Pro (ONNX), 36,0 ms con fast; 83,0 ms en Xeon Gold 6148 (ONNX), 38,6 ms con fast; 15,5 ms en RTX 2080 Ti con ONNX Runtime CUDA. El modelo base de la primera serie dispone de kernels Triton dedicados y es mas rapido en esa tarjeta (3,7 ms).

## Comparativa con modelos similares

| Modelo | Parametros | Read EM % | Hard EM % | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| manga-ocr-charspot-v2-base | 47,2M | 96,69 | 93,77 | Apache 2.0 | Hugging Face (ONNX y PyTorch) |
| ns3-98k | 131M | 96,58 | 93,16 | no disponible | no disponible |
| Hayai v2.7 Supernova (auto) | 158M | 96,20 | 91,90 | no disponible | no disponible |
| manga-ocr-base-CPT-flex | 111M | 92,21 | 76,45 | no disponible | no disponible |
| PaddleOCR-VL-1.6 manga LoRA v6 | 959M | 90,06 | 80,40 | no disponible | no disponible |
| mangaOCR | 111M | 79,08 | 31,71 | no disponible | no disponible |

v2-base es el modelo con mayor exact match en ambos benchmarks con solo 47,2M de parametros, por delante de alternativas de 111M a 959M. La comparativa debe leerse con la cautela del conflicto de interes declarado por el autor en la model card.

## Limitaciones y advertencias

- La entrada debe ser un recorte de un unico bocadillo de texto; no esta disenado para procesar paginas completas de manga.
- Solo soporta japones (ja); no reconoce otros idiomas.
- No incorpora decodificador de texto ni capacidades de generacion, razonamiento o tool calling.
- Conflicto de interes: los benchmarks JMangaBench_Read y JMangaBench_Hard y estos modelos comparten autor; las versiones de 2026-12-26 del benchmark se corrigieron en parte segun donde los modelos OCR difieren de las etiquetas, lo que favorece ligeramente a estos modelos.
- El conjunto de desarrollo se uso para detener el entrenamiento y seleccionar checkpoints, por lo que los resultados en esas cajas pueden estar ligeramente sobreestimados.
- No hubo deduplicacion a nivel de pagina en el entrenamiento, por lo que no se excluye un pequeno solapamiento de paginas entre entrenamiento y evaluacion.
- Las puntuaciones de versiones distintas del benchmark no son comparables.
- Riesgo de errores en tipografias muy estilizadas o caracteres de gran tamano: la tasa de error por caracter en Hard es del 2,42 %, superior a la de Read (0,45 %).
- La variante `fast` reduce la precision ligeramente (hasta 0,34 puntos de exact match) a cambio de 1,8-2,6 veces mas velocidad; esta pensada para CPU.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del dataset de entrenamiento (JustANormalTinkerer/animetext-ocr) si se usa en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/anrihaglund/manga-ocr-charspot-v2-base
- Repositorio GitHub: https://github.com/muscgab/manga-ocr-charspot
- Variante v2-small: https://huggingface.co/muscgab/manga-ocr-charspot-v2-small
- Variante v2-tiny: https://huggingface.co/muscgab/manga-ocr-charspot-v2-tiny
- Variante v2-nano: https://huggingface.co/muscgab/manga-ocr-charspot-v2-nano
- Modelo base de la primera serie: https://huggingface.co/muscgab/manga-ocr-charspot-base
- Modelo small de la primera serie: https://huggingface.co/muscgab/manga-ocr-charspot-small
- Modelo nano de la primera serie: https://huggingface.co/muscgab/manga-ocr-charspot-nano
- Documentacion de la primera serie: https://github.com/muscgab/manga-ocr-charspot/blob/main/FIRST_SERIES.md
- Benchmark JMangaBench_Read: https://github.com/muscgab/JMangaBench_Read
- Benchmark JMangaBench_Hard: https://github.com/muscgab/JMangaBench_Hard
- Dataset: JustANormalTinkerer/animetext-ocr (referenciado en la model card)
