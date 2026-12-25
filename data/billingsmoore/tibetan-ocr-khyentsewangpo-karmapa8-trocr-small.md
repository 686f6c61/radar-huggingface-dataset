# billingsmoore/tibetan-ocr-khyentsewangpo-karmapa8-trocr-small

## Resumen

`billingsmoore/tibetan-ocr-khyentsewangpo-karmapa8-trocr-small` es un modelo de reconocimiento optico de caracteres (OCR) a nivel de linea para tibetano impreso, tanto tipografico moderno como xilografico. Lo desarrolla Jacob Moore (con Paula Lauren como coautora del articulo asociado) y parte de `microsoft/trocr-small-stage1`, un encoder-decoder de vision (DeiT-Small + decodificador de 6 capas) de 28,7 millones de parametros que se ha ajustado completamente.

El problema que aborda es el OCR de una lengua de bajos recursos con escritura compleja: el tibetano presenta ligaduras, apilamientos verticales y delimitadores silabicos (tsheg) que los modelos multilingues genericos tratan mal. La innovacion practica es sustituir el vocabulario de subpalabras del decodificador por un vocabulario de caracteres tibetanos antes del ajuste fino, de modo que el modelo genere directamente secuencias de caracteres tibetanos en lugar de tokens BPE.

Es relevante ahora porque se publica junto a un articulo (arXiv:2611.21303) que propone evaluacion a nivel de silaba y palabra (CER, SER, BoTok-SWER, BERT-SWER y Gem-SWER) y porque el checkpoint es pequeno (0,1 GB en el repositorio) y desplegable en hardware modesto, lo que facilita digitalizar corpus buddhistas del BDRC sin infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (DeiT-Small como encoder + decodificador Transformer de 6 capas), tipo TrOCR |
| Parametros totales | 28.730.496 (28,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; entrada de imagen redimensionada a 384x384 y decodificacion a nivel de linea |
| Tipos de cuantizacion | fp32/fp16 estandar; 8-bit y 4-bit post-entrenamiento con bitsandbytes (`load_in_8bit`, `load_in_4bit` con computo fp16) |
| Idiomas soportados | tibetano (`bo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), con `config.json`, `generation_config.json`, `char_vocab.json`, `tokenizer_config.json`, `tokenizer.py`, `meta.json`, `history.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR: un encoder de vision DeiT-Small que procesa la imagen de linea (384x384) y un decodificador Transformer autoregresivo de 6 capas que genera la transcripcion. El ajuste es completo sobre `microsoft/trocr-small-stage1`, pero con un cambio estructural: el vocabulario de subpalabras del decodificador se reemplaza por un vocabulario de caracteres tibetanos, redimensionando y reinicializando aleatoriamente `embed_tokens` y `output_projection` mientras se conservan el resto de pesos. La tokenizacion se implementa con la clase `TibetanCharTokenizer` incluida en el repositorio.

El entrenamiento se hizo de forma conjunta sobre dos corpus del Buddhist Digital Resource Center: KhyentseWangpo (tipografia moderna) y Karmapa8 (impresion xilografica). Cada dataset se dividio 90/10 agrupando por pagina de origen para evitar fuga entre particiones, resultando en 34.648 lineas de entrenamiento y 3.852 de test. El presupuesto de pasos se escala con el numero de datasets para mantener aproximadamente constante el numero de pasadas por ejemplo. Hiperparametros: 8.000 pasos, warmup del 12,5% (1.000 pasos), learning rate 3,75e-5, batch efectivo 32 (4 x 8 de acumulacion de gradiente), optimizador AdamW con estados en 8 bits y semilla 42. No se menciona RLHF ni DPO; es un ajuste supervisado puro.

## Capacidades

- Reconocimiento de texto tibetano a nivel de linea sobre imagenes de paginas tipograficas modernas y xilograficas.
- Generacion directa de caracteres tibetanos mediante vocabulario de caracteres propio, sin pasar por subpalabras.
- Salida de texto plano alineado con la linea de entrada; la decodificacion greedy se documenta en el script `inference.py` del bundle de entrenamiento.
- Integracion con `transformers` (pipeline `image-to-text`) y compatibilidad con los endpoints del Hub.
- Cuantizacion en carga (8 y 4 bits) con bitsandbytes, sin pesos separados.
- No soporta tool calling, agentes, razonamiento multi-paso, vision general fuera de OCR ni audio.
- No es multilingue: solo tibetano (`bo`).

## Casos de uso

- Digitalizacion de canon buddhista: procesar lineas segmentadas de escaneos del BDRC y obtener transcripciones tibetanas en lote; el modelo esta entrenado precisamente sobre dos colecciones de ese repositorio, por lo que la distribucion de entrada coincide.
- OCR de xilografias historicas: Karmapa8 aporta impresion xilografica al conjunto de entrenamiento, lo que permite tratar ediciones antiguas con un unico modelo en vez de uno especifico por tipo de impresion.
- Construccion de corpus para investigacion linguistica: la salida a nivel de caracter permite despues segmentar con `botok` o con un modelo BERT tibetano para obtener metricas y anotaciones a nivel de silaba y palabra.
- Revision asistida de ediciones: generar una transcripcion inicial y comparar con la version humana usando `tibetan-wer` para localizar discrepancias linea a linea.
- Despliegue en servidor modesto o en local: con 28,7 M de parametros y un repositorio de 0,1 GB, se puede servir en una unica GPU consumer o incluso en CPU para lotes pequenos de lineas.
- Evaluacion comparativa de pipelines de OCR tibetano: el checkpoint forma parte de una coleccion con otros modelos y salidas de test publicas (`tibetan-ocr-eval-outputs`), util para reproducir la comparativa del articulo con la misma segmentacion y las mismas metricas.
- Indexacion y busqueda en archivos monasticos: convertir imagenes de lineas en texto buscable para catalogos y sistemas de consulta internos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test conjunto KhyentseWangpo + Karmapa8 (3.852 lineas), promediados por linea tras eliminar espacios iniciales y finales. Entre corchetes, intervalos bootstrap al 95% con 10.000 remuestreos. SER se calcula sobre silabas delimitadas por tsheg; BoTok-SWER y BERT-SWER son tasas de error a nivel de palabra tras segmentar con `botok` y con `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER usa segmentacion de Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 lineas. Tasas calculadas con el paquete `tibetan-wer`.

| Configuracion | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| standard | 0,2407 [0,2357; 0,2469] | 0,4869 [0,4792; 0,4957] | 0,6153 [0,6074; 0,6237] | 0,6601 [0,6534; 0,6671] | 1,1981 [1,0931; 1,3157] |
| 8-bit | 0,2516 [0,2466; 0,2578] | 0,5089 [0,5010; 0,5178] | 0,6393 [0,6312; 0,6481] | 0,6878 [0,6810; 0,6947] | 1,2884 [1,1608; 1,4351] |
| 4-bit | 0,6481 [0,6442; 0,6532] | 1,1430 [1,1363; 1,1510] | 1,2519 [1,2440; 1,2612] | 1,2773 [1,2696; 1,2852] | 1,7019 [1,5411; 1,8778] |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de comparativas contra otros modelos de OCR tibetano dentro de esta ficha.

## Requisitos de hardware

- VRAM estimada: entorno a 0,2-0,4 GB en precision fp32/fp16 para un lote pequeno de lineas a 384x384; el 8-bit recorta aproximadamente a la mitad y el 4-bit a un cuarto, con el coste de calidad que refleja la tabla de benchmarks.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; modelos como RTX 3060, RTX 4090, A100 o H100 funcionan, aunque el modelo es tan pequeno que una A100 o H100 solo aporta throughput en lotes muy grandes.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna e incluso en GPU integrada; tambien es viable en CPU para procesamiento por lotes.
- Opciones de despliegue: `transformers` (pipeline `image-to-text` o carga directa del modelo), integracion en servidores de inferencia basados en transformers; no se publican instrucciones para vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion greedy del script de inferencia es el modo de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tibetan-ocr-khyentsewangpo-karmapa8-trocr-small | 28,7 M | imagen 384x384, linea a linea | CER 0,2407; SER 0,4869; BoTok-SWER 0,6153 (standard) | Apache 2.0 | Hugging Face, coleccion Tibetan OCR |
| microsoft/trocr-small-stage1 | del orden de 60 M en el modelo base de TrOCR-small (dato no confirmado en la informacion) | imagen, linea a linea | no disponible en esta informacion | no disponible en esta informacion | Hugging Face |
| Otros checkpoints de la coleccion Tibetan OCR de billingsmoore | no disponibles en esta informacion | no disponible | no disponibles en esta informacion | no disponible | Hugging Face, coleccion enlazada |

No se dispone en la informacion proporcionada de cifras de modelos comparables de OCR tibetano para Contrastar CER o SER directamente.

## Limitaciones y advertencias

- Solo cubre tibetano; no esta entrenado ni evaluado para otras lenguas ni para texto mezclado.
- El rendimiento a nivel de palabra es pobre en terminos absolutos: BoTok-SWER de 0,6153 y BERT-SWER de 0,6601, muy por encima del CER de 0,2407. La segmentacion en palabras agrava los errores de caracter, y con segmentacion generativa (Gem-SWER) las tasas superan 1,0.
- La cuantizacion a 4 bits degrada gravemente la calidad: CER 0,6481 y SER 1,1430 frente a 0,2407 y 0,4869 en precision estandar. El 8-bit apenas penaliza (CER 0,2516), pero el 4-bit no es una opcion recomendable para produccion.
- Riesgo de alucinacion en la decoder autoregresiva: el modo de fallo tipico en OCR es generar caracteres plausibles ausentes en la imagen o repetir segmentos; no se documentan filtros de confianza.
- El vocabulario es de caracteres tibetanos reinicializado aleatoriamente antes del ajuste, por lo que el modelo no hereda ningun conocimiento lexico previo de la lengua por esa via.
- Requiere una segmentacion previa de la pagina en lineas: es un modelo de linea, no de pagina completa; errores de segmentacion degradan la salida.
- El modelo base `microsoft/trocr-small-stage1` y los corpus del BDRC tienen sus propias condiciones; Karmapa8 no declara licencia en su pagina, aunque el modelo se publica como Apache 2.0, conviene revisar la licencia del dataset para uso comercial.
- Las metricas no estan verificadas (`verified: false` en el model-index) y proceden de un unico split de test conjunto; no hay datos de generalizacion a otras colecciones tibetanas.
- El articulo referencia preprocesado y decodificacion greedy especificos; desviarse de ese pipeline puede alterar el CER.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-karmapa8-trocr-small
- Articulo: J. Moore y P. Lauren, "Syllable- and Word-Level Evaluation of Tibetan OCR", arXiv:2611.21303 (2026): https://arxiv.org/abs/2611.21303
- Salidas de evaluacion: https://huggingface.co/datasets/billingsmoore/tibetan-ocr-eval-outputs
- Coleccion Tibetan OCR: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Bundle con codigo de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-bundle
- Dataset BDRC/KhyentseWangpo: https://huggingface.co/datasets/BDRC/KhyentseWangpo
- Dataset BDRC/Karmapa8: https://huggingface.co/datasets/BDRC/Karmapa8
- Modelo base: https://huggingface.co/microsoft/trocr-small-stage1
- Paquete `tibetan-wer`: https://pypi.org/project/tibetan-wer/
- Segmentador de palabras para tibetano: https://huggingface.co/KoichiYasuoka/tibetan-bert-base-upos
