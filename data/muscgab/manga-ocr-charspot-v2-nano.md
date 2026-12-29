# muscgab/manga-ocr-charspot-v2-nano

## Resumen
`manga-ocr-charspot-v2-nano` es un modelo de reconocimiento óptico de caracteres (OCR) especializado en cuadros de texto de manga japonés, desarrollado por el usuario muscgab. Con apenas 1,9 millones de parámetros, es la variante más pequeña de la serie CharSpot v2 y está diseñada para funcionar en CPU. A diferencia de los OCR de tipo encoder-decoder, no utiliza un decodificador de texto: localiza cada carácter del recorte, lo clasifica y predice el orden de lectura, devolviendo además la caja delimitadora y la puntuación de cada carácter.

El modelo resuelve el caso concreto del reconocimiento de texto japonés en viñetas de manga, donde la tipografía es muy variable, el texto puede estar dispuesto en vertical y los caracteres suelen estar muy juntos o deformados. Su relevancia radica en que, pese a su reducido tamaño (1,9 M de parámetros frente a los 959 M de variantes de PaddleOCR-VL con ajuste LoRA para manga), alcanza un 93,09 % de coincidencia exacta en el conjunto de evaluación Read y un 87,14 % en el conjunto Hard, según los benchmarks publicados por el propio autor.

La entrada esperada es un recorte de un único cuadro de texto, no una página completa. La salida puede ser una cadena de texto o una estructura con el texto, la lista de caracteres, sus cajas y sus puntuaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Detector-clasificador de caracteres sin decodificador de texto (no se detalla el backbone) |
| Parámetros totales | 1.917.131 (1,9 M) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión por recorte; la entrada es una imagen) |
| Tipos de cuantización | No disponible (se distribuye en ONNX y safetensors en precisión original) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, 7,8 MB) y PyTorch (`model.safetensors`, 7,7 MB) |

## Arquitectura y entrenamiento
El modelo sigue un enfoque basado en detección y clasificación de caracteres: localiza cada carácter dentro del recorte, lo clasifica en la clase correspondiente del vocabulario (`vocab.json`) y predice el orden de lectura. No hay decodificador de secuencia; la salida final se obtiene concatenando las entradas del vocabulario según `order` y separando los caracteres de sonorización (`゛`, `゜`) que comparten caja con su carácter base. Los detalles concretos del backbone y la configuración de entrenamiento (tasa de aprendizaje, épocas, número de tokens de imagen) no están disponibles en la documentación proporcionada.

En cuanto a los datos de entrenamiento, se cita el conjunto `JustANormalTinkerer/animetext-ocr`. El autor indica que se eliminaron los recortes de entrenamiento de 8 o más caracteres cuyo texto coincidía con una etiqueta del conjunto Read, y que no hubo deduplicación a nivel de página, por lo que no se descarta un pequeño solapamiento de páginas. La selección de checkpoints usó una parte dela dev set (Read v1.2 y una submuestra fija de 500 cajas de Hard), lo que introduce un sesgo ligeramente optimista en esas cajas. No se menciona el uso de RLHF, DPO ni técnicas de aprendizaje por refuerzo. Como innovación destacable, el modelo es un caso claro de diseño miniatura para inferencia en CPU: ONNX Runtime y safetensors comparten interfaz, y se ofrecen umbrales de decodificación en `config.json`.

