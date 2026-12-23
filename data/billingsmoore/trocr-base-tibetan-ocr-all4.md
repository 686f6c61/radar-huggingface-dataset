# billingsmoore/trocr-base-tibetan-ocr-all4

## Resumen

TrOCR-base para OCR de tibetano es un modelo de visión y lenguaje desarrollado por Jacob Moore (usuario `billingsmoore`) que resuelve el reconocimiento de texto tibetano impreso y manuscrito a nivel de línea. Se construye sobre `microsoft/trocr-base-stage1`, un modelo vision-encoder-decoder formado por un encoder BEiT-Base y un decoder de 12 capas, y ha sido ajustado completamente con un vocabulario de caracteres tibetanos que sustituye al vocabulario de subpalabras original. Cuenta con 281,6 millones de parámetros y procesa imágenes redimensionadas a 384x384 píxeles.

El modelo se entrena de forma conjunta sobre cuatro corpus tibetanos que cubren tipografía moderna, impresión xilográfica, escritura cursiva y semicursiva, lo que le permite abordar la variabilidad de estilos de un idioma con recursos limitados. Su relevancia radica en que el tibetano es un idioma de bajos recursos con poca cobertura en sistemas OCR comerciales, y este checkpoint ofrece una alternativa abierta (licencia Apache 2.0) con métricas publicadas de CER y errores a nivel de sílaba y palabra.

