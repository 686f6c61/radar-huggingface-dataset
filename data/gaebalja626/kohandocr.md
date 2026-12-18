# gaebalja626/KoHandOCR

## Resumen

KoHandOCR es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura manuscrita coreana, inglesa y en fórmulas matemáticas escritas a mano. Lo desarrolla el usuario gaebalja626 y consiste en un ajuste fino (finetune) del reconocedor PaddlePaddle/PP-OCRv5_server_rec, manteniendo su arquitectura y adaptando el diccionario de caracteres al coreano (11.945 caracteres) mediante el redimensionado de las capas de salida CTC y NRTR.

El modelo se distribuye junto a un script (`read_page.py`) que lo combina con el detector oficial PP-OCRv5_mobile_det para leer una fotografía de página completa de una sola pasada, generando una imagen anotada y un fichero de texto. Está pensado para el escenario de corrección y digitalización de cuadernos y exámenes de estudiantes, donde la escritura es irregular y el vocabulario incluye notación matemática.

Su relevancia radica en que reduce drásticamente el error de reconocimiento en escritura manuscrita coreana frente al modelo oficial: el CER pasa de 0,314 a 0,046 sobre 1.000 líneas de evaluación de estudiantes de secundaria, y de 0,178 a 0,091 en inglés sobre el conjunto de test de IAM. El repositorio ocupa 0,2 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor de texto de PaddleOCR (PP-OCRv5_server_rec) con cabezas de salida CTC y NRTR; el pipeline completo añade el detector PP-OCRv5_mobile_det |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (hangul) e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | pesos de PaddleOCR en la carpeta `rec/` (81 MB); el repositorio completo ocupa 0,2 GB |
| Diccionario de caracteres | 11.945 caracteres (diccionario coreano de PP-OCRv5) |
| Libreria | paddleocr (>= 3.3), paddlepaddle 3.3.0 |
| Pipeline | image-to-text |
| Modelo base | PaddlePaddle/PP-OCRv5_server_rec (finetune) |
| Detector asociado | PP-OCRv5_mobile_det (oficial, sin ajuste) |

## Arquitectura y entrenamiento

El modelo conserva la estructura de PP-OCRv5_server_rec sin cambios; únicamente sustituye el diccionario de caracteres por el diccionario coreano de PP-OCRv5 (11.945 caracteres) y ajusta el tamaño de las capas de salida CTC y NRTR para que coincida. El entrenamiento se realizó en dos fases: una primera de 5 épocas con tasa de aprendizaje 3e-4 con decaimiento coseno sobre 2 GPU con 128 líneas por GPU (unos 54.000 pasos), seguida de 3 épocas adicionales y del promediado de los 5 últimos checkpoints; una segunda fase de 1 época con recortes de líneas extraídos de páginas reales de documentos mezclados con parte de los datos originales, promediando al 50:50 con los pesos anteriores. Por último, se incrementó en 1,0 el sesgo de espacio de la capa CTC para reducir la pérdida de espacios.

El corpus de entrenamiento suma 1.991.000 líneas: 746.891 de escritura manuscrita coreana (cuadernos de primaria, secundaria y bachillerato de AI Hub y un conjunto masivo de manuscritos), 341.370 de documentos administrativos escaneados, 111.775 de fórmulas matemáticas manuscritas, 105.410 de escritura manuscrita inglesa (IAM, GNHK y escritura inglesa de estudiantes coreanos), 70.076 de rótulos exteriores, 328.936 de escritura generada sintéticamente con Kor_HandWriting_Generator (107.000 líneas coreanas, 208.000 inglesas y 14.000 de fórmulas), 178.214 de líneas dibujadas con fuentes manuscritas, 55.444 de impresión sintética de NVIDIA y 54.250 de fórmulas sintéticas de MathWriting. Las líneas sintéticas en inglés y de fórmulas se filtraron releyéndolas con PP-OCRv5_server_rec y conservando solo las que se reconocían exactamente o con un único carácter de diferencia. En cuanto a aumentos de datos, se aplicaron los aumentos por defecto de PaddleOCR (TIA, recorte, desenfoque, color, ruido) con probabilidad 0,2, además de cambio de color de fondo, sangrado de tinta y oclusión de líneas.

## Capacidades

- Reconocimiento de texto manuscrito en coreano (hangul) con escritura irregular de estudiantes.
- Reconocimiento de texto manuscrito en inglés.
- Reconocimiento de fórmulas matemáticas manuscritas, con normalización de superíndices a notación `x^2`.
- Reconocimiento de texto impreso y de documentos administrativos escaneados.
- Lectura de páginas completas mediante el script `read_page.py`, que detecta las líneas con PP-OCRv5_mobile_det y las reconoce con el modelo ajustado.
- Generación de una imagen anotada con las líneas detectadas y de un fichero de texto con el resultado.
- Puntuación de confianza por línea (`rec_score`) en la API de PaddleOCR.
- Reconocimiento de una sola línea mediante la API `TextRecognition` de PaddleOCR.
- No dispone de tool calling, modo de razonamiento, visión general ni capacidades de agente: es un modelo de OCR puro.

## Casos de uso