## Capacidades
- Reconocimiento de texto japonés en recortes de cuadros de texto de manga.
- Detección y clasificación individual de cada carácter (`ids`), con caja delimitadora (`boxes`), puntuación de confianza (`scores`) y orden de lectura (`order`).
- Manejo de texto vertical y horizontal con predicción de orden de lectura.
- Manejo de caracteres combinados: `゛` y `゜` se asocian a su carácter base con la misma caja.
- Entrada de una imagen por recorte, procesable por lotes (`ocr(["a.png", "b.png"])`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de audio.
- Idiomas: únicamente japonés.

## Casos de uso
- Digitalización de mangas para archivo y búsqueda: aplicando el modelo a cada recorte de cuadro, se obtiene texto seleccionable y metadatos de cada carácter que permiten construir un pipeline de indexación y búsqueda semántica sobre cómics japoneses.
- Traducción asistida de manga: el texto extraído en japonés y el orden de lectura puede enviarse a un traductor para generar glosarios o subtítulos; la predicción de orden de lectura evita reconstruir manualmente la dirección del texto vertical.
- Sistemas de lectura accesible: en una aplicación de lectura para personas con discapacidad visual, el modelo procesa recortes de cuadros a baja latencia en CPU (9,2-10 ms por recorte en los equipos probados) para sintetizar voz en japonés.
- Análisis editorial y estudios de corpus: extracción masiva de texto de colecciones de manga para medir frecuencia de kanji, vocabulario o evolución estilística, aprovechando el bajo coste computacional en servidores sin GPU.
- Verificación de calidad en OCR de producción: al devolver `score` por carácter, se pueden marcar automáticamente recortes con confianza baja para revisión humana o para reenviarlos a un modelo de mayor tamaño (v2-base, 47,2 M).
- Integración como preprocesador en pipelines de visión: las cajas y puntuaciones por carácter pueden alimentar sistemas de detección de globos, detección de texto o clasificación de regiones, con un coste de inferencia minimal.
- Protección de contenido y detección de texto incrustado: en aplicaciones que necesitan localizar y leer texto superpuesto en imágenes japonesas, el modelo ofrece texto más cajas con 9-10 ms por recorte.

## Benchmarks y rendimiento

| Modelo | Params | Read EM % ↑ | Read CER % ↓ | Hard EM % ↑ | Hard CER % ↓ |
|---|---:|---:|---:|---:|---:|
| `v2-base` | 47,2 M | 96,69 | 0,45 | 93,77 | 2,42 |
| `v2-small` | 10,3 M | 95,88 | 0,60 | 91,83 | 3,13 |
| `v2-tiny` | 5,3 M | 95,40 | 0,68 | 90,81 | 3,55 |
| **`v2-nano`** | **1,9 M** | **93,09** | **0,99** | **87,14** | **5,28** |
| `base` (primera serie) | 44,2 M | 95,44 | 0,84 | 90,23 | 4,05 |
| `small` (primera serie) | 11,0 M | 93,01 | 1,28 | 75,77 | 10,68 |
| `nano` (primera serie) | 1,7 M | 90,10 | 2,01 | 66,59 | 17,15 |
| ns3-98k | 131 M | 96,58 | 0,65 | 93,16 | 2,78 |
| Hayai v2.7 Supernova (auto) | 158 M | 96,20 | 0,73 | 91,90 | 3,10 |
| manga-ocr-base-CPT-flex | 111 M | 92,21 | 1,44 | 76,45 | 10,39 |
| PaddleOCR-VL-1.6 manga LoRA v6 | 959 M | 90,06 | 1,93 | 80,40 | 8,56 |
| PaddleOCR-VL-1.6 manga LoRA v8_preview | 906 M | — | — | 86,83 | 5,76 |
| PaddleOCR-VL-For-Manga | 959 M | 88,52 | 1,88 | — | — |
| mangaOCR | 111 M | 79,08 | 4,68 | 31,71 | 47,96 |

Los resultados proceden de JMangaBench_Read v1.3.4 (7.745 cajas) y JMangaBench_Hard v1.2 (2.939 cajas), con el script oficial `eval/score.py` (RIN v1.2). EM es la proporción de cajas leídas sin ningún error y CER la tasa de error por carácter. El autor advierte de un conflicto de interés: los benchmarks y los modelos son del mismo autor y las versiones del 26-12-2026 corrigieron y eliminaron algunas cajas elegidas parcialmente según dónde difieren los modelos OCR, lo que favorece ligeramente a estos modelos. En las cajas añadidas en v1.3 (4.638 en total) la EM de `v2-nano` es 93,04 %.

Rendimiento en CPU, media de 100 recortes (72 de Read, 28 de Hard), una imagen a la vez, sin redimensionar, 4 hilos:

| ms por recorte ↓ | M1 Pro | Xeon 6148 |
|---|---:|---:|
| `v2-nano` | 9,2 | 10,0 |

Ambos CPU son más rápidos que una RTX 2080 Ti (12,0 ms). En GPU existe un problema conocido en ONNX Runtime: con cuDNN 9.10 y PyTorch 2.10 la inferencia tarda ~0,4 s cada vez que cambia el tamaño del recorte; con cuDNN 9.1 tarda ~0,03 s. El texto no se ve afectado y `v2-base` no presenta este problema.

## Requisitos de hardware
- VRAM estimada para inferencia: no aplica en CPU; en GPU, el modelo pesa 7,8 MB en ONNX y 7,7 MB en safetensors, por lo que la memoria necesaria es mínima (no se publican cifras de VRAM).
- GPU recomendadas: no hay GPU recomendada; de hecho, el modelo está pensado para CPU y supera a una RTX 2080 Ti en M1 Pro y Xeon 6148. En GPU se ha probado una RTX 4070 con ONNX Runtime y cuDNN 9.10, con la limitación de latencia descrita.
- Cabe en cualquier GPU consumer, pero no es el entorno óptimo; en CPU de portátil o servidor es donde mejor rinde.
- Opciones de despliegue: ONNX Runtime (CPU), PyTorch con safetensors; el paquete `manga-ocr-charspot` (instalable con `pip install "manga-ocr-charspot[cpu] @ git+https://github.com/muscgab/manga-ocr-charspot"`) ofrece CLI (`manga-ocr-charspot --model v2-nano crop.png`) y API Python `MangaOcrCharspot`.
- Latencia: 9,2 ms/recorte en M1 Pro y 10,0 ms/recorte en Xeon Gold 6148, con 4 hilos y sin redimensionar. No se mide throughput por lotes.

## Comparativa con modelos similares

| Modelo | Params | Read EM % | Hard EM % | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `v2-nano` | 1,9 M | 93,09 | 87,14 | Apache 2.0 | Hugging Face + GitHub |
| `nano` (serie 1) | 1,7 M | 90,10 | 66,59 | No indicada | Hugging Face |
| `v2-tiny` | 5,3 M | 95,40 | 90,81 | Apache 2.0 | Hugging Face |
| manga-ocr-base-CPT-flex | 111 M | 92,21 | 76,45 | No indicada | No disponible |
| PaddleOCR-VL-1.6 manga LoRA v6 | 959 M | 90,06 | 80,40 | No indicada | No disponible |
| mangaOCR | 111 M | 79,08 | 31,71 | No indicada | No disponible |

`v2-nano` mejora a la variante `nano` de la primera serie en 2,99 puntos de EM en Read y 20,55 puntos en Hard con solo 0,2 M de parámetros adicionales. Frente al modelo de PaddleOCR-VL-1.6 con LoRA para manga (959 M), gana 3,03 puntos en Read y 6,74 en Hard con unas 500 veces menos parámetros. Su principal desventaja frente a `v2-tiny` es la pérdida de 2,31 puntos en Read y 3,67 en Hard, a cambio de ser unas 3 veces más pequeño y más rápido.

## Limitaciones y advertencias
- Evaluación con conflicto de interés: los benchmarks JMangaBench y los modelos provienen del mismo autor, y los datos se revisaron en parte según dónde difieren los modelos, lo que introduce sesgo favorable a estos pesos.
- Benchmark distinto en cada versión: las puntuaciones de versiones distintas de los benchmarks no son comparables; los resultados de otros modelos proceden de las tablillas públicas de la fecha indicada y los pesos nuevos pueden mejorar esas cifras.
- Datos de entrenamiento con posible solapamiento: se eliminaron recortes de 8 o más caracteres con texto coincidente con etiquetas de Read, pero no hubo deduplicación a nivel de página, por lo que puede existir un pequeño solapamiento entre entrenamiento y test.
- Sesgo de selección de checkpoints: la dev set se usó para detener el entrenamiento y elegir checkpoint, de modo que los resultados sobre esas cajas son ligeramente optimistas; en cajas no usadas para eso (las añadidas en v1.3), la EM es 93,04 %.
- Idioma único: solo japonés. No hay evaluación ni garantía para otros idiomas, incluido el chino.
- Riesgo de alucinación: el modelo de clasificación no generativo no inventa texto libre, pero puede clasificar incorrectamente caracteres ambiguos o devolver códigos de vocabulario erróneos; existe un 1,0 % de CER en Read y un 5,28 % en Hard.
- Entrada limitada: espera un recorte de un solo cuadro de texto con dimensiones múltiples de 16; no realiza detección de cuadros a nivel de página.
- Problema en GPU con ONNX Runtime: con cuDNN 9.10 la inferencia tarda ~0,4 s cuando cambia el tamaño del recorte, lo que puede degradar pipelines con recortes de dimensiones variables; con cuDNN 9.1 el problema no se observa.
- Licencia Apache 2.0: permite uso comercial y modificación, sin restricciones adicionales conocidas, salvo conservar avisos y atribución.
- El modelo card indica que la primera llamada descarga los ficheros y verifica su SHA-256, algo relevante en entornos sin red o con controles de integridad.
- Solo se ha probado la model card de `v2-nano`; no se ha verificado el comportamiento de la serie completa.

## Enlaces
- Hugging Face: https://huggingface.co/muscgab/manga-ocr-charspot-v2-nano
- Variante base: https://huggingface.co/muscgab/manga-ocr-charspot-v2-base
- Variante small: https://huggingface.co/muscgab/manga-ocr-charspot-v2-small
- Variante tiny: https://huggingface.co/muscgab/manga-ocr-charspot-v2-tiny
- Primera serie base: https://huggingface.co/muscgab/manga-ocr-charspot-base
- Primera serie small: https://huggingface.co/muscgab/manga-ocr-charspot-small
- Primera serie nano: https://huggingface.co/muscgab/manga-ocr-charspot-nano
- Repositorio GitHub: https://github.com/muscgab/manga-ocr-charspot
- Benchmark Read: https://github.com/muscgab/JMangaBench_Read
- Benchmark Hard: https://github.com/muscgab/JMangaBench_Hard
- Model card en chino: README_zh.md (referenciado dentro de la model card)
