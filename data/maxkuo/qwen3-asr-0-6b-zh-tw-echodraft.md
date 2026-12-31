# Maxkuo/Qwen3-ASR-0.6B-zh-TW-EchoDraft

## Resumen

EchoDraft para Qwen3-ASR-0.6B-zh-TW es un modelo borrador (draft model) de 21 millones de parametros disenado para acelerar la decodificacion del modelo de reconocimiento automatico del habla Maxkuo/Qwen3-ASR-0.6B-zh-TW mediante decodificacion especulativa. Lo desarrolla el usuario Maxkuo y se publica bajo licencia CC-BY-SA-4.0. No es un modelo de ASR autonomo: propone tokens candidatos que el modelo Qwen3-ASR completo verifica en una sola pasada, de modo que la salida final sigue siendo responsabilidad del modelo principal.

El interes practico reside en la ganancia de velocidad medida: hasta 3,0x en decodificacion de mandarin de Taiwan (2,57x de media en otros seis conjuntos de ingles y mandarin) con 5 conjeturas por ronda sobre una NVIDIA RTX 3060 Ti, alcanzando 4,18 tokens por ronda en mandarin de Taiwan frente al 1 de la decodificacion sin borrador. Su arquitectura prescinde de autoatencion y de una cache que crezca durante la decodificacion, lo que reduce el coste de memoria y permite ejecutar los mismos pesos tanto en PyTorch como en MLX.

Su relevancia actual es limitada pero especifica: sirve para desplegar transcripcion de mandarin de Taiwan en GPU de consumo con una mejora de latencia cercana al triple en la fase de decodificacion, sin modificar el modelo de referencia ni sacrificar la calidad de verificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de un solo bloque, sin autoatencion, para decodificacion especulativa (EchoDraft) |
| Parametros totales | 21.008.640 (21,0 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (atencion sobre los estados de audio de la capa 21 de 28 del modelo Qwen3-ASR base) |
| Tipos de cuantizacion | Pesos completos en PyTorch (bfloat16) y version q8 del modelo Qwen3-ASR de referencia para MLX; cuantizacion del borrador no disponible |
| Idiomas soportados | zh (mandarin, con enfasis en mandarin de Taiwan), en |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (PyTorch); pesos compatibles con MLX |
| Tamano del repositorio | 0,3 GB |
| Modelo base | Maxkuo/Qwen3-ASR-0.6B-zh-TW |
| Vocabulario de puntuacion de conjeturas | 32.768 tokens mas frecuentes de los transcriptos de entrenamiento |
| Dataset de entrenamiento | Maxkuo/Qwen3-ASR-zh-TW-draft-train |

## Arquitectura y entrenamiento

El borrador es un bloque unico que no utiliza self-attention ni cache creciente durante la decodificacion. En Qwen3-ASR el audio forma parte de la entrada del decodificador y atraviesa todas sus capas; el borrador atiende a los estados que la capa 21 de 28 del modelo principal deja en las posiciones de audio, que Qwen ya calcula de todos modos. Para cada conjetura, un bloque combina el token anterior con un estado arrastrado de la conjetura previa, atiende a esos estados de audio y aplica una capa feed-forward. El estado arrastrado parte del estado oculto final de Qwen y de las salidas de las capas 7, 14 y 21, y se normaliza antes de propagarse. Las conjeturas se puntuan con la matriz de embeddings propia de Qwen sobre los 32.768 tokens mas frecuentes de los transcriptos de entrenamiento de la version anterior.

El entrenamiento congela Qwen por completo: el borrador aprende a predecir lo que Qwen escribe, por lo que no se emplean transcripciones humanas como objetivo. Los datos consisten en 223 horas de mandarin de Taiwan, mandarin continental e ingles procedentes de nueve corpus publicos, con 127.948 segmentos (la informacion de la model card se interrumpe en ese punto). El metodo y los experimentos completos se documentan en el informe tecnico "EchoDraft: Where Should the Draft Listen?".

## Capacidades

- Generacion de conjeturas de tokens para decodificacion especulativa sobre Qwen3-ASR-0.6B-zh-TW.
- Verificacion delegada al modelo Qwen3-ASR completo, que decide cada token final.
- Soporte para mandarin de Taiwan, mandarin continental e ingles.
- Ejecucion con los mismos pesos en PyTorch (GPU NVIDIA) y en MLX (Apple Silicon).
- Funcionamiento sin cache creciente durante la decodificacion.
- Integracion mediante el paquete `qwen3-asr-draft` (version 0.2.0 o superior) con VAD opcional.
- No es un modelo de reconocimiento del habla: no transcribe por si solo.
- No es un `assistant_model` valido para transformers ni vLLM.
- Solo es compatible con Maxkuo/Qwen3-ASR-0.6B-zh-TW (version de precision completa o MLX q8).

## Casos de uso

- Transcripcion acelerada de mandarin de Taiwan en GPU de consumo: desplegar Qwen3-ASR-0.6B-zh-TW junto al borrador en una RTX 3060 Ti permite reducir el tiempo de decodificacion hasta 3,0x, factible para archivos largos y lotes pequenos.
- Servicios de subtitulado de conferencias y clases en mandarin de Taiwan: el test NTUML2021 (clases con terminos en ingles) alcanza 4,38 tokens por ronda con 5 conjeturas, lo que reduce la latencia en transcripcion en tiempo casi real.
- Procesado por lotes de corpus de audio en ingles y mandarin: con 2,57x de media en seis conjuntos adicionales (LibriSpeech, AISHELL-1, AliMeeting, AISHELL-4, AMI), el borrador acelera pipelines de generacion masiva de transcripciones.
- Despliegue en portatiles Mac con Apple Silicon: usando Qwen3-ASR-0.6B-zh-TW-mlx-q8 en MLX junto al borrador, se puede transcribir audio localmente sin GPU dedicada.
- Integracion en un bucle de decodificacion propio: partir de la funcion `decode_chunk` del repositorio echodraft para integrar la decodificacion especulativa en un servicio existente.
- Evaluacion comparativa de estrategias de decodificacion especulativa: la herramienta `qwen3-asr-draft try` decodifica un archivo dos veces (con y sin borrador) e imprime tiempos, tokens por ronda y numero de fragmentos identicos, util para validar despliegues antes de produccion.
- Transcripcion de reuniones con mezcla de idiomas zh/en: los conjuntos AliMeeting y AMI, con 3,35 a 3,42 tokens por ronda, muestran que el borrador funciona en audio conversacional multi-hablante.

## Benchmarks y rendimiento

Tokens por ronda medidos en modo offline sobre todos los segmentos de cada conjunto (100 segmentos de NTUML2021 y las primeras 300 frases de Common Voice):

| Conjunto de test | 1 conjetura | 2 conjeturas | 3 conjeturas | 5 conjeturas | 8 conjeturas |
|---|---|---|---|---|---|
| Common Voice 19 zh-TW test (mandarin de Taiwan, leido) | 1,85 | 2,53 | 3,13 | 3,97 | 4,94 |
| NTUML2021 test (clases en mandarin de Taiwan con terminos en ingles) | 1,88 | 2,60 | 3,29 | 4,38 | 5,50 |
| LibriSpeech test-clean (ingles, leido) | 1,84 | 2,54 | 3,14 | 4,04 | 4,94 |
| LibriSpeech test-other (ingles, leido) | 1,81 | 2,46 | 3,00 | 3,79 | 4,50 |
| AISHELL-1 test (mandarin, leido) | 1,78 | 2,38 | 2,88 | 3,55 | 4,02 |
| AliMeeting (reuniones en mandarin) | 1,76 | 2,37 | 2,81 | 3,41 | 3,89 |
| AISHELL-4 test (reunion en mandarin) | 1,76 | 2,37 | 2,78 | 3,42 | 3,88 |
| AMI (reuniones en ingles) | 1,75 | 2,35 | 2,76 | 3,35 | 3,81 |

Velocidad en RTX 3060 Ti, PyTorch con CUDA Graphs en bfloat16, 5 conjeturas por ronda, un segmento a la vez (conjuntos de mandarin de Taiwan con 100 segmentos cronometrados 5 veces; los demas, 40 segmentos cronometrados 3 veces):

| Conjunto de test | Solo decodificacion | Incluyendo codificador de audio y prompt |
|---|---|---|
| Common Voice 19 zh-TW test | 2,88x | 1,71x |
| NTUML2021 test | 3,11x | 1,80x |
| LibriSpeech test-clean | 2,85x | 2,17x |
| LibriSpeech test-other | 2,77x | 2,06x |
| AISHELL-1 test | 2,61x | 1,76x |
| AliMeeting | 2,39x | 1,77x |
| AISHELL-4 test | 2,57x | 2,09x |
| AMI | 2,23x | 1,68x |
| Media, mandarin de Taiwan | 3,00x | 1,75x |
| Media, otros seis conjuntos | 2,57x | 1,92x |

## Requisitos de hardware

- VRAM estimada para el borrador: 21,0 M de parametros, aproximadamente 42 MB en bfloat16; el peso real lo determina el modelo Qwen3-ASR-0.6B-zh-TW que lo acompana.
- GPU recomendadas: el autor reporta mediciones en una NVIDIA RTX 3060 Ti; no se disponen datos de A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, con el tamano de 0,6B del modelo principal; la RTX 3060 Ti es la referencia medida.
- Opciones de despliegue: PyTorch con CUDA Graphs en GPU NVIDIA, MLX en Apple Silicon (con el modelo Qwen3-ASR-0.6B-zh-TW-mlx-q8), y el paquete `qwen3-asr-draft` con soporte de VAD opcional. No es compatible como `assistant_model` en transformers ni en vLLM.
- Latencia y throughput: aceleracion de 2,23x a 3,11x en decodificacion segun conjunto; al incluir codificador de audio y prompt, la ganancia baja a 1,68x-2,17x. La ganancia es menor cuando se decodifican varios segmentos a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maxkuo/Qwen3-ASR-0.6B-zh-TW-EchoDraft | 21,0 M | no disponible | Borrador para decodificacion especulativa del modelo zh-TW | cc-by-sa-4.0 | Hugging Face, 245 descargas |
| Maxkuo/Qwen3-ASR-0.6B-EchoDraft | no disponible | no disponible | Borrador para el modelo oficial Qwen3-ASR-0.6B | no disponible | Hugging Face |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW | 0,6B (indicado en el nombre) | no disponible | Modelo ASR completo en el que se apoya | no disponible | Hugging Face |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8 | no disponible | no disponible | Version 8-bit en MLX compatible con el borrador | no disponible | Hugging Face |

Los datos de parametros, contexto y licencia de los modelos comparados no estan disponibles en la informacion proporcionada mas alla de lo indicado en los enlaces.

## Limitaciones y advertencias

- No es un modelo de ASR: no transcribe por si solo y solo funciona con Qwen3-ASR-0.6B-zh-TW (version de precision completa o MLX q8).
- Incompatibilidad con transformers y vLLM como `assistant_model`; requiere el bucle de decodificacion del repositorio echodraft.
- El texto puede diferir ligeramente del generado sin borrador: al verificar varios tokens a la vez el redondeo numerico cambia, y en 4 de 200 segmentos cronometrados de mandarin de Taiwan la salida fue distinta.
- La ganancia disminuye al decodificar varios segmentos simultaneamente.
- Vocabulario de conjeturas restringido a los 32.768 tokens mas frecuentes de los transcriptos de entrenamiento, lo que puede afectar a terminos poco frecuentes.
- Datos de entrenamiento: Common Voice zh-TW y NTUML2021 contienen grabaciones distintas pero no disjuntas con los conjuntos de test, lo que supone un riesgo de fuga parcial en las metricas.
- Licencia CC-BY-SA-4.0: obliga a atribucion y a compartir con la misma licencia las obras derivadas; revisar su compatibilidad con el uso comercial deseado.
- No hay informacion publicada sobre sesgos, tasas de alucinacion en produccion ni comportamiento fuera de zh/en.

## Enlaces

- Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-EchoDraft
- Modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Version MLX 8-bit: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8
- Borrador para el modelo oficial: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-EchoDraft
- Dataset de entrenamiento: https://huggingface.co/datasets/Maxkuo/Qwen3-ASR-zh-TW-draft-train
- Repositorio echodraft: https://github.com/maxkuo-gc/echodraft
- Informe tecnico (PDF): https://github.com/maxkuo-gc/echodraft/blob/main/docs/EchoDraft-report.pdf
