# Celarvel/BetterRecall-OCR-1.0

## Resumen

BetterRecall-OCR-1.0 es un modelo de reconocimiento de texto (OCR, solo la etapa de *recognition*, no de detección) desarrollado por Celarvel como *fine-tune* de PaddlePaddle/PP-OCRv6_medium_rec. Su funcionamiento es estrictamente de una línea recortada a una cadena: recibe una imagen de una línea de texto ya recortada y devuelve el string correspondiente. La detección de texto es un modelo separado y no forma parte de este repositorio. Está empaquetado en formato ONNX y orientado a su uso dentro de la aplicación BetterRecall, cuyo objetivo es leer el texto que aparece en pantalla para poder buscarlo después.

El modelo está especializado en texto de pantalla: ventanas, menús, chats, documentos, páginas web y código. El ajuste fino se centró en vietnamita con todos sus diacríticos (que el modelo base no incluye en su diccionario), en inglés y otras lenguas de escritura latina, y en texto de interfaz en chino y japonés. Según la model card, la precisión en líneas de pantalla en vietnamita pasa del 52,67 % al 97,57 %, y en interfaz japonesa del 54,87 % al 93,56 %, a costa de degradar el reconocimiento de texto en fotos reales de escenas, especialmente en chino y japonés.

El compromiso declarado es explícito: se gana mucho en pantalla y se pierde en fotografía de escenas. El autor indica que la versión 1.0 recupera parte de la precisión perdida en fotos mediante un segundo entrenamiento con texto renderizado sobre fotos reales y destilación desde el modelo base, y que después mezcla los pesos con el modelo ajustado a pantalla, manteniendo la precisión en pantalla dentro de 0,5 puntos. El repositorio ocupa 0,2 GB y la licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de reconocimiento de texto derivado de PaddleOCR PP-OCRv6_medium_rec) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa una línea de texto recortada por inferencia) |
| Tipos de cuantización | No disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | vi, en, zh, ja, ca, cs, da, de, es, et, fi, fr, hr, hu, id, it, lt, lv, nl, no, pl, pt, ro, sk, sl, sv, tr (27 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (número de capas, tipo de encoder, mecanismo de atención ni tamaño de los tensores). Se sabe que es un *fine-tune* de PaddlePaddle/PP-OCRv6_medium_rec, un modelo de reconocimiento de texto de la familia PaddleOCR, y que se distribuye como grafo ONNX. El pipeline es de imagen a texto sobre un recorte de una sola línea; la detección de texto queda fuera del alcance del modelo.

El entrenamiento combina texto renderizado sobre fondos sintéticos y reales. Las fuentes de texto son Wikipedia (vietnamita, chino, japonés y 24 lenguas latinas), Wiktionary (vietnamita) y Tatoeba (frases cortas en vietnamita y lenguas latinas). Las imágenes provienen de TextOCR (recortes reales de escena en inglés y parches sin texto usados como fondo), Open Images y DOCCI (fotos reales sobre las que se renderiza texto) y JaWildText (recortes reales de carteles japoneses). Las tipografías empleadas son Google Fonts (Noto Sans/Serif en latín, SC y JP, Noto Sans CJK y varias fuentes decorativas chinas y japonesas), Liberation, Carlito, Caladea, Cascadia Code y DejaVu. El autor declara que no se usó ningún dataset solo de investigación o no comercial para entrenar, y que la destilación se hizo desde el propio PP-OCRv6_medium. No se documentan detalles de RLHF, DPO ni fases de alineación, algo esperable en un modelo OCR.

## Capacidades

- Reconocimiento de una línea de texto recortada y devolución de la cadena correspondiente.
- Lectura de texto de pantalla: ventanas, menús, chats, documentos, páginas web y código.
- Vietnamita completo con todos los diacríticos, incluyendo caracteres ausentes del diccionario del modelo base.
- Inglés y otras lenguas de escritura latina (hasta 24 lenguas latinas en el conjunto de entrenamiento).
- Texto de interfaz en chino y japonés.
- Lectura de texto en fotogramas de vídeo y en fotografías, con las limitaciones indicadas más abajo.
- No soporta *tool calling*, *function calling*, razonamiento multi-paso ni modo *thinking*: es un modelo OCR puro de imagen a texto.
- No tiene capacidades multimodales más allá del reconocimiento de texto en imagen (no describe escenas, no responde preguntas sobre la imagen).

## Casos de uso

- Indexación y búsqueda de texto en pantalla: integrado en una aplicación de escritorio, el modelo lee las líneas capturadas de la pantalla del usuario y permite buscar posteriormente por ese contenido. Es el caso de uso original de BetterRecall y para el que está ajustado.
- Digitalización de documentación técnica y código: al leer líneas de editores, terminales y visores de documentación con alta precisión en texto de pantalla, sirve para extraer fragmentos de código o referencias de capturas.
- Extracción de texto de capturas de chats y correo: útil para archivar conversaciones o generar transcripciones de capturas de aplicaciones de mensajería en varias lenguas latinas y en vietnamita.
- Procesamiento de fotogramas de vídeo: al funcionar sobre recortes de línea, se puede encadenar tras un detector de texto para leer subtítulos, rótulos o texto en pantalla en vídeos, con la precisión limitada que se describe en la sección de benchmarks.
- Localización y control de calidad de interfaces: permite verificar que los textos renderizados en una UI multilingüe (chino, japonés, vietnamita, lenguas latinas) se muestran correctamente, comparando la lectura OCR con la cadena esperada.
- Accesibilidad: lectura en voz alta o ampliación del texto presente en la pantalla para usuarios con dificultades visuales, siempre que se combine con un detector de líneas.
- Digitalización de carteles y fotos en vietnamita o inglés: el modelo supera al base en vietnamita de escena (53,87 % frente a 42,27 %) y empata prácticamente en inglés de escena (57,83 % frente a 57,87 %), por lo que es una opción razonable para esos dos casos concretos.

## Benchmarks y rendimiento

Los datos publicados en la model card miden precisión por línea (una línea es correcta solo si coincide cada carácter). "Stock" es PP-OCRv6_medium con el diccionario ampliado con caracteres vietnamitas.

| Conjunto | Descripción | Stock | Lite | 1.0 | Δ vs stock |
|---|---|---|---|---|---|
| val | líneas de pantalla renderizadas, vietnamita y mixto | 52,67 | 97,67 | 97,57 | +44,90 |
| eval-fonts | líneas de pantalla con fuentes no vistas en entrenamiento | 20,48 | 92,65 | 93,38 | +72,90 |
| eval-text | líneas de pantalla con texto no visto en entrenamiento | 21,51 | 94,35 | 95,23 | +73,72 |
| gate-en | texto de pantalla en inglés | 91,59 | 97,07 | 97,78 | +6,19 |
| gate-zh | texto de pantalla en chino | 86,74 | 98,63 | 99,19 | +12,45 |
| gate-ja | texto de pantalla en japonés | 54,87 | 94,00 | 93,56 | +38,69 |
| val3 | texto estilo pantalla sobre fondos de foto | 56,33 | 87,11 | 90,65 | +34,32 |
| vintext-dev | texto de escena en vietnamita (VinText) | 42,27 | 52,10 | 53,87 | +11,60 |
| textocr-val | texto de escena en inglés (TextOCR) | 57,87 | 54,37 | 57,83 | −0,04 |
| jawild-dev | carteles japoneses (JaWildText) | 60,10 | 49,12 | 53,55 | −6,55 |
| bctr-dev | texto de escena en chino (BCTR) | 67,40 | 24,73 | 29,70 | −37,70 |
| photo-check | texto zh/ja renderizado sobre fotos reales (held out) | 74,68 | 60,43 | 63,09 | −11,59 |

## Requisitos de hardware

- El repositorio ocupa 0,2 GB, lo que sugiere un modelo compacto apto para inferencia en CPU; no se publica el número de parámetros ni el consumo de VRAM.
- VRAM estimada: no disponible. Por el tamaño del repositorio, es previsible que quepa en GPUs de consumo, pero no hay cifras oficiales.
- GPU recomendadas: no disponibles. Al ejecutarse en ONNX Runtime puede correr en CPU, GPU NVIDIA (CUDA/TensorRT) y otros *backends* compatibles con ONNX.
- Cabe en GPU de consumo: muy probablemente sí, dado el tamaño del artefacto, aunque no se confirma en la documentación.
- Opciones de despliegue: ONNX Runtime (principal), y cualquier *runtime* compatible con ONNX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y *throughput*: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Idiomas | Licencia | Formato | Precisión relativa |
|---|---|---|---|---|---|
| BetterRecall-OCR-1.0 | PP-OCRv6_medium_rec | 27 | Apache 2.0 | ONNX | Mejor en pantalla; peor en escena zh/ja |
| BetterRecall-OCR-1.0-Lite | PP-OCRv6_medium_rec | 27 | Apache 2.0 | ONNX | Algo peor en pantalla; algo mejor en algunas fotos |
| PaddlePaddle/PP-OCRv6_medium_rec | — | No disponible | Apache 2.0 | PaddlePaddle | Mejor en escena zh/ja; mucho peor en pantalla y vietnamita |

## Limitaciones y advertencias

- Solo reconoce texto: no detecta líneas ni regiones; requiere un detector externo que recorte cada línea antes de la inferencia.
- Degradación clara en texto de escena en chino (29,70 % frente a 67,40 % del base) y en japonés (53,55 % frente a 60,10 %), y también en texto zh/ja renderizado sobre fotos reales (63,09 % frente a 74,68 %). El autor recomienda usar el modelo base si priman las fotos de carteles en chino o japonés.
- El ajuste a pantalla puede introducir sesgos hacia tipografías y estilos de interfaz; el rendimiento en dominios muy distintos (manuscrito, documentos históricos, formularios) no está evaluado.
- Riesgo de error carácter a carácter: la métrica publicada exige coincidencia exacta de toda la línea, por lo que una sola sustitución invalida el resultado; en producción conviene contemplar umbrales de confianza y verificación.
- No se documentan sesgos demográficos ni de contenido, pero al ser un OCR puro el riesgo principal es de exactitud, no de generación.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datasets y tipografías citadas si se redistribuyen derivados; el autor declara que no se usaron datos solo de investigación para entrenar.
- El modelo se publicó con 0 descargas y 0 *likes* en el momento de la consulta; es un artefacto reciente y sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Celarvel/BetterRecall-OCR-1.0
- Versión Lite: https://huggingface.co/Celarvel/BetterRecall-OCR-1.0-Lite
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec
- PaddleOCR (repositorio y código de entrenamiento): https://github.com/PaddlePaddle/PaddleOCR
