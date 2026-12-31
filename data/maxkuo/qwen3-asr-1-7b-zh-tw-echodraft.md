# Maxkuo/Qwen3-ASR-1.7B-zh-TW-EchoDraft

## Resumen
EchoDraft para Qwen3-ASR-1.7B-zh-TW es un modelo borrador (draft model) de 71,3 millones de parametros disenado para acelerar la decodificacion del modelo de reconocimiento automatico del habla Maxkuo/Qwen3-ASR-1.7B-zh-TW mediante decodificacion especulativa. Lo desarrolla el autor Maxkuo y se publica bajo licencia CC-BY-SA-4.0, con pesos en safetensors y soporte tanto para PyTorch como para MLX.

El problema que resuelve es la latencia de decodificacion en tareas de ASR: el modelo borrador propone varios tokens por ronda y el modelo Qwen verifica en una sola pasada cuales acepta, de modo que la salida final sigue siendo la del modelo grande. Segun la model card, con 5 conjeturas por ronda se alcanzan 4,16 tokens por ronda en mandarin de Taiwan y 2,9x de velocidad de decodificacion en una RTX 3060 Ti.

Es relevante porque demuestra una tecnica de decodificacion especulativa especifica para ASR multimodal (la entrada de audio forma parte del decodificador) con un modelo de un solo bloque, sin self-attention ni cache creciente, y porque no es un modelo autonomo: solo funciona emparejado con Qwen3-ASR-1.7B-zh-TW.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque unico sin self-attention, con estado recurrente y atencion a estados de audio de la capa 21 de Qwen3-ASR; modelo borrador para decodificacion especulativa |
| Parametros totales | 71.344.384 (71,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base Qwen3-ASR-1.7B-zh-TW) |
| Tipos de cuantizacion | No es un modelo para cuantizar: se usa junto al base en bf16 (PyTorch/CUDA) o con la version 8-bit MLX del base |
| Idiomas soportados | zh, en (mandarin de Taiwan, mandarin continental e ingles segun los corpus de entrenamiento) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (libreria pytorch; mismos pesos ejecutables en PyTorch y MLX) |
| Tamano del repo | 0,5 GB |
| Pipeline | automatic-speech-recognition (como draft de ASR, no autonomo) |

## Arquitectura y entrenamiento
El modelo es un borrador especifico para Qwen3-ASR, donde el audio forma parte de la entrada del decodificador y atraviesa todas sus capas. El draft atiende a los estados que deja la capa 21 de 28 en las posiciones de audio, estados que Qwen calcula de todos modos. Por cada conjetura, un unico bloque combina el token anterior con un estado que arrastra de la conjetura previa, atiende a esos estados de audio y aplica una capa feed-forward. El estado arrastrado parte del estado oculto final de Qwen y de las salidas de las capas 7, 14 y 21, y se normaliza antes de pasarse. Las conjeturas se puntuan con la matriz de embeddings del propio Qwen sobre los 32.768 tokens mas frecuentes de las transcripciones de entrenamiento de la release anterior.

El entrenamiento congela Qwen y entrena al borrador para predecir lo que Qwen mismo escribe, sin usar transcripciones humanas. Los datos son 223 horas de mandarin de Taiwan, mandarin continental e ingles procedentes de nueve corpus publicos, con 127.948 segmentos (cifra segun la model card). El metodo y los experimentos se describen en el informe tecnico "EchoDraft: Where Should the Draft Listen?".

## Capacidades
- Generacion de conjeturas de tokens para decodificacion especulativa en ASR; no transcribe por si solo.
- Verificacion delegada en Qwen3-ASR-1.7B-zh-TW: cada token final lo decide el modelo base.
- Funciona con el modelo base en precision completa (PyTorch/CUDA) y con su version 8-bit MLX para Apple Silicon.
- Soporta lotes de conjeturas configurables (1, 2, 3, 5 u 8 conjeturas por ronda), con rendimiento creciente a mas conjeturas.
- Decodificacion de audio con VAD opcional mediante el paquete `qwen3-asr-draft[vad]`.
- Multiples dominios de audio: lectura, conferencias, reuniones y conversaciones, en mandarin de Taiwan, mandarin continental e ingles.
- No soporta tool calling, function calling, agentes, vision, audio de salida ni modo de razonamiento explicito.

