# muscgab/manga-ocr-charspot-v2-tiny

## Resumen

`manga-ocr-charspot-v2-tiny` es un modelo de reconocimiento óptico de caracteres (OCR) especializado en bocadillos de texto de manga japonés, desarrollado por el usuario de Hugging Face muscgab dentro de la familia `manga-ocr-charspot`. No funciona como un OCR clásico de extremo a extremo con decodificador de texto: recibe un recorte de un único bocadillo, localiza cada carácter, lo clasifica y predice el orden de lectura, devolviendo además la caja delimitadora y una puntuación por carácter. Con 5.305.633 parámetros (unos 5,3 M), está pensado para ejecutarse en CPU y en GPUs modestas.

Su relevancia actual radica en la relación entre precisión y tamaño: según los benchmarks del propio autor, alcanza un 94,70 % de coincidencia exacta (EM) en JMangaBench_Read y un 90,07 % en JMangaBench_Hard, cifras cercanas a las del `base` de la primera serie (44,2 M de parámetros, 94,84 % / 89,56 %) y muy por encima de modelos de 111 M a 959 M como mangaOCR o PaddleOCR-VL. Se distribuye con pesos en ONNX y safetensors, licencia Apache 2.0, y soporta exclusivamente japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector y clasificador de caracteres por caja; sin decodificador de texto, según la model card) |
| Parametros totales | 5.305.633 (según metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la entrada es una imagen de un recorte de bocadillo, no texto) |
| Tipos de cuantizacion | no disponible; se ofrecen variantes `model.onnx` y `model_fast.onnx` con tamaños de 21,5 MB |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, `model_fast.onnx`) y safetensors |

## Arquitectura y entrenamiento

La model card describe un sistema que detecta cada carácter dentro del recorte, lo clasifica y predice el orden de lectura, sin decodificador de texto. Devuelve, por cada recorte, la cadena de texto, la caja delimitadora y una puntuación por carácter. El backend de inferencia puede ser PyTorch (CUDA) u ONNX Runtime (CPU o GPU CUDA), y existe una variante `fast` que primero procesa una imagen reducida y solo recurre a la imagen completa cuando el modelo no está seguro.

El entrenamiento se realizó sobre el dataset `JustANormalTinkerer/animetext-ocr`. Para evitar fugas, se eliminaron los recortes de entrenamiento de 8 o más caracteres cuyo texto coincidía con una etiqueta de JMangaBench_Read; la model card advierte de que no hubo deduplicación de imágenes a nivel de página, por lo que no se puede descartar un pequeño solapamiento. En la evaluación se usaron JMangaBench_Read v1.3.3 (7.789 recortes) y JMangaBench_Hard v1.1 (2.980 recortes), con el script oficial `eval/score.py` (RIN v1.2). El conjunto de desarrollo (Read v1.2 y un subconjunto fijo de 500 recortes de Hard) se utilizó para detener el entrenamiento y elegir checkpoints. No se mencionan detalles sobre RLHF ni DPO.

## Capacidades

- Reconocimiento de texto japonés en bocadillos de manga recortados.
- Localización de cada carácter con caja delimitadora y puntuación de confianza.
- Predicción del orden de lectura de los caracteres.
- Entrada por lotes: `ocr(["a.png", "b.png"])` devuelve una lista de cadenas.
- Modo de lectura detallada (`ocr.read(...)`) con texto, caracteres, cajas y scores.
- Inferencia en CPU (ONNX Runtime) o en GPU NVIDIA (PyTorch o ONNX Runtime con `CUDAExecutionProvider`).
- Variante `fast` para CPU, con una aceleración de 1,8 a 2,6 veces y una caída de EM de hasta 0,34 puntos.
- No incluye detección de página completa: la entrada debe ser un recorte de un único bocadillo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otras modalidades.

## Casos de uso

- Reconocimiento de texto en digitalización de páginas de manga: tras un paso previo de detección de bocadillos, cada recorte se pasa al modelo para obtener el texto en orden de lectura, dado que su precisión en JMangaBench_Read (94,70 % EM) es equivalente a la de modelos hasta ocho veces mayores.
- Traducción automática de manga: extraer el texto japonés por bocadillo con coordenadas para reinyectarlo alineado en la imagen traducida; las cajas y scores permiten filtrar caracteres de baja confianza antes de traducir.
- Indexación y búsqueda en catálogos de manga: procesar lotes de recortes en CPU (unos 9,4 a 17,3 ms por recorte en procesadores Xeon Gold 6148 y M1 Pro) para construir un índice de texto consultable sin GPU.
- Extracción de datos para investigación lingüística o de corpus: recopilar corpus japonés con puntuación por carácter y cajas, útil para medir la calidad de la transcripción y depurar manualmente los casos difíciles.
- Aplicaciones móviles o de escritorio offline: el tamaño del repositorio (0,1 GB) y los 5,3 M de parámetros permiten integrar OCR de manga en dispositivos con hardware modesto usando ONNX Runtime; la variante `fast` baja a 7,4 ms por recorte en M1 Pro.
- Herramientas de lectura asistida para usuarios con discapacidad visual: sobre un flujo de captura de páginas, transcribir bocadillos y leer el texto en voz alta con puntuaciones de confianza para avisar de posibles errores.
- Detección de texto de baja calidad o letras estilizadas: el benchmark JMangaBench_Hard mide 90,07 % EM y 3,91 % CER, útil para estimar qué tan bien se transcribirán recortes con tipografías o fondos complicados.