La evaluación se realiza sobre 9.929 líneas de test con métricas específicas para tibetano (CER, SER, BoTok-SWER, BERT-SWER y Gem-SWER), lo que facilita la comparación reproducible con otros sistemas de OCR para este idioma.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (encoder BEiT-Base + decoder transformer de 12 capas) |
| Parámetros totales | 281.708.288 (281,6 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (OCR a nivel de línea, sin contexto textual) |
| Tipos de cuantización | 8-bit y 4-bit post-entrenamiento con bitsandbytes al cargar el modelo |
| Idiomas soportados | Tibetano (bo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/trocr-base-stage1` y se ajusta completamente. La innovación principal consiste en reemplazar el vocabulario de subpalabras del decoder por un vocabulario de caracteres tibetanos: las matrices `embed_tokens` y `output_projection` se redimensionan y reinicializan aleatoriamente, mientras que el resto de los pesos se conservan del checkpoint base. Las imágenes se redimensionan a 384x384 mediante el procesador del checkpoint base.

El entrenamiento se realiza de forma conjunta sobre cuatro datasets: KhyentseWangpo (tipografía moderna), Karmapa8 (impresión xilográfica), OCR-Drutsa (manuscrito cursivo) y OCR-Betsug (manuscrito semicursivo). Cada dataset se divide 90/10 agrupando por página de origen para evitar fugas entre particiones, lo que da un total de 89.249 líneas de entrenamiento y 9.929 de test. Se ejecutan 16.000 pasos con un warmup del 12,5% (2.000 pasos), tasa de aprendizaje 2,5e-5, tamaño de lote efectivo de 16 (batch 2 x 8 de acumulación de gradientes) y optimizador AdamW en 8 bits. El presupuesto de pasos se escala con el número de datasets para mantener aproximadamente constante el número de pasadas por ejemplo. La decodificación en inferencia es greedy.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) a nivel de línea en tibetano, tanto impreso como manuscrito.
- Manejo de múltiples estilos de escritura: tipografía moderna, xilografía, cursiva y semicursiva.
- Generación de texto a partir de imagen (pipeline `image-to-text`).
- Tokenización a nivel de carácter tibetano mediante la clase `TibetanCharTokenizer`.
- Compatibilidad con cuantización post-entrenamiento en 8 y 4 bits vía bitsandbytes.
- Evaluación reproducible con métricas específicas: CER, SER, BoTok-SWER, BERT-SWER y Gem-SWER.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni soporte multimodal más allá de imagen a texto.

## Casos de uso

- Digitalización de textos budistas xilográficos: el modelo reconoce líneas de Karmapa8 (impresión xilográfica) con CER del 9,4%, adecuado para proyectos de preservación digital de colecciones históricas del BDRC.
- Transcripción de manuscritos cursivos tibetanos: entrenado sobre OCR-Drutsa y OCR-Betsug, permite procesar colecciones de escritura cursiva y semicursiva que los OCR genéricos no cubren.
- Construcción de corpus paralelos para investigación lingüística: la salida a nivel de línea con tokenización por carácter facilita la alineación y el análisis de textos tibetanos para estudios filológicos.
- Alimentación de pipelines de búsqueda documental: integrado con el tokenizador `TibetanCharTokenizer` y la segmentación con botok, permite indexar textos tibetanos digitalizados para motores de búsqueda.
- Evaluación comparativa de sistemas OCR: el modelo sirve como referencia abierta con métricas publicadas (CER, SER, BoTok-SWER) para comparar nuevos sistemas de OCR tibetano.
- Procesamiento por lotes en entornos con recursos limitados: la cuantización en 8 bits mantiene el CER en 0,0901 y reduce el consumo de memoria, útil para desplegar el modelo en GPUs de gama media.
- Digitalización de alto rendimiento en servidores: el checkpoint estándar con 281,6 M de parámetros se ejecuta en GPU de consumo y permite procesar miles de líneas por hora en pipelines de digitalización masiva.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test conjunto de los cuatro datasets (9.929 líneas), con intervalos de confianza bootstrap al 95% entre corchetes:

| Configuración | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| standard | 0,0944 [0,0858, 0,1071] | 0,1371 [0,1333, 0,1410] | 0,1719 [0,1678, 0,1761] | 0,2591 [0,2543, 0,2638] | 0,5143 [0,4572, 0,5781] |
| 8-bit | 0,0901 [0,0855, 0,0951] | 0,1400 [0,1362, 0,1439] | 0,1757 [0,1716, 0,1799] | 0,2644 [0,2594, 0,2694] | 0,5479 [0,4761, 0,6297] |
| 4-bit | 0,1680 [0,1609, 0,1755] | 0,2472 [0,2418, 0,2528] | 0,3014 [0,2958, 0,3071] | 0,3925 [0,3865, 0,3988] | 0,7833 [0,6928, 0,8833] |

Las métricas se calculan con el paquete `tibetan-wer`. SER se mide sobre sílabas delimitadas por tsheg; BoTok-SWER y BERT-SWER son tasas de error a nivel de palabra tras segmentación con botok y `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER usa segmentación de Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 líneas. La cuantización en 8 bits mantiene el rendimiento (CER ligeramente inferior), mientras que la de 4 bits degrada notablemente (CER 0,1680).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp32 (tamaño del repo), alrededor de 0,6 GB en fp16, y valores inferiores con cuantización 8-bit o 4-bit.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funcionan RTX 4090, RTX 3090, A100, H100 y GPUs de consumo como RTX 3060 o superiores.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con más de 2 GB de VRAM.
- Opciones de despliegue: transformers (con `BitsAndBytesConfig` para 8/4 bits), endpoints compatibles del Hub; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (tibetano) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| billingsmoore/trocr-base-tibetan-ocr-all4 | 281,6 M | No aplica (línea) | 0,0944 (standard) | Apache 2.0 | Hugging Face |
| microsoft/trocr-base-stage1 | ~334 M | No aplica (línea) | No disponible (no entrenado en tibetano) | MIT | Hugging Face |
| Otros OCR tibetanos | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo base `microsoft/trocr-base-stage1` no está entrenado en tibetano y su vocabulario de subpalabras no cubre caracteres tibetanos, por lo que no es directamente comparable en CER. No se han identificado en la información proporcionada otros modelos OCR tibetanos abiertos con métricas publicadas para una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en tibetano (código `bo`); no reconoce otros idiomas ni escrituras.
- La cuantización en 4 bits degrada el CER de 0,0944 a 0,1680, por lo que no se recomienda para producción si se requiere precisión.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- El dataset Karmapa8 no declara licencia en su página, lo que puede afectar a la redistribución o uso comercial derivado de los datos de entrenamiento.
- El modelo procesa imágenes a nivel de línea; no está diseñado para documentos completos ni para detección de layout.
- Riesgo de alucinación en líneas con baja calidad de imagen o estilos de escritura no representados en el entrenamiento.
- La licencia Apache 2.0 permite uso comercial del modelo, pero las condiciones de los datasets de entrenamiento deben revisarse por separado.
- No se documentan sesgos específicos más allá de la cobertura limitada a los cuatro estilos de escritura incluidos en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/trocr-base-tibetan-ocr-all4
- Paper: https://arxiv.org/abs/2611.21303
- Salidas de evaluación: https://huggingface.co/datasets/billingsmoore/tibetan-ocr-eval-outputs
- Colección de checkpoints OCR tibetanos: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Código de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-bundle
- Dataset KhyentseWangpo: https://huggingface.co/datasets/BDRC/KhyentseWangpo
- Dataset Karmapa8: https://huggingface.co/datasets/BDRC/Karmapa8
- Dataset OCR-Drutsa: https://huggingface.co/datasets/openpecha/OCR-Drutsa
- Dataset OCR-Betsug: https://huggingface.co/datasets/openpecha/OCR-Betsug
- Paquete tibetan-wer: https://pypi.org/project/tibetan-wer/
- Modelo base: https://huggingface.co/microsoft/trocr-base-stage1