- Corrección automática de exámenes y cuadernos: el modelo lee respuestas manuscritas de estudiantes y devuelve texto con puntuación de confianza por línea, lo que permite digitalizar cuadernillos completos y comparar con plantillas de corrección. Su CER de 0,046 en escritura de secundaria lo hace adecuado para este escenario.
- Digitalización de apuntes escolares: con `read_page.py` se procesa una fotografía de página y se obtienen las líneas detectadas y su transcripción, útil para archivar material docente o alimentar bases de conocimiento.
- Extracción de fórmulas matemáticas manuscritas: el entrenamiento incluye 111.775 líneas de fórmulas de AI Hub y 54.250 sintéticas, con normalización de superíndices, lo que permite convertir ejercicios resueltos a notación textual reutilizable.
- Procesamiento de documentos administrativos escaneados: el corpus incluye 341.370 líneas de documentos públicos de AI Hub, por lo que el modelo es aplicable a la digitalización de formularios y expedientes.
- Lectura de rótulos y carteles: el entrenamiento con 70.076 líneas de rótulos exteriores permite transcribir texto en imágenes de señalética y cartelería.
- Reconocimiento de escritura inglesa: con un CER de 0,091 sobre IAM, es utilizable para transcribir notas y formularios manuscritos en inglés.
- Integración en pipelines de digitalización por lotes: al ser un modelo de PaddleOCR con licencia Apache-2.0, puede desplegarse en servidores con GPU o CPU y encadenarse con etapas posteriores de corrección ortográfica o anonimización.

## Benchmarks y rendimiento

Evaluación con CER (tasa de error de caracteres, menor es mejor), comparando el modelo ajustado con el modelo oficial korean_PP-OCRv5_mobile_rec sobre las mismas imágenes de línea:

| Conjunto de evaluacion | Lineas | korean_PP-OCRv5_mobile_rec (oficial) | PP-OCRv5_server_rec ajustado |
|---|---|---|---|
| Coreano: AI Hub OCR (educación), escritura de secundaria | 1.000 | 0,314 | 0,046 |
| Inglés: IAM, partición test (Teklia/IAM-line) | 2.915 | 0,178 | 0,091 |

Las líneas coreanas se seleccionaron de 341 páginas de apuntes manuscritos de secundaria separadas a nivel de página antes del entrenamiento, por lo que no se usaron en el ajuste. Las imágenes y las etiquetas están incluidas en la carpeta `eval/` y los números se reproducen con `python eval/eval.py` (o con `--official` para el modelo oficial). En IAM, tanto las salidas como las etiquetas se normalizaron a la convención habitual de puntuación (`song, a` en lugar de `song , a`) antes de calcular el CER.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el reconocedor pesa 81 MB en la carpeta `rec/` y el repositorio completo 0,2 GB, por lo que la huella en memoria es reducida.
- GPU recomendadas: no se especifican; el autor documenta la instalación con `paddlepaddle-gpu==3.3.0` para CUDA 12.6 y también soporta ejecución en CPU con `paddlepaddle==3.3.0`.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (81 MB de pesos del reconocedor), aunque no se publican mediciones concretas por tarjeta.
- Opciones de despliegue: PaddleOCR (>= 3.3) con `TextRecognition` para líneas sueltas y el script `read_page.py` para páginas completas; el detector PP-OCRv5_mobile_det se descarga automáticamente en la primera ejecución.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | CER coreano (eval. del autor) | CER inglés IAM | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KoHandOCR (este modelo) | Reconocedor OCR ajustado sobre PP-OCRv5_server_rec | ko, en | 0,046 | 0,091 | Apache-2.0 | Hugging Face |
| korean_PP-OCRv5_mobile_rec (oficial) | Reconocedor OCR móvil de PaddleOCR | ko, en | 0,314 | 0,178 | Apache-2.0 (PaddleOCR) | PaddleOCR |
| PP-OCRv5_server_rec (base sin ajustar) | Reconocedor OCR servidor de PaddleOCR | multilingüe | no evaluado en la información disponible | no evaluado en la información disponible | Apache-2.0 (PaddleOCR) | PaddleOCR |

La comparación se limita a los modelos de la familia PP-OCRv5 porque la información proporcionada no incluye resultados de otros sistemas de OCR manuscrito.

## Limitaciones y advertencias

- El detector PP-OCRv5_mobile_det no se ha ajustado: es el modelo oficial y puede fragmentar en varios trozos el texto escrito dentro de una misma casilla de respuesta.
- PP-OCRv5_server_rec se entrenó con escaneos sobre papel blanco; no se ha evaluado en fotografías tomadas en ángulo ni con poca luz.
- El alcance lingüístico se limita a coreano e inglés; no hay soporte declarado para otras lenguas.
- El diccionario de 11.945 caracteres cubre hangul y caracteres habituales, pero no se documenta el tratamiento de símbolos poco frecuentes.
- La evaluación en coreano procede de un único dominio (apuntes de secundaria de AI Hub); el rendimiento en otros dominios manuscritos no está medido.
- Riesgo de alucinación en el sentido de transcripciones incorrectas: el modelo puede producir caracteres plausibles en lugar de marcar texto ilegible, por lo que conviene usar `rec_score` para filtrar líneas de baja confianza en producción.
- La licencia Apache-2.0 permite uso comercial; los datos de entrenamiento provienen de AI Hub (https://aihub.or.kr), cuyas condiciones de uso deben verificarse para el modelo derivado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gaebalja626/KoHandOCR
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv5_server_rec
- Generador de escritura manuscrita usado para datos sintéticos: https://huggingface.co/gaebalja626/Kor_HandWriting_Generator
- Conjunto de evaluación IAM-line: https://huggingface.co/datasets/Teklia/IAM-line
- AI Hub (fuente de datos de entrenamiento): https://aihub.or.kr
- Repositorio de paquetes de PaddlePaddle: https://www.paddlepaddle.org.cn/packages/stable/cu126/
