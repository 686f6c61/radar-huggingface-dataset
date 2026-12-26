# muscgab/manga-ocr-charspot-v2-nano

## Resumen

`manga-ocr-charspot-v2-nano` es un modelo de reconocimiento optico de caracteres (OCR) especializado en globos y cajas de texto de manga japones. Lo desarrolla el usuario de Hugging Face `muscgab` como parte de la familia `manga-ocr-charspot` (v2), que incluye variantes `nano`, `tiny`, `small` y `base`. El modelo recibe un recorte de una unica caja de texto y devuelve la transcripcion, ademas de la caja delimitadora y una puntuacion de confianza por caracter.

Su relevancia radica en la relacion entre precision y coste computacional: con solo 1,9 millones de parametros, alcanza un 92,40 % de coincidencia exacta (EM) en el benchmark JMangaBench_Read v1.3.3 y un 86,28 % en JMangaBench_Hard v1.1, superando en ambas metricas a PaddleOCR-VL-1.6 con LoRA para manga v6 (959 millones de parametros, 89,33 % / 79,90 %). No emplea decodificador de texto: detecta cada caracter, lo clasifica y predice el orden de lectura, lo que reduce el coste de inferencia y el riesgo de alucinacion textual.

El modelo se distribuye en ONNX (7,8 MB) y safetensors (7,7 MB), con licencia Apache 2.0 y soporte exclusivo para japones. Esta pensado para ejecutarse en CPU o en GPU de gama media con latencias del orden de 9 a 16 ms por recorte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deteccion y clasificacion de caracteres con prediccion de orden de lectura; sin decodificador de texto (arquitectura concreta no disponible) |
| Parametros totales | 1.917.131 (1,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision por recorte, no de secuencia de texto) |
| Tipos de cuantizacion | No disponible (se distribuye en fp32 en ONNX y safetensors; el benchmark de velocidad usa fp16 en PyTorch) |
| Idiomas soportados | Japones (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`) y safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue un enfoque de "charspot": en lugar de un pipeline clasico de deteccion de lineas mas reconocimiento secuencial con decodificador autoregresivo o CTC, localiza cada caracter dentro del recorte, lo clasifica y estima el orden de lectura. La salida es estructurada: texto completo, y por cada caracter su caja (`box`) y su puntuacion (`score`). Esta ausencia de decodificador de texto implica que el modelo no genera caracteres que no haya detectado previamente, lo que limita la alucinacion tipica de los modelos generativos aplicados a OCR.

Los datos de entrenamiento provienen del dataset `JustANormalTinkerer/animetext-ocr`. Segun la model card, se eliminaron los recortes de 8 o mas caracteres cuyo texto coincidia con una etiqueta de JMangaBench_Read para evitar fuga de datos; no se realizo deduplicacion a nivel de pagina, por lo que no se descarta una pequena superposicion. No se detalla el numero total de tokens ni si hubo fases de RLHF o DPO (no aplicables en un modelo de OCR de este tipo). El conjunto de desarrollo fueron Read v1.2 (3.142 cajas) y un subconjunto fijo de 500 cajas de Hard, usados para parar el entrenamiento y seleccionar checkpoints.

## Capacidades

- OCR de japones sobre recortes de una unica caja de texto de manga (no sobre paginas completas).
- Deteccion de cada caracter con caja delimitadora y puntuacion de confianza.
- Prediccion del orden de lectura de los caracteres dentro de la caja.
- Salida en texto plano (`ocr(ruta)`) o estructurada con caracteres, cajas y scores (`ocr.read(ruta)`).
- Procesamiento por lotes de imagenes (`ocr(["a.png", "b.png"])`).
- Ejecucion en CPU mediante ONNX Runtime y en GPU NVIDIA mediante PyTorch o ONNX Runtime con `CUDAExecutionProvider`.
- No dispone de tool calling, modo de razonamiento, capacidades multimodales de audio o vision general, ni soporte multilingue fuera del japones.

## Casos de uso

- Digitalizacion de manga para traduccion automatica: el modelo transcribe cada globo de texto a japones con cajas por caracter, lo que permite alimentar pipelines de traduccion (por ejemplo, con un modelo de traduccion ja-es) manteniendo la correspondencia espacial entre texto y bocadillo.
- Indexacion y busqueda de texto en archivos de manga escaneados: al procesar pagina por pagina los recortes de globos, se puede construir un indice de texto buscable para bibliotecas digitales o catalogos editoriales.
- Control de calidad en editoriales: comparar la transcripcion OCR con el guion original para detectar erratas o caracteres mal renderizados en pruebas de imprenta, usando la puntuacion por caracter para priorizar revisiones.
- Asistencia a traductores humanos: la salida estructurada con cajas y orden de lectura permite mostrar al traductor el texto ya segmentado y ordenado, reduciendo el trabajo manual de localizacion de caracteres.
- Extraccion de texto en aplicaciones moviles o de escritorio sin GPU: con 7,8 MB en ONNX y unos 10 ms por recorte en CPU (Xeon Gold 6148), cabe en dispositivos con recursos limitados para escanear manga con la camara.
- Generacion de subtitulos o audiolibros de manga: combinando la transcripcion con un TTS japones, se pueden producir versiones habladas de capitulos completos a partir de los recortes de cada globo.
- Investigacion en OCR de escritura japonesa: el modelo sirve como linea base ligera (1,9 M de parametros) para comparar tecnicas de deteccion de caracteres frente a modelos de cientos de millones de parametros.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre JMangaBench_Read v1.3.3 (7.789 cajas) y JMangaBench_Hard v1.1 (2.980 cajas), con `eval/score.py` (RIN v1.2). EM = porcentaje de cajas leidas sin ningun error; CER = tasa de error por caracter.

| Modelo | Parametros | Read EM % ↑ | Read CER % ↓ | Hard EM % ↑ | Hard CER % ↓ |
|---|---:|---:|---:|---:|---:|
| `v2-base` | 47,2 M | 95,99 | 0,55 | 92,95 | 2,77 |
| `v2-small` | 10,3 M | 95,21 | 0,70 | 90,97 | 3,47 |
| `v2-tiny` | 5,3 M | 94,70 | 0,77 | 90,07 | 3,91 |
| **`v2-nano`** | **1,9 M** | **92,40** | **1,10** | **86,28** | **5,64** |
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

Notas de la model card: ambos benchmarks y los modelos v2 son del mismo autor (conflicto de interes declarado); los resultados de otros modelos proceden de los leaderboards publicos. Sobre las 4.660 cajas anadidas en Read v1.3 (no usadas para seleccion de checkpoint), `v2-nano` obtiene 92,49 % EM.

Velocidad (media de 100 recortes, uno a uno, sin redimensionado, 4 hilos de CPU):

| ms por recorte ↓ | M1 Pro | Xeon 6148 | RTX 2080 Ti, ONNX | RTX 2080 Ti, PyTorch |
|---|---:|---:|---:|---:|
| `v2-nano` | 9,2 | 10,0 | 12,0 | 16,3 |

En RTX 2080 Ti, ONNX Runtime CUDA es entre 1,4 y 2,2 veces mas rapido que el backend PyTorch. La primera serie `base` sigue siendo mas rapida en recortes individuales (3,7 ms) porque v2 aun no incluye sus kernels Triton.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los pesos ocupan 7,8 MB en ONNX y 7,7 MB en safetensors, por lo que la memoria necesaria la determina el tamano del lote y de la imagen de entrada.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; el benchmark oficial usa una RTX 2080 Ti. No se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en cualquier GPU NVIDIA con soporte CUDA (incluidas GTX y RTX de gama media y baja). Tambien funciona en CPU sin GPU.
- Opciones de despliegue: ONNX Runtime (CPU y CUDA), PyTorch con CUDA, y el paquete `manga-ocr-charspot` (CLI y API Python). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 9,2 ms por recorte en M1 Pro (ONNX Runtime), 10,0 ms en Xeon Gold 6148 (ONNX Runtime), 12,0 ms en RTX 2080 Ti (ONNX Runtime CUDA) y 16,3 ms en RTX 2080 Ti (PyTorch fp16). Medido con 100 recortes, de uno en uno, sin redimensionado y con 4 hilos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Read EM % | Hard EM % | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `manga-ocr-charspot-v2-nano` | 1,9 M | 92,40 | 86,28 | Apache 2.0 | Hugging Face (ONNX y safetensors) |
| `manga-ocr-charspot-v2-tiny` | 5,3 M | 94,70 | 90,07 | Apache 2.0 | Hugging Face |
| `manga-ocr-charspot-v2-small` | 10,3 M | 95,21 | 90,97 | Apache 2.0 | Hugging Face |
| `manga-ocr-charspot-v2-base` | 47,2 M | 95,99 | 92,95 | Apache 2.0 | Hugging Face |
| PaddleOCR-VL-1.6 manga LoRA v6 | 959 M | 89,33 | 79,90 | No disponible | No disponible |
| mangaOCR | 111 M | 78,52 | 31,41 | No disponible | No disponible |

La comparativa se limita a los datos de los benchmarks JMangaBench publicados en la model card; no se dispone de informacion sobre licencias ni contexto de los modelos de terceros.

## Limitaciones y advertencias

- Entrada restringida a un recorte de una sola caja de texto; no procesa paginas completas ni realiza deteccion de globos.
- Solo soporta japones; no hay capacidad multilingue.
- Precision inferior a las variantes mayores de la misma familia: 92,40 % frente a 95,99 % de `v2-base` en Read y 86,28 % frente a 92,95 % en Hard.
- Conflictos de interes: los benchmarks JMangaBench y los modelos v2 son del mismo autor, por lo que los resultados deben interpretarse con cautela.
- Los resultados en el conjunto de desarrollo (Read v1.2 y 500 cajas de Hard) son ligeramente optimistas porque se usaron para parar el entrenamiento y elegir checkpoints.
- No se realizo deduplicacion a nivel de pagina en los datos de entrenamiento, por lo que no se descarta una pequena superposicion con los benchmarks.
- Riesgo de alucinacion reducido por la ausencia de decodificador de texto, pero el modelo puede omitir caracteres o clasificarlos mal en recortes dificiles (CER de 5,64 % en Hard).
- No se publican datos sobre sesgos, robustez frente a ruido, resolucion minima de imagen ni comportamiento con tipografias no vistas.
- No se mencionan restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0.
- No dispone de kernels Triton en la serie v2, por lo que la latencia en recortes individuales es mayor que la de la primera serie `base`.
- La interfaz de los archivos ONNX exige entrada `img [1, 3, H, W]` en float32 RGB normalizada en el rango 0-1 (la model card se corta en ese punto).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muscgab/manga-ocr-charspot-v2-nano
- Repositorio GitHub: https://github.com/muscgab/manga-ocr-charspot
- Variante `v2-base`: https://huggingface.co/muscgab/manga-ocr-charspot-v2-base
- Variante `v2-small`: https://huggingface.co/muscgab/manga-ocr-charspot-v2-small
- Variante `v2-tiny`: https://huggingface.co/muscgab/manga-ocr-charspot-v2-tiny
- Primera serie `base`: https://huggingface.co/muscgab/manga-ocr-charspot-base
- Primera serie `small`: https://huggingface.co/muscgab/manga-ocr-charspot-small
- Primera serie `nano`: https://huggingface.co/muscgab/manga-ocr-charspot-nano
- Documentacion de la primera serie: https://github.com/muscgab/manga-ocr-charspot/blob/main/FIRST_SERIES.md
- Benchmark JMangaBench_Read: https://github.com/muscgab/JMangaBench_Read
- Benchmark JMangaBench_Hard: https://github.com/muscgab/JMangaBench_Hard
- Dataset de entrenamiento: https://huggingface.co/datasets/JustANormalTinkerer/animetext-ocr