## Casos de uso
- Transcripcion de audio en tiempo casi real: al reducir la decodificacion 2,9x en mandarin de Taiwan, el modelo acelera la generacion de subtitulos y transcripciones en aplicaciones donde la latencia importa.
- Procesado por lotes de archivos de audio largos: el draft reduce el coste total de decodificacion de cada segmento, util en pipelines de ingestas de podcasts, clases o reuniones.
- Subtitulado de conferencias y clases en mandarin de Taiwan: NTUML2021, con terminos en ingles, obtiene 4,35 tokens por ronda con 5 conjeturas y 3,06x de velocidad de decodificacion.
- Transcripcion de reuniones multilingues (mandarin e ingles): los conjuntos AliMeeting, AISHELL-4 y AMI muestran entre 2,47x y 2,59x de aceleracion en decodificacion.
- Despliegue en equipos de consumo: con una RTX 3060 Ti se obtiene un 2,9x de mejora, lo que permite ASR local en hardware modesto.
- Integracion en flujos de investigacion sobre decodificacion especulativa: el codigo de `decode_chunk` del repositorio permite montar el draft en un bucle propio y medir tokens por ronda y coincidencia de fragmentos.
- Evaluacion comparativa de ASR en Apple Silicon: la version 8-bit MLX permite ejecutar ASR con draft en Macs con chip Apple.

## Benchmarks y rendimiento

Tokens por ronda (medidos offline, todos los segmentos de cada conjunto; 100 segmentos de NTUML2021 y las primeras 300 frases de Common Voice):

| Conjunto de prueba | 1 conjetura | 2 conjeturas | 3 conjeturas | 5 conjeturas | 8 conjeturas |
|---|---|---|---|---|---|
| Common Voice 19 zh-TW test (mandarin de Taiwan, lectura) | 1,83 | 2,52 | 3,13 | 3,96 | 5,09 |
| NTUML2021 test (clases en mandarin de Taiwan con terminos en ingles) | 1,86 | 2,61 | 3,27 | 4,35 | 5,48 |
| LibriSpeech test-clean (ingles, lectura) | 1,84 | 2,55 | 3,16 | 4,09 | 5,05 |
| LibriSpeech test-other (ingles, lectura) | 1,82 | 2,49 | 3,05 | 3,88 | 4,66 |
| AISHELL-1 test (mandarin, lectura) | 1,76 | 2,37 | 2,85 | 3,50 | 3,98 |
| AliMeeting (reuniones en mandarin) | 1,77 | 2,40 | 2,88 | 3,56 | 4,16 |
| AISHELL-4 test (reunion en mandarin) | 1,76 | 2,38 | 2,85 | 3,46 | 4,03 |
| AMI (reuniones en ingles) | 1,78 | 2,45 | 2,94 | 3,65 | 4,27 |

Velocidad en RTX 3060 Ti (PyTorch con CUDA Graphs en bfloat16, 5 conjeturas por ronda, un segmento cada vez):

| Conjunto de prueba | Solo decodificacion | Incluyendo encoder de audio y prompt |
|---|---|---|
| Common Voice 19 zh-TW test | 2,82x | 1,85x |
| NTUML2021 test | 3,06x | 1,96x |
| LibriSpeech test-clean | 3,13x | 2,44x |
| LibriSpeech test-other | 2,69x | 2,16x |
| AISHELL-1 test | 2,44x | 1,79x |
| AliMeeting | 2,47x | 1,93x |
| AISHELL-4 test | 2,59x | 2,16x |
| AMI | 2,58x | 1,95x |
| Media, mandarin de Taiwan | 2,94x | 1,90x |
| Media, otros seis conjuntos | 2,65x | 2,07x |

