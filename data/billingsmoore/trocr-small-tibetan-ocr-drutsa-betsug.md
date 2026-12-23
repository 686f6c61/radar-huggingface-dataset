# billingsmoore/trocr-small-tibetan-ocr-drutsa-betsug

## Resumen

`billingsmoore/trocr-small-tibetan-ocr-drutsa-betsug` es un modelo de reconocimiento óptico de caracteres (OCR) a nivel de línea especializado en escritura tibetana manuscrita cursiva (drutsa) y semicursiva (betsug). Lo desarrolla el investigador Jacob Moore (usuario de Hugging Face `billingsmoore`) y se publica como parte del trabajo "Syllable- and Word-Level Evaluation of Tibetan OCR" (arXiv:2611.21303, 2026). Se trata de un fine-tuning completo de `microsoft/trocr-small-stage1`, un encoder-decoder visión-texto de 28,7 millones de parámetros (DeiT-Small como encoder y un decoder de 6 capas).

El problema que resuelve es la digitalización de texto tibetano manuscrito, un dominio de bajos recursos donde los OCR genéricos fallan de forma sistemática. La innovación principal es que el vocabulario de subpalabras del decoder se sustituye por un vocabulario de caracteres tibetanos antes del fine-tuning (se redimensionan y reinicializan `embed_tokens` y `output_projection`, manteniendo el resto de pesos), lo que adapta el modelo a la morfología del tibetano sin partir de un vocabulario multilingüe inadecuado.

