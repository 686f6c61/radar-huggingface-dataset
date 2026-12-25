# billingsmoore/tibetan-ocr-drutsa-betsug-trocr-base

## Resumen

`tibetan-ocr-drutsa-betsug-trocr-base` es un modelo de OCR a nivel de linea para tibetano manuscrito en escritura cursiva (drutsa) y semicursiva (betsug), desarrollado por billingsmoore. Se construye sobre `microsoft/trocr-base-stage1` (encoder BEiT-Base y decoder de 12 capas) y se afina por completo en los corpus openpecha/OCR-Drutsa y openpecha/OCR-Betsug, ambas curadas por el Buddhist Digital Resource Center.

La particularidad tecnica es que el vocabulario de subpalabras del decoder se sustituye por un vocabulario de caracteres tibetanos antes del ajuste fino: se redimensionan y reinicializan aleatoriamente `embed_tokens` y la proyeccion de salida, manteniendo el resto de pesos. El modelo tiene 281,6 millones de parametros y procesa imagenes redimensionadas a 384x384.

Es relevante porque el tibetano es un idioma de bajos recursos con escasa cobertura en OCR, y el modelo publica evaluacion a nivel de caracter, silaba y palabra (con segmentadores independientes) sobre 6.077 lineas de test, lo que permite comparar de forma reproducible. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (BEiT-Base como encoder + decoder transformer de 12 capas, TrOCR-base) |
| Parametros totales | 281.661.184 (281,6 M) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (OCR a nivel de linea; secuencia generada acotada por el decoder) |
| Tipos de cuantizacion | Post-entrenamiento en tiempo de carga con bitsandbytes: 8 bits (`load_in_8bit=True`) y 4 bits (`load_in_4bit=True` con computo fp16). No existen pesos cuantizados separados |
| Idiomas soportados | Tibetano (bo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), con `config.json`, `generation_config.json`, `char_vocab.json`, `tokenizer_config.json`, `tokenizer.py` |
| Tamano del repositorio | 1,1 GB |
| Entrada | Imagen 384x384 (procesador del checkpoint base) |
| Tokenizador | `TibetanCharTokenizer` (vocabulario de caracteres tibetanos) |

## Arquitectura y entrenamiento

TrOCR-base consta de un encoder de vision BEiT-Base y un decoder autoregresivo de 12 capas. En este ajuste, el vocabulario de subpalabras del decoder se reemplaza por un vocabulario de caracteres tibetanos: `embed_tokens` y `output_projection` se redimensionan y reinicializan aleatoriamente, mientras el resto de los pesos del checkpoint `microsoft/trocr-base-stage1` se conservan como inicializacion.

El entrenamiento se realiza conjuntamente sobre Drutsa (cursiva) y Betsug (semicursiva). Cada dataset se divide 90/10 agrupando por pagina de origen, de modo que ninguna pagina aporta lineas a train y test a la vez; los splits finales son la concatenacion de los componentes: 54.601 lineas de entrenamiento y 6.077 de test. El presupuesto de pasos se escala con el numero de datasets para mantener aproximadamente constante el numero de pasadas sobre cada ejemplo. Hiperparametros: 8.000 pasos, warmup del 12,5% (1.000 pasos), learning rate 2,5e-5, tamano de lote efectivo 16 (2 x 8 de acumulacion de gradiente), optimizador AdamW con estados en 8 bits y semilla 42.

Las configuraciones de 8 y 4 bits del paper no se entrenaron por separado: son el mismo checkpoint cuantizado en carga con bitsandbytes.

## Capacidades

- Reconocimiento de texto tibetano manuscrito a nivel de linea, en escritura cursiva (drutsa) y semicursiva (betsug).
- Generacion autoregresiva de la transcripcion caracter a caracter mediante vocabulario de caracteres tibetanos.
- Procesamiento de imagenes de linea redimensionadas a 384x384 con el procesador del checkpoint base.
- Inferencia en precision completa, 8 bits o 4 bits sin cambiar de pesos.
- No dispone de tool calling, function calling, modo agente, vision general, audio ni modo de razonamiento: es un modelo especializado de OCR.
- Cobertura linguistica limitada al tibetano (bo); no es multilingue.
- Decodificacion voraz (greedy) documentada en el script de inferencia del bundle.

## Casos de uso

