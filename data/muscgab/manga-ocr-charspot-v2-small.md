# muscgab/manga-ocr-charspot-v2-small

## Resumen

manga-ocr-charspot-v2-small es un modelo de reconocimiento óptico de caracteres (OCR) especializado en bocadillos de texto de manga japonés, desarrollado por muscgab. Con 10,3 millones de parámetros, aborda la detección y clasificación de caracteres individuales dentro de un recorte de bocadillo, prediciendo además el orden de lectura. A diferencia de los modelos OCR secuenciales con decodificador de texto, este enfoque "character spotting" devuelve, para cada carácter, su caja delimitadora y una puntuación de confianza.

El modelo forma parte de la serie v2, que mejora sustancialmente a la primera generación del mismo tamaño: pasa de un 92,37 % de coincidencia exacta en el conjunto Read y un 75,17 % en Hard a un 95,21 % y un 90,97 % respectivamente. Es relevante porque ofrece un rendimiento competitivo con modelos de 47,2 M (v2-base) e incluso con sistemas de 131 M a 158 M parámetros, con un coste computacional muy bajo que permite inferencia en CPU.

Se distribuye en formato ONNX y safetensors bajo licencia Apache 2.0, con soporte para PyTorch (CUDA) y ONNX Runtime (CPU/GPU), lo que facilita su despliegue en pipelines de traducción de manga sin infraestructura GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de detección de caracteres sin decodificador de texto; detalles de la red no especificados) |
| Parámetros totales | 10.324.821 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a texto; entrada es un recorte de un bocadillo) |
| Tipos de cuantización | fp16 (PyTorch CUDA) y ONNX; no se detallan otras cuantizaciones (int8, etc.) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx, model_fast.onnx) y safetensors |

## Arquitectura y entrenamiento

El modelo emplea un enfoque de "character spotting": localiza cada carácter dentro de un recorte de bocadillo, lo clasifica y predice el orden de lectura, devolviendo texto, caja delimitadora y puntuación por carácter. No utiliza decodificador de texto, lo que reduce el tamaño y la latencia frente a arquitecturas encoder-decoder convencionales. Los detalles internos de la red (tipo de backbone, capas, mecanismos de atención) no están disponibles en la información proporcionada.

El entrenamiento se realizó sobre el dataset JustANormalTinkerer/animetext-ocr. Se eliminaron los recortes de entrenamiento de 8 o más caracteres cuyo texto coincidiera con una etiqueta de Read. No hubo deduplicación de imágenes a nivel de página, por lo que no se puede descartar una pequeña superposición de páginas. El conjunto de desarrollo (Read v1.2, 3.142 cajas, y un subconjunto fijo de 500 cajas de Hard) se usó para detener el entrenamiento y seleccionar checkpoints, por lo que los resultados en esas cajas son ligeramente optimistas. No se menciona el uso de RLHF, DPO ni técnicas de alineación por preferencias.

El modelo incluye una variante `fast` que lee primero una imagen reducida y solo procesa la imagen completa cuando no está seguro, lo que acelera la inferencia en CPU entre 1,8 y 2,6 veces manteniendo la coincidencia exacta dentro de 0,34 puntos. En la serie v2 no están disponibles los kernels Triton de la primera serie `base`.

## Capacidades

- Reconocimiento de texto en japonés dentro de recortes de bocadillos de manga.
- Detección y clasificación de cada carácter individual, con caja delimitadora y puntuación de confianza por carácter.
- Predicción del orden de lectura del texto.
- Procesamiento por lotes de imágenes (lista de recortes).
- Inferencia en CPU (ONNX Runtime) y GPU (PyTorch CUDA u ONNX Runtime con CUDAExecutionProvider).
- No dispone de decodificador de texto ni capacidades de generación libre, razonamiento, tool calling, agentes o visión general.

## Casos de uso

