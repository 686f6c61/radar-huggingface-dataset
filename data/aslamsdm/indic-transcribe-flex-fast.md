# Aslamsdm/indic-transcribe-flex-fast

## Resumen
Indic-Transcribe Flex Fast es un derivado comunitario no oficial de Bodhan Flex (Bodhan AI / AI4Bharat, a su vez derivado de NVIDIA Canary-1B-v2) publicado por el usuario Aslamsdm. El repositorio contiene dos cabezales CTC pequenos (19,8 MB cada uno en fp16) que sustituyen el decodificador autorregresivo de 24 capas del modelo base por un camino no autorregresivo de 2 capas Transformer, reduciendo el coste de decodificacion de aproximadamente 300 ms a unos 4 ms por clip en Apple Silicon.

El modelo resuelve la transcripcion de voz en malayalam (script nativo) y en malayalam romanizado (manglish) mas ingles. No incluye el codificador FastConformer (1024 dimensiones por frame, ~80 ms por frame, ventana maxima de 30 s), que debe obtenerse por separado de los pesos de Bodhan Flex. Se distribuye en formato safetensors para la libreria MLX y esta marcado como experimental.

Su relevancia actual es de nicho: demuestra que una destilacion por CTC sobre las salidas del profesor permite dictado en tiempo real en macOS, y sirve como referencia tecnica para quien quiera portar decodificadores ASR a entornos con presupuesto de computo muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos cabezales CTC: LayerNorm(1024) -> Linear(1024, 512) -> 2 capas Transformer encoder pre-norm (d_model 512, 8 cabezas, FFN 2048, ReLU) -> Linear(512, 6001). Requiere el encoder FastConformer de Bodhan Flex (no incluido) |
| Parametros totales | No disponible de forma explicita; los ficheros de pesos ocupan 19.823.066 bytes en fp16 cada uno (aproximadamente 9,9 M de parametros por cabezal) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Maximo 30 s de audio por llamada al encoder; frames de ~80 ms con 1024 valores |
| Tipos de cuantizacion | Pesos en fp16; el encoder asociado se puede ejecutar en int8 via CoreML (Apple Neural Engine). No se documentan otras cuantizaciones para los cabezales |
| Idiomas soportados | Malayalam (script nativo) y malayalam romanizado (manglish) + ingles (`ml`, `en`) |
| Licencia | Indic Open Model License v1 (`license: other` con `license_name: indic-open-model-license-v1`) |
| Formato de pesos | `safetensors` (fp16), con nombres de clave estilo PyTorch; libreria declarada `mlx` |

## Arquitectura y entrenamiento
Cada cabezal es un modulo pequeno que consume la salida del encoder FastConformer de Bodhan Flex sin modificarlo. La secuencia es: normalizacion LayerNorm sobre las 1024 dimensiones del frame, proyeccion lineal a 512, dos capas de encoder Transformer con atencion de 8 cabezas y FFN de 2048 con ReLU (norm_first, dropout 0), y una capa de salida lineal a 6001 clases. La clase 0 es el token blank de CTC y la clase k (k >= 1) mapea al id `k - 1 + 1152` del tokenizador de Bodhan, saltando los 1152 tokens especiales. La decodificacion consiste en argmax por frame, colapso de repeticiones, eliminacion de blanks y union de piezas del `tokenizer.json` sustituyendo `▁` por espacio.

El entrenamiento se hizo por destilacion de conocimiento con perdida CTC, usando como objetivos las transcripciones greedy del profesor Bodhan Flex sobre audio publico. `ctc2` se entreno con el prompt de script nativo y `ctc2r` con el prompt romanizado; este ultimo uso unos 550.000 clips. Las fuentes son IMaSC (CC BY-SA 4.0), IndicVoices (CC BY 4.0), Shrutilipi (CC BY 4.0), YODAS2 subconjuntos `ml000` y `en000` (CC BY 3.0) y MLCommons People's Speech subconjunto limpio. Se deduplico el audio por hash y se reservaron clips de evaluacion. No se reporta RLHF ni DPO.

## Capacidades
- Reconocimiento automatico de voz en malayalam en script nativo con el cabezal `ctc2`.
- Reconocimiento de malayalam romanizado (manglish) y de ingles con el cabezal `ctc2r`.
- Decodificacion CTC no autorregresiva, aproximadamente 75 veces mas rapida que el decodificador de 24 capas del profesor (4 ms frente a 300 ms por clip en Apple M-series).
- Ejecucion en local en macOS con MLX y con encoder CoreML int8 en Apple Neural Engine (60-70 ms por clip).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de transcripcion.
- No ofrece marcas de tiempo ni puntuacion garantizada.
- No hay modo thinking ni capacidad de vision o audio generativo.

## Casos de uso
- Dictado en tiempo real en macOS: integrado en la opcion experimental "Bodhan Flex Fast" de la aplicacion Muesli, donde la latencia del cabezal (4 ms) hace viable la transcripcion continua sin bloquear la interfaz.
- Transcripcion de notas de voz en malayalam y manglish: el cabezal `ctc2r` produce texto romanizado directamente, lo que evita conversiones de script posteriores en aplicaciones de mensajeria.
- Pipelines de ASR por lotes con audio de dominio limpio: en People's Speech el error de token romanizado es del 2,92 %, adecuado para subtitulado de grabaciones de estudio con audio controlado.
- Evaluacion comparativa de decodificadores CTC frente a autorregresivos: el repositorio proporciona codigo de carga y decodificacion que permite medir el compromiso entre tasa de error y latencia en un mismo encoder.
- Prototipado de investigacion en destilacion ASR: el esquema de destilacion con objetivos greedy del profesor sirve de plantilla reproducible para crear cabezales rapidos sobre otros encoders.
- Transcripcion de bajo consumo en dispositivos Apple: al ejecutar el encoder en Neural Engine y el cabezal en MLX, el conjunto cabe en un portatil sin GPU dedicada, apto para aplicaciones de accesibilidad sin conexion.
- Base para experimentos de mezcla de codigos malayalam-ingles: el codificador compartido y los dos cabezales permiten comparar el rendimiento en script nativo frente a romanizado sobre el mismo audio.

