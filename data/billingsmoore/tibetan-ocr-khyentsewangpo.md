# billingsmoore/tibetan-ocr-khyentsewangpo

## Resumen

El repositorio `billingsmoore/tibetan-ocr-khyentsewangpo` no contiene un unico modelo, sino una coleccion de cinco reconocedores de lineas de texto tibetano entrenados y publicados por Jacob Moore y Paula Lauren como material del articulo "Syllable- and Word-Level Evaluation of Tibetan OCR" (arXiv:2611.21303). Todos ellos resuelven la misma tarea: recibir una imagen de linea de texto tibetano ya recortada y devolver su transcripcion. La coleccion incluye tres arquitecturas distintas: dos modelos CTC (una CRNN con CNN + BiLSTM + CTC, y un port a PyTorch de Easter2.0), dos variantes de TrOCR (small y base) con ajuste fino completo, y un adaptador QLoRA de 4 bits sobre Qwen3-VL-2B-Instruct.

El interes del repositorio es doble. Por un lado, es un caso practico de evaluacion comparativa de arquitecturas muy distintas sobre el mismo corpus y el mismo split; por otro, la CRNN alcanza un CER de 0,0018 y un SER de 0,0041 sobre el conjunto de test, un rendimiento que supera ampliamente al TrOCR-small (CER 0,2002) y que es competitivo con TrOCR-base (CER 0,0066) a una fraccion del coste computacional, ya que la CRNN se ejecuta en CPU. Los modelos se entrenaron sobre `BDRC/KhyentseWangpo`, un corpus de tibetano tipografiado moderno publicado por el Buddhist Digital Resource Center.

La relevancia actual reside en que el tibetano es un idioma de bajos recursos con escritura compleja (silabica, con apilamientos verticales de consonantes y subindices), y la mayoria de los OCR comerciales no lo cubren con precision. Este repositorio ofrece checkpoints abiertos con licencia MIT, vocabularios de caracteres y el codigo de entrenamiento e inferencia completo, lo que permite reproducir los resultados y ajustar los modelos sobre material propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + BiLSTM + CTC), Easter2.0 (CTC), TrOCR (VisionEncoderDecoder), Qwen3-VL-2B con adaptador LoRA |
| Parametros totales | no disponible (no se indica el recuento por checkpoint; Qwen3-VL-2B tiene 2B en el modelo base) |
| Parametros activos | no aplica (ningun modelo es MoE) |
| Longitud de contexto | no aplica (reconocimiento de linea, no generacion autoregresiva de contexto largo); los modelos CTC emiten como maximo ~511 caracteres por linea |
| Tipos de cuantizacion | QLoRA NF4 de 4 bits (Qwen3-VL); el articulo reporta cuantizacion post-entrenamiento de 8 y 4 bits para TrOCR via `BitsAndBytesConfig` |
| Idiomas soportados | tibetano (`bo`) |
| Licencia | MIT (codigo y pesos); datos de entrenamiento bajo ODC-By 1.0 |
| Formato de pesos | `model.pt` (state_dict de PyTorch) para CTC; `safetensors`/checkpoint de `VisionEncoderDecoderModel` para TrOCR; adaptador PEFT LoRA para Qwen3-VL |

## Arquitectura y entrenamiento

La CRNN combina un extractor convolucional, una capa BiLSTM y una cabeza CTC, con inicializacion aleatoria. Easter2.0 es un port a PyTorch de la arquitectura homonima, tambien con CTC. Ambos comparten un vocabulario de 113 entradas (`ctc_vocab.json`), con el indice 0 reservado para el blank de CTC, y redimensionan cada linea a 64x2048 px. Los TrOCR son `VisionEncoderDecoderModel` inicializados desde `microsoft/trocr-small-stage1` y `microsoft/trocr-base-stage1` respectivamente, con ajuste fino completo y un vocabulario de decoder a nivel de caracter leido por `TibetanCharTokenizer`. El adaptador Qwen3-VL aplica LoRA con r=8 y alpha=16 sobre las proyecciones de atencion y MLP del modelo de lenguaje, partiendo de una base cuantizada en NF4.