- Traducción automática de manga: el modelo extrae el texto de cada bocadillo y devuelve el orden de lectura correcto, que alimenta directamente un pipeline de traducción japonés-español u otros idiomas.
- Digitalización de mangas escaneados: integración en un pipeline OCR que procesa página por página, recortando previamente cada bocadillo y usando este modelo para reconocer el texto con cajas y puntuaciones de confianza.
- Indexación y búsqueda de texto en archivos de manga: permite construir un índice de diálogos para búsqueda por palabras clave en colecciones digitalizadas.
- Accesibilidad: generación de transcripciones de texto para lectores de pantalla o versiones con texto alternativo en publicaciones de manga.
- Control de calidad en editoriales: verificación automática de que la tipografía y la transcripción coinciden en pruebas de imprenta.
- Despliegue en dispositivos con recursos limitados: con 10,3 M de parámetros y tiempos de 11 a 12,5 ms por recorte en CPU (Xeon 6148 con variante fast), es viable en portátiles o servidores sin GPU para procesamiento por lotes.
- Investigación en OCR de japonés: como línea base ligera y reproducible para comparar enfoques de character spotting frente a modelos secuenciales.

## Benchmarks y rendimiento

| Modelo | Params | Read EM % ↑ | Read CER % ↓ | Hard EM % ↑ | Hard CER % ↓ |
|---|---:|---:|---:|---:|---:|
| v2-base | 47,2 M | 95,99 | 0,55 | 92,95 | 2,77 |
| **v2-small** | **10,3 M** | **95,21** | **0,70** | **90,97** | **3,47** |
| v2-tiny | 5,3 M | 94,70 | 0,77 | 90,07 | 3,91 |
| v2-nano | 1,9 M | 92,40 | 1,10 | 86,28 | 5,64 |
| base (primera serie) | 44,2 M | 94,84 | 0,95 | 89,56 | 4,36 |
| small (primera serie) | 11,0 M | 92,37 | 1,37 | 75,17 | 11,01 |
| nano (primera serie) | 1,7 M | 89,40 | 2,14 | 66,04 | 17,47 |
| ns3-98k | 131 M | 95,99 | 0,73 | 92,42 | 3,09 |
| Hayai v2.7 Supernova (auto) | 158 M | 95,63 | 0,81 | 91,28 | 3,34 |
| manga-ocr-base-CPT-flex | 111 M | 91,71 | 1,50 | 75,64 | 10,76 |
| PaddleOCR-VL-1.6 manga LoRA v6 | 959 M | 89,33 | 2,02 | 79,90 | 8,75 |
| PaddleOCR-VL-1.6 manga LoRA v8_preview | 906 M | — | — | 86,21 | 6,03 |
| PaddleOCR-VL-For-Manga | 959 M | 87,91 | 1,99 | — | — |
| mangaOCR | 111 M | 78,52 | 4,81 | 31,41 | 48,16 |

Benchmarks JMangaBench_Read v1.3.3 (7.789 cajas) y JMangaBench_Hard v1.1 (2.980 cajas), evaluación oficial `eval/score.py` (RIN v1.2). EM es el porcentaje de cajas leídas sin ningún error; CER es la tasa de error de caracteres. Las puntuaciones de versiones diferentes del benchmark no son comparables. Advertencia: los benchmarks y estos modelos proceden del mismo autor, por lo que existe conflicto de intereses. En las 4.660 cajas añadidas en v1.3 (no usadas para selección), la EM es: v2-base 96,20, v2-small 95,32, v2-tiny 94,81, v2-nano 92,49.

Rendimiento en velocidad (media de 100 recortes, un recorte a la vez, sin redimensionado, 4 hilos de CPU):

| ms por recorte ↓ | M1 Pro | M1 Pro, fast | Xeon 6148 | Xeon 6148, fast | RTX 2080 Ti, ONNX | RTX 2080 Ti, PyTorch |
|---|---:|---:|---:|---:|---:|---:|
| v2-small | 28,5 | 11,0 | 27,7 | 12,5 | 14,5 | 22,9 |

