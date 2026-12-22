# billingsmoore/tibetan-ocr-drutsa-betsug-trocr-base

## Resumen

`billingsmoore/tibetan-ocr-drutsa-betsug-trocr-base` es un modelo de reconocimiento óptico de caracteres (OCR) para escritura tibetana, desarrollado por J. Moore (billingsmoore) en el marco de un trabajo de investigación publicado en arXiv (2611.21303). Se trata de un TrOCR-base completamente ajustado (fine-tuned) sobre el checkpoint `microsoft/trocr-base-stage1`, con el vocabulario de subpalabras del decodificador sustituido por un vocabulario de caracteres tibetanos. El modelo está especializado en dos estilos de escritura manuscrita: Drutsa (cursiva) y Betsug (semicursiva).

El modelo resuelve un problema de baja disponibilidad de recursos: el OCR para escritura tibetana manuscrita cuenta con muy pocos modelos públicos y datasets anotados. Con 281,6 millones de parámetros y una arquitectura visión-codificador/decodificador de tipo transformer, ofrece una alternativa ligera (1,1 GB en el repositorio) frente a modelos de visión-lenguaje de mayor tamaño como Qwen3-VL. Es relevante ahora porque forma parte de una colección de 32 checkpoints que cubren nueve configuraciones de reconocedor y siete condiciones de escritura, con evaluación sistemática a nivel de sílaba y palabra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR-base: encoder BEiT-Base + decoder transformer de 12 capas) |
| Parametros totales | 281.661.184 (281,6 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (modelo de OCR; procesa imágenes de 384x384 y genera secuencias de caracteres) |
| Tipos de cuantizacion | FP32/BF16 nativo; 8-bit y 4-bit vía bitsandbytes en tiempo de carga (cuantización post-entrenamiento, sin pesos separados) |
| Idiomas soportados | Tibetano (bo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), más `config.json`, `generation_config.json`, `char_vocab.json`, `tokenizer.py` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR-base: un encoder de visión BEiT-Base y un decoder transformer de 12 capas. Antes del ajuste fino se sustituyó el vocabulario de subpalabras del decoder por un vocabulario de caracteres tibetanos, redimensionando y reinicializando aleatoriamente `embed_tokens` y `output_projection`, mientras que el resto de pesos se conservaron. Las imágenes se redimensionan a 384x384 mediante el procesador del checkpoint base.

El entrenamiento se realizó de forma conjunta sobre los datasets `openpecha/OCR-Drutsa` (escritura cursiva) y `openpecha/OCR-Betsug` (escritura semicursiva), ambos curados por el Buddhist Digital Resource Center y publicados por OpenPecha bajo licencia ODC-By 1.0. Cada dataset se dividió 90/10 agrupando por página de origen para evitar fugas entre particiones, resultando en 54.601 líneas de entrenamiento y 6.077 de test. Se ejecutaron 8.000 pasos con warmup del 12,5 % (1.000 pasos), tasa de aprendizaje 2,5e-5, batch efectivo de 16 (2 x 8 de acumulación de gradiente), optimizador AdamW en 8 bits y semilla 42. El presupuesto de pasos se escaló con el número de datasets para mantener constante el número de pasadas por ejemplo.

## Capacidades

- Reconocimiento de texto manuscrito tibetano en dos estilos: Drutsa (cursiva) y Betsug (semicursiva).
- Conversión de imagen a texto (pipeline `image-to-text`) línea a línea.
- Tokenización a nivel de carácter tibetano mediante la clase `TibetanCharTokenizer` incluida en el repositorio.
- Decodificación greedy según el script de inferencia de referencia del autor.
- Evaluación a nivel de sílaba (SER) y de palabra (BoTok-SWER, BERT-SWER, Gem-SWER) mediante el paquete `tibetan-wer`.
- No dispone de tool calling, modo de razonamiento, capacidades de agente ni soporte multimodal más allá de la lectura de imágenes.

## Casos de uso

- Digitalización de manuscritos budistas: el modelo convierte líneas escaneadas de textos en Drutsa o Betsug a texto tibetano, adecuado para archivos y bibliotecas que digitalizan colecciones del BDRC.
- Construcción de corpus para investigación lingüística: permite transcribir automáticamente grandes volúmenes de manuscritos tibetanos para alimentar estudios de filología o entrenamiento de modelos de lenguaje en tibetano.
- Preservación cultural y patrimonial: instituciones con fondos manuscritos pueden aplicar OCR masivo con un modelo de 281,6 M de parámetros que cabe en hardware modesto.
- Integración en pipelines de edición crítica: combinado con el paquete `tibetan-wer` y herramientas de segmentación como botok, sirve para comparar transcripciones y detectar discrepancias.
- Investigación en OCR de bajos recursos: sirve como línea base reproducible (con código de entrenamiento e inferencia públicos) para comparar con CRNN, Easter2.0, TrOCR-small o Qwen3-VL.
- Despliegue en entornos con recursos limitados: las variantes 8-bit y 4-bit vía bitsandbytes permiten ejecutar el modelo en GPUs de gama media o consumer con pérdida acotada de precisión (CER de 0,1456 en 8-bit frente a 0,1427 en estándar).
- Procesamiento por lotes de líneas de texto: el script de inferencia del autor facilita el procesamiento línea a línea de páginas completas segmentadas previamente.

## Benchmarks y rendimiento

Evaluación sobre el split de test (6.077 líneas), con medias macro por línea tras eliminar espacios iniciales y finales, e intervalos bootstrap del 95 % (10.000 remuestreos) entre corchetes. SER se calcula sobre sílabas delimitadas por tsheg; BoTok-SWER y BERT-SWER usan segmentación con botok y `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER usa segmentación de Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 líneas.

| Configuración | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| standard | 0,1427 [0,1342; 0,1528] | 0,1860 [0,1810; 0,1911] | 0,2330 [0,2273; 0,2388] | 0,3267 [0,3202; 0,3333] | 0,7367 [0,6307; 0,8677] |
| 8-bit | 0,1456 [0,1388; 0,1526] | 0,1905 [0,1855; 0,1956] | 0,2379 [0,2323; 0,2437] | 0,3302 [0,3238; 0,3368] | 0,7756 [0,6578; 0,9137] |
| 4-bit | 0,2199 [0,2117; 0,2288] | 0,3100 [0,3036; 0,3164] | 0,3740 [0,3673; 0,3809] | 0,4561 [0,4491; 0,4630] | 0,9307 [0,8333; 1,0432] |

La cuantización a 8 bits apenas degrada el rendimiento (CER 0,1456 frente a 0,1427), mientras que la cuantización a 4 bits incrementa el CER hasta 0,2199 y el SER hasta 0,3100.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión completa (FP32), alrededor de 1,1 GB de pesos más overhead de activaciones; en 8-bit, aproximadamente 0,3 GB de pesos; en 4-bit, aproximadamente 0,15 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para precisión completa; el modelo cabe holgadamente en GPUs consumer como RTX 3060, RTX 4090 o incluso GPUs integradas con suficiente memoria.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna, y también en CPU para procesamiento por lotes sin requisitos de latencia estrictos.
- Opciones de despliegue: `transformers` con el procesador y el tokenizer incluidos; cuantización vía bitsandbytes (`BitsAndBytesConfig(load_in_8bit=True)` o `load_in_4bit=True` con cómputo en fp16); no se mencionan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tibetan-ocr-drutsa-betsug-trocr-base | 281,6 M | Imágenes 384x384 | 0,1427 (estándar) | Apache 2.0 | Hugging Face |
| TrOCR-small (variante del mismo estudio) | No disponible | No disponible | No disponible | No disponible | Colección Tibetan OCR |
| CRNN (variante del mismo estudio) | No disponible | No disponible | No disponible | No disponible | Colección Tibetan OCR |
| Easter2.0 (variante del mismo estudio) | No disponible | No disponible | No disponible | No disponible | Colección Tibetan OCR |
| Qwen3-VL 4-bit QLoRA (variante del mismo estudio) | No disponible | No disponible | No disponible | No disponible | Colección Tibetan OCR |

El paper de referencia (arXiv:2611.21303) compara nueve configuraciones de reconocedor (CRNN, Easter2.0, TrOCR-small y TrOCR-base en estándar/8-bit/4-bit, y Qwen3-VL 4-bit QLoRA) en siete condiciones de escritura, pero los resultados concretos de los modelos alternativos no están incluidos en la información disponible.

## Limitaciones y advertencias

- El modelo está entrenado únicamente para tibetano y para dos estilos de escritura (Drutsa y Betsug); no se ha evaluado en otras condiciones de escritura ni en otros idiomas.
- Riesgo de alucinación en OCR: como todo modelo generativo de imagen a texto, puede producir caracteres plausibles pero incorrectos en regiones borrosas, dañadas o con iluminación deficiente.
- La cuantización a 4 bits degrada notablemente la precisión (CER de 0,2199 frente a 0,1427), por lo que no se recomienda para producción con requisitos de exactitud.
- El vocabulario del decoder se reinicializó aleatoriamente antes del ajuste fino, lo que implica que el modelo no conserva capacidades multilingües del checkpoint base.
- La licencia Apache 2.0 permite uso comercial, pero los datasets de entrenamiento (OCR-Drutsa y OCR-Betsug) están bajo ODC-By 1.0, que exige atribución; conviene revisar las obligaciones de atribución en productos derivados.
- El modelo procesa líneas individuales; requiere una etapa previa de segmentación de página a línea.
- No se han publicado datos de latencia, throughput ni requisitos de hardware verificados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-drutsa-betsug-trocr-base
- Paper de referencia: https://arxiv.org/abs/2611.21303
- Colección Tibetan OCR: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Código de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo
- Dataset OCR-Drutsa: https://huggingface.co/datasets/openpecha/OCR-Drutsa
- Dataset OCR-Betsug: https://huggingface.co/datasets/openpecha/OCR-Betsug
- Paquete tibetan-wer: https://pypi.org/project/tibetan-wer/
- Modelo base: https://huggingface.co/microsoft/trocr-base-stage1
- Tokenizer de segmentación BERT: https://huggingface.co/KoichiYasuoka/tibetan-bert-base-upos
