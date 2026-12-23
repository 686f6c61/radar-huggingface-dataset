# billingsmoore/trocr-small-tibetan-ocr-khyentsewangpo-karmapa8

## Resumen

TrOCR-small para OCR de tibetano es un modelo de vision-encoder-decoder derivado de `microsoft/trocr-small-stage1`, ajustado por billingsmoore para reconocimiento óptico de caracteres a nivel de línea sobre texto tibetano tipográfico e impreso en xilografía. El modelo parte de la arquitectura TrOCR-small (encoder DeiT-Small y decoder de 6 capas) con 28,7 millones de parámetros y sustituye el vocabulario de subpalabras del decoder por un vocabulario de caracteres tibetanos antes del ajuste fino.

El problema que resuelve es el OCR de una lengua de bajos recursos como el tibetano, donde los modelos multilingües genéricos rinden mal. Se ha entrenado de forma conjunta sobre dos corpus del Buddhist Digital Resource Center: KhyentseWangpo (texto tipográfico moderno) y Karmapa8 (impresión xilográfica), con 34.648 líneas de entrenamiento y 3.852 de test. Es relevante porque publica métricas a nivel de sílaba y palabra (CER, SER, BoTok-SWER, BERT-SWER, Gem-SWER) y evalúa configuraciones de cuantización de 8 y 4 bits, lo que facilita su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR-small: encoder DeiT-Small + decoder de 6 capas) |
| Parametros totales | 28.730.496 (28,7 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit y 4-bit post-entrenamiento con bitsandbytes (load_in_8bit / load_in_4bit con cómputo fp16); no tienen pesos separados |
| Idiomas soportados | Tibetano (bo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), más `config.json`, `generation_config.json`, `char_vocab.json`, `tokenizer_config.json`, `tokenizer.py`, `meta.json`, `history.json` |

## Arquitectura y entrenamiento

El modelo es un TrOCR-small completamente ajustado. El encoder es DeiT-Small y el decoder tiene 6 capas. Antes del ajuste fino se reemplaza el vocabulario de subpalabras del decoder por un vocabulario de caracteres tibetanos: se redimensionan y reinicializan aleatoriamente `embed_tokens` y `output_projection`, manteniendo el resto de pesos del checkpoint base. Las imágenes se redimensionan a 384x384 con el procesador del checkpoint base.

El entrenamiento es conjunto sobre KhyentseWangpo (tipográfico moderno) y Karmapa8 (xilografía). Cada dataset se divide 90/10 agrupando por página fuente, de modo que ninguna página aporta líneas a ambos splits; el conjunto de entrenamiento suma 34.648 líneas y el de test 3.852. Se realizaron 8.000 pasos con warmup del 12,5 % (1.000 pasos), tasa de aprendizaje 3,75e-5, tamaño de batch efectivo 32 (4 x 8 de acumulación de gradientes) con estados del optimizador AdamW en 8 bits y semilla 42. El presupuesto de pasos se escala con el número de datasets para mantener aproximadamente constante el número de pasadas por ejemplo.

## Capacidades

- Reconocimiento óptico de caracteres a nivel de línea sobre texto tibetano tipográfico e impreso en xilografía.
- Generación de texto a partir de imágenes (pipeline `image-to-text`).
- Tokenización por caracteres tibetanos mediante la clase `TibetanCharTokenizer` incluida en el repositorio.
- Decodificación greedy según el script de inferencia de referencia del bundle de entrenamiento.
- Evaluación a nivel de sílaba (SER) y de palabra tras segmentación (BoTok-SWER, BERT-SWER, Gem-SWER).
- No soporta tool calling, agentes, razonamiento multi-paso, visión general ni audio: es un modelo especializado de OCR.

## Casos de uso

- Digitalización de canon budista tibetano: el modelo convierte líneas escaneadas de xilografías (como Karmapa8) en texto tibetano, lo que permite indexar y buscar colecciones históricas que hasta ahora solo existían como imagen.
- Procesamiento de ediciones tipográficas modernas: para textos como KhyentseWangpo, el ajuste conjunto con datos xilográficos mantiene un CER de 0,2407 en el test combinado, adecuado para pipelines de digitalización de publicaciones recientes.
- Construcción de corpus para investigación lingüística: las salidas a nivel de línea y la tokenización por caracteres facilitan generar transcripciones alineadas con imágenes para estudios de filología tibetana.
- Despliegue en entornos con GPU modesta: con 28,7 M de parámetros y cuantización de 8 bits (CER 0,2516, apenas 1 punto peor que fp32), cabe en GPUs de consumo y en servidores sin aceleradores de gama alta.
- Evaluación comparativa de sistemas de OCR tibetano: el modelo sirve como referencia reproducible gracias a las métricas publicadas con intervalos bootstrap y a los outputs de test liberados.
- Integración en herramientas de lectura asistida: al ser un modelo pequeño y con licencia Apache 2.0, puede embeberse en aplicaciones de escritorio o web para ayudar a leer manuscritos y textos impresos tibetanos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test (3.852 líneas), promediados por línea tras eliminar espacios iniciales y finales; entre corchetes, intervalos bootstrap del 95 % (10.000 remuestreos). SER se calcula sobre sílabas delimitadas por tsheg; BoTok-SWER y BERT-SWER son tasas de error por palabra tras segmentar con botok y con `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER usa segmentación de Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 líneas.

| Configuracion | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| standard | 0,2407 [0,2357; 0,2469] | 0,4869 [0,4792; 0,4957] | 0,6153 [0,6074; 0,6237] | 0,6601 [0,6534; 0,6671] | 1,1981 [1,0931; 1,3157] |
| 8-bit | 0,2516 [0,2466; 0,2578] | 0,5089 [0,5010; 0,5178] | 0,6393 [0,6312; 0,6481] | 0,6878 [0,6810; 0,6947] | 1,2884 [1,1608; 1,4351] |
| 4-bit | 0,6481 [0,6442; 0,6532] | 1,1430 [1,1363; 1,1510] | 1,2519 [1,2440; 1,2612] | 1,2773 [1,2696; 1,2852] | 1,7019 [1,5411; 1,8778] |

No se han publicado en la información disponible resultados comparativos frente a otros modelos de OCR tibetano.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida por el tamaño (28,7 M de parámetros, repositorio de 0,1 GB). En fp32 el peso ronda los 115 MB; en 8 bits, unos 29 MB; en 4 bits, unos 14 MB, más el overhead de activaciones y del encoder de imagen a 384x384.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; funciona en A100, H100, RTX 4090, RTX 3090, RTX 3060 y GPUs integradas modestas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo actual e incluso en CPU para procesamiento por lotes.
- Opciones de despliegue: `transformers` (pipeline `image-to-text`), cuantización con bitsandbytes (8 y 4 bits); no se mencionan integraciones específicas con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| billingsmoore/trocr-small-tibetan-ocr-khyentsewangpo-karmapa8 | 28,7 M | No disponible | CER 0,2407; SER 0,4869 (test conjunto) | Apache 2.0 | Hugging Face |
| microsoft/trocr-small-stage1 (modelo base) | ~62 M (TrOCR-small estándar; dato no confirmado en la información disponible) | No disponible | No disponible para tibetano | No disponible en la información | Hugging Face |
| Otros modelos de OCR tibetano | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en tibetano (bo) y en OCR de líneas; no es un modelo de propósito general ni multilingüe.
- Las métricas son modestas: un CER de 0,2407 y un SER de 0,4869 implican que aproximadamente uno de cada cuatro caracteres y casi la mitad de las sílabas se reconocen con error en el test; no es apto para transcripción sin revisión humana.
- La cuantización de 4 bits degrada gravemente el rendimiento (CER 0,6481, SER 1,1430), por lo que no se recomienda para producción; la de 8 bits es una alternativa aceptable con una pérdida pequeña.
- El entrenamiento cubre solo dos dominios (tipográfico moderno y xilografía); el rendimiento sobre manuscritos, otros estilos de impresión o imágenes de baja calidad no está evaluado.
- El dataset Karmapa8 no declara licencia en su página, lo que puede afectar a la redistribución o al uso comercial de los pesos derivados; los pesos del modelo se publican bajo Apache 2.0, pero conviene revisar la atribución de datos.
- Riesgo de alucinación en OCR: el decoder generativo puede producir caracteres plausibles pero incorrectos en zonas degradadas de la imagen.
- El modelo no incluye segmentación de líneas; requiere un paso previo que recorte la imagen en líneas antes de la inferencia.
- La tokenización depende de la clase personalizada `TibetanCharTokenizer` incluida en el repositorio; no funciona con un tokenizador estándar de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/trocr-small-tibetan-ocr-khyentsewangpo-karmapa8
- Paper: https://arxiv.org/abs/2611.21303 (J. Moore y P. Lauren, "Syllable- and Word-Level Evaluation of Tibetan OCR", 2026)
- Outputs de evaluación: https://huggingface.co/datasets/billingsmoore/tibetan-ocr-eval-outputs
- Colección Tibetan OCR: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Bundle de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-bundle
- Dataset KhyentseWangpo: https://huggingface.co/datasets/BDRC/KhyentseWangpo
- Dataset Karmapa8: https://huggingface.co/datasets/BDRC/Karmapa8
- Modelo base: https://huggingface.co/microsoft/trocr-small-stage1
- Paquete `tibetan-wer`: https://pypi.org/project/tibetan-wer/