## Benchmarks y rendimiento
Los numeros miden acuerdo con la transcripcion greedy del profesor, no WER frente a etiquetas humanas.

| Conjunto | Cabezal | Metrica | Valor |
|---|---|---|---|
| IMaSC eval (150 clips) | ctc2r | Tasa de error de token romanizado | 5,82 % |
| Shrutilipi held-out | ctc2r | Tasa de error de token romanizado | 28,44 % |
| People's Speech held-out | ctc2r | Tasa de error de token romanizado | 2,92 % |
| YODAS ingles held-out | ctc2r | Tasa de error de token romanizado | 34,92 % |
| YODAS malayalam | ctc2r | Tasa de error de token romanizado | 35,89 % |
| IMaSC eval (150 clips) | ctc2 | CER en script nativo | 2,29 % |

El conjunto de evaluacion de IMaSC procede de la misma distribucion que parte de los datos de entrenamiento, y YODAS malayalam solapa con datos previos, por lo que ambos resultados son optimistas. No se publican MMLU, HumanEval, GSM8K ni otros benchmarks al no aplicar a un modelo ASR.

## Requisitos de hardware
- VRAM: no disponible de forma explicita. Cada cabezal ocupa 19,8 MB en fp16, por lo que el cuello de botella es el encoder FastConformer de Bodhan Flex (no incluido en este repositorio).
- GPU recomendadas: no hay datos para GPU dedicadas; el modelo esta pensado para Apple Silicon (M-series) con MLX y CoreML int8 en Apple Neural Engine.
- Cabe en hardware consumer: si, en Mac con chip de la serie M; no se documenta soporte para GPU NVIDIA o AMD.
- Opciones de despliegue: MLX (libreria declarada) con decodificacion CTC manual segun el codigo de la model card; el encoder puede portarse a CoreML int8. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un cabezal CTC de este tamano.
- Latencia: cabezal ~4 ms por clip; decodificador del profesor ~300 ms; encoder 60-70 ms en Neural Engine (CoreML int8) en Apple M-series. Throughput no disponible.
- Restriccion de ventana: una llamada al encoder admite como maximo 30 s de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indic-Transcribe Flex Fast (ctc2 / ctc2r) | ~9,9 M por cabezal (19,8 MB fp16), requiere encoder externo | 30 s de audio (~80 ms/frame) | 2,29 % CER en IMaSC (script nativo); 34,92 %-35,89 % de error de token en YODAS | Indic Open Model License v1 | HF, experimental, 0 descargas |
| Bodhan Flex (`bodhan-ai/indic-transcribe-flex`) | No disponible en la informacion | 30 s de audio | Profesor de referencia; sin numeros publicados aqui | No disponible en la informacion | HF |
| NVIDIA Canary-1B-v2 | 1 B (indicado en la model card del autor) | No disponible | No disponible | CC BY 4.0 | HF |

La comparativa se limita a los tres modelos nombrados en la model card; no se dispone de mas datos para ampliarla.

## Limitaciones y advertencias
- El modelo es experimental y no cuenta con el respaldo de Bodhan AI, AI4Bharat ni IIT Madras; el autor declara no tener afiliacion con ellos.
- El cabezal no funciona sin el encoder FastConformer de Bodhan Flex, que no esta incluido en el repositorio.
- Los cabezales heredan los errores y sesgos del profesor: si Bodhan Flex transcribe mal jerga o palabras raras, el cabezal aprende ese texto erroneo.
- Lenguaje casual y audio de YouTube presentan aproximadamente un 35 % de error de token.
- La puntuacion no esta garantizada.
- Solo se ha probado con malayalam e ingles; no hay evidencia de generalizacion a otros idiomas.
- No se generan marcas de tiempo.
- Una llamada al encoder admite un maximo de 30 s de audio.
- Los resultados de IMaSC y de YODAS malayalam son optimistas por solapamiento con datos de entrenamiento.
- Uso comercial: la licencia Indic Open Model License v1 es de tipo "other"; deben revisarse los terminos del fichero LICENSE.md antes de cualquier despliegue productivo. El modelo base NVIDIA Canary-1B-v2 esta bajo CC BY 4.0 y las fuentes de audio tienen licencias CC BY, CC BY-SA y CC BY 3.0 que pueden imponer condiciones adicionales.
- La model card cita como origen un directorio `Muesli-HQ/indic-transcribe-flex-coreml` y un repositorio GitHub de Muesli cuya referencia exacta no figura completa en los datos disponibles.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Aslamsdm/indic-transcribe-flex-fast
- Modelo base Bodhan Flex: https://huggingface.co/bodhan-ai/indic-transcribe-flex
- Canary-1B-v2 de NVIDIA: https://huggingface.co/nvidia/canary-1b-v2
- Encoder CoreML y `native-assets/tokenizer.json`: https://huggingface.co/Muesli-HQ/indic-transcribe-flex-coreml
- Aplicacion Muesli: https://github.com/Muesli-HQ/muesli
- Repositorio originalmente citado como `Muesli-HQ/indic-transcribe-flex-coreml`: referencia incompleta en los datos proporcionados; verificar en Hugging Face.
