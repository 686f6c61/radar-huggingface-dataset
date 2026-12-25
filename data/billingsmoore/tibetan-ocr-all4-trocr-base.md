# billingsmoore/tibetan-ocr-all4-trocr-base

## Resumen

`tibetan-ocr-all4-trocr-base` es un modelo de reconocimiento optico de caracteres (OCR) a nivel de linea para tibetano, desarrollado por Jacob Moore y Paula Lauren y publicado en el hub bajo el identificador `billingsmoore/tibetan-ocr-all4-trocr-base`. Se trata de un TrOCR-base (codificador BEiT-Base mas decodificador de 12 capas) afinado por completo sobre cuatro corpus de tibetano impreso, xilografia y escritura manuscrita, con un total de 281,6 millones de parametros. El vocabulario de subpalabras del decodificador se sustituye por un vocabulario de caracteres tibetanos antes del ajuste fino.

El modelo resuelve un problema practico: el OCR de tibetano es un caso de baja disponibilidad de recursos, con escasez de modelos especificos y una evaluacion habitualmente mal definida por la ausencia de segmentacion de palabras en la escritura tibetana. Este checkpoint entrena de forma conjunta sobre cuatro datasets (KhyentseWangpo, Karmapa8, OCR-Drutsa y OCR-Betsug) y se acompana de una evaluacion a nivel de silaba y de palabra (CER, SER, BoTok-SWER, BERT-SWER y Gem-SWER) publicada en el articulo arXiv:2611.21303.

