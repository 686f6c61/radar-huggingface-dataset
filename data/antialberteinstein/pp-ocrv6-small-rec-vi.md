# antialberteinstein/PP-OCRv6-small-rec-vi

## Resumen

PP-OCRv6-small-rec-vi es un modelo de reconocimiento de texto (OCR) para líneas de texto en imágenes, derivado de `PaddlePaddle/PP-OCRv6_small_rec` y ajustado (fine-tuning) por el usuario antialberteinstein para leer vietnamita manteniendo chino, inglés y japonés. Se distribuye en formato ONNX FP32 (opset 11) con la lista de caracteres embebida en los metadatos `character`, listo para su uso con RapidOCR u ONNX Runtime. La entrada son recortes de líneas de texto de 48 píxeles de alto y ancho dinámico.

El problema que resuelve es concreto: el diccionario del modelo base (18.708 caracteres) carecía de 88 de las 146 letras del vietnamita (ạ, ả, ấ, ự, etc.), por lo que el 27 % de las palabras vietnamitas de su benchmark no podían leerse. La solución pasa por ampliar el diccionario a 18.796 caracteres y ajustar con 25.745 palabras vietnamitas (split de entrenamiento de VinText) mezcladas con datos de repetición en chino, japonés e inglés.

Es relevante ahora porque demuestra una técnica de extensión de vocabulario en modelos OCR pequeños que preserva el rendimiento multilingüe, aunque con una advertencia importante: el modelo está entrenado con recortes de palabra individual, no con líneas completas, y pierde espacios y puntuación en frases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor de texto PaddleOCR PP-OCRv6 small (red neuronal de reconocimiento de líneas; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a texto; entrada de 48 px de alto y ancho dinámico) |
| Tipos de cuantizacion | FP32 (ONNX opset 11); resultados publicados con cuantización dinámica INT8 solo en MatMul |
| Idiomas soportados | vietnamita (vi), chino (zh), inglés (en), japonés (ja) |
| Licencia | Apache-2.0 (los pesos); los datos de entrenamiento tienen sus propios términos |
| Formato de pesos | ONNX (FP32, opset 11) con lista de caracteres en metadatos `character` |

## Arquitectura y entrenamiento

El modelo parte de `PaddlePaddle/PP-OCRv6_small_rec`, un reconocedor de líneas de texto de PaddleOCR. La innovación principal es la extensión del diccionario: de 18.708 a 18.796 caracteres (`dict.txt`), añadiendo las 88 letras vietnamitas ausentes. Los pesos de salida originales se conservan intactos y cada letra nueva se inicializa a partir de su letra base (por ejemplo, ặ desde ă), de modo que antes del entrenamiento el modelo extendido se comporta exactamente igual que el original.

El ajuste fino se realizó durante 20 épocas sobre 25.745 palabras vietnamitas (split de entrenamiento de VinText), mezcladas con datos de repetición para preservar los otros idiomas: 12.000 en chino, 12.000 en japonés y 2.221 en inglés. Se usó una tasa de aprendizaje de 3e-5 con decaimiento coseno y 1 época de warm-up, en 2 GPU T4. El mejor checkpoint fue la época 11. La entrada son recortes de palabra individual de 48 px de alto con ancho dinámico.

## Capacidades

- Reconocimiento de texto en imágenes (OCR) sobre recortes de palabra individual, en vietnamita, chino, inglés y japonés.
- Extensión de vocabulario para cubrir el alfabeto vietnamita completo con diacríticos.
- Inferencia ligera en ONNX Runtime y RapidOCR, sin dependencias de framework pesado.
- Capacidad multilingüe preservada mediante datos de repetición en chino, japonés e inglés.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades distintas de imagen a texto.
- No está entrenado para líneas de texto completas: pierde espacios y puntuación en frases.

## Casos de uso

- Digitalización de documentos vietnamitas escaneados: el modelo lee recortes de palabra con diacríticos correctos (mejora de exact-match de 0,448 a 0,828 en el conjunto held-out vietnamita), adecuado para pipelines de OCR que segmentan primero en palabras.
- Indexación de carteles y rótulos callejeros en vietnamita: con un 0,828 de exact-match en palabras held-out, es útil para proyectos de extracción de texto en escenas urbanas donde el texto aparece aislado o segmentado.
- Procesamiento multilingüe de formularios: al mantener chino (0,708), inglés (0,938) y japonés (0,740) en held-out, puede integrarse en sistemas que reciben documentos de varios idiomas asiáticos.
- Prototipado rápido con RapidOCR: al ser un ONNX FP32 con metadatos de caracteres embebidos, se despliega directamente en ONNX Runtime sin conversiones adicionales.
- Sistemas embebidos o de bajo consumo: el tamaño small de PP-OCRv6 y el formato ONNX permiten inferencia en CPU para aplicaciones de escaneo móvil.
- Investigación en extensión de vocabulario OCR: sirve como referencia reproducible de cómo añadir un alfabeto nuevo a un reconocedor existente sin degradar los idiomas originales.

