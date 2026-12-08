# gaebalja626/KoHandOCR

## Resumen

KoHandOCR es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura manuscrita coreana, desarrollado por el usuario gaebalja626. Se trata de un ajuste fino (fine-tuning) del reconocedor PP-OCRv5_server_rec de PaddlePaddle, adaptado para leer letra manuscrita de estudiantes en coreano, inglés y fórmulas matemáticas escritas a mano. El modelo forma parte del ecosistema PaddleOCR y se distribuye con licencia Apache-2.0.

El problema que resuelve es concreto: los reconocedores OCR generalistas rinden mal con caligrafía irregular, como la de exámenes escolares. El autor reporta una reducción del error de carácter (CER) del 0,504 al 0,140 sobre un conjunto de validación de 8.434 líneas manuscritas reales no vistas durante el entrenamiento. El modelo se acompaña de un script que lo combina con el detector oficial PP-OCRv5_mobile_det para leer páginas completas a partir de una sola imagen.

La relevancia actual reside en su enfoque vertical: en lugar de competir como modelo multimodal general, se posiciona como herramienta de producción para digitalización de exámenes y apuntes manuscritos. El repositorio ocupa 0,2 GB y el reconocedor pesa 81 MB, con un diccionario coreano de 11.945 caracteres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PP-OCRv5_server_rec (reconocedor CTC + NRTR) ajustado; detector PP-OCRv5_mobile_det para páginas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de reconocimiento de líneas, no de texto generativo) |
| Tipos de cuantizacion | no disponible (pesos en formato nativo PaddlePaddle) |
| Idiomas soportados | coreano (hangul), inglés; fórmulas matemáticas manuscritas |
| Licencia | Apache-2.0 |
| Formato de pesos | PaddlePaddle (directorio `rec/`, 81 MB); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura de PP-OCRv5_server_rec, un reconocedor de texto que combina cabeceras CTC y NRTR. El ajuste sustituye el diccionario de caracteres por el diccionario coreano de PP-OCRv5 (11.945 caracteres) y redimensiona las capas de salida CTC y NRTR en consecuencia. El entrenamiento se realizó en dos fases: una primera de 5 épocas con learning rate 3e-4 y scheduler coseno sobre 2 GPU (128 líneas por GPU), seguida de 3 épocas adicionales y un promediado de los 5 últimos checkpoints; una segunda fase de 1 época mezclando recortes de líneas de páginas reales con datos previos, promediando al 50:50 con los pesos anteriores. Finalmente se incrementó en 1.0 el sesgo de espacio de la capa CTC para reducir la omisión de espacios.

El corpus de entrenamiento suma 1.991.000 líneas: 746.891 de escritura manuscrita coreana (AI Hub), 341.370 de documentos administrativos escaneados, 111.775 de fórmulas manuscritas, 105.410 de inglés manuscrito (IAM, GNHK), 70.076 de carteles callejeros, 328.936 de escritura generada con el propio modelo Kor_HandWriting_Generator, 178.214 de fuentes sintéticas, 55.444 de impresión sintética (NVIDIA) y 54.250 de fórmulas sintéticas (MathWriting). Las líneas sintéticas en inglés y fórmulas se filtraron releyéndolas con PP-OCRv5_server_rec y conservando solo las que coincidían o diferían en un carácter. Se aplicaron aumentos de datos propios (cambio de color de fondo, sangrado de tinta, ocultación de líneas) además de los estándar de PaddleOCR.

## Capacidades

- Reconocimiento de líneas de texto manuscrito en coreano (hangul) con diccionario de 11.945 caracteres.
- Reconocimiento de palabras y frases manuscritas en inglés.
- Reconocimiento de fórmulas matemáticas manuscritas, con normalización de superíndices a notación `x^2`.
- Reconocimiento de dígitos y agrupaciones entre paréntesis (por ejemplo, `(8,28,32)`).
- Lectura de páginas completas mediante el script `read_page.py`, que encadena detección de líneas y reconocimiento y genera una imagen anotada y un fichero de texto.
- Salida con puntuación de confianza por línea (`rec_score`).
- No soporta tool calling, agentes ni razonamiento multi-paso; es un modelo de imagen a texto, no generativo conversacional.

## Casos de uso