Todos los modelos se entrenaron durante 4000 pasos con acumulacion de gradiente 8 y un 12,5 % de warmup lineal; el tamano de batch y la tasa de aprendizaje varian por arquitectura y estan en `config.py`. El split es 90/10 agrupado por pagina con semilla 42: 12 172 lineas de entrenamiento y 1355 de test. No se menciona RLHF ni DPO; el entrenamiento es supervisado con perdida CTC o de entropia cruzada segun el modelo. La innovacion practica del repositorio es la comparacion controlada de cinco enfoques sobre el mismo corpus, incluyendo la reproducibilidad exacta de las salidas del articulo en las primeras 20 lineas de test.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de lineas de texto tibetano tipografiado moderno.
- Transcripcion a nivel de caracter y de silaba, con metricas CER y SER reportadas.
- Procesamiento por lotes de directorios de imagenes, con salida TSV (`filename<TAB>transcription`).
- Ejecucion en CPU para CRNN, Easter2.0 y TrOCR; la variante Qwen3-VL requiere GPU CUDA con soporte bfloat16.
- Ajuste fino sobre material propio: el codigo de entrenamiento esta incluido y los checkpoints sirven como punto de partida.
- No soporta deteccion ni segmentacion de lineas: trabaja exclusivamente sobre recortes ya preparados.
- No soporta tool calling, agentes ni razonamiento multi-paso; son modelos de reconocimiento, no asistentes conversacionales.
- Capacidad multilingue limitada al tibetano; no se reporta transferencia a otros idiomas.

## Casos de uso

- Digitalizacion de canon budista tibetano: dado un lote de imagenes de lineas ya segmentadas por una herramienta externa como `tibetan-ocr-app`, la CRNN transcribe miles de lineas en CPU con un CER de 0,0018, lo que permite generar texto buscable a partir de escaneos de ediciones tipografiadas.
- Creacion de corpus paralelos imagen-texto para entrenamiento: las transcripciones de alta precision de la CRNN sirven como pseudoetiquetas para preentrenar modelos mayores o para ampliar el vocabulario de los TrOCR.
- Investigacion en OCR de bajos recursos: el repositorio incluye codigo de entrenamiento, hiperparametros y splits agrupados por pagina, lo que facilita experimentos reproducibles y comparaciones entre arquitecturas CTC y encoder-decoder.
- Verificacion de calidad en pipelines editoriales: usar TrOCR-base (CER 0,0066) como segundo modelo y comparar sus salidas con las de la CRNN para marcar lineas discrepantes y enviarlas a revision humana.
- Ajuste fino sobre nuevas colecciones: los checkpoints y el vocabulario permiten reentrenar sobre material de otra tradicion tipografica o de otra epoca, extendiendo la capa de salida si aparecen caracteres fuera del vocabulario de 113 entradas.
- Despliegue en entornos sin GPU: CRNN, Easter2.0 y TrOCR corren en CPU, lo que habilita su uso en servidores modestos o en estaciones de trabajo de bibliotecas y archivos sin aceleradores.
- Prototipado con modelos multimodales: el adaptador QLoRA de Qwen3-VL-2B (CER 0,0172) demuestra como un VLM generico puede adaptarse a una tarea OCR especifica con un adaptador pequeno, util para equipos que ya usan la familia Qwen3-VL.

## Benchmarks y rendimiento

Resultados sobre el split de test del corpus `BDRC/KhyentseWangpo` (1355 lineas), segun la Tabla 6 del articulo:

| Modelo | Inicializacion | CER | SER |
|---|---|---|---|
| CRNN (CNN + BiLSTM + CTC) | aleatoria | 0,0018 | 0,0041 |
| Easter2.0 (port a PyTorch, CTC) | aleatoria | 0,0048 | 0,0066 |
| TrOCR-small, ajuste fino completo | `microsoft/trocr-small-stage1` | 0,2002 | 0,4398 |
| TrOCR-base, ajuste fino completo | `microsoft/trocr-base-stage1` | 0,0066 | 0,0169 |
| Qwen3-VL-2B, adaptador QLoRA 4 bits | `Qwen/Qwen3-VL-2B-Instruct` | 0,0172 | 0,0260 |

El intervalo de confianza al 95 % por bootstrap para el CER de la CRNN es 0,0010-0,0029. El articulo reporta ademas tres tasas de error a nivel de palabra segmentada y las cuantizaciones post-entrenamiento de 8 y 4 bits de ambos TrOCR; estas ultimas no son checkpoints separados, sino los pesos de precision completa cargados con `BitsAndBytesConfig`.