## Benchmarks y rendimiento

Resultados de la model card, extraídos de JMangaBench_Read v1.3.3 (7.789 recortes) y JMangaBench_Hard v1.1 (2.980 recortes). El autor advierte de un conflicto de interés: los benchmarks y los modelos provienen del mismo autor; las cifras de otros modelos proceden de sus leaderboards públicos.

| Modelo | Params | Read EM % ↑ | Read CER % ↓ | Hard EM % ↑ | Hard CER % ↓ |
|---|---:|---:|---:|---:|---:|
| `v2-base` | 47,2 M | 95,99 | 0,55 | 92,95 | 2,77 |
| `v2-small` | 10,3 M | 95,21 | 0,70 | 90,97 | 3,47 |
| **`v2-tiny`** | **5,3 M** | **94,70** | **0,77** | **90,07** | **3,91** |
| `v2-nano` | 1,9 M | 92,40 | 1,10 | 86,28 | 5,64 |
| `base` (primera serie) | 44,2 M | 94,84 | 0,95 | 89,56 | 4,36 |
| `small` (primera serie) | 11,0 M | 92,37 | 1,37 | 75,17 | 11,01 |
| `nano` (primera serie) | 1,7 M | 89,40 | 2,14 | 66,04 | 17,47 |
| ns3-98k | 131 M | 95,99 | 0,73 | 92,42 | 3,09 |
| Hayai v2.7 Supernova (auto) | 158 M | 95,63 | 0,81 | 91,28 | 3,34 |
| manga-ocr-base-CPT-flex | 111 M | 91,71 | 1,50 | 75,64 | 10,76 |
| PaddleOCR-VL-1.6 manga LoRA v6 | 959 M | 89,33 | 2,02 | 79,90 | 8,75 |
| PaddleOCR-VL-1.6 manga LoRA v8_preview | 906 M | — | — | 86,21 | 6,03 |
| PaddleOCR-VL-For-Manga | 959 M | 87,91 | 1,99 | — | — |
| mangaOCR | 111 M | 78,52 | 4,81 | 31,41 | 48,16 |

El autor indica además que en los 4.660 recortes añadidos en la versión v1.3 de Read (no usados para seleccionar checkpoints) la EM de `v2-tiny` es 94,81 %.

Respecto a velocidad, en la model card se publica el siguiente cuadro (media de 100 recortes, sin redimensionado, 4 hilos de CPU, un recorte a la vez):

| ms por recorte ↓ | M1 Pro | M1 Pro, fast | Xeon 6148 | Xeon 6148, fast | RTX 2080 Ti, ONNX | RTX 2080 Ti, PyTorch |
|---|---:|---:|---:|---:|---:|---:|
| `v2-tiny` | 16,3 | 7,4 | 17,3 | 9,4 | 13,4 | 19,3 |

## Requisitos de hardware

- VRAM estimada: el tamaño de los pesos ONNX rondan los 21,5 MB, por lo que cabe con holgura en cualquier GPU comercial y en memoria de CPU; no se detalla un consumo exacto de VRAM en la model card.
- GPU recomendadas: con los datos disponibles hay tiempos medidos en una RTX 2080 Ti (13,4 ms por recorte con ONNX Runtime CUDA, 19,3 ms con PyTorch fp16, un recorte a la vez).
- Cabe en GPU de consumo y en CPU: los tiempos en M1 Pro (16,3 ms, o 7,4 ms en modo `fast`) y Xeon Gold 6148 (17,3 ms, o 9,4 ms en modo `fast`) muestran que funciona sin GPU dedicada.
- Opciones de despliegue: PyTorch con CUDA; ONNX Runtime en CPU; ONNX Runtime con GPU (`onnxruntime-gpu` y `CUDAExecutionProvider`). Se instala con `pip install "manga-ocr-charspot[cpu] @ git+https://github.com/muscgab/manga-ocr-charspot"` y se lanza con `manga-ocr-charspot --model v2-tiny crop.png`.
- Throughput: la model card solo publica milisegundos por recorte, procesando un recorte a la vez; no hay cifras de lotes ni de rendimiento agregado.
- Nota sobre backend: en RTX 2080 Ti, ONNX Runtime CUDA es entre 1,4 y 2,2 veces más rápido que el backend PyTorch. La primera serie `base` todavía es más rápida en recortes individuales (3,7 ms con los kernels Triton que v2 aún no incluye).
- La variante `fast` está pensada para CPU; se recomienda el archivo por defecto en GPU.