- Digitalización de exámenes escolares: el modelo lee respuestas manuscritas en coreano con un CER de 0,140 sobre líneas reales, lo que permite convertir pruebas en papel en texto estructurado para corrección asistida o análisis estadístico.
- Procesamiento de apuntes de estudiantes: al estar entrenado con cuadernos de primaria, secundaria y bachillerato de AI Hub, es adecuado para transcribir libretas y material de estudio con caligrafía irregular.
- Extracción de fórmulas matemáticas: reconoce expresiones manuscritas y las normaliza a notación textual, útil para plataformas de evaluación automática de matemáticas.
- Digitalización de documentos administrativos escaneados: parte del corpus incluye 341.370 líneas de documentos públicos coreanos, por lo que puede emplearse en la conversión de formularios y expedientes.
- Lectura de carteles y rótulos en fotografía: los 70.076 ejemplos de carteles callejeros del corpus permiten su uso en tareas de extracción de texto en imágenes de exterior.
- Pipeline de OCR por lotes: el script `read_page.py` procesa una imagen completa y devuelve imagen anotada y texto, lo que facilita integrarlo en flujos automáticos de digitalización masiva.
- Reconocimiento bilingüe coreano-inglés en material académico: útil en contextos educativos donde los estudiantes mezclan ambos idiomas en una misma página.

## Benchmarks y rendimiento

El autor publica una evaluación de CER (menor es mejor) sobre 8.434 líneas manuscritas reales no vistas en entrenamiento, comparando el modelo ajustado con el reconocedor oficial korean_PP-OCRv5_mobile_rec:

| Tipo de linea | Lineas | korean_PP-OCRv5_mobile_rec (CER) | PP-OCRv5_server_rec ajustado (CER) |
|---|---|---|---|
| Respuestas largas en coreano | 4.084 | 0,542 | 0,140 |
| Frases en coreano | 670 | 0,463 | 0,120 |
| Palabras en inglés | 1.327 | 0,443 | 0,278 |
| Fórmulas manuscritas | 368 | 0,413 | 0,187 |
| Dígitos | 1.570 | 0,144 | 0,039 |
| Grupos entre paréntesis | 415 | 0,074 | 0,028 |
| Total | 8.434 | 0,504 | 0,140 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a un modelo OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el reconocedor pesa 81 MB, por lo que la huella en memoria es reducida y cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU compatible con PaddlePaddle-GPU; el autor documenta la instalación con `paddlepaddle-gpu==3.3.0` para CUDA 12.6. También funciona en CPU con `pip install paddlepaddle==3.3.0`.
- Cabe en GPU de consumo: sí, dado el tamaño del reconocedor; el detector PP-OCRv5_mobile_det es igualmente ligero.
- Opciones de despliegue: PaddleOCR (librería `paddleocr>=3.3`), con el script `read_page.py` incluido; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | CER manuscrito coreano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KoHandOCR (este) | OCR ajustado sobre PP-OCRv5_server_rec | ko, en, fórmulas | 0,140 (total) | Apache-2.0 | Hugging Face |
| korean_PP-OCRv5_mobile_rec (oficial) | OCR oficial PaddleOCR | ko | 0,504 (total) | Apache-2.0 (PaddleOCR) | PaddlePaddle / Hugging Face |
| PP-OCRv5_server_rec (base) | OCR oficial PaddleOCR | multilingüe | no evaluado en el conjunto del autor | Apache-2.0 (PaddleOCR) | PaddlePaddle / Hugging Face |

La comparativa se limita a los modelos del ecosistema PaddleOCR referenciados en la model card; no se dispone de datos frente a otros OCR manuscritos (por ejemplo, TrOCR o Kraken) en la información proporcionada.

## Limitaciones y advertencias

- El detector PP-OCRv5_mobile_det no fue reentrenado; puede fragmentar en varias piezas el texto de una misma casilla de respuesta.
- El reconocedor se entrenó con escaneos sobre papel blanco; el autor no evaluó fotografías inclinadas ni con poca luz, por lo que el rendimiento en esas condiciones es incierto.
- El CER en inglés (0,278) y en fórmulas (0,187) es notablemente peor que en coreano (0,120-0,140), lo que refleja un sesgo hacia el idioma principal.
- Riesgo de alucinación de caracteres en caligrafía muy irregular o en textos con ruido; el modelo devuelve una puntuación de confianza que conviene filtrar en producción.
- El modelo es un reconocedor de líneas, no un sistema de comprensión; no genera texto libre ni razona sobre el contenido.
- Licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento provienen de AI Hub, cuyos términos de uso deben verificarse para despliegues comerciales.
- No se publican pesos en safetensors ni GGUF, lo que limita su uso fuera del ecosistema PaddlePaddle.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gaebalja626/KoHandOCR
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv5_server_rec
- Generador de escritura manuscrita usado en el corpus: https://huggingface.co/gaebalja626/Kor_HandWriting_Generator
- AI Hub (fuente de datos): https://aihub.or.kr
- PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
