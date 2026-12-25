# billingsmoore/tibetan-ocr-drutsa-betsug-trocr-small

## Resumen

`tibetan-ocr-drutsa-betsug-trocr-small` es un modelo de reconocimiento óptico de caracteres (OCR) a nivel de línea para escritura tibetana manuscrita cursiva (drutsa) y semicursiva (betsug). Lo desarrolla Jacob Moore (usuario `billingsmoore`) y se publica como acompañamiento del artículo "Syllable- and Word-Level Evaluation of Tibetan OCR" (arXiv:2611.21303, 2026), firmado junto a Paula Lauren.

Se trata de un fine-tuning completo de `microsoft/trocr-small-stage1` (arquitectura vision-encoder-decoder: encoder DeiT-Small y decoder de 6 capas) con 28,7 millones de parámetros. Antes del ajuste se sustituye el vocabulario de subpalabras del decoder por un vocabulario de caracteres tibetanos, de modo que la salida es directamente texto en escritura tibetana (idioma `bo`).

Su relevancia radica en que ataca un caso de muy bajos recursos: el tibetano manuscrito apenas cuenta con modelos OCR públicos, y este checkpoint se entrena de forma conjunta sobre dos corpus curados por el Buddhist Digital Resource Center (BDRC) y publicados por OpenPecha, con 54.601 líneas de entrenamiento y 6.077 de test. Además, el artículo evalúa la salida con métricas específicas para tibetano (sílabas delimitadas por tsheg y segmentación de palabras con botok y un modelo BERT tibetano), lo que permite comparar configuraciones de cuantización de forma reproducible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR): encoder DeiT-Small + decoder transformer de 6 capas |
| Parámetros totales | 28.740.736 (28,7 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen redimensionada a 384x384; longitud máxima de secuencia de salida no declarada) |
| Tipos de cuantización | 8-bit y 4-bit post-entrenamiento con bitsandbytes en tiempo de carga (`load_in_8bit`, `load_in_4bit` con cómputo fp16); no hay pesos cuantizados separados |
| Idiomas soportados | Tibetano (`bo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), con `config.json`, `generation_config.json`, `char_vocab.json`, `tokenizer_config.json`, `tokenizer.py`, `meta.json`, `history.json` |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/trocr-small-stage1` y se ajusta por completo. La principal modificación estructural es el reemplazo del vocabulario de subpalabras del decoder por un vocabulario de caracteres tibetanos (`TibetanCharTokenizer`, definido en `char_vocab.json` y `tokenizer.py`): se redimensionan y reinicializan aleatoriamente `embed_tokens` y `output_projection`, y se conservan el resto de pesos del checkpoint base. Las imágenes se redimensionan a 384x384 con el procesador del modelo base.

El entrenamiento es conjunto sobre Drutsa (manuscrito cursivo) y Betsug (manuscrito semicursivo), ambos de OpenPecha. Cada corpus se divide 90/10 agrupando por página de origen, de modo que ninguna página aporta líneas a ambos splits; los conjuntos finales son la concatenación de las particiones: 54.601 líneas de entrenamiento y 6.077 de test. El presupuesto de pasos se escala con el número de datasets para mantener aproximadamente constante el número de pasadas por ejemplo. Hiperparámetros: 8.000 pasos, warmup del 12,5 % (1.000 pasos), learning rate 3,75e-5, batch efectivo 32 (4 x 8 de acumulación de gradientes) con estados del optimizador AdamW en 8 bits, semilla 42. No se documenta RLHF ni DPO; el entrenamiento es supervisado sobre pares imagen-transcripción.

## Capacidades

- OCR a nivel de línea de manuscrito tibetano cursivo (drutsa) y semicursivo (betsug).
- Generación de texto en escritura tibetana con vocabulario de caracteres (no subpalabras), lo que evita errores de tokenización subléxica en una lengua morfológicamente distinta de las cubiertas por el vocabulario original.
- Decodificación voraz (greedy) según el script de inferencia publicado.
- Evaluación con métricas específicas de tibetano: CER, SER sobre sílabas delimitadas por tsheg, BoTok-SWER y BERT-SWER (segmentación con `botok` y `KoichiYasuoka/tibetan-bert-base-upos`), y Gem-SWER (segmentación con Gemini 2.5 Flash Lite en un subconjunto de 500 líneas).
- Soporte de cuantización en carga con bitsandbytes (8-bit y 4-bit) para reducir huella de memoria.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, visión general (VQA) ni audio.

## Casos de uso

- Digitalización de manuscritos budistas tibetanos: el modelo transcribe líneas de drutsa y betsug, los dos estilos dominantes en los fondos del BDRC, lo que permite convertir imágenes de páginas en texto buscable para catálogos y archivos digitales.
- Construcción de corpus para investigación lingüística: al generar transcripciones alineadas con imágenes, se pueden alimentar estudios de frecuencia léxica, morfología o variación ortográfica en tibetano clásico.
- Evaluación comparativa de pipelines OCR: el checkpoint sirve como referencia reproducible (CER 0,3044 en test conjunto) frente a otros sistemas OCR tibetanos, con el paquete `tibetan-wer` para calcular métricas.
- Integración en flujos de digitalización con recursos limitados: con 28,7 M de parámetros y 8-bit/4-bit en carga, puede ejecutarse en una GPU de gama media o incluso en CPU para volúmenes moderados.
- Post-procesado y corrección asistida: las salidas del modelo pueden combinarse con segmentadores como botok o un BERT tibetano para normalizar palabras y detectar errores de segmentación.
- Investigación en OCR de bajos recursos: el código de entrenamiento y el script de inferencia publicados permiten reproducir el ajuste y adaptarlo a otros estilos caligráficos o colecciones.
- Preservación patrimonial en instituciones con presupuesto escaso: al ser Apache 2.0 y tener un tamaño reducido, puede desplegarse localmente sin depender de APIs externas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test (6.077 líneas), promediados por línea tras eliminar espacios iniciales y finales; entre corchetes, intervalos bootstrap del 95 % (10.000 remuestreos). SER se calcula sobre sílabas delimitadas por tsheg; BoTok-SWER y BERT-SWER son tasas de error a nivel de palabra tras segmentar con botok y con `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER usa segmentación con Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 líneas.

| Configuración | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| standard | 0.3044 [0.2946, 0.3142] | 0.4241 [0.4176, 0.4307] | 0.5271 [0.5202, 0.5339] | 0.5846 [0.5778, 0.5916] | 1.0448 [0.9462, 1.1585] |
| 8-bit | 0.3266 [0.3160, 0.3376] | 0.4382 [0.4316, 0.4447] | 0.5417 [0.5349, 0.5486] | 0.5995 [0.5927, 0.6064] | 1.0649 [0.9659, 1.1790] |
| 4-bit | 0.6776 [0.6659, 0.6902] | 0.9595 [0.9554, 0.9637] | 1.1105 [1.1052, 1.1158] | 1.0522 [1.0462, 1.0582] | 1.4876 [1.3607, 1.6341] |

La cuantización a 8 bits degrada ligeramente las métricas (CER de 0,3044 a 0,3266), mientras que la de 4 bits las empeora de forma sustancial (CER 0,6776, SER 0,9595). No se han publicado comparaciones con otros modelos OCR tibetanos en la información disponible; los valores de Gem-SWER superan 1,0 porque se miden tasas de error de palabra tras una segmentación distinta, no directamente comparables con BoTok-SWER o BERT-SWER.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 28,7 M de parámetros, en fp32 ocupa aproximadamente 0,11 GB de pesos; en 8-bit alrededor de 0,03 GB y en 4-bit alrededor de 0,015 GB, más el coste de activaciones por imagen a 384x384. En la práctica, cualquier GPU con 1-2 GB de VRAM libre es suficiente.
- GPU recomendadas: no requiere GPU de datacenter; funciona en GPUs de consumo como RTX 3060, RTX 4060 o superiores, y también en CPU para lotes pequeños.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna, e incluso en CPU.
- Opciones de despliegue: `transformers` (el modelo es compatible con la librería y con los endpoints de Hugging Face), con cuantización mediante bitsandbytes en carga. No se declaran pesos GGUF ni integración específica con llama.cpp, Ollama, vLLM o TGI; al ser un vision-encoder-decoder de OCR, el despliegue habitual es un script de inferencia por lotes como `inference.py` del bundle del autor.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tibetan-ocr-drutsa-betsug-trocr-small (este) | 28,7 M | no disponible | CER 0,3044 / SER 0,4241 en test Drutsa+Betsug | Apache 2.0 | Hugging Face, safetensors |
| microsoft/trocr-small-stage1 (modelo base) | 28,7 M (aprox.) | no disponible | no disponible para tibetano | no disponible en la información dada | Hugging Face |
| Otros OCR tibetanos | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay en la información proporcionada resultados de benchmarks de modelos alternativos de OCR tibetano que permitan una comparación cuantitativa; la única referencia cuantitativa del artículo es la variación entre las configuraciones standard, 8-bit y 4-bit de este mismo checkpoint.

## Limitaciones y advertencias

- Dominio restringido: está entrenado únicamente para OCR de líneas manuscritas en drutsa y betsug; no cubre tibetano impreso (por ejemplo, tipografía uchen) ni otros estilos caligráficos.
- Calidad limitada: el CER de 0,3044 y el SER de 0,4241 en test implican que aproximadamente uno de cada tres caracteres y más de uno de cada cinco caracteres a nivel de sílaba puede ser erróneo; no es apto para transcripción precisa sin revisión humana.
- Sensible a la cuantización: el modo 4-bit degrada severamente el rendimiento (CER 0,6776, SER 0,9595), por lo que no se recomienda para producción si se requiere fidelidad razonable.
- Salidas con posible bucle o deriva: los decoders autoregresivos de OCR pueden repetir tokens o truncar líneas; el script de inferencia del autor usa decodificación voraz, pero no se documentan heurísticas de filtrado.
- Sin datos sobre sesgos: no se han publicado análisis de sesgo demográfico, regional o de variantes ortográficas del tibetano.
- Riesgo de alucinación: como todo modelo generativo secuencia a secuencia, puede producir caracteres o palabras plausibles ausentes en la imagen; la evaluación con Gem-SWER superior a 1 en el subconjunto de 500 líneas sugiere desalineaciones relevantes a nivel de palabra.
- Licencia: Apache 2.0 permite uso comercial, pero los datasets de entrenamiento (OCR-Drutsa y OCR-Betsug) están bajo ODC-By v1.0, que exige atribución al Buddhist Digital Resource Center y a OpenPecha; conviene revisar los términos de atribución antes de redistribuir derivados.
- Longitud de contexto de salida no declarada: no se especifica el número máximo de tokens generados, lo que condiciona el procesamiento de líneas muy largas o con notas interlineales.
- Idioma único: el tokenizer de caracteres tibetanos no cubre otros idiomas ni signos auxiliares no incluidos en `char_vocab.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-drutsa-betsug-trocr-small
- Artículo: J. Moore y P. Lauren, "Syllable- and Word-Level Evaluation of Tibetan OCR", arXiv:2611.21303 (2026): https://arxiv.org/abs/2611.21303
- Salidas de evaluación en test: https://huggingface.co/datasets/billingsmoore/tibetan-ocr-eval-outputs
- Colección de checkpoints OCR tibetanos: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Código de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-bundle
- Dataset OCR-Drutsa: https://huggingface.co/datasets/openpecha/OCR-Drutsa
- Dataset OCR-Betsug: https://huggingface.co/datasets/openpecha/OCR-Betsug
- Modelo base: https://huggingface.co/microsoft/trocr-small-stage1
- Paquete de métricas: https://pypi.org/project/tibetan-wer/
- Segmentador BERT tibetano: https://huggingface.co/KoichiYasuoka/tibetan-bert-base-upos
