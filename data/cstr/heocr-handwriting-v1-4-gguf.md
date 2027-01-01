# cstr/heocr-handwriting-v1.4-GGUF

## Resumen

HeOCR Hebrew handwriting line reader v1.4 (CrispEmbed GGUF) es una conversión a formato GGUF de `HeOCR/heocr-reader-handwriting` v1.4, un modelo compacto de reconocimiento de escritura manuscrita (HTR) en hebreo sin puntuar a nivel de línea. Lo distribuye el usuario `cstr` en Hugging Face bajo licencia Apache-2.0 y está pensado para integrarse en el runtime CrispEmbed, un motor de inferencia en CPU.

El modelo resuelve la lectura de líneas manuscritas en hebreo no vocalizado: recibe una imagen de línea en escala de grises de 64 px de alto (ancho múltiplo de 4, hasta 2048 px) y produce texto mediante un codificador HTR-VT con cabeza CTC de 55 clases (54 caracteres más blank), con conversión de orden visual a orden lógico para escritura de derecha a izquierda con islas LTR y numéricas.

Su relevancia radica en su tamaño reducido (31,17 millones de parámetros, repositorio de 0,1 GB) y en que permite ejecutar OCR de manuscrito hebreo en CPU sin GPU. La conversión incluye evidencia de paridad numérica frente al ONNX de referencia y dos cuantizaciones publicadas (F16 y Q8_0), aunque no existe todavía una evaluación independiente de calidad (CER) sobre escritura manuscrita real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | HTR-VT (vision transformer para reconocimiento de texto manuscrito) con cabeza CTC |
| Parámetros totales | 31.167.319 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No aplica: entrada de imagen de línea de 64 px de alto y ancho múltiplo de 4 hasta 2048 px |
| Tipos de cuantización | F16 (referencia) y Q8_0; no se publican Q6_K, Q5_K, Q4_K, Q4_0 ni IQ4_NL |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (conversión desde ONNX `heocr-reader-handwriting-v1.4.onnx`) |

## Arquitectura y entrenamiento

El modelo es un lector de líneas HTR-VT con decodificación CTC de 55 clases (54 caracteres más blank). La entrada es una imagen de línea en escala de grises normalizada como `1 - pixel/255`, con 64 px de altura y anchura múltiplo de 4 hasta un máximo de 2048 px. La decodificación del proyecto original utiliza tres escalas de anchura (1.0, 0.9 y 1.1), búsqueda beam top-k 12/8 con un modelo de lenguaje de caracteres de 6-gramas y priors de palabras, además de conversión del orden visual al orden lógico de lectura para RTL con islas LTR y numéricas.

La conversión a GGUF se realizó con el script `models/convert-heocr-to-gguf.py` de CrispEmbed a partir del ONNX de la revisión `59621c84ee0141ff458f4695bf2790ffffbbd8ad` del repositorio `HeOCR/heocr-reader-handwriting`, desnormalizando los pesos int8 dinámicos mediante `(q - zp) * scale` e incrustando en los metadatos GGUF los priors y todos los hiperparámetros de decodificación. La cuantización se realizó con `crispembed-quantize`. En la conversión, las convoluciones permanecen en F16 y `position_embedding`, normas y sesgos en F32; todas las anchuras de fila de matriz están alineadas a 256 para que los k-quants se apliquen sin fallback. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo sin puntuar a nivel de línea (HTR).
- Conversión de orden visual a orden lógico de lectura para hebreo RTL, incluyendo islas LTR y numéricas.
- Decodificación CTC con búsqueda beam, modelo de lenguaje de caracteres de 6-gramas y priors de palabras en el decodificador de referencia.
- Procesado de una línea por imagen; la segmentación y detección de página es una etapa separada.
- Ejecución en CPU a través del runtime CrispEmbed, incluyendo un modo pipeline OCR de página con motor `heocr`.
- No incluye capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni agentes.

## Casos de uso

- Digitalización de archivos manuscritos hebreos: el modelo lee líneas individuales de manuscritos escaneados y devuelve texto en orden lógico, útil para proyectos de preservación documental que requieren transcripción sin puntuación vocálica.
- Procesamiento de documentos históricos en lotes: al ser un modelo de 31,17 millones de parámetros ejecutable en CPU, permite transcribir grandes volúmenes de líneas en servidores sin GPU.
- Integración en pipelines OCR de página completa: el modo `--ocr-pipeline` de CrispEmbed combina la detección de líneas con este lector para reconstruir el texto de una página completa.
- Extracción de texto de formularios y notas manuscritas: la entrada de línea con normalización `1 - pixel/255` y anchura configurable hasta 2048 px permite procesar líneas de distintas longitudes.
- Investigación en HTR hebreo: los archivos GGUF F16 y Q8_0, con paridad verificada frente al ONNX de referencia, sirven como base reproducible para experimentos de cuantización y comparación de motores.
- Despliegue en entornos limitados o sin GPU: el modelo Q8_0 ocupa 41,2 MB y puede ejecutarse en CPU, lo que lo hace adecuado para dispositivos con poca memoria.
- Verificación de paridad en conversiones ONNX a GGUF: el repositorio documenta una comparación paso a paso con 86 etapas y métricas de similitud coseno, útil como referencia metodológica para otras conversiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (como CER en hebreo manuscrito) en la información disponible. Los datos de rendimiento disponibles son de paridad numérica y cuantización:

