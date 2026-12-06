# Izahat2/AchillASR-Tiny-AZ

## Resumen

AchillASR-Tiny-AZ es un modelo de reconocimiento automatico del habla (ASR) especializado en azerbaiyano, desarrollado por el usuario Izahat2. Se trata de un modelo extremadamente compacto, con solo 982.097 parametros totales, que parte del modelo base AuroraASR-1M y se entrena adicionalmente sobre 1.150 horas de audio en azerbaiyano. Su proposito es ofrecer transcripcion de voz en azerbaiyano con una huella de computo minima, priorizando velocidad de inferencia sobre precision absoluta.

El modelo emplea una arquitectura Conformer-lite con salida CTC y pesos de bloque compartidos, junto con un tokenizador SentencePiece BPE de 512 tokens de texto mas un token blank de CTC (513 clases de salida). Procesa audio mono a 16 kHz con caracteristicas log-Mel de 80 valores (ventana de 25 ms y paso de 10 ms).

Su relevancia radica en la relacion entre precision y coste: alcanza un WER del 21,97% y un CER del 7,08%, cifras cercanas a Whisper-large-v3 (21,00% WER) pero con tres ordenes de magnitud menos parametros y una velocidad de inferencia declarada de hasta 1.787,8x tiempo real en GPU. Esta pensado para despliegues en entornos con recursos muy limitados o para procesamiento masivo de audio a bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-lite con salida CTC y pesos de bloque compartidos |
| Parametros totales | 982.097 (0,982M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; procesa audio mono a 16 kHz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | azerbaiyano (az) |
| Licencia | unknown (no especificada) |
| Formato de pesos | safetensors, custom_code (aurora_asr) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura Conformer-lite, una variante reducida del Conformer que combina capas convolucionales y de atencion, con pesos de bloque compartidos para minimizar el numero de parametros. La salida es CTC (Connectionist Temporal Classification) con decodificacion greedy, que elimina repeticiones y tokens blank antes de leer los tokens de texto. El tokenizador es SentencePiece BPE con 512 tokens de texto y un token blank adicional, totalizando 513 clases de salida.

El entrenamiento parte del modelo base AuroraASR-1M y se continua sobre 1.150 horas de audio en azerbaiyano. El preprocesado de audio utiliza caracteristicas log-Mel de 80 valores con ventana de 25 ms y paso de 10 ms sobre audio mono a 16 kHz. No se especifica en la informacion disponible si se aplicaron tecnicas de RLHF, DPO u otras fases de ajuste, ni la composicion exacta del dataset de entrenamiento.

## Capacidades

- Transcripcion de voz a texto en azerbaiyano (ASR) con salida CTC.
- Procesamiento de audio mono a 16 kHz con extraccion de caracteristicas log-Mel.
- Decodificacion greedy CTC que elimina repeticiones y tokens blank.
- Inferencia de alta velocidad: hasta 1.787,8x tiempo real en GPU con extraccion de caracteristicas Triton y aproximadamente 917x en CPU.
- Extraccion de caracteristicas acelerada con Triton (2,74x mas throughput que el extractor CPU oficial).
- Evaluacion de transcripciones con calculo de WER y CER mediante script incluido (`evaluate_manifest.py`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio mas alla del ASR.

## Casos de uso

- Transcripcion masiva de archivos de audio en azerbaiyano: el modelo puede procesar grandes volumenes de grabaciones a bajo coste gracias a su velocidad de hasta 1.787,8x tiempo real en GPU y su minimo consumo de VRAM (0,02 GiB pico con Triton), ideal para pipelines de datos a escala.
- Subtitulado automatico de contenido audiovisual en azerbaiyano: su velocidad permite generar subtitulos en tiempo casi real incluso en hardware modesto, con un WER del 21,97% aceptable para aplicaciones no criticas.
- Despliegue en dispositivos de borde o sistemas embebidos: con menos de un millon de parametros y capacidad de ejecucion en CPU a aproximadamente 917x tiempo real, puede integrarse en entornos sin GPU dedicada.
- Preprocesamiento de voz para pipelines de NLP: transcripcion de audio a texto como paso previo a analisis de sentimiento, indexacion o busqueda en azerbaiyano.
- Investigacion en ASR de bajos recursos: modelo de referencia ultraligero para comparar tecnicas de compresion, destilacion o entrenamiento en idiomas con pocos datos.
- Evaluacion y benchmarking de sistemas ASR: el script incluido `evaluate_manifest.py` permite medir WER y CER sobre manifiestos JSONL propios, util para validar el modelo en dominios especificos antes de produccion.
- Prototipado rapido de aplicaciones de voz: su facil integracion via `transformers` (`AutoModelForCTC`) y su bajo coste computacional permiten iterar rapidamente en demos y pruebas de concepto.

## Benchmarks y rendimiento

Datos publicados en la model card (las velocidades de Whisper provienen de tests externos con distinto hardware y configuracion, por lo que son referencias aproximadas):

| Modelo | Parametros | WER | CER | Velocidad GPU (x tiempo real) | Velocidad CPU (x tiempo real) |
|---|---:|---:|---:|---:|---:|
| Whisper-small (baseline) | 242M | 52,17% | 14,52% | 10x | 5,6x |
| Whisper-medium (baseline) | 769M | 34,54% | 9,00% | 3,3x | 2,0x |
| Whisper-large-v3 (baseline) | 1.543M | 21,00% | 5,51% | 1,5x | 0,57x* |
| Whisper-large-v3-turbo (baseline) | 809M | 22,99% | 6,55% | 15,1x | 5,1x |
| AchillASR-Tiny-AZ | 0,982M | 21,97% | 7,08% | 1.787,8x / 652,2x | ~917x |

Notas de la model card: la velocidad GPU de Achill se midio en una RTX 4060 Laptop con batch size 1 y decodificacion greedy CTC, incluyendo extraccion de caracteristicas, computo y decodificacion (sin lectura de archivo ni remuestreo). Con extraccion Triton: 1.042,6 segundos de audio en 0,583 segundos (342,9 clips/s); con extractor CPU: 1,598 segundos (125,1 clips/s). La prueba CPU-only uso un Intel Core i7-13650HX con 4 hilos de PyTorch. El resultado de Whisper-large-v3 en CPU vario entre ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: 0,02 GiB de pico asignado con extraccion Triton y 0,01 GiB con extractor CPU (segun PyTorch); el uso total de GPU puede ser superior.
- GPU recomendadas: cualquier GPU con CUDA; el benchmark se realizo en una RTX 4060 Laptop.
- Cabe en cualquier GPU consumer, incluidas las de gama baja, y tambien funciona en CPU.
- Opciones de despliegue: `transformers` con `AutoModelForCTC` y `trust_remote_code=True`; extraccion de caracteristicas Triton (recomendada en GPU) o extractor CPU oficial; script de benchmark `benchmark_inference.py` y evaluador `evaluate_manifest.py` incluidos en el repositorio.
- Latencia y throughput: 1.787,8x tiempo real en GPU con Triton (342,9 clips/s), 652,2x con extractor CPU en GPU (125,1 clips/s) y aproximadamente 917x en CPU-only.

## Comparativa con modelos similares

| Modelo | Parametros | WER | CER | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| AchillASR-Tiny-AZ | 0,982M | 21,97% | 7,08% | unknown | Hugging Face (Izahat2) |
| Whisper-large-v3 | 1.543M | 21,00% | 5,51% | no disponible en la informacion | OpenAI / Hugging Face |
| Whisper-large-v3-turbo | 809M | 22,99% | 6,55% | no disponible en la informacion | OpenAI / Hugging Face |
| Whisper-medium | 769M | 34,54% | 9,00% | no disponible en la informacion | OpenAI / Hugging Face |
| Whisper-small | 242M | 52,17% | 14,52% | no disponible en la informacion | OpenAI / Hugging Face |

AchillASR-Tiny-AZ ofrece una precision en WER cercana a Whisper-large-v3 (21,97% frente a 21,00%) con aproximadamente 1.570 veces menos parametros, a costa de un CER algo superior (7,08% frente a 5,51%) y de estar limitado al azerbaiyano. Frente a Whisper-large-v3-turbo, mejora ligeramente el WER (21,97% frente a 22,99%) con una fraccion minima de los parametros.

## Limitaciones y advertencias

- Licencia no especificada ("unknown"): no se puede confirmar el uso comercial; la model card recomienda revisar las licencias del modelo original (AuroraASR-1M) y del audio de entrenamiento antes de compartir o desplegar el modelo.
- Modelo monoidioma: solo soporta azerbaiyano; no se documentan capacidades multilingues.
- Precision limitada: un WER del 21,97% y un CER del 7,08% implican errores frecuentes en transcripciones, no apto para aplicaciones donde la exactitud sea critica sin revision humana.
- Riesgo de alucinacion y errores en audio con ruido, acentos no representados o dominios alejados del dataset de entrenamiento; no se documentan analisis de sesgo.
- Entrenado sobre 1.150 horas de audio: posible menor robustez en dominios especificos (tecnico, medico, jerga) no cubiertos.
- Requiere `trust_remote_code=True` por el uso de codigo personalizado (aurora_asr), lo que implica ejecutar codigo del autor del modelo.
- No se dispone de informacion sobre cuantizaciones, contexto maximo de audio ni limites de duracion por clip.
- El rendimiento en velocidad depende en gran medida del extractor de caracteristicas elegido (Triton frente a CPU); usar el extractor CPU reduce el throughput a aproximadamente un tercio.

## Enlaces

- Hugging Face: https://huggingface.co/Izahat2/AchillASR-Tiny-AZ
- Modelo base AuroraASR-1M: https://huggingface.co/AuroraAI-Research/AuroraASR-1M
- Benchmark de velocidad Whisper (gigagpu): https://gigagpu.com/whisper-rtf-by-gpu/
- Benchmark Whisper turbo (saharshkoli14): https://github.com/saharshkoli14/ASR-fairness-research/blob/main/RESULTS.md
- Resultados CPU Whisper (PBNZ): https://github.com/PBNZ/watch-local/blob/main/docs/benchmarks.md
- Benchmark Whisper turbo CPU (thefastscribe): https://thefastscribe.com/guides/whisper-speed-benchmarks