En RTX 2080 Ti, ONNX Runtime CUDA es entre 1,4 y 2,2 veces más rápido que el backend PyTorch.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente; con 10,3 M de parámetros y pesos en fp16, el modelo ocupa del orden de decenas de MB en GPU, muy inferior a 1 GB.
- GPU recomendadas: RTX 2080 Ti (medido: 14,5 ms por recorte con ONNX CUDA); cualquier GPU NVIDIA con soporte CUDA es suficiente; no se requieren A100 ni H100.
- Cabe en cualquier GPU consumer (incluso integradas) y en CPU: 11 a 28 ms por recorte en Apple M1 Pro y Xeon Gold 6148 según variante.
- Opciones de despliegue: ONNX Runtime (CPU y CUDA), PyTorch (CUDA). La librería oficial `manga-ocr-charspot` se instala vía pip desde el repositorio de GitHub y selecciona automáticamente el backend.
- Latencia y throughput: medidos en la tabla de velocidad anterior; en modo `fast` en CPU se reduce a 11–12,5 ms por recorte. No se proporcionan datos de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Params | Read EM % | Hard EM % | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| manga-ocr-charspot v2-small | 10,3 M | 95,21 | 90,97 | Apache 2.0 | Hugging Face, ONNX y safetensors |
| manga-ocr-charspot v2-base | 47,2 M | 95,99 | 92,95 | Apache 2.0 | Hugging Face |
| ns3-98k | 131 M | 95,99 | 92,42 | no disponible | listado en leaderboard |
| Hayai v2.7 Supernova (auto) | 158 M | 95,63 | 91,28 | no disponible | listado en leaderboard |
| mangaOCR | 111 M | 78,52 | 31,41 | no disponible | listado en leaderboard |

v2-small alcanza un rendimiento cercano a v2-base (0,78 puntos menos en Read, 1,98 puntos menos en Hard) con menos de una cuarta parte de parámetros, y supera a modelos de 131 M a 158 M parámetros como Hayai v2.7 en coincidencia exacta.

## Limitaciones y advertencias

- Entrada restringida a recortes de un solo bocadillo; no procesa páginas completas ni detecta bocadillos automáticamente.
- Solo soporta japonés; no está entrenado para otros idiomas.
- Sin decodificador de texto: no genera texto libre ni corrige errores de forma contextual.
- Sesgos y riesgo de alucinación: no se documentan sesgos específicos, pero como clasificador de caracteres puede producir sustituciones o errores en tipografías inusuales o imágenes de baja calidad.
- Conflicto de intereses declarado: los benchmarks y los modelos proceden del mismo autor.
- Posible solapamiento de páginas en el entrenamiento por falta de deduplicación a nivel de página.
- Resultados en el conjunto de desarrollo ligeramente optimistas por selección de checkpoints.
- La serie v2 carece de los kernels Triton de la primera serie `base`, que sigue siendo más rápida en recortes individuales (3,7 ms).
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos de los datasets de evaluación y de las imágenes procesadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muscgab/manga-ocr-charspot-v2-small
- Repositorio GitHub: https://github.com/muscgab/manga-ocr-charspot
- Versión base v2: https://huggingface.co/muscgab/manga-ocr-charspot-v2-base
- Versión tiny v2: https://huggingface.co/muscgab/manga-ocr-charspot-v2-tiny
- Versión nano v2: https://huggingface.co/muscgab/manga-ocr-charspot-v2-nano
- Benchmark JMangaBench_Read: https://github.com/muscgab/JMangaBench_Read
- Benchmark JMangaBench_Hard: https://github.com/muscgab/JMangaBench_Hard
- Documentación de la primera serie: https://github.com/muscgab/manga-ocr-charspot/blob/main/FIRST_SERIES.md
- Dataset de entrenamiento: https://huggingface.co/datasets/JustANormalTinkerer/animetext-ocr