| Prueba | Resultado |
|---|---|
| Paridad F32 frente a referencia float-MatMul (86 etapas) | Todos los pasos PASS, cos_min = cos_global = 1,0000000; logits 4,39e-5; 0/223 desajustes argmax |
| Paridad F16 frente a referencia float-MatMul | Todos los pasos PASS, logits cos_min 0,9999974; 0/223 desajustes argmax |
| Frente al ONNX int8 dinámico sin modificar | Logits cos_global 0,9999692; 0/223 argmax; 8/9 líneas de estrés idénticas |
| Conjunto de estrés de nueve líneas, F32 | 9/9 texto, 0/2.274 argmax |
| Conjunto de estrés de nueve líneas, F16 | 9/9 texto, 0/2.274 argmax |
| Q8_0 | 8/9 líneas, 2/2.274 argmax, logits cos_global mínimo 0,9999866 |
| Q6_K | 7/9 líneas, 5/2.274 argmax |
| Q5_K | 8/9 líneas, 10/2.274 argmax |
| Q4_K | 6/9 líneas, 14/2.274 argmax |
| Q4_0 | 7/9 líneas, 9/2.274 argmax |
| IQ4_NL | 8/9 líneas, 8/2.274 argmax |
| Q5_0 | 9/9 líneas, 5/2.274 argmax |

## Requisitos de hardware

- El motor CrispEmbed es solo CPU; no se ha ejecutado en WASM ni con procesamiento por lotes de varias líneas.
- F16: archivo de 65.493.472 bytes (aproximadamente 62,5 MiB).
- Q8_0: archivo de 41.203.488 bytes (aproximadamente 39,3 MiB).
- No se han publicado requisitos de VRAM ni de memoria RAM; por el tamaño, la inferencia en CPU es viable en equipos de consumo.
- No se han documentado GPU recomendadas ni soporte de aceleración por GPU.
- No se ha publicado latencia ni throughput; la ejecución puede instrumentarse con la variable de entorno `CRISPEMBED_HEOCR_BENCH=1` para imprimir tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| HeOCR Hebrew handwriting line reader v1.4 (este) | 31,17 M | Imagen de línea de 64 px de alto, hasta 2048 px de ancho | Apache-2.0 | GGUF en Hugging Face (`cstr/heocr-handwriting-v1.4-GGUF`), ONNX en `HeOCR/heocr-reader-handwriting` |
| HeOCR handwriting-mobile v1.0 | No disponible | No disponible | No disponible | Repositorio HeOCR; no verificado en esta conversión |
| HeOCR print v1.1 | No disponible | No disponible | No disponible | Repositorio HeOCR; no verificado en esta conversión |
| HeOCR pointed v2.0 | No disponible | No disponible | No disponible | Repositorio HeOCR; no verificado en esta conversión |

El autor indica que los lectores hermanos de HeOCR (handwriting-mobile v1.0, print v1.1, modern v1.1, pointed v2.0, literature v1.0, `heocr-tess-*`, flatten-uvdoc y modelos de tabla y orden) no fueron comprobados a nivel de grafo y no están cubiertos por este archivo; no se dispone de sus especificaciones para una comparación cuantitativa.

## Limitaciones y advertencias

- No se ha medido un panel independiente de CER en hebreo manuscrito; el fixture y las líneas de estrés son entradas de paridad y cuantización, no una afirmación de calidad.
- Procesa una línea por imagen; la segmentación y detección de página es una etapa separada.
- El conjunto de prueba de nueve líneas es reducido (fixture más 8 líneas renderizadas) y no sustituye a una evaluación sobre datos reales.
- Q8_0 es la única cuantización conservadora publicada; las de 4 bits (Q6_K, Q5_K, Q4_K, Q4_0, IQ4_NL) muestran un peor comportamiento en el conjunto de estrés y no se publican; una versión de 4 bits requeriría su propio panel de CER sobre escritura real.
- El motor CrispEmbed es solo CPU; no se ha probado en WASM ni con lotes de varias líneas.
- No cubre otros lectores HeOCR, ni segmentación de página, tablas o modelos de orden.
- Puede existir riesgo de alucinación en decodificación CTC con beam y modelo de lenguaje de caracteres, pero no se documenta cuantitativamente.
- Solo soporta hebreo; no se documenta soporte multilenguaje.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de los términos de la licencia; no se documentan otras restricciones.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/cstr/heocr-handwriting-v1.4-GGUF
- Modelo original ONNX: https://huggingface.co/HeOCR/heocr-reader-handwriting
- Repositorio del decodificador de referencia (revisión `8d6506deb41b02eb56af92aacc04aeaf7276659d`): disponible dentro del proyecto `HeOCR/heocr` (ver `src/heocr/ocr/handwriting_reader.py` y `bidi.py`)
- Runtime CrispEmbed: no se proporciona URL en la información disponible
- Dataset de referencia `HeOCR/hebrew-handwriting-lines-v1`: no se proporciona URL en la información disponible