## Requisitos de hardware

- CRNN, Easter2.0 y TrOCR-small/base: inferencia en CPU; no se especifica VRAM minima porque no requieren GPU.
- Qwen3-VL-2B con adaptador QLoRA: requiere GPU CUDA con soporte bfloat16; el modelo base se descarga del Hub en tiempo de ejecucion y se cuantiza en NF4, por lo que el peso en memoria es del orden de unos pocos GB, aunque el autor no publica la cifra exacta.
- GPU recomendadas: no especificadas por el autor; para Qwen3-VL-2B cualquier GPU con bfloat16 (por ejemplo, RTX 4090, A100, H100) es suficiente por el tamano del modelo base.
- Cabe en GPU de consumo: si, la variante Qwen3-VL-2B en NF4; los modelos CTC y TrOCR ni siquiera la necesitan.
- Opciones de despliegue: el repositorio proporciona `inference.py` (PyTorch, `transformers`, `peft`, `bitsandbytes`, `accelerate`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Entorno de referencia del articulo: Python 3.14, `torch==2.13.0`, `torchvision==0.28.0`, `transformers==5.15.0`, `peft==0.20.0`, `bitsandbytes==0.50.1`; los checkpoints TrOCR se entrenaron bajo Python 3.13.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | CER (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRNN (este repo) | no disponible | linea 64x2048 px, ~511 caracteres | 0,0018 | MIT | Hugging Face |
| TrOCR-base (este repo) | no disponible (base: ~334 M) | linea, imagen del procesador base | 0,0066 | MIT (base sin etiqueta de licencia) | Hugging Face |
| Qwen3-VL-2B QLoRA (este repo) | 2B (base) | linea, prompt de texto e imagen | 0,0172 | MIT (base Apache 2.0) | Hugging Face |
| Easter2.0 (este repo) | no disponible | linea 64x2048 px | 0,0048 | MIT | Hugging Face |

No se dispone de datos de benchmarks de otros OCR tibetanos comparables en la informacion proporcionada, por lo que la comparativa se limita a los cinco checkpoints del propio repositorio.

## Limitaciones y advertencias

- Solo lineas: ningun modelo segmenta paginas ni lee PDFs; es necesario detectar y recortar lineas con una herramienta externa antes de la inferencia.
- Un unico dominio de escritura: el entrenamiento cubre exclusivamente lineas tipografiadas modernas de KhyentseWangpo, pre-recortadas a aproximadamente 2000x77 px. El articulo muestra que la precision depende fuertemente del dominio, por lo que no deben esperarse estos CER/SER en impresiones xilograficas ni en escritura manual *dbu med*.
- Limite de salida: los modelos CTC redimensionan a 64x2048 px y emiten como maximo unos 511 caracteres por linea.
- Vocabulario cerrado: un caracter fuera del vocabulario se descarta de los objetivos CTC o se mapea a `[UNK]` en TrOCR; ampliarlo exige crecer la capa de salida o los embeddings del decoder antes de reentrenar.
- Riesgo de alucinacion: inherente a los modelos generativos (TrOCR y Qwen3-VL), que pueden producir texto plausible pero ausente en la imagen; la CRNN con CTC es menos propensa a este fenomeno.
- Licencias de modelos base: `Qwen/Qwen3-VL-2B-Instruct` es Apache 2.0, pero los checkpoints `microsoft/trocr-*-stage1` del Hub no llevan etiqueta de licencia, lo que conviene revisar antes de un uso comercial.
- Atribucion de datos: los pesos se publican bajo MIT, pero el corpus `BDRC/KhyentseWangpo` es ODC-By 1.0 y exige acreditar a BDRC.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado resultados de benchmarks independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo
- Articulo: Moore, J. y Lauren, P. (2026). "Syllable- and Word-Level Evaluation of Tibetan OCR". arXiv:2611.21303 — https://arxiv.org/abs/2611.21303
- Dataset de entrenamiento: https://huggingface.co/datasets/BDRC/KhyentseWangpo
- Herramienta de segmentacion de lineas de BDRC: https://github.com/buda-base/tibetan-ocr-app
- Modelo base Qwen3-VL: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Modelo base TrOCR-small: https://huggingface.co/microsoft/trocr-small-stage1
- Modelo base TrOCR-base: https://huggingface.co/microsoft/trocr-base-stage1
