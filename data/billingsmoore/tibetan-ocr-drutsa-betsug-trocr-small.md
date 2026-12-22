# billingsmoore/tibetan-ocr-drutsa-betsug-trocr-small

## Resumen

El modelo `billingsmoore/tibetan-ocr-drutsa-betsug-trocr-small` es un reconocedor óptico de caracteres (OCR) especializado en escritura tibetana manuscrita, desarrollado por J. Moore (billingsmoore) como parte de un estudio comparativo de OCR tibetano publicado en arXiv:2611.21303. Se trata de un ajuste fino completo de `microsoft/trocr-small-stage1` (arquitectura DeiT-Small como codificador visual y decodificador transformer de 6 capas), con el vocabulario de subpalabras del decodificador sustituido por un vocabulario de caracteres tibetanos.

El modelo está entrenado conjuntamente sobre dos estilos caligráficos: Drutsa (cursiva) y Betsug (semicursiva), con un total de 54.601 líneas de entrenamiento y 6.077 de test. Con 28,7 millones de parámetros y un repositorio de 0,1 GB, es un modelo muy ligero pensado para escenarios de bajos recursos y para servir como referencia en la evaluación de sistemas OCR tibetanos. Es relevante porque cubre un idioma y una tarea (OCR de manuscritos) con muy pocos modelos públicos disponibles, y porque el artículo asociado publica métricas a nivel de sílaba y palabra (CER, SER, SWER) con intervalos bootstrap.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (DeiT-Small encoder + decodificador transformer de 6 capas, TrOCR) |
| Parametros totales | 28.740.736 (28,7 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen-a-texto; entrada de imagen redimensionada a 384x384) |
| Tipos de cuantizacion | FP32/BF16 nativo; 8-bit y 4-bit mediante bitsandbytes en carga (configuraciones del articulo, sin pesos separados) |
| Idiomas soportados | Tibetano (bo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR: un codificador visual DeiT-Small que procesa la imagen de entrada (redimensionada a 384x384 por el procesador del checkpoint base) y un decodificador transformer de 6 capas que genera la transcripción carácter a carácter. Antes del ajuste fino se sustituyó el vocabulario de subpalabras del decodificador por un vocabulario de caracteres tibetanos: `embed_tokens` y `output_projection` se redimensionaron y reinicializaron aleatoriamente, conservando el resto de pesos del checkpoint base `microsoft/trocr-small-stage1`.

El ajuste fino se realizó conjuntamente sobre los conjuntos `openpecha/OCR-Drutsa` (cursiva) y `openpecha/OCR-Betsug` (semicursiva), con particiones 90/10 agrupadas por página de origen para evitar fugas entre entrenamiento y test. El entrenamiento usó 8.000 pasos con warmup del 12,5 % (1.000 pasos), tasa de aprendizaje 3,75e-5, batch efectivo de 32 (4 x 8 de acumulación de gradiente), optimizador AdamW en 8 bits y semilla 42. El presupuesto de pasos se escaló con el número de conjuntos para mantener constante el número de pasadas por ejemplo. Las configuraciones de 8 y 4 bits del artículo no se entrenaron por separado: son el mismo checkpoint cuantizado post-entrenamiento en tiempo de carga con bitsandbytes.

## Capacidades

- Reconocimiento óptico de caracteres manuscritos en escritura tibetana, en estilos cursivo (Drutsa) y semicursivo (Betsug).
- Transcripción imagen-a-texto a nivel de línea, con decodificación greedy según el script de inferencia del autor.
- Tokenización a nivel de carácter tibetano mediante la clase `TibetanCharTokenizer` incluida en el repositorio.
- Evaluación y métricas específicas del dominio tibetano (CER, SER, BoTok-SWER, BERT-SWER) a través del paquete `tibetan-wer`.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, visión general más allá del OCR ni modo de pensamiento.

## Casos de uso

- Digitalización de manuscritos budistas: el modelo transcribe líneas de textos tibetanos cursivos y semicursivos procedentes de colecciones como las del BDRC, reduciendo el trabajo manual de catalogación.
- Construcción de corpus para investigación lingüística: al producir transcripciones a nivel de línea y carácter, permite alimentar corpus tibetanos anotados para estudios filológicos o entrenamiento de modelos de lenguaje de bajos recursos.
- Evaluación comparativa de sistemas OCR: sirve como referencia ligera (28,7 M de parámetros) frente a modelos más grandes como Qwen3-VL en 4 bits, con métricas publicadas y reproducibles.
- Despliegue en entornos con recursos limitados: su tamaño reducido (0,1 GB de repositorio) permite ejecutarlo en CPU o en GPU de gama baja para digitalización en campo o en instituciones con infraestructura modesta.
- Integración en pipelines de procesamiento documental: el modelo se puede cargar con `transformers` (pipeline `image-to-text`) y encadenar con segmentadores de palabras tibetanas como `botok` para obtener transcripciones segmentadas.
- Anotación asistida de líneas manuscritas: combinado con el script de inferencia del autor, permite preanotar líneas para que revisores humanos corrijan, acelerando la creación de nuevos conjuntos de datos.
- Investigación en cuantización: las configuraciones de 8 y 4 bits publicadas permiten estudiar el impacto de la cuantización en OCR de bajos recursos (el CER pasa de 0,3044 en estándar a 0,3266 en 8 bits y 0,6776 en 4 bits).

## Benchmarks y rendimiento

Resultados en el split de test (6.077 líneas), promediados macro por línea tras eliminar espacios al inicio y al final; intervalos bootstrap del 95 % (10.000 remuestreos) entre corchetes. SER sobre sílabas delimitadas por tsheg; BoTok-SWER y BERT-SWER tras segmentación con `botok` y `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER con segmentación de Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 líneas.

| Configuracion | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| standard | 0,3044 [0,2946, 0,3142] | 0,4241 [0,4176, 0,4307] | 0,5271 [0,5202, 0,5339] | 0,5846 [0,5778, 0,5916] | 1,0448 [0,9462, 1,1585] |
| 8-bit | 0,3266 [0,3160, 0,3376] | 0,4382 [0,4316, 0,4447] | 0,5417 [0,5349, 0,5486] | 0,5995 [0,5927, 0,6064] | 1,0649 [0,9659, 1,1790] |
| 4-bit | 0,6776 [0,6659, 0,6902] | 0,9595 [0,9554, 0,9637] | 1,1105 [1,1052, 1,1158] | 1,0522 [1,0462, 1,0582] | 1,4876 [1,3607, 1,6341] |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (28,7 M de parámetros, unos 115 MB de pesos) más el overhead de activaciones del codificador visual a 384x384; en 8 bits aproximadamente la mitad y en 4 bits alrededor de un cuarto.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; funciona en RTX 3060, RTX 4090, A100, H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo y también en CPU; es viable en portátiles y dispositivos embebidos con memoria modesta.
- Opciones de despliegue: `transformers` (pipeline `image-to-text`), con cuantización vía bitsandbytes (`BitsAndBytesConfig`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tibetan-ocr-drutsa-betsug-trocr-small (este) | 28,7 M | Imagen 384x384; salida por línea | CER 0,3044 (estándar) | Apache 2.0 | Hugging Face |
| TrOCR-small (base, `microsoft/trocr-small-stage1`) | ~62 M (checkpoint base; el ajuste reporta 28,7 M) | Imagen; salida por línea | No entrenado en tibetano | MIT (checkpoint base) | Hugging Face |
| Otros checkpoints de la colección Tibetan OCR (CRNN, Easter2.0, TrOCR-base, Qwen3-VL 4-bit QLoRA) | Variable (desde decenas de M hasta miles de M) | Variable | Métricas publicadas en el mismo artículo | Variable | Colección `billingsmoore/tibetan-ocr` |

No se dispone de datos comparativos detallados de los demás checkpoints de la colección en la información proporcionada; el artículo arXiv:2611.21303 los evalúa bajo las mismas siete condiciones de escritura.

## Limitaciones y advertencias

- Solo cubre escritura tibetana en dos estilos manuscritos (Drutsa y Betsug); no está entrenado para otros idiomas ni para texto impreso.
- El CER de 0,3044 en configuración estándar indica que aproximadamente un 30 % de caracteres se reconocen incorrectamente, por lo que requiere revisión humana en producción.
- La cuantización a 4 bits degrada gravemente el rendimiento (CER 0,6776, SER 0,9595); no se recomienda para uso real.
- Riesgo de alucinación en la transcripción: como modelo generativo, puede producir caracteres o secuencias plausibles pero incorrectas, especialmente en líneas degradadas o con caligrafía atípica.
- El modelo está entrenado a nivel de línea; no realiza detección ni segmentación de líneas por sí mismo, por lo que necesita un paso previo de segmentación.
- Los datos de entrenamiento (OCR-Drutsa y OCR-Betsug) están bajo licencia ODC-By v1.0, que exige atribución; el modelo en sí es Apache 2.0, pero conviene revisar las obligaciones de atribución de los datos si se redistribuye.
- No se han publicado evaluaciones fuera del dominio de los dos conjuntos de entrenamiento; el rendimiento en otras colecciones o estilos caligráficos es desconocido.
- Las métricas Gem-SWER superan 1,0, lo que indica que la segmentación automática con Gemini introduce errores adicionales; deben interpretarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-drutsa-betsug-trocr-small
- Artículo: J. Moore and P. Lauren, "Syllable- and Word-Level Evaluation of Tibetan OCR," arXiv:2611.21303, 2026: https://arxiv.org/abs/2611.21303
- Colección Tibetan OCR: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Código de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo
- Dataset OCR-Drutsa: https://huggingface.co/datasets/openpecha/OCR-Drutsa
- Dataset OCR-Betsug: https://huggingface.co/datasets/openpecha/OCR-Betsug
- Modelo base: https://huggingface.co/microsoft/trocr-small-stage1
- Paquete de métricas: https://pypi.org/project/tibetan-wer/
- Segmentador BERT tibetano: https://huggingface.co/KoichiYasuoka/tibetan-bert-base-upos
