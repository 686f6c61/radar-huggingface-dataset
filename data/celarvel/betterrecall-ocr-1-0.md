# Celarvel/BetterRecall-OCR-1.0

## Resumen

BetterRecall-OCR-1.0 es un modelo de reconocimiento de texto (OCR de línea, no de detección) desarrollado por Celarvel y afinado a partir de PaddleOCR PP-OCRv6_medium, distribuido bajo licencia Apache 2.0. Su función es leer una línea de texto ya recortada de una imagen y devolver la cadena correspondiente; la detección de regiones de texto corre a cargo de un modelo separado. El modelo está orientado específicamente a texto en pantalla (ventanas, menús, chats, documentos, páginas web y código) y añade soporte completo de vietnamita con todos sus diacríticos, ausente en el diccionario del modelo original.

La propuesta de valor es un ajuste fino centrado en pantallas que eleva la precisión de línea en vietnamita del 52,67% al 97,57% y en texto de interfaz japonés del 54,87% al 93,56%, a costa de degradar el texto en fotos reales de escenas, especialmente en chino y japonés. Esta versión incorpora entrenamiento adicional sobre texto renderizado en fotos reales con destilación del modelo original, y los pesos se mezclan con el modelo afinado en pantallas para conservar la precisión en pantalla dentro de 0,5 puntos.

Se distribuye exclusivamente en formato ONNX (fp32 de 76,7 MB y fp16 de 38,4 MB), lo que lo hace desplegable en CPU, GPU integrada y NPU mediante OpenVINO u ONNX Runtime. Su hermano menor, BetterRecall-OCR-1.0-Lite, cubre el caso de uso en CPU con menor coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de PaddleOCR PP-OCRv6_medium, reconocedor de línea) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa una línea de texto recortada por inferencia) |
| Tipos de cuantizacion | fp32, fp16 (int8 mencionado en evaluaciones del modelo Lite y en comparativas; el listado de ficheros solo detalla fp32 y fp16) |
| Idiomas soportados | vi, en, zh, ja, ca, cs, da, de, es, et, fi, fr, hr, hu, id, it, lt, lv, nl, no, pl, pt, ro, sk, sl, sv, tr |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (rec-fp32.onnx, rec-fp16.onnx) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de texto de línea derivado de PaddleOCR PP-OCRv6_medium mediante ajuste fino supervisado. No se detalla en la información disponible la arquitectura interna exacta (backbone, cabeza de decodificación ni mecanismo de atención), aunque por su origen PaddleOCR se trata de un reconocedor de secuencia típico de la familia CRNN/CTC o atención, no de un transformer generativo. El pipeline es de dos etapas: un detector externo localiza y recorta las líneas, y este modelo las transcribe.

El entrenamiento se organizó en fases. Un primer ajuste fino sobre texto de pantalla mejoró drásticamente la precisión en ese dominio pero provocó olvido catastrófico en fotos reales. La versión 1.0 corrige parcialmente ese problema entrenando sobre texto renderizado en fotos reales con destilación desde el modelo original, y después mezclando los pesos con el modelo afinado en pantallas para no perder precisión en pantalla (variación inferior a 0,5 puntos). El diccionario se amplió con caracteres vietnamitas. No se especifican el número de tokens de entrenamiento ni la composición exacta del dataset; sí se indica que los conjuntos de evaluación con licencia de investigación (VinText, BCTR, ICDAR MLT 2019) nunca se usaron para entrenar.

## Capacidades

- Reconocimiento de texto de una línea recortada, devolviendo la cadena transcrita.
- Lectura de texto en pantalla: ventanas, menús, chats, documentos, páginas web y código.
- Vietnamita completo con todos los diacríticos, no cubierto por el diccionario del modelo original.
- Inglés y otras lenguas de escritura latina, además de texto de interfaz en chino y japonés.
- Lectura de texto en fotogramas de vídeo y fotos, con las limitaciones descritas.
- Soporte multilingüe en 27 idiomas según la model card.
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso: es un modelo puramente perceptivo de imagen a texto.
- No dispone de modo de pensamiento, visión general, audio ni generación de texto libre.

## Casos de uso