No se han publicado resultados de benchmarks de calidad de transcripcion (WER/CER) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; depende del modelo base Qwen3-ASR-1.7B-zh-TW, al que se anaden los 71,3 M de parametros del borrador (47,9 MB en bf16, 23,9 MB en 8-bit, calculo propio a partir de los parametros).
- GPU medidas en la model card: NVIDIA RTX 3060 Ti, con PyTorch y CUDA Graphs en bfloat16.
- Apple Silicon: soportado via MLX, emparejado con la version 8-bit del modelo base.
- Cabe en GPU de consumo: si, la RTX 3060 Ti es la GPU de referencia con la que se midio.
- Opciones de despliegue: paquete `qwen3-asr-draft` (v0.2.0 o posterior) instalado desde GitHub, modo CLI `try` y API `decode_chunk`; en Apple Silicon, repositorio `echodraft` con `mlx-qwen3-asr` y ejemplo `examples/mlx_try.py`.
- No es un `assistant_model` compatible directamente con transformers ni con vLLM.
- Latencia y throughput: no disponible en valores absolutos (segundos o tokens/s); solo se publican factores de aceleracion relativos (2,44x a 3,13x en decodificacion segun el conjunto). Con varios segmentos decodificados a la vez, la ganancia es menor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maxkuo/Qwen3-ASR-1.7B-zh-TW-EchoDraft (este modelo) | 71,3 M | no disponible | 2,9x en decodificacion de mandarin de Taiwan (RTX 3060 Ti, 5 conjeturas); 4,16 tokens/ronda | cc-by-sa-4.0 | Hugging Face |
| Maxkuo/Qwen3-ASR-1.7B-EchoDraft | no disponible | no disponible | no disponible | no disponible | Hugging Face (borrador oficial para Qwen3-ASR-1.7B) |
| Maxkuo/Qwen3-ASR-1.7B-zh-TW (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8 (base en 8-bit MLX) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Otros modelos borradores comparables (por ejemplo, borradores de decodificacion especulativa de otras familias ASR) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- No es un modelo de reconocimiento del habla: no puede transcribir por si solo y solo funciona con Qwen3-ASR-1.7B-zh-TW (en precision completa o en la version 8-bit MLX).
- No es un `assistant_model` directo para transformers ni vLLM; requiere el paquete `qwen3-asr-draft` (v0.2.0 o superior) o el ejemplo MLX del repositorio.
- El texto puede diferir ligeramente respecto a la decodificacion sin borrador: al verificar varios tokens a la vez se redondean numeros de manera distinta y dos elecciones casi empatadas pueden intercambiarse. En las pruebas medidas, 2 de 200 segmentos de mandarin de Taiwan difirieron.
- Con lotes de varios segmentos decodificados a la vez, la ganancia de velocidad es menor.
- El vocabulario de conjetura se limita a los 32.768 tokens mas frecuentes de las transcripciones de entrenamiento de la release anterior, lo que puede limitar la cobertura de tokens raros.
- Existe solapamiento entre los datos de entrenamiento y los conjuntos de prueba: hay otras grabaciones de Common Voice zh-TW y otras clases de NTUML2021 en el entrenamiento, por lo que las cifras de esos conjuntos no son estrictamente fuera de distribucion.
- Licencia CC-BY-SA-4.0: uso comercial permitido, pero con obligaciones de atribucion y de compartir bajo la misma licencia las obras derivadas; revisar la compatibilidad con el resto del pipeline.
- Sesgos conocidos y riesgos de alucinacion: no disponibles en la informacion proporcionada; al delegarse la salida final en el modelo base, estos riesgos dependen de Qwen3-ASR-1.7B-zh-TW.
- Idiomas: solo zh y en; no se declara soporte para otras lenguas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-EchoDraft
- Modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Version 8-bit MLX del modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8
- Borrador oficial para el modelo Qwen3-ASR-1.7B: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-EchoDraft
- Repositorio de codigo: https://github.com/maxkuo-gc/echodraft
- Informe tecnico (PDF): https://github.com/maxkuo-gc/echodraft/blob/main/docs/EchoDraft-report.pdf
- Dataset de entrenamiento: https://huggingface.co/datasets/Maxkuo/Qwen3-ASR-zh-TW-draft-train
