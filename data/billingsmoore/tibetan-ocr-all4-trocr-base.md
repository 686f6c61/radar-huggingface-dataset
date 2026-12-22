# billingsmoore/tibetan-ocr-all4-trocr-base

## Resumen

`billingsmoore/tibetan-ocr-all4-trocr-base` es un modelo de reconocimiento óptico de caracteres (OCR) para tibetano, desarrollado por J. Moore y P. Lauren en el marco del artículo "Syllable- and Word-Level Evaluation of Tibetan OCR" (arXiv:2611.21303). Se trata de un TrOCR-base (encoder BEiT-Base y decoder de 12 capas) afinado completamente sobre cuatro corpus de distinta tipología de escritura tibetana: tiposet moderno (KhyentseWangpo), xilografía (Karmapa8), cursiva (Drutsa) y semicursiva (Betsug).

El modelo sustituye el vocabulario de subpalabras del decoder por un vocabulario de caracteres tibetanos y se entrena de forma conjunta sobre los cuatro conjuntos, con 89.249 líneas de entrenamiento y 9.929 de test. Es relevante porque aborda un idioma de bajos recursos con una arquitectura encoder-decoder ligera (281,7 millones de parámetros) que puede ejecutarse en GPU de consumo, y porque publica métricas a nivel de carácter, sílaba y palabra con intervalos de confianza bootstrap, algo poco habitual en OCR de lenguas de bajos recursos.