- Indexación y búsqueda de contenido en pantalla: el modelo transcribe lo que aparece en ventanas, menús y documentos para que el usuario pueda buscar posteriormente ese texto, que es el caso de uso principal declarado por el autor.
- Accesibilidad y lectores de pantalla: transcripción de interfaces y menús para usuarios con discapacidad visual, con especial utilidad en vietnamita, donde el modelo original falla en los diacríticos.
- Extracción de texto de capturas de pantalla y chats: digitalización de conversaciones y documentos capturados como imagen, con alta precisión en fuentes no vistas durante el entrenamiento (93,38% en eval-fonts).
- Procesamiento de fotogramas de vídeo: lectura de texto superpuesto o embebido en vídeos, aprovechando el rendimiento en texto renderizado sobre fondos fotográficos (90,65% en val3).
- Digitalización de documentación técnica y código: transcripción de fragmentos de código y documentación mostrados en pantalla, gracias a la cobertura de texto de interfaz en inglés, chino y japonés.
- Localización de software y control de calidad de interfaces: verificación automática de que los textos renderizados en distintas lenguas y fuentes se muestran correctamente, con la ventaja de cubrir 27 idiomas.
- Despliegue en dispositivos sin GPU: al ejecutarse en ONNX Runtime u OpenVINO sobre CPU, GPU integrada o NPU, encaja en aplicaciones de escritorio con latencias de 7,8 a 9,8 ms por línea en fp16 (versión completa).

## Benchmarks y rendimiento

Precisión de línea en porcentaje (una línea es correcta solo si coincide cada carácter). "Stock" es PP-OCRv6_medium con el diccionario ampliado con caracteres vietnamitas.

| Conjunto | Descripción | Stock | Lite | Full | Δ vs stock |
|---|---|---|---|---|---|
| val | líneas de pantalla renderizadas, vi y mixto | 52,67 | 97,67 | 97,57 | +44,90 |
| eval-fonts | pantalla con fuentes no vistas en entrenamiento | 20,48 | 92,65 | 93,38 | +72,90 |
| eval-text | pantalla con texto no visto en entrenamiento | 21,51 | 94,35 | 95,23 | +73,72 |
| gate-en | texto de pantalla en inglés | 91,59 | 97,07 | 97,78 | +6,19 |
| gate-zh | texto de pantalla en chino | 86,74 | 98,63 | 99,19 | +12,45 |
| gate-ja | texto de pantalla en japonés | 54,87 | 94,00 | 93,56 | +38,69 |
| val3 | texto estilo pantalla sobre fondos fotográficos | 56,33 | 87,11 | 90,65 | +34,32 |
| vintext-dev | escena vietnamita (VinText) | 42,27 | 52,10 | 53,87 | +11,60 |
| textocr-val | escena inglesa (TextOCR) | 57,87 | 54,37 | 57,83 | −0,04 |
| jawild-dev | carteles japoneses (JaWildText) | 60,10 | 49,12 | 53,55 | −6,55 |
| bctr-dev | escena china (BCTR) | 67,40 | 24,73 | 29,70 | −37,70 |
| mlt-latin | escena latina (ICDAR MLT 2019) | 82,27 | 78,60 | 80,47 | −1,80 |
| mlt-zh | escena china (ICDAR MLT 2019) | 73,49 | 36,88 | 42,90 | −30,59 |
| mlt-ja | escena japonesa (ICDAR MLT 2019) | 55,43 | 46,73 | 52,33 | −3,10 |
| photo-check | zh/ja renderizado sobre fotos reales (held out) | 74,68 | 60,43 | 63,09 | −11,59 |

Precisión media en seis conjuntos de pantalla bajo condiciones degradadas (línea de precisión, %):

| Condición | Lite fp32 | Full fp32 | Δ | Lite int8 | Full int8 | Δ |
|---|---|---|---|---|---|---|
| limpio | 95,4 | 95,7 | +0,3 | 95,0 | 95,1 | +0,1 |
| texto de 12 px | 80,7 | 83,3 | +2,6 | 79,5 | 80,0 | +0,5 |
| texto de 9 px | 58,3 | 62,4 | +4,1 | 56,4 | 57,8 | +1,4 |
| 12 px y JPEG q35 | 41,0 | 45,4 | +4,4 | 40,4 | 41,0 | +0,6 |
| JPEG q20 | 86,0 | 87,4 | +1,4 | 84,9 | 85,7 | +0,8 |
| tres líneas unidas en una | 80,5 | 82,5 | +1,9 | 79,5 | 79,6 | +0,1 |
| bajo contraste | 94,6 | 95,3 | +0,7 | 93,4 | 94,4 | +1,0 |
| desenfoque gaussiano | 92,8 | 93,6 | +0,8 | 91,8 | 89,7 | −2,1 |