## Benchmarks y rendimiento

Exact-match accuracy con cuantización INT8 (cuantización dinámica solo en MatMul, tal como se despliega):

| Conjunto de prueba | Vietnamita | Chino | Inglés | Japonés |
|---|---|---|---|---|
| Benchmark, 100 muestras, base | 0,40 | 0,80 | 0,97 | 0,60 |
| Benchmark, 100 muestras, este modelo | 0,65 | 0,80 | 0,95 | 0,73 |
| Held-out, 500 por idioma, base | 0,448 | 0,724 | 0,974 | 0,646 |
| Held-out, 500 por idioma, este modelo | 0,828 | 0,708 | 0,938 | 0,740 |

Benchmark: VinText test split, IIIT5K test, Baidu Chinese street text, JaWildText (semilla 7749). Conjuntos held-out: VinText unseen-test split y filas de los otros datasets no usadas en entrenamiento ni benchmark. Regresión conocida: el inglés baja 0,02 en el benchmark y 0,036 en held-out; algunas palabras inglesas adquieren marcas vietnamitas (NAG → "NẠG"). En líneas completas se pierden espacios y puntuación, con tasas de error de caracteres peores que el modelo base en todos los idiomas (inglés 0,000 → 0,162; chino 0,000 → 0,078; japonés 0,000 → 0,019; vietnamita 0,124 → 0,141).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo es de tamaño small y se ejecuta en CPU con ONNX Runtime.
- GPU recomendadas: no especificadas; el entrenamiento se realizó en 2 × T4, lo que indica que la inferencia cabe en GPU de gama media o consumer.
- Cabe en GPU consumer: sí, por el tamaño small del modelo base y el formato ONNX; no se detallan modelos concretos.
- Opciones de despliegue: ONNX Runtime y RapidOCR (soportados explícitamente); otras opciones no disponibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-OCRv6-small-rec-vi (este) | no disponible | no aplica (imagen a texto) | Exact-match held-out: vi 0,828, zh 0,708, en 0,938, ja 0,740 | Apache-2.0 (pesos) | Hugging Face, ONNX |
| PaddlePaddle/PP-OCRv6_small_rec (base) | no disponible | no aplica | Exact-match held-out: vi 0,448, zh 0,724, en 0,974, ja 0,646 | Apache-2.0 | Hugging Face, PaddleOCR |
| Otros modelos OCR de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado solo con recortes de palabra individual: en líneas completas pierde espacios y puntuación (por ejemplo, "Revenue grew by 25% in the third quarter." → "Revenue grew by25%in thethird quarter").
- En líneas renderizadas de frase es peor que el modelo base en todos los idiomas (CER: inglés 0,000 → 0,162; chino 0,000 → 0,078; japonés 0,000 → 0,019; vietnamita 0,124 → 0,141). Usar el modelo base para documentos.
- Regresión en inglés: pierde 0,02 en benchmark y 0,036 en held-out; algunas palabras inglesas adquieren marcas vietnamitas (NAG → "NẠG").
- Los datos de entrenamiento tienen sus propios términos: VinText (VinAI Research) es solo para investigación; los datasets de repetición (chinese-street-text-baidu, IIIT5K_OCR, jawildtext_cropped) deben revisarse antes de uso comercial.
- Licencia Apache-2.0 para los pesos, pero el uso comercial puede verse restringido por los términos de los datos de entrenamiento.
- Riesgo de alucinación en OCR: no disponible como dato medido; el modelo puede confundir caracteres en recortes de baja calidad.
- No se han publicado datos de sesgos ni de latencia/throughput.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; tamaño del repo 0,0 GB.

## Enlaces

- Hugging Face: https://huggingface.co/antialberteinstein/PP-OCRv6-small-rec-vi
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec
- RapidOCR: https://github.com/RapidAI/RapidOCR
- PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Datasets de repetición: `JustANormalTinkerer/chinese-street-text-baidu`, `MiXaiLL76/IIIT5K_OCR`, `nagohachi/jawildtext_cropped` (Hugging Face)