Forma parte de una colección de 32 checkpoints que cubren nueve configuraciones de reconocedor (CRNN, Easter2.0, TrOCR-small y TrOCR-base en precisión estándar, 8 bits y 4 bits, y Qwen3-VL 4 bits con QLoRA) y siete condiciones de escritura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR-base: encoder BEiT-Base + decoder transformer de 12 capas) |
| Parametros totales | 281.708.288 (281,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen a texto; la longitud de secuencia de salida no se especifica en la información proporcionada) |
| Tipos de cuantizacion | Estándar (fp32/fp16), 8 bits y 4 bits mediante bitsandbytes en tiempo de carga (`BitsAndBytesConfig`) |
| Idiomas soportados | Tibetano (`bo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), más `config.json`, `generation_config.json`, `char_vocab.json`, `tokenizer_config.json`, `tokenizer.py`, `meta.json` y `history.json` |
| Modelo base | `microsoft/trocr-base-stage1` |
| Resolución de entrada | 384 x 384 píxeles (procesador del checkpoint base) |
| Tamaño del repositorio | 1,1 GB |
| Pipeline | `image-to-text` |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR: un encoder de visión BEiT-Base que procesa la imagen de entrada redimensionada a 384 x 384 y un decoder transformer de 12 capas que genera la secuencia de texto. Antes del ajuste fino se reemplaza el vocabulario de subpalabras del decoder por un vocabulario de caracteres tibetanos: las matrices `embed_tokens` y `output_projection` se redimensionan y se reinicializan aleatoriamente, mientras que el resto de los pesos se conserva. El tokenizador es `TibetanCharTokenizer`, definido en `tokenizer.py` y respaldado por `char_vocab.json`.

El entrenamiento se realiza de forma conjunta sobre cuatro datasets de escritura tibetana: KhyentseWangpo (tiposet moderno), Karmapa8 (xilografía), Drutsa (cursiva) y Betsug (semicursiva). Cada conjunto se divide 90/10 agrupando por página de origen, de modo que ninguna página aporta líneas a ambas particiones; los conjuntos de entrenamiento y test son la concatenación de las particiones de cada componente, con 89.249 líneas de entrenamiento y 9.929 de test. El presupuesto de pasos se escala con el número de datasets para mantener aproximadamente constante el número de pasadas sobre cada ejemplo.

Hiperparámetros: 16.000 pasos, warmup del 12,5 % (2.000 pasos), tasa de aprendizaje 2,5e-5, tamaño de lote efectivo 16 (2 x 8 con acumulación de gradiente), optimizador AdamW con estados en 8 bits y semilla 42. Las variantes de 8 y 4 bits no se entrenan por separado: son este mismo checkpoint cuantizado a posteriori en tiempo de carga con bitsandbytes (4 bits con cómputo en fp16).

## Capacidades

- Reconocimiento de texto tibetano en imagen (OCR de imagen a texto) en cuatro estilos de escritura: tiposet moderno, xilografía, cursiva y semicursiva.
- Generación de transcripciones a nivel de carácter tibetano mediante decodificación greedy, según el script de inferencia publicado.
- Manejo de vocabulario específico de caracteres tibetanos, incluido el separador de sílabas tsheg.
- Evaluación a nivel de carácter (CER), sílaba (SER) y palabra (BoTok-SWER, BERT-SWER, Gem-SWER), con el paquete `tibetan-wer`.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento: es un modelo especializado exclusivamente en OCR de un único idioma.
- Capacidad multilingüe: no; solo tibetano (`bo`).

## Casos de uso

- Digitalización de canon budista tibetano en xilografía: el modelo se entrenó específicamente con Karmapa8 (xilografía) y puede transcribir páginas escaneadas de ediciones de bloque, un material abundante en archivos como BDRC que apenas tiene herramientas OCR disponibles.
- Procesamiento de manuscritos cursivos y semicursivos: al incluir Drutsa y Betsug en el entrenamiento conjunto, es adecuado para transcribir documentos manuscritos de archivo donde los OCR genéricos fallan por la variabilidad de trazo.
- Construcción de corpus de texto tibetano para investigación lingüística: la salida a nivel de carácter y la evaluación con segmentación por tsheg permiten alimentar corpus anotados y medir la calidad por sílaba antes de integrarlos en bases de datos textuales.
- Digitalización de textos tibetanos impresos modernos: KhyentseWangpo aporta tiposet moderno, por lo que el modelo sirve para convertir libros impresos en texto plano indexable y buscable.
- Integración en pipelines de preservación digital de bibliotecas: el checkpoint cabe en GPU de consumo y puede desplegarse con transformers o cuantizado a 8 bits para procesar lotes de imágenes en servidores modestos.
- Evaluación comparativa de OCR de bajos recursos: al formar parte de una colección de 32 checkpoints con métricas homogéneas (CER, SER, SWER con tres segmentadores), se puede usar como referencia para comparar reconocedores y estrategias de cuantización en tibetano.
- Extracción de texto para motores de búsqueda y análisis de contenido en colecciones tibetanas: la transcripción carácter a carácter permite indexar documentos y aplicar búsqueda por sílabas o palabras tras segmentación con botok o BERT tibetano.

## Benchmarks y rendimiento

Resultados en el split de test (9.929 líneas), promediados macro por línea tras eliminar espacios iniciales y finales; entre corchetes, intervalos bootstrap del 95 % con 10.000 remuestreos. SER se calcula sobre sílabas delimitadas por tsheg; BoTok-SWER y BERT-SWER son tasas de error por palabra tras segmentar con botok y con `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER usa segmentación de Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 líneas. Tasas calculadas con el paquete `tibetan-wer`.

| Configuración | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| Estándar | 0,0944 [0,0858; 0,1071] | 0,1371 [0,1333; 0,1410] | 0,1719 [0,1678; 0,1761] | 0,2591 [0,2543; 0,2638] | 0,5143 [0,4572; 0,5781] |
| 8 bits | 0,0901 [0,0855; 0,0951] | 0,1400 [0,1362; 0,1439] | 0,1757 [0,1716; 0,1799] | 0,2644 [0,2594; 0,2694] | 0,5479 [0,4761; 0,6297] |
| 4 bits | 0,1680 [0,1609; 0,1755] | 0,2472 [0,2418; 0,2528] | 0,3014 [0,2958; 0,3071] | 0,3925 [0,3865; 0,3988] | 0,7833 [0,6928; 0,8833] |

La cuantización a 8 bits mantiene el rendimiento dentro del intervalo de confianza de la configuración estándar en CER y SER; la cuantización a 4 bits degrada claramente las métricas (CER de 0,1680 frente a 0,0944 en estándar).

## Requisitos de hardware

- VRAM estimada para inferencia: con 281,6 M de parámetros, en fp32 rondan 1,1 GB solo de pesos; en fp16 aproximadamente 0,56 GB; en 8 bits unos 0,28 GB; en 4 bits unos 0,14 GB. A esto hay que sumar la activación del encoder BEiT sobre imágenes de 384 x 384 y el búfer de generación, por lo que en la práctica se recomienda al menos 2-4 GB de VRAM en fp16.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM. Modelos como RTX 3050, RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas; las GPU de gama alta no aportan ventaja significativa salvo por mayor throughput en procesamiento por lotes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (incluso en CPU con cuantización 8/4 bits, aunque con mayor latencia).
- Opciones de despliegue: transformers con `TrOCRForCausalLM`/`VisionEncoderDecoderModel` y el tokenizador `TibetanCharTokenizer`; cuantización con bitsandbytes (`load_in_8bit=True` o `load_in_4bit=True` con cómputo fp16). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La información proporcionada menciona que este checkpoint es uno de los 32 de la colección del artículo, que incluye CRNN, Easter2.0, TrOCR-small y Qwen3-VL 4 bits con QLoRA en siete condiciones de escritura, pero no se publican en la información disponible las métricas individuales de esos modelos para construir una comparativa numérica.

| Modelo | Parámetros | Contexto | CER (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tibetan-ocr-all4-trocr-base (este) | 281,6 M | No disponible | 0,0944 (estándar) | Apache 2.0 | Hugging Face, transformers |
| TrOCR-small (variante de la colección) | No disponible | No disponible | No disponible | No disponible | Colección Tibetan OCR de billingsmoore |
| Qwen3-VL 4 bits QLoRA (variante de la colección) | No disponible | No disponible | No disponible | No disponible | Colección Tibetan OCR de billingsmoore |
| CRNN / Easter2.0 (variantes de la colección) | No disponible | No disponible | No disponible | No disponible | Colección Tibetan OCR de billingsmoore |

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en tibetano (`bo`); no reconoce otros idiomas ni escrituras.
- La cuantización a 4 bits degrada sustancialmente la precisión (CER 0,1680 frente a 0,0944 en estándar); para producción se recomienda la configuración estándar o, como mucho, 8 bits.
- Las métricas de error por palabra dependen fuertemente del segmentador utilizado: BoTok-SWER es 0,1719 mientras que Gem-SWER alcanza 0,5143 con el mismo modelo, lo que indica que la evaluación a nivel de palabra no es directamente comparable entre segmentadores.
- La resolución de entrada está fijada en 384 x 384 por el procesador del checkpoint base; imágenes de mayor resolución se reescalan y pueden perder detalle en trazos finos.
- El conjunto de entrenamiento Karmapa8 no declara licencia en su página de dataset, lo que puede afectar a la redistribución o al uso comercial de modelos derivados pese a que el checkpoint se publique con Apache 2.0.
- Riesgo de alucinación en OCR: como todo modelo generativo de imagen a texto, puede producir caracteres o secuencias plausibles pero incorrectas en imágenes degradadas o con escritura no vista durante el entrenamiento.
- No se han publicado datos de latencia, throughput ni requisitos de hardware específicos en la información disponible.
- El modelo no incorpora mecanismos de detección de líneas ni de layout: se espera que la imagen de entrada corresponda a una línea de texto ya recortada, según el script de inferencia de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-all4-trocr-base
- Artículo: J. Moore y P. Lauren, "Syllable- and Word-Level Evaluation of Tibetan OCR", arXiv:2611.21303, 2026: https://arxiv.org/abs/2611.21303
- Colección Tibetan OCR (32 checkpoints): https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Código de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo
- Dataset BDRC/KhyentseWangpo: https://huggingface.co/datasets/BDRC/KhyentseWangpo
- Dataset BDRC/Karmapa8: https://huggingface.co/datasets/BDRC/Karmapa8
- Dataset openpecha/OCR-Drutsa: https://huggingface.co/datasets/openpecha/OCR-Drutsa
- Dataset openpecha/OCR-Betsug: https://huggingface.co/datasets/openpecha/OCR-Betsug
- Modelo base: https://huggingface.co/microsoft/trocr-base-stage1
- Paquete de evaluación: https://pypi.org/project/tibetan-wer/
- Segmentador BERT tibetano: https://huggingface.co/KoichiYasuoka/tibetan-bert-base-upos