Es relevante ahora porque ofrece una linea base reproducible y de licencia permisiva (Apache 2.0) para digitalizacion de colecciones tibetanas, con codigo de entrenamiento e inferencia publico y una comparativa cuantitativa de configuraciones en punto flotante, 8 bits y 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR-base: BEiT-Base como codificador + decodificador transformer de 12 capas) |
| Parametros totales | 281.708.288 (281,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: OCR a nivel de linea, entrada de imagen 384x384) |
| Tipos de cuantizacion | fp32/fp16 nativo; cuantizacion post-entrenamiento en tiempo de carga con bitsandbytes (8 bits y 4 bits con computo fp16) |
| Idiomas soportados | Tibetano (`bo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), mas `config.json`, `generation_config.json`, `char_vocab.json`, `tokenizer_config.json`, `tokenizer.py`, `meta.json`, `history.json` |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/trocr-base-stage1` y se afina por completo. La innovacion principal respecto al checkpoint base es la sustitucion del vocabulario de subpalabras del decodificador por un vocabulario de caracteres tibetanos: `embed_tokens` y `output_projection` se redimensionan y reinicializan de forma aleatoria, mientras que el resto de pesos se conservan. Las imagenes se redimensionan a 384x384 segun el procesador del checkpoint base. El tokenizador es `TibetanCharTokenizer`, definido en `tokenizer.py` con el vocabulario en `char_vocab.json`.

El entrenamiento es conjunto sobre cuatro datasets: KhyentseWangpo (tipografia moderna), Karmapa8 (xilografia), OCR-Drutsa (manuscrito cursivo) y OCR-Betsug (manuscrito semicursivo). Cada dataset se divide 90/10 agrupando por pagina de origen, de modo que ninguna pagina aporta lineas a ambas particiones; el conjunto de entrenamiento suma 89.249 lineas y el de test 9.929 lineas. El presupuesto de pasos se escala con el numero de datasets para mantener aproximadamente constante el numero de pasadas por ejemplo. La configuracion es de 16.000 pasos, warmup del 12,5 % (2.000 pasos), tasa de aprendizaje 2,5e-5, batch efectivo de 16 (2 x 8 de acumulacion) con estados del optimizador AdamW en 8 bits y semilla 42. No se menciona RLHF ni DPO: es un ajuste supervisado de OCR.

## Capacidades

- Reconocimiento optico de caracteres a nivel de linea sobre tibetano: texto impreso moderno, xilografia y escritura manuscrita cursiva y semicursiva.
- Generacion de transcripcion de texto a partir de imagen (pipeline `image-to-text`, tipo `vision-encoder-decoder`).
- Salida en caracteres tibetanos consistente con el vocabulario `char_vocab.json`.
- Compatible con endpoints del Hub (`endpoints_compatible`) y con la libreria `transformers`.
- Inferencia cuantizada en 8 y 4 bits mediante `BitsAndBytesConfig` para reducir requisitos de memoria.
- Evaluacion reproducible a nivel de silaba y de palabra con el paquete `tibetan-wer` (CER, SER, BoTok-SWER, BERT-SWER, Gem-SWER).
- No soporta tool calling, razonamiento multietapa ni capacidades de audio; no se declaran capacidades agente.

## Casos de uso

- Digitalizacion de colecciones BDRC y OpenPecha: el modelo transcribe lineas de xilografia y de manuscritos cursivos de los mismos dominios de entrenamiento, con un CER de 0,0944 en el test conjunto.
- Extraccion de texto de textos canonicos tibetanos tipografiados modernamente (KhyentseWangpo): adecuado porque el checkpoint incorpora tipografia moderna en su mezcla de entrenamiento.
- Procesamiento de fondos historicos xilografiados (Karmapa8): permite convertir imagenes de bloques impresos en texto plano sin entrenar un modelo especifico.
- Transcripcion de manuscritos cursivos y semicursivos: cubre los dos estilos caligraficos de Drutsa y Betsug, tareas habitualmente fuera del alcance de los OCR genericos.
- Creacion de corpus para investigacion o para entrenamiento posterior de modelos de lenguaje en tibetano: genera transcripciones a nivel de linea que pueden encadenarse a pipelines de segmentacion con Botok o con el modelo `KoichiYasuoka/tibetan-bert-base-upos`.
- Despliegue con restricciones de memoria: la configuracion en 8 bits mantiene un CER de 0,0901 con un consumo reducido frente a fp32, y permite ejecutar el modelo en entornos limitados.
- Evaluacion comparativa de metodos de OCR tibetano: el checkpoint y los ficheros de salida de evaluacion (`billingsmoore/tibetan-ocr-eval-outputs`) sirven de linea base reproducible.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el test conjunto de los cuatro datasets (9.929 lineas), con intervalos bootstrap del 95 % (10.000 remuestreos) entre corchetes. SER se calcula sobre silabas delimitadas por tsheg; BoTok-SWER y BERT-SWER son tasas de error a nivel de palabra tras segmentacion con botok y con `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER usa segmentacion de Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 lineas.

| Configuracion | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| standard | 0,0944 [0,0858; 0,1071] | 0,1371 [0,1333; 0,1410] | 0,1719 [0,1678; 0,1761] | 0,2591 [0,2543; 0,2638] | 0,5143 [0,4572; 0,5781] |
| 8-bit | 0,0901 [0,0855; 0,0951] | 0,1400 [0,1362; 0,1439] | 0,1757 [0,1716; 0,1799] | 0,2644 [0,2594; 0,2694] | 0,5479 [0,4761; 0,6297] |
| 4-bit | 0,1680 [0,1609; 0,1755] | 0,2472 [0,2418; 0,2528] | 0,3014 [0,2958; 0,3071] | 0,3925 [0,3865; 0,3988] | 0,7833 [0,6928; 0,8833] |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones directas con otros modelos de OCR tibetano.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp32 para los pesos (281,6 M de parametros); en torno a 0,56 GB en fp16/bf16; menos de 0,3 GB con cuantizacion de 8 bits y alrededor de 0,15 GB con 4 bits, mas overhead de activaciones y del procesador de imagenes.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente en 8 bits o fp16. Para lotes grandes o fine-tuning completo conviene una A100, H100 o L40S; para investigacion y despliegue ligero, RTX 4090 o RTX 3090.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y tarjetas con 4 GB o mas; en cuantizacion de 8 o 4 bits puede ejecutarse incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (referencia del autor, con `inference.py` en el bundle de codigo) y endpoints del Hub; tambien es viable exportar a ONNX o usar servidores de inferencia compatibles con modelos vision-encoder-decoder.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La decodificacion es greedy segun el script de inferencia del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tibetan-ocr-all4-trocr-base | 281,6 M | no aplica (384x384 por linea) | CER 0,0944; SER 0,1371 (test all4) | Apache 2.0 | Hugging Face, pesos safetensors y codigo publico |
| microsoft/trocr-base-stage1 | ~334 M (base de partida) | no aplica | no disponible sobre tibetano (vocabulario sin caracteres tibetanos) | MIT | Hugging Face |
| OCRs genericos multilenguaje (p. ej. variantes de TrOCR o Tesseract) | no disponible | no aplica | no disponible en la informacion | variable | no disponible |

No se dispone en la informacion proporcionada de resultados comparativos con otros OCR tibetanos, por lo que no se pueden ofrecer cifras contrastadas.

## Limitaciones y advertencias

- Ambito restringido: el modelo trabaja a nivel de linea y esta entrenado sobre imagenes de 384x384; imagenes con paginas completas o lineas muy largas requeriran recorte previo.
- Cobertura de dominios limitada: solo se evalua sobre los cuatro datasets de entrenamiento, con estilos tipograficos y caligraficos concretos; el rendimiento fuera de esos dominios no esta documentado.
- Riesgo de alucinacion caracteristica de modelos secuenciales de OCR: en lineas borrosas o danadas puede generar caracteres plausibles ausentes en la imagen.
- Las metricas de la model card estan marcadas como no verificadas (`verified: false`) en el model-index; son resultados declarados por el autor.
- La cuantizacion de 4 bits degrada notablemente la precision (CER 0,1680 frente a 0,0944 en estandar) y no debe usarse en produccion si se exige calidad maxima.
- Las metricas Gem-SWER tienen intervalos de confianza amplios (subconjunto de 500 lineas) y no son directamente comparables con las calculadas sobre el test completo.
- Restricciones de licencia de datos: el modelo es Apache 2.0, pero los datasets de entrenamiento incluyen ODC-By v1.0 y Karmapa8 sin licencia declarada en su pagina; conviene revisar la atribucion antes de uso comercial de los datos derivados.
- La lengua soportada es exclusivamente tibetano (`bo`); no hay soporte declarado para otras lenguas ni para mezcla de scripts.
- Para usos con segmentacion de palabras hay una dependencia externa (botok o `KoichiYasuoka/tibetan-bert-base-upos`) cuyo comportamiento afecta a las metricas de palabra.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-all4-trocr-base
- Articulo: J. Moore y P. Lauren, "Syllable- and Word-Level Evaluation of Tibetan OCR", arXiv:2611.21303 (2026): https://arxiv.org/abs/2611.21303
- Salidas de evaluacion del test: https://huggingface.co/datasets/billingsmoore/tibetan-ocr-eval-outputs
- Coleccion con todos los checkpoints: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Codigo de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-bundle
- Dataset BDRC/KhyentseWangpo: https://huggingface.co/datasets/BDRC/KhyentseWangpo
- Dataset BDRC/Karmapa8: https://huggingface.co/datasets/BDRC/Karmapa8
- Dataset openpecha/OCR-Drutsa: https://huggingface.co/datasets/openpecha/OCR-Drutsa
- Dataset openpecha/OCR-Betsug: https://huggingface.co/datasets/openpecha/OCR-Betsug
- Paquete de evaluacion `tibetan-wer`: https://pypi.org/project/tibetan-wer/
- Modelo base: https://huggingface.co/microsoft/trocr-base-stage1