Es relevante porque publica una evaluación rigurosa a nivel de sílaba y palabra (CER, SER, BoTok-SWER, BERT-SWER y Gem-SWER) con intervalos bootstrap, además de cuantizaciones de 8 y 4 bits evaluadas, lo que permite valorar el coste real de comprimir el modelo en un caso de uso de bajos recursos. El modelo es pequeño (0,1 GB de repositorio) y cabe en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR): encoder DeiT-Small + decoder transformer de 6 capas |
| Parametros totales | 28.740.736 (28,7 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (OCR a nivel de línea; la entrada es una imagen redimensionada a 384x384 y la salida es una secuencia de caracteres) |
| Tipos de cuantizacion | fp32/fp16 estándar, 8 bits y 4 bits post-entrenamiento con bitsandbytes (`load_in_8bit`, `load_in_4bit` con cómputo fp16); no hay pesos cuantizados separados |
| Idiomas soportados | Tibetano (`bo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR: un encoder de visión DeiT-Small procesa la imagen de la línea de texto (redimensionada a 384x384 por el procesador del checkpoint base) y un decoder autorregresivo de 6 capas genera la transcripción carácter a carácter. Partiendo de `microsoft/trocr-small-stage1`, se reemplaza el vocabulario de subpalabras del decoder por un vocabulario de caracteres tibetanos (`char_vocab.json`, tokenizador `TibetanCharTokenizer`), redimensionando y reinicializando aleatoriamente `embed_tokens` y `output_projection`; el resto de pesos se conserva y se hace fine-tuning completo.

El entrenamiento se realiza conjuntamente sobre dos corpus de escritura manuscrita curados por el Buddhist Digital Resource Center (BDRC) y publicados por OpenPecha: OCR-Drutsa (cursiva) y OCR-Betsug (semicursiva). Cada dataset se divide 90/10 agrupando por página de origen para evitar fuga de datos entre splits, dando un total de 54.601 líneas de entrenamiento y 6.077 líneas de test. El presupuesto de pasos se escala con el número de datasets para mantener aproximadamente constante el número de pasadas por ejemplo. Hiperparámetros: 8.000 pasos, warmup del 12,5 % (1.000 pasos), learning rate 3,75e-5, batch efectivo de 32 (4 x 8 de acumulación de gradiente), optimizador AdamW con estados en 8 bits y semilla 42. No se menciona RLHF ni DPO; es un fine-tuning supervisado de OCR.

## Capacidades

- Reconocimiento óptico de caracteres a nivel de línea sobre texto tibetano manuscrito cursivo (drutsa) y semicursivo (betsug).
- Transcripción a nivel de carácter mediante un vocabulario específico de caracteres tibetanos, no de subpalabras.
- Funciona con decodificación greedy (así se documenta en el script de inferencia del bundle de entrenamiento).
- Inferencia en precisión estándar, 8 bits y 4 bits mediante cuantización post-entrenamiento con bitsandbytes.
- Integración con la librería `transformers` (pipeline `image-to-text`), con tokenizador propio incluido en el repositorio (`tokenizer.py`).
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento: es un OCR de un solo paso imagen-a-texto.
- Capacidad multilingüe limitada al tibetano (`bo`).

## Casos de uso

- Digitalización de manuscritos budistas tibetanos: el modelo transcribe líneas de escritura cursiva y semicursiva de los corpus drutsa y betsug, adecuado para proyectos de preservación documental de BDRC y OpenPecha donde el volumen de páginas hace inviable la transcripción manual.
- Construcción de corpus de entrenamiento para modelos de lenguaje tibetanos: al transcribir líneas manuscritas con CER de 0,3044 en el conjunto de test, sirve como primera pasada para generar texto que luego se revisa manualmente, reduciendo el coste de anotación.
- Indexación y búsqueda de archivos históricos: transcribir líneas para alimentar índices de texto completo sobre colecciones digitalizadas, permitiendo búsquedas por sílaba o palabra en documentos previamente solo en imagen.
- Despliegue en hardware modesto o en el borde: con 28,7 M de parámetros y 0,1 GB de repositorio, puede ejecutarse en CPU o en GPUs de consumo para digitalización por lotes en entornos con recursos limitados.
- Evaluación comparativa de OCR tibetano: el modelo y sus métricas publicadas (CER, SER, BoTok-SWER, BERT-SWER, Gem-SWER con intervalos bootstrap) sirven como línea base reproducible para investigaciones sobre segmentación y OCR en lenguas de bajos recursos.
- Procesamiento de lotes en pipelines de investigación: el script de inferencia del bundle `tibetan-ocr-khyentsewangpo-bundle` documenta el preprocesado y la decodificación greedy, lo que facilita integrar el modelo en flujos batch de transcripción de páginas completas divididas en líneas.
- Estudio del impacto de la cuantización: las configuraciones de 8 y 4 bits están evaluadas, lo que permite decidir el compromiso entre precisión y memoria en producción (el 8 bits degrada el CER de 0,3044 a 0,3266; el 4 bits lo degrada a 0,6776).

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test (6.077 líneas), promediados por línea tras eliminar espacios al inicio y al final, con intervalos bootstrap del 95 % (10.000 remuestreos) entre corchetes. SER se calcula sobre sílabas delimitadas por tsheg; BoTok-SWER y BERT-SWER son tasas de error a nivel de palabra tras segmentar con botok y `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER usa segmentación de Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 líneas. Las métricas se calculan con el paquete `tibetan-wer`.

| Configuracion | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| standard | 0,3044 [0,2946, 0,3142] | 0,4241 [0,4176, 0,4307] | 0,5271 [0,5202, 0,5339] | 0,5846 [0,5778, 0,5916] | 1,0448 [0,9462, 1,1585] |
| 8-bit | 0,3266 [0,3160, 0,3376] | 0,4382 [0,4316, 0,4447] | 0,5417 [0,5349, 0,5486] | 0,5995 [0,5927, 0,6064] | 1,0649 [0,9659, 1,1790] |
| 4-bit | 0,6776 [0,6659, 0,6902] | 0,9595 [0,9554, 0,9637] | 1,1105 [1,1052, 1,1158] | 1,0522 [1,0462, 1,0582] | 1,4876 [1,3607, 1,6341] |

Estos resultados no están verificados (`verified: false` en el model-index) y no se han publicado comparaciones con otros modelos de OCR tibetano en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 28,7 M de parámetros, los pesos en fp32 ocupan aproximadamente 115 MB, en fp16 unos 57 MB y en 8 bits unos 29 MB; el consumo real lo domina el procesamiento de la imagen de 384x384 y los buffers de activación, no los pesos.
- GPU recomendadas: no requiere GPU dedicada. Cualquier GPU con más de 1-2 GB de VRAM es suficiente; también es viable en CPU para procesamiento por lotes.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (por ejemplo, series RTX 20/30/40, incluso modelos de gama baja) y en GPUs integradas.
- Opciones de despliegue: `transformers` (pipeline `image-to-text`), con soporte de bitsandbytes para 8 y 4 bits; el repositorio es compatible con endpoints (`endpoints_compatible`). No se documentan integraciones específicas con vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El modelo usa decodificación greedy por carácter, lo que implica una generación autorregresiva secuencial por línea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| billingsmoore/trocr-small-tibetan-ocr-drutsa-betsug | 28,7 M | Imagen 384x384, salida por línea | Tibetano | Apache 2.0 | CER 0,3044 en Drutsa+Betsug test |
| microsoft/trocr-small-stage1 (modelo base) | ~61 M (TrOCR-small estándar) | Imagen 384x384 | Inglés (preentrenado) | MIT (según el modelo base de Microsoft) | No disponible para tibetano |
| microsoft/trocr-base-stage1 | ~334 M | Imagen 384x384 | Inglés (preentrenado) | MIT (según el modelo base de Microsoft) | No disponible para tibetano |
| Otros OCR tibetanos de la colección del autor | No disponible | No disponible | Tibetano | No disponible | No disponible en la información proporcionada |

La comparación directa con alternativas de OCR tibetano no está disponible en la información proporcionada; el autor publica una colección de checkpoints de OCR tibetano (`billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d`) que podría servir de referencia, pero no se detallan sus métricas aquí.

## Limitaciones y advertencias

- El modelo está entrenado únicamente con escritura manuscrita cursiva (drutsa) y semicursiva (betsug); no se documenta su rendimiento en escritura impresa (uchen) ni en otros estilos.
- El CER de 0,3044 y el SER de 0,4241 indican una tasa de error alta para uso sin revisión humana: es adecuado como primera pasada, no como transcripción final automática.
- La cuantización a 4 bits degrada gravemente el rendimiento (CER 0,6776, SER 0,9595); no se recomienda para producción. La de 8 bits es una degradación moderada (CER 0,3266).
- Los resultados del model-index están marcados como no verificados (`verified: false`); son datos declarados por el autor.
- El vocabulario es exclusivamente de caracteres tibetanos: no puede transcribir texto en otros idiomas ni mezclas de escrituras.
- La evaluación se hace a nivel de línea sobre líneas ya segmentadas; el modelo no realiza detección ni segmentación de líneas en páginas completas.
- La licencia del modelo es Apache 2.0, pero los datos de entrenamiento (OCR-Drutsa y OCR-Betsug) están bajo ODC-By v1.0, que exige atribución al BDRC y a OpenPecha; conviene revisar las obligaciones de atribución en productos derivados.
- No se documentan sesgos específicos ni tasas de alucinación; en OCR, el riesgo principal es la sustitución de caracteres por otros visualmente similares, que las métricas de error capturan pero no desglosan por tipo.
- El modelo es de 2026 y tiene muy pocas descargas (38) y ningún like en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/trocr-small-tibetan-ocr-drutsa-betsug
- Paper: https://arxiv.org/abs/2611.21303 (J. Moore y P. Lauren, "Syllable- and Word-Level Evaluation of Tibetan OCR", 2026)
- Salidas de evaluación en test: https://huggingface.co/datasets/billingsmoore/tibetan-ocr-eval-outputs
- Colección de OCR tibetano: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Código de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-bundle
- Dataset OCR-Drutsa: https://huggingface.co/datasets/openpecha/OCR-Drutsa
- Dataset OCR-Betsug: https://huggingface.co/datasets/openpecha/OCR-Betsug
- Modelo base: https://huggingface.co/microsoft/trocr-small-stage1
- Paquete de métricas: https://pypi.org/project/tibetan-wer/
- Segmentador BERT tibetano: https://huggingface.co/KoichiYasuoka/tibetan-bert-base-upos
