# billingsmoore/tibetan-ocr-all4-trocr-small

## Resumen

`billingsmoore/tibetan-ocr-all4-trocr-small` es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura tibetana, desarrollado por J. Moore (billingsmoore) como parte de un estudio académico sobre evaluación de OCR tibetano a nivel de sílaba y palabra (arXiv:2611.21303). Se trata de un TrOCR-small (encoder DeiT-Small y decoder de 6 capas) afinado completamente sobre cuatro corpus distintos que cubren cuatro condiciones de escritura: tiposet moderno, impresión xilográfica, cursiva y semicursiva.

El modelo resuelve un problema de nicho con pocos recursos: la digitalización fiable de textos tibetanos en múltiples estilos caligráficos. Para ello sustituye el vocabulario de subpalabras del decoder por un vocabulario de caracteres tibetanos y reentrena conjuntamente sobre 89.249 líneas de entrenamiento y 9.929 de test. Con 28,7 millones de parámetros y un peso de repositorio de 0,1 GB, es un modelo muy ligero, desplegable en hardware modesto y con licencia Apache 2.0, lo que facilita su integración en pipelines de digitalización de archivos budistas y colecciones históricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR): encoder DeiT-Small + decoder transformer de 6 capas |
| Parametros totales | 28.752.512 (28,7 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (OCR por línea de imagen; resolución de entrada 384x384) |
| Tipos de cuantizacion | FP32/BF16/FP16 estándar; 8-bit y 4-bit post-entrenamiento con bitsandbytes (configuraciones evaluadas en el paper) |
| Idiomas soportados | Tibetano (bo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/trocr-small-stage1` y se afina completamente. La innovación principal respecto al checkpoint base es la sustitución del vocabulario de subpalabras del decoder por un vocabulario de caracteres tibetanos (`char_vocab.json`), con `embed_tokens` y `output_projection` redimensionados y reinicializados aleatoriamente mientras el resto de pesos se conserva. Las imágenes se redimensionan a 384x384 mediante el procesador del checkpoint base. El tokenizador es una clase propia, `TibetanCharTokenizer`, incluida en el repositorio.

El entrenamiento conjunto emplea cuatro datasets: KhyentseWangpo (tiposet moderno), Karmapa8 (impresión xilográfica), OCR-Drutsa (cursiva) y OCR-Betsug (semicursiva). Cada uno se divide 90/10 agrupando por página de origen para evitar fuga entre splits, resultando en 89.249 líneas de entrenamiento y 9.929 de test. El presupuesto de pasos se escala con el número de datasets para mantener constante el número de pasadas por ejemplo. Se entrenó durante 16.000 pasos con warmup del 12,5% (2.000 pasos), learning rate de 3,75e-5, batch efectivo de 32 (4 x 8 de acumulación de gradiente), optimizador AdamW en 8-bit y semilla 42. Las configuraciones de 8 y 4 bits del paper son cuantizaciones post-entrenamiento en tiempo de carga con bitsandbytes, no pesos entrenados por separado.

## Capacidades

- Reconocimiento de texto tibetano en imagen a nivel de línea, en cuatro estilos de escritura: tiposet moderno, xilográfico, cursiva y semicursiva.
- Transcripción a nivel de carácter con vocabulario tibetano dedicado (no subpalabras), lo que evita fragmentación arbitraria de sílabas.
- Evaluación y métricas a nivel de sílaba (SER) y de palabra tras segmentación con botok o BERT tibetano (BoTok-SWER, BERT-SWER, Gem-SWER).
- Inferencia con decodificación greedy sobre imágenes de 384x384.
- Cuantización post-entrenamiento a 8 y 4 bits con bitsandbytes para reducir huella de memoria.
- No dispone de tool calling, modo de razonamiento, capacidades de agente, visión general más allá del OCR ni soporte multilingüe fuera del tibetano.

## Casos de uso

- Digitalización de canon budista y colecciones BDRC: el modelo transcribe líneas de xilografías y tiposet moderno con CER de 0,21 en configuración estándar, adecuado para proyectos de preservación documental a gran escala donde se prioriza el coste por página.
- Reconocimiento de manuscritos cursivos y semicursivos: al haberse entrenado conjuntamente sobre Drutsa y Betsug, cubre estilos caligráficos que los OCR genéricos no manejan, útil en archivos monásticos y colecciones privadas.
- Pipeline de búsqueda full-text sobre corpus tibetanos: la salida a nivel de carácter con vocabulario tibetano permite indexar directamente en motores de búsqueda tras segmentación con botok, sin post-procesado de subpalabras.
- Extracción de texto en proyectos de humanidades digitales: el modelo y su código de entrenamiento e inferencia son públicos, lo que permite reproducir el pipeline de preprocesado y decodificación greedy del paper en nuevos corpus.
- Evaluación comparativa de sistemas OCR tibetanos: sirve como referencia reproducible (checkpoint incluido en la colección de 32 modelos del paper) para medir CER/SER de otros reconocedores en las mismas condiciones de test.
- Despliegue en entornos con recursos limitados: con 28,7 M de parámetros y 0,1 GB de pesos, puede ejecutarse en CPU o en GPU consumer para digitalización por lotes de bajo coste, e incluso cuantizado a 8 bits con pérdida mínima (CER 0,2174 frente a 0,2115).
- Integración en aplicaciones de lectura asistida de textos tibetanos: la inferencia por línea con imágenes de 384x384 encaja en un flujo de segmentación de página y reconocimiento secuencial.

## Benchmarks y rendimiento

Resultados en el split de test (9.929 líneas), media macro por línea tras eliminar espacios iniciales y finales; intervalos bootstrap del 95% (10.000 remuestreos) entre corchetes. SER sobre sílabas delimitadas por tsheg; BoTok-SWER y BERT-SWER tras segmentación con botok y `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER con segmentación de Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 líneas. Métricas calculadas con el paquete `tibetan-wer`.

| Configuración | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| standard | 0,2115 [0,2063, 0,2166] | 0,3546 [0,3497, 0,3596] | 0,4444 [0,4391, 0,4498] | 0,5152 [0,5099, 0,5204] | 0,9812 [0,8777, 1,1058] |
| 8-bit | 0,2174 [0,2121, 0,2226] | 0,3644 [0,3595, 0,3694] | 0,4572 [0,4519, 0,4626] | 0,5276 [0,5223, 0,5327] | 0,9817 [0,8941, 1,0784] |
| 4-bit | 0,6531 [0,6468, 0,6594] | 1,1225 [1,1173, 1,1281] | 1,1037 [1,0993, 1,1082] | 1,1128 [1,1054, 1,1204] | 1,5870 [1,4293, 1,7714] |

La cuantización a 8 bits degrada el CER en apenas 0,006 puntos absolutos, mientras que la de 4 bits lo degrada severamente (CER 0,6531), por lo que en producción conviene usar la versión estándar o, como mucho, 8 bits.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (28,7 M de parámetros, unos 115 MB de pesos más activaciones de imágenes 384x384); menos de 300 MB en 8 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo está pensado para CPU o GPU consumer (GTX 1660, RTX 3060, RTX 4090) y no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna, e incluso en CPU con latencia aceptable para procesamiento por lotes.
- Opciones de despliegue: transformers (librería nativa, pipeline `image-to-text`), cuantización con bitsandbytes (8/4 bits), exportación a ONNX para inferencia en CPU. No hay soporte oficial documentado para vLLM, llama.cpp u Ollama, al no ser un modelo de lenguaje generativo de texto.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un encoder-decoder pequeño por línea, se espera un throughput alto en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| billingsmoore/tibetan-ocr-all4-trocr-small | 28,7 M | Imagen 384x384, línea | CER 0,2115 (standard) | Apache 2.0 | Hugging Face |
| TrOCR-base (variante tibetana del mismo paper) | No disponible en la información proporcionada | Imagen, línea | No disponible en la información proporcionada | No disponible en la información proporcionada | Colección Tibetan OCR en Hugging Face |
| CRNN (variante tibetana del mismo paper) | No disponible en la información proporcionada | Imagen, línea | No disponible en la información proporcionada | No disponible en la información proporcionada | Colección Tibetan OCR en Hugging Face |
| Easter2.0 (variante tibetana del mismo paper) | No disponible en la información proporcionada | Imagen, línea | No disponible en la información proporcionada | No disponible en la información proporcionada | Colección Tibetan OCR en Hugging Face |
| Qwen3-VL 4-bit QLoRA (variante del mismo paper) | No disponible en la información proporcionada | Imagen, línea | No disponible en la información proporcionada | No disponible en la información proporcionada | Colección Tibetan OCR en Hugging Face |

El paper compara nueve configuraciones de reconocedor (CRNN, Easter2.0, TrOCR-small, TrOCR-base en estándar/8-bit/4-bit y Qwen3-VL 4-bit QLoRA) en siete condiciones de escritura, pero los resultados concretos de esos modelos no están incluidos en la información disponible; solo se publican las métricas de este checkpoint.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se limita a cuatro corpus (KhyentseWangpo, Karmapa8, Drutsa, Betsug); el rendimiento fuera de esas condiciones de escritura o de fuentes no representadas no está garantizado.
- Riesgo de alucinación: como todo OCR generativo, puede producir caracteres plausibles pero incorrectos en imágenes degradadas; el CER de 0,21 implica aproximadamente un 21% de errores a nivel de carácter en el test, insuficiente para transcripciones críticas sin revisión humana.
- Limitaciones de contexto o idioma: solo tibetano (bo); no reconoce otros idiomas ni mezclas de escritura. La entrada está fijada a 384x384, por lo que líneas muy largas o de baja resolución pueden degradar el resultado.
- Restricciones de licencia: el modelo es Apache 2.0, pero los datasets de entrenamiento tienen licencias propias (ODC-By v1.0 en tres de ellos y sin licencia declarada en Karmapa8), lo que conviene revisar si se redistribuyen derivados.
- Caveat de producción: la cuantización a 4 bits degrada gravemente el rendimiento (CER 0,6531); usar estándar o 8 bits. El modelo fue entrenado y evaluado en el marco de un paper; no hay evidencia de uso en producción a gran escala ni cifras de latencia publicadas.
- El tokenizador es una clase personalizada (`TibetanCharTokenizer`) incluida en el repo, por lo que la carga requiere `trust_remote_code=True` en transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-all4-trocr-small
- Paper: https://arxiv.org/abs/2611.21303
- Colección Tibetan OCR (32 checkpoints): https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Código de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo
- Dataset BDRC/KhyentseWangpo: https://huggingface.co/datasets/BDRC/KhyentseWangpo
- Dataset BDRC/Karmapa8: https://huggingface.co/datasets/BDRC/Karmapa8
- Dataset openpecha/OCR-Drutsa: https://huggingface.co/datasets/openpecha/OCR-Drutsa
- Dataset openpecha/OCR-Betsug: https://huggingface.co/datasets/openpecha/OCR-Betsug
- Paquete de métricas tibetan-wer: https://pypi.org/project/tibetan-wer/
- Modelo base: https://huggingface.co/microsoft/trocr-small-stage1
