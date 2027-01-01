# cstr/heocr-pointed-v2.0-GGUF

## Resumen

`cstr/heocr-pointed-v2.0-GGUF` es una redistribución en formato GGUF del modelo de reconocimiento óptico de caracteres (OCR) `HeOCR/heocr-reader-pointed` (v2.0), desarrollado por HeOCR y portado por el usuario cstr para el motor `heocr_crnn` de CrispEmbed (id 32, invocable con `--ocr-engine heocr-crnn` o `CRISPEMBED_HEOCR_CRNN_OCR=1`). El modelo está especializado en lectura de texto hebreo puntiagudo (con nikud y, opcionalmente, cantilación) a partir de imágenes en escala de grises de 48 píxeles de altura, y resuelve el problema de reconocer líneas de texto hebreo con marcas diacríticas en aplicaciones de digitalización documental, transcripción de fuentes y procesamiento de corpus lingüísticos.

Su relevancia radica en que ofrece una alternativa ligera y cuantizable (unos 15,3 millones de parámetros de pesos completos según los metadatos del Hub) con licencia Apache-2.0, ejecutable en CPU, que mantiene paridad funcional con el artefacto ONNX original. El modelo se apoya en una arquitectura CRNN con cabezas CTC de 162 clases y soporta tres convenciones de puntuación (moderna, bíblica y litúrgica) mediante una entrada `convention` y dos etapas de corrección posteriores a la cabeza.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (`heocr.crnn.line.v1`): 6 conv convolucionales 3x3, 8 capas transformer (384d, FFN 1536, 8 cabezas, head_dim 48), cabeza CTC de 162 clases |
| Parámetros totales | 15.277.090 (metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 48 px de altura; anchura variable redondeada a múltiplos de 4, entre 4 y 2048 px) |
| Tipos de cuantización | F16 (referencia) y Q8_0 (conservadora); el barrido del autor también evaluó Q6_K, Q5_K, Q4_K, Q4_0 e IQ4_NL |
| Idiomas soportados | hebreo (`he`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`heocr-pointed-v2.0-f16.gguf`, `heocr-pointed-v2.0-q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo implementa la arquitectura `heocr.crnn.line.v1`, un CRNN orientado a líneas de texto que recibe una imagen en escala de grises de 48 píxeles de alto (normalizada como `1 - pixel/255`), aplica seis convoluciones 3x3 hasta 384 dimensiones, introduce ocho capas transformer con FFN de 1536, 8 cabezas y `head_dim` 48, y culmina en una cabeza CTC que emite logits directos sobre 162 clases (con la clase 0 reservada para el token en blanco). El preprocesado consiste en un redimensionado con Pillow a `(clamp(ceil(w*48/h) redondeado hacia arriba a múltiplos de 4, 4, 2048), 48)` usando filtro lanczos.

En la decodificación se emplea CTC greedy con confianza softmax sobre los frames no en blanco, un umbral `min_confidence` de 0,8 y una serie de limpiezas posteriores propias del proyecto (redondeo de letras, samekh, bidireccionalidad y orden canónico de marcas). La versión pointed v2.0 añade una entrada `convention` (0 moderno, 1 bíblico, 2 litúrgico) y dos etapas de corrección tras la cabeza almacenadas en los metadatos del GGUF; un enrutador visual de cantilación selecciona la convención salvo que se fije manualmente. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. El autor referencia un panel acotado de 100 líneas (HeOCR/pointed-synthetic-train, licencia CC0-1.0) con CER normalizado micro 0,0002 y macro 0,0002, CER bruto micro 0,0025 y WER normalizado micro 0,0010, con una latencia media de 1475 ms/línea en CPU.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) en texto hebreo puntiagudo, incluyendo nikud y marcas de cantilación.
- Clasificación de tres convenciones de puntuación: moderna, bíblica y litúrgica, seleccionables manualmente o de forma automática mediante el enrutador visual de cantilación.
- Decodificación CTC greedy con umbral de confianza configurable (`min_confidence` 0,8) y correcciones posteriores de normalización.
- Procesado línea a línea con anchuras variables limitadas a 2048 px tras el redimensionado a 48 px de altura.
- Ejecución en CPU con paridad de etapas verificada frente a ONNX Runtime (76 etapas sin fallos en F32 y F16).
- Cuantización a Q8_0 conservando el texto decodificado en las 6 líneas de prueba del barrido, con 0/953 cambios de argmax por frame y coseno global mínimo de logits de 0,9999952.
- No dispone de capacidades de tool calling, agentes, visión general, razonamiento multi-paso, generación de código ni multilingüismo fuera del hebreo.

## Casos de uso

- Digitalización de fuentes hebreas puntiagudas: el modelo lee líneas con nikud y cantilación, lo que lo hace adecuado para proyectos de transcripción de textos bíblicos y litúrgicos que requieren preservar las marcas diacríticas.
- Procesamiento de corpus lingüísticos: al soportar las convenciones moderna, bíblica y litúrgica, permite transcribir colecciones heterogéneas y etiquetar la convención mediante el enrutador visual de cantilación.
- OCR en dispositivos sin GPU: al ejecutarse en CPU con un consumo de cómputo moderado (latencia media de 1475 ms/línea en el panel del autor), es utilizable en servidores pequeños o entornos de I+D sin aceleradores.
- Integración en pipelines CrispEmbed: se invoca de forma nativa con `--ocr-engine heocr-crnn` o `CRISPEMBED_HEOCR_CRNN_OCR=1`, lo que permite incorporarlo directamente a flujos de extracción de texto existentes en el proyecto.
- Archivística y bibliotecas: la licencia Apache-2.0 y la distribución GGUF permiten desplegar el modelo en sistemas de gestión documental interna con requisitos de fiabilidad reproducibles.
- Validación de líneas individuales: el acotado de anchura (4 a 2048 px tras redimensionar a 48 px) y la limpieza posterior de marcas lo hacen apropiado para comprobar transcripciones línea a línea en estudios de calidad.
- Investigación en OCR de lenguas semíticas: la paridad verificada con ONNX Runtime y el barrido de cuantización lo convierten en una referencia ligera para experimentos de comparación de cuantizaciones.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| CER normalizado (micro) | 0,0002 |
| CER normalizado (macro) | 0,0002 |
| CER bruto (micro) | 0,0025 |
| WER normalizado (micro) | 0,0010 |
| Latencia media | 1475 ms/línea (CPU) |
| Panel | 100 líneas (HeOCR/pointed-synthetic-train, CC0-1.0) |

No se han publicado resultados de benchmarks en la información disponible más allá del panel acotado anterior ni comparaciones cuantitativas frente a modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se ejecuta en CPU. A modo orientativo, los pesos en F16 ocupan 32.465.344 bytes (unos 31 MB) y los Q8_0 19.011.648 bytes (unos 18 MB), según los tamaños de fichero publicados.
- GPU recomendadas: no se han publicado recomendaciones; el autor ofrece evidencias solo en CPU.
- ¿Cabe en GPU de consumo?: sí, por tamaño del fichero, aunque no hay datos publicados de despliegue en GPU.
- Opciones de despliegue: CrispEmbed con `--ocr-engine heocr-crnn` o `CRISPEMBED_HEOCR_CRNN_OCR=1`; el autor no documenta soporte para llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: 1475 ms/línea de media en CPU, según el panel de 100 líneas.
- Proceso de cuantización: el autor referencia `build/crispembed-quantize` y `build/test-heocr-crnn-diff` para verificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cstr/heocr-pointed-v2.0-GGUF | 15.277.090 | no disponible | CER norm. 0,0002 en panel de 100 líneas | Apache-2.0 | GGUF en Hub, ejecución en CrispEmbed |
| HeOCR/heocr-reader-pointed (ONNX) | 15.277.090 (compartidos) | no disponible | Referencia, 76 etapas sin fallos en ONNX Runtime | Apache-2.0 | ONNX en Hub |
| Otros modelos OCR de hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en hebreo (`he`) y en la tarea específica de OCR de líneas; no es un modelo de propósito general.
- Sesgos conocidos: no se ha publicado información sobre sesgos en la información disponible.
- Riesgo de alucinación: al ser un modelo OCR con decodificación CTC y umbral `min_confidence` 0,8, pueden existir errores en caracteres ambiguos o imágenes de baja calidad; el autor documenta limpiezas posteriores (round-letter, samekh, bidi), lo que implica que el texto final puede incluir correcciones heurísticas.
- Limitaciones de entrada: la altura está fijada en 48 píxeles y la anchura se acota tras redimensionado a 2048 px; imágenes fuera de ese rango pueden degradar la transcripción.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y preservación del aviso; el autor advierte que las lecturas producidas son responsabilidad del modelo y no de CrispEmbed, y remite a `UPSTREAM.md` para datos de entrenamiento y licencias del modelo base.
- Caveats de producción: la cuantización Q8_0 mantiene el texto decodificado en el barrido de 6 líneas, pero si se requiere identidad exacta por frame el autor recomienda `+head_f32`; el modelo no está pensado para inferencia concurrente de gran volumen sin verificar throughput.
- El repositorio tiene actualmente 0 descargas y 0 likes, por lo que carece de validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/cstr/heocr-pointed-v2.0-GGUF
- Modelo base: https://huggingface.co/HeOCR/heocr-reader-pointed
- Repositorio CrispEmbed: no disponible (referenciado por el autor como origen de `src/heocr_crnn_ocr.cpp`, `models/convert-heocr-crnn-to-gguf.py` y `tests/results/heocr-crnn/20270101/`, sin URL directa en la información)
- Dataset de evaluación: HeOCR/pointed-synthetic-train (CC0-1.0), sin URL directa en la información
- Resultados de búsqueda web: no relevantes (corresponden a siglas ajenas al modelo: CSTR como reactor y como centro de rehabilitación)