## Comparativa con modelos similares

| Modelo | Params | Read EM % | Hard EM % | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `manga-ocr-charspot-v2-tiny` | 5,3 M | 94,70 | 90,07 | Apache 2.0 | Hub: `muscgab/manga-ocr-charspot-v2-tiny` |
| `manga-ocr-charspot` base (primera serie) | 44,2 M | 94,84 | 89,56 | no disponible en la información | Hub: `muscgab/manga-ocr-charspot-base` |
| `manga-ocr-charspot-v2-small` | 10,3 M | 95,21 | 90,97 | no disponible en la información | Hub: `muscgab/manga-ocr-charspot-v2-small` |
| Hayai v2.7 Supernova (auto) | 158 M | 95,63 | 91,28 | no disponible en la información | leaderboard; pesos actuales de 2026-11-22 |
| mangaOCR | 111 M | 78,52 | 31,41 | no disponible en la información | leaderboard |
| PaddleOCR-VL-1.6 manga LoRA v6 | 959 M | 89,33 | 79,90 | no disponible en la información | leaderboard |

Mismo tamaño o misma tarea: el `v2-tiny` ofrece una precisión en Read prácticamente igual a la del `base` de la primera serie con un tamaño ocho veces menor, y supera en Hard (90,07 % frente a 89,56 %) a ese modelo 8 veces mayor. Las licencias y condiciones de uso de los modelos comparados no aparecen en la información proporcionada.

## Limitaciones y advertencias

- La entrada debe ser un recorte de un único bocadillo; el modelo no detecta páginas ni bocadillos por sí mismo.
- Solo soporta japonés; no se documentan otros idiomas.
- La arquitectura exacta y la longitud de contexto no están disponibles en la información proporcionada.
- Conflicto de interés: los benchmarks JMangaBench_Read y JMangaBench_Hard y los modelos `manga-ocr-charspot` tienen el mismo autor; las cifras de otros modelos se tomaron de leaderboards públicos y pueden no reflejar sus pesos más recientes (la model card indica que Hayai v2.7 se re-midió con `max_patches="auto"` y fp16, y que "—" significa no medido).
- Optimismo en las cifras: parte del conjunto de validación (Read v1.2 y un subconjunto fijo de 500 recortes de Hard) se usó para detener el entrenamiento y elegir checkpoints, por lo que los resultados en esos recortes están ligeramente sesgados al alza.
- Posible solapamiento de datos: no hubo deduplicación de imágenes a nivel de página, por lo que no se puede excluir un pequeño solapamiento entre entrenamiento y evaluación.
- Rendimiento comparativo: en recortes individuales en RTX 2080 Ti, la primera serie `base` sigue siendo más rápida (3,7 ms frente a los 13,4 ms de v2-tiny con ONNX Runtime CUDA) porque v2 aún no tiene los kernels Triton de la primera serie.
- Sesgos y alucinaciones: no se documentan sesgos específicos; como todo clasificador de caracteres, puede producir errores en recortes difíciles (3,91 % CER en Hard), por lo que se recomienda usar las puntuaciones por carácter para revisiones.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia.
- Modelo muy reciente con muy poca tracción: 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/muscgab/manga-ocr-charspot-v2-tiny
- GitHub: https://github.com/muscgab/manga-ocr-charspot
- Documentación de la primera serie: https://github.com/muscgab/manga-ocr-charspot/blob/main/FIRST_SERIES.md
- Benchmark Read: https://github.com/muscgab/JMangaBench_Read
- Benchmark Hard: https://github.com/muscgab/JMangaBench_Hard
- Modelo hermano v2-base: https://huggingface.co/muscgab/manga-ocr-charspot-v2-base
- Modelo hermano v2-small: https://huggingface.co/muscgab/manga-ocr-charspot-v2-small
- Modelo hermano v2-nano: https://huggingface.co/muscgab/manga-ocr-charspot-v2-nano
- Modelo primera serie base: https://huggingface.co/muscgab/manga-ocr-charspot-base
- Dataset: `JustANormalTinkerer/animetext-ocr`