- Digitalizacion de manuscritos budistas: transcripcion automatica de lineas de textos en cursiva drutsa y semicursiva betsug procedentes de colecciones digitalizadas, reduciendo el trabajo manual de transcripcion en proyectos de preservacion.
- Evaluacion comparativa de OCR tibetano: el modelo sirve como linea base reproducible, con salidas de test publicadas (`trocr_base_standard`, `trocr_base_8bit`, `trocr_base_4bit`) para contrastar frente a otros sistemas.
- Pipeline de publicacion de corpus abiertos: transcripcion en lote de imagenes de pagina segmentadas en lineas para alimentar corpus de investigacion en linguistica tibetana.
- Busqueda full-text sobre archivos escaneados: generar transcripciones indexables de documentos tibetanos que no tienen capa de texto, habilitando consultas por silaba o palabra.
- Investigacion academica en OCR de bajos recursos: al liberar codigo de entrenamiento e inferencia, permite reproducir y adaptar el ajuste a otros estilos caligraficos o colecciones.
- Digitalizacion de bajo coste en hardware modesto: la cuantizacion a 8 bits en carga practicamente conserva el CER (0,1456 frente a 0,1427), lo que permite ejecutar el modelo en GPUs de menor VRAM.
- Integracion via API en aplicacion de gestion documental: al ser compatible con el pipeline `image-to-text` de transformers y con endpoints, puede exponerse como servicio de OCR especializado en un flujo de digitalizacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test Drutsa + Betsug conjunto, 6.077 lineas, con macro-averaging por linea tras eliminar espacios iniciales y finales. Intervalos de confianza bootstrap al 95% (10.000 remuestreos) entre corchetes. SER se calcula sobre silabas delimitadas por tsheg; BoTok-SWER y BERT-SWER son tasas de error a nivel de palabra tras segmentar con botok y con `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER usa segmentacion de Gemini 2.5 Flash Lite sobre una submuestra aleatoria de 500 lineas. Las tasas se calculan con el paquete `tibetan-wer`.

| Configuracion | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| standard | 0,1427 [0,1342; 0,1528] | 0,1860 [0,1810; 0,1911] | 0,2330 [0,2273; 0,2388] | 0,3267 [0,3202; 0,3333] | 0,7367 [0,6307; 0,8677] |
| 8 bits | 0,1456 [0,1388; 0,1526] | 0,1905 [0,1855; 0,1956] | 0,2379 [0,2323; 0,2437] | 0,3302 [0,3238; 0,3368] | 0,7756 [0,6578; 0,9137] |
| 4 bits | 0,2199 [0,2117; 0,2288] | 0,3100 [0,3036; 0,3164] | 0,3740 [0,3673; 0,3809] | 0,4561 [0,4491; 0,4630] | 0,9307 [0,8333; 1,0432] |

No se han publicado en la informacion disponible benchmarks frente a otros modelos de OCR (MMLU, HumanEval, GSM8K u otros no aplican a esta tarea).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en fp32 para los 281,6 M de parametros, mas activaciones y memoria del encoder de vision a 384x384; alrededor de 0,4-0,6 GB en 8 bits y 0,25-0,4 GB en 4 bits, mas activaciones.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM libre, por ejemplo RTX 3060, RTX 4060, RTX 4090, A100 o H100. El modelo es pequeno y no requiere GPUs de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas de VRAM; en 8 y 4 bits incluso en GPUs de gama de entrada.
- Opciones de despliegue: libreria `transformers` con el tokenizador incluido (`tokenizer.py`, `TibetanCharTokenizer`), cuantizacion con bitsandbytes en carga, endpoints compatibles con transformers. No se documenta soporte para llama.cpp, Ollama, vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La decodificacion documentada es greedy sobre lineas individuales de 384x384.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tibetan-ocr-drutsa-betsug-trocr-base | 281,6 M | Imagen 384x384, salida por linea | OCR de tibetano manuscrito (drutsa + betsug) | Apache 2.0 | Hugging Face, transformers |
| microsoft/trocr-base-stage1 | Arquitectura equivalente (BEiT-Base + decoder de 12 capas) | Imagen 384x384 | Preentrenamiento OCR generico (checkpoint base del que parte este ajuste) | No disponible en la informacion proporcionada | Hugging Face |
| Otros modelos de la coleccion Tibetan OCR de billingsmoore | No disponible | No disponible | OCR de tibetano (variantes de checkpoint) | No disponible | Coleccion en Hugging Face |

No hay en la informacion disponible resultados de benchmarks de los modelos comparables que permitan contrastar CER o SER.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena exclusivamente con Drutsa y Betsug, dos estilos manuscritos de una coleccion concreta (BDRC/OpenPecha); su rendimiento puede degradarse en otros estilos caligraficos, epocas, soportes o calidades de escaneo no representados.
- Riesgo de alucinacion: al ser un modelo generativo autoregresivo, puede producir transcripciones plausibles pero incorrectas en lineas danadas, borrosas o con ruido; el CER de 0,1427 implica un error apreciable por linea.
- Limitaciones de contexto e idioma: solo tibetano (bo) y solo a nivel de linea; no procesa paginas completas ni documentos de varias lineas sin segmentacion previa.
- La cuantizacion a 4 bits degrada notablemente la calidad: CER 0,2199 frente a 0,1427 en precision completa y SER 0,3100 frente a 0,1860. La cuantizacion a 8 bits es casi equivalente a la version estandar.
- Evaluacion no verificada: el model-index marca las metricas como `verified: false`; los resultados provienen del autor, no de un tercero independiente.
- Restricciones de licencia: el modelo es Apache 2.0, pero los datasets de entrenamiento estan bajo ODC-By v1.0, que exige atribucion al Buddhist Digital Resource Center y OpenPecha en productos derivados.
- Caveat de produccion: las imagenes deben preprocesarse con el procesador del checkpoint base (redimensionado a 384x384); no se documentan datos de latencia o throughput para planificacion de capacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-drutsa-betsug-trocr-base
- Paper: https://arxiv.org/abs/2611.21303
- Dataset de salidas de evaluacion: https://huggingface.co/datasets/billingsmoore/tibetan-ocr-eval-outputs
- Coleccion Tibetan OCR: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Codigo de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-bundle
- Dataset OCR-Drutsa: https://huggingface.co/datasets/openpecha/OCR-Drutsa
- Dataset OCR-Betsug: https://huggingface.co/datasets/openpecha/OCR-Betsug
- Paquete `tibetan-wer`: https://pypi.org/project/tibetan-wer/
- Checkpoint base: https://huggingface.co/microsoft/trocr-base-stage1