Velocidad en milisegundos por línea, en lotes de 8, sobre un portátil con iGPU Intel y NPU:

| Runtime | Lite | Full |
|---|---|---|
| OpenVINO iGPU, fp16 | 2,9 | 7,8 |
| OpenVINO NPU, fp16 | 5,1 | 9,8 |
| OpenVINO CPU, int8 | 3,6 | 9,6 |
| ONNX Runtime CPU, fp32 | 3,9 | 52,5 |

## Requisitos de hardware

- VRAM estimada: el modelo es muy pequeño; los pesos ocupan 76,7 MB en fp32 y 38,4 MB en fp16, por lo que la huella de memoria es mínima y no requiere GPU dedicada.
- GPU recomendadas: no necesita GPU de datacenter. Funciona en iGPU Intel mediante OpenVINO y en NPU Intel con fp16.
- Cabe en cualquier GPU de consumo y en CPU convencional; el cuello de botella es el rendimiento por línea, no la memoria.
- Opciones de despliegue: ONNX Runtime (CPU, fp32) y OpenVINO (iGPU fp16, NPU fp16, CPU int8). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: de 2,9 a 9,8 ms por línea en OpenVINO según runtime y variante; en ONNX Runtime CPU fp32 la versión completa sube a 52,5 ms por línea, por lo que en CPU conviene usar la variante Lite en int8 (3,6 ms).
- Recomendación del autor: Lite en CPU (int8 o fp32); Full en fp16 sobre GPU o NPU para obtener 2 a 4 puntos más en texto pequeño, comprimido y largo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión pantalla (val) | Licencia | Formato |
|---|---|---|---|---|---|
| BetterRecall-OCR-1.0 | No disponible | No aplica (línea) | 97,57 | Apache 2.0 | ONNX |
| BetterRecall-OCR-1.0-Lite | No disponible | No aplica (línea) | 97,67 | Apache 2.0 | ONNX |
| PP-OCRv6_medium (stock, dict. ampliado) | No disponible | No aplica (línea) | 52,67 | Apache 2.0 | PaddlePaddle / ONNX |

La comparativa se limita a estos tres modelos porque son los únicos con datos de evaluación en la información disponible. Frente al modelo original, la ganancia en pantalla es de casi 45 puntos en el conjunto val y de más de 72 puntos en fuentes y textos no vistos; frente a Lite, la versión completa rinde mejor en texto pequeño y comprimido (hasta +4,4 puntos a 12 px con JPEG q35) pero es más lenta en CPU.

## Limitaciones y advertencias

- El texto en fotos reales de escenas chinas y japonesas se lee peor que con el modelo original: −37,70 puntos en BCTR, −30,59 en MLT-zh y −6,55 en JaWildText. Si predominan carteles y escenas en chino o japonés, el autor recomienda usar el modelo stock.
- Pérdida de precisión en escena latina (−1,80 en MLT-latin) y en texto renderizado sobre fotos en chino/japonés (−11,59 en photo-check).
- No disponible datos de sesgos; al ser un modelo OCR, el riesgo principal es la transcripción errónea de caracteres, no la generación de contenido.
- Riesgo de alucinación bajo: el modelo transcribe, no genera texto libre, aunque puede producir caracteres incorrectos en texto degradado (9 px, JPEG q35, bajo contraste).
- El modelo solo reconoce líneas ya recortadas; requiere un detector de texto externo en el pipeline.
- En CPU, la versión completa en fp32 es 13 veces más lenta que Lite (52,5 frente a 3,9 ms por línea); el autor desaconseja Full int8 por su escasa ganancia y su peor rendimiento en texto desenfocado.
- Licencia Apache 2.0, que permite uso comercial; deben respetarse las licencias de los conjuntos de evaluación con licencia de investigación, que no se usaron para entrenar.
- No se especifican parámetros, arquitectura interna ni composición del dataset de entrenamiento, lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Celarvel/BetterRecall-OCR-1.0
- Modelo Lite: https://huggingface.co/Celarvel/BetterRecall-OCR-1.0-Lite
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium
