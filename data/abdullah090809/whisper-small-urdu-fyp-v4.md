# abdullah090809/whisper-small-urdu-fyp-v4

## Resumen

whisper-small-urdu-fyp-v4 es un ajuste fino del modelo de reconocimiento automatico del habla (ASR) openai/whisper-small, desarrollado por el usuario abdullah090809 en el contexto de un proyecto de fin de grado (FYP). Su objetivo es transcribir urdu pakistani, incluyendo el fenomeno del code-switching urdu-ingles, es decir, el uso de prestamos lexicos en ingles dentro de enunciados en urdu, un patron muy comun en el habla real de Pakistan. El modelo parte de whisper-small (241,7 millones de parametros) y se ha entrenado adicionalmente sobre el corpus ASLP-lab/UrduSpeech, convertido a escritura urdu pakistani y verificado con un modelo mayor del mismo autor.

La relevancia de este ajuste reside en que Whisper original rinde de forma notablemente peor en urdu y, sobre todo, en el cambio de codigo: los modelos base tienden a omitir o transcribir mal los prestamos ingleses. Este modelo mejora el WER normalizado en todos los conjuntos de evaluacion reportados, con una reduccion especialmente marcada en el benchmark especifico de code-switching (urduspeech_cs_bench), donde pasa del 34,48 % al 22,37 % con decodificacion beam. Se distribuye con licencia Apache 2.0 y pesos en safetensors.

Se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a investigacion y a aplicaciones de transcripcion en urdu. No es un modelo de proposito general ni compite en tareas de texto; su ambito es exclusivamente la transcripcion de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), ajuste fino de openai/whisper-small |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | urdu (ur); incluye manejo de prestamos lexicos en ingles dentro de habla urdu |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper: un transformer encoder-decoder con entrada de audio en espectrograma log-Mel y salida de tokens de texto, con 241,7 millones de parametros en la variante small. El ajuste fino se realizo por warm-start desde abdullah090809/whisper-small-urdu-fyp-v3d, es decir, no desde el checkpoint original de OpenAI sino desde una version previa ya adaptada al urdu. El entrenamiento combina urdu pakistani con datos de code-switching urdu-ingles abiertos, procedentes de ASLP-lab/UrduSpeech, convertidos a escritura urdu pakistani y verificados con otro modelo del mismo autor (whisper-turbo-urdu-fyp-v5).

El run seleccionado es V4_small_cs_s1, elegido sobre validacion como mejor checkpoint unico. La decodificacion recomendada por el autor es beam search de anchura 5 con length_penalty 0,85 y no_repeat_ngram_size 6, fijando language=ur y task=transcribe. No se detalla en la informacion disponible el numero de tokens de audio de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un modelo ASR, estas tecnicas no resultan habituales.

## Capacidades

- Transcripcion de voz a texto en urdu pakistani.
- Reconocimiento de prestamos lexicos en ingles dentro de enunciados en urdu (code-switching), con prediccion en escritura urdu en lugar de caracteres latinos (Latin_Pred_pct = 0,0 %).
- Decodificacion configurable con beam search, length penalty y control de repeticiones (no_repeat_ngram_size).
- Salida de texto normalizada, evaluada con WER y CER normalizados.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de modo thinking, vision ni audio generativo; solo transcribe audio de entrada.
- Capacidad multilingue limitada al urdu y al ingles embebido en habla urdu; no se reporta soporte para otros idiomas.

## Casos de uso

- Transcripcion de reuniones y entrevistas en urdu: el modelo puede convertir audio de conversaciones reales en texto escrito en urdu, incluyendo las palabras en ingles que los hablantes intercalan, gracias a su entrenamiento especifico en code-switching.
- Subtitulado de contenido audiovisual pakistani: resulta adecuado para generar subtitulos de videos, podcasts o programas de television donde el habla mezcla urdu e ingles, con un WER normalizado del 18,69 % en Common Voice y del 22,37 % en el benchmark de code-switching.
- Atencion al cliente en centros de llamadas: permite transcribir grabaciones de llamadas de soporte en urdu para su analisis posterior, auditoria de calidad o busqueda en texto.
- Documentacion clinica o legal dictada: sirve para convertir notas de voz en urdu en texto revisable, con la advertencia de que al ser un modelo small conviene una revision humana por su tasa de error.
- Investigacion linguistica sobre code-switching: el modelo y sus benchmarks (urduspeech_cs_bench) permiten estudiar como se transcriben los prestamos ingleses y comparar estrategias de decodificacion.
- Prototipado de asistentes de voz en urdu: puede integrarse en pipelines de ASR previos a un modulo de comprension o traduccion, dado su tamano reducido y su licencia permisiva.
- Generacion de corpus transcritos para entrenamiento: util para crear datos etiquetados en urdu a partir de audio sin transcripcion previa, con cuantificacion del error mediante WER.

## Benchmarks y rendimiento

Resultados de WER normalizado (%) reportados por el autor:

| Modelo | common_voice | fleurs | urduspeech | csalt_voice | urduspeech_cs_bench | Std-3 media | CS-2 media | All-5 media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Small v3d | 19,87 | 19,48 | 19,12 | 16,60 | 34,48 | 19,49 | 25,54 | 21,91 |
| Turbo v5 | 16,26 | 16,31 | 16,39 | 13,62 | 28,78 | 16,32 | 21,20 | 18,27 |
| Small v4 CS final (greedy_nr6) | 19,47 | 19,91 | 18,03 | 16,06 | 23,28 | 19,13 | 19,67 | 19,35 |
| Small v4 CS final (beam5_lp085_nr6) | 18,69 | 18,94 | 17,47 | 15,10 | 22,37 | 18,37 | 18,73 | 18,51 |

Rendimiento en prestamos lexicos ingleses (urduspeech_cs_bench_test):

| Modelo | WER_norm_pct | CER_norm_pct | English_Tokens | Missed | Loanword_Err_pct | Latin_Pred_pct |
|---|---:|---:|---:|---:|---:|---:|
| Small v3d | 34,48 | 18,9 | 15068 | 10224 | 67,85 | 0,0 |
| Turbo v5 | 28,78 | 15,29 | 15068 | 8342 | 55,36 | 0,06 |
| Small v4 CS final (greedy_nr6) | 23,28 | 12,35 | 15068 | 4727 | 31,37 | 0,0 |
| Small v4 CS final (beam5_lp085_nr6) | 22,37 | 11,88 | 15068 | 4562 | 30,28 | 0,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 241,7 millones de parametros, en precision fp16 ocupa aproximadamente 0,5 GB de pesos; con overhead de activaciones y decodificacion beam de anchura 5, un presupuesto de 2 a 4 GB de VRAM es suficiente.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) puede ejecutarlo; en entornos de servidor, A100 o H100 no son necesarias pero funcionan sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU con latencia mayor.
- Opciones de despliegue: transformers de Hugging Face, pipeline automatic-speech-recognition; tambien es compatible con frameworks de inferencia ASR como faster-whisper o WhisperX si se convierte el checkpoint, y con llama.cpp no aplica por ser ASR. No se confirma en la informacion disponible el soporte nativo en vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-urdu-fyp-v4 | 241,7 M | ventanas de 30 s | urdu + prestamos ingleses | apache-2.0 | Hugging Face, 0 descargas |
| openai/whisper-small | 241,7 M | ventanas de 30 s | multilingue (99 idiomas) | apache-2.0 | Hugging Face, ampliamente usado |
| whisper-turbo-urdu-fyp-v5 | no disponible (variante turbo) | ventanas de 30 s | urdu + prestamos ingleses | no disponible | Hugging Face, del mismo autor |
| whisper-small-urdu-fyp-v3d | 241,7 M (whisper-small) | ventanas de 30 s | urdu | no disponible | Hugging Face, del mismo autor |

El modelo mejora a su predecesor v3d en todos los conjuntos reportados y reduce a la mitad el error en prestamos ingleses (del 67,85 % al 30,28 %). Frente a whisper-turbo-urdu-fyp-v5, este ultimo obtiene mejor WER global (16,32 % de media estandar frente a 18,37 %), pero el modelo small v4 es mejor en el benchmark especifico de code-switching (22,37 % frente a 28,78 %) y requiere muchos menos recursos por su menor tamano.

## Limitaciones y advertencias

- Modelo de nicho con cero descargas y cero likes: no hay validacion independiente de los resultados reportados, que proceden unicamente del autor.
- WER normalizado de aproximadamente el 18-19 % en conjuntos estandar: la tasa de error es alta para produccion sin revision humana.
- El error en prestamos lexicos ingleses sigue siendo del 30,28 %, es decir, cerca de un tercio de las palabras inglesas se transcriben mal u omiten.
- Capacidad multilingue limitada: solo urdu y prestamos ingleses; no se debe esperar buen rendimiento en otros idiomas.
- Riesgo de alucinacion tipico de Whisper en audio con ruido, silencios largos o acentos no representados en el entrenamiento.
- Sesgos posibles hacia el urdu pakistani y hacia el dominio de los corpus de entrenamiento (Common Voice, FLEURS, UrduSpeech), con menor cobertura de otras variantes dialectales.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- La fecha de creacion indicada (2026-12-09) resulta anomala y conviene verificarla antes de citar el modelo.
- No se detalla la composicion exacta del dataset de entrenamiento ni el numero de horas de audio, lo que dificulta evaluar su cobertura.

## Enlaces

- Hugging Face: https://huggingface.co/abdullah090809/whisper-small-urdu-fyp-v4
- Modelo base: https://huggingface.co/openai/whisper-small
- Checkpoint previo: https://huggingface.co/abdullah090809/whisper-small-urdu-fyp-v3d
- Modelo de verificacion: https://huggingface.co/abdullah090809/whisper-turbo-urdu-fyp-v5 (referenciado en la model card)
- Dataset de entrenamiento: https://huggingface.co/datasets/ASLP-lab/UrduSpeech (referenciado en la model card)
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Repositorio de Whisper en OpenAI: https://github.com/openai/whisper
