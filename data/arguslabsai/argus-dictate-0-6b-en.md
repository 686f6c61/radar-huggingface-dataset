# ArgusLabsAI/argus-dictate-0.6b-en

## Resumen

Argus Dictate 0.6B (English) es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por ArgusLabsAI. Se trata de un derivado de la familia NVIDIA Parakeet TDT 0.6B v3: sus pesos parten de moondream/parakeet-ultra, que a su vez deriva de nvidia/parakeet-tdt-0.6b-v3. El modelo resuelve el problema de la transcripción literal de audio con puntuación y mayúsculas, incluyendo titubeos y reinicios propios del habla espontánea.

La arquitectura combina un codificador FastConformer con un decodificador transducer TDT (Token-and-Duration Transducer), con aproximadamente 627 millones de parámetros. Su rasgo diferencial es la doble modalidad de salida: un modo verbatim (por defecto) que preserva muletillas y repeticiones, y un modo clean que las elimina mediante un pequeño adaptador de bajo rango fusionado en los pesos al cargar el modelo.

Es relevante porque mejora el WER medio de los siete conjuntos públicos del Open ASR Leaderboard hasta 5,62 % (frente a 6,51 % de Parakeet TDT 0.6B v3 y 6,05 % de Parakeet Ultra), con un rendimiento de entre 1.000 y 2.200 veces tiempo real en el arnés de evaluación del autor. La licencia CC BY 4.0 facilita su uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador FastConformer + decodificador transducer TDT |
| Parametros totales | Aproximadamente 627 millones (0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en formato .nemo; la evaluacion se realizo en bfloat16 y el script de inferencia en float32) |
| Idiomas soportados | Ingles |
| Licencia | CC BY 4.0 |
| Formato de pesos | .nemo (checkpoint de NVIDIA NeMo) |
| Frecuencia de muestreo de entrada | 16 kHz mono |
| Modos de transcripcion | Verbatim (por defecto) y clean |
| Decodificacion por defecto en script | Beam search TDT con 16 haces, normalizacion de puntuaciones, sin modelo de lenguaje |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura FastConformer como codificador acústico, que reduce la longitud de la secuencia mediante subsampling convolucional, combinada con un decodificador transducer TDT. Este ultimo predice conjuntamente tokens y duraciones, lo que permite emitir varios tokens por fotograma y acelera la decodificacion frente a transductores convencionales. El checkpoint almacena greedy decoding como estrategia por defecto (mas rapida), mientras que el script `transcribe.py` conmuta a beam search de 16 haces, que es la configuracion usada en los resultados publicados.

Los pesos parten de moondream/parakeet-ultra, derivado de nvidia/parakeet-tdt-0.6b-v3. El autor no detalla en la model card el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esa informacion no esta disponible. La innovacion tecnica destacable es el adaptador de bajo rango para el modo clean, que se fusiona en los pesos al cargar el modelo y por tanto no anade coste de decodificacion. El adaptador esta disenado para eliminar muletillas y palabras repetidas, no para parafrasear.

## Capacidades

- Transcripcion de audio en ingles con puntuacion y mayusculas automaticas.
- Modo verbatim: conserva titubeos, reinicios y repeticiones ("we we should uh probably wait"), util para auditoria y datos de investigacion.
- Modo clean: elimina muletillas y repeticiones para producir texto legible ("we should probably wait").
- Decodificacion TDT con beam search de 16 haces configurable, o greedy decoding para mayor velocidad.
- Procesamiento por lotes de multiples ficheros de audio mediante la funcion `run` del script incluido.
- Ejecucion en GPU (CUDA) con precision float32 en el script y bfloat16 en la evaluacion de referencia.
- No soporta tool calling, function calling, agentes, vision ni audio multimodal; es un modelo puramente ASR.

## Casos de uso

- Transcripcion de reuniones y actas: el modo verbatim permite auditar exactamente lo dicho, mientras que el modo clean genera texto listo para circulacion interna; el WER de 7,52 % en AMI lo respalda en dominio de reuniones.
- Subtitulado sincronizado con el habla: el modo verbatim conserva pausas y repeticiones, lo que facilita el alineamiento temporal con la locucion original.
- Investigacion cualitativa y linguistica: transcripcion literal de entrevistas donde las disfluencias son objeto de analisis y no ruido a eliminar.
- Notas dictadas y documentacion personal: el modo clean convierte dictado espontaneo en texto legible sin muletillas, adecuado para cuadernos de notas o borradores.
- Transcripcion de llamadas de resultados financieros: el WER de 5,53 % en Earnings-22 y 3,43 % en SPGISpeech (2,40 % en modo clean) lo hacen apto para actas de earnings calls y llamadas financieras.
- Procesamiento de podcasts, audiolibros y contenido de YouTube: el WER de 7,42 % en GigaSpeech y el throughput de 1.000 a 2.200 veces tiempo real permiten transcribir grandes volumenes de audio en lotes.
- Discursos parlamentarios y archivado institucional: el WER de 1,81 % en VoxPopuli lo situa como opcion solida para diarios de sesiones y archivos audiovisuales.
- Habla con acento indio: el WER de 3,60 % en Voice Arena Monsoon sugiere utilidad en centros de atencion con plantillas o clientes de esa procedencia.
- Audio ruidoso: el WER de 10,05 % en URGENT 2024 indica robustez razonable en condiciones adversas, aunque conviene validar con audio propio.

## Benchmarks y rendimiento

Word error rate (%) en los siete conjuntos publicos del Open ASR Leaderboard. Menor es mejor. La evaluacion de Argus Dictate fue realizada por el autor con el codigo, normalizador y contenedor del leaderboard (una H200, bfloat16, lote 128, beam 16); no es una entrada oficial del leaderboard.

| Conjunto de prueba | Dominio | Parakeet TDT 0.6B v3 | Parakeet Ultra | Argus Dictate |
|---|---:|---:|---:|---:|
| AMI | reuniones | 9,42 | 8,42 | 7,52 |
| Earnings-22 | llamadas de resultados | 5,85 | 5,77 | 5,53 |
| GigaSpeech | podcasts, audiolibros, YouTube | 7,99 | 7,64 | 7,42 |
| SPGISpeech | llamadas financieras | 3,63 | 3,34 | 3,43 (2,40 en modo clean) |
| URGENT 2024 | habla ruidosa | 11,52 | 10,23 | 10,05 |
| Voice Arena Monsoon | ingles con acento indio | 4,14 | 3,87 | 3,60 |
| VoxPopuli | discursos parlamentarios | 3,05 | 3,10 | 1,81 |
| Media de los 7 conjuntos publicos | | 6,51 | 6,05 | 5,62 |

Notas del autor: la media de siete conjuntos no es directamente comparable con la "Average WER" del leaderboard, que incluye dos conjuntos privados. Argus Dictate reduce la media de siete conjuntos un 14 % relativo frente a Parakeet TDT 0.6B v3 y un 7 % relativo frente a Parakeet Ultra; en modo verbatim solo queda por detras de Parakeet Ultra en SPGISpeech. Ejecutando el modo clean en SPGISpeech la media de siete conjuntos baja a 5,48. El throughput medido en el mismo arnes fue de aproximadamente 1.000 a 2.200 veces tiempo real por conjunto de prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; con 627 millones de parametros, en float32 el peso de los parametros ronda los 2,5 GB y en bfloat16 alrededor de 1,25 GB, a lo que hay que sumar memoria para activaciones y estados del decodificador.
- Tamano del repositorio: 2,6 GB.
- GPU de referencia en la evaluacion: una NVIDIA H200 en bfloat16.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas de VRAM (por ejemplo RTX 3060, RTX 4060, RTX 4070), aunque el autor no publica una tabla de requisitos por GPU.
- Opciones de despliegue: NVIDIA NeMo (probado con NeMo 2.4.1 en el contenedor nvcr.io/nvidia/nemo:25.07 y con NeMo 2.7.2), mediante el script `transcribe.py` incluido o cargando el checkpoint .nemo en codigo propio. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: entre 1.000 y 2.200 veces tiempo real por conjunto de prueba en el arnes del autor (H200, bfloat16, lote 128, beam 16).

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Media WER (7 conjuntos publicos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Argus Dictate 0.6B EN | ~627M | FastConformer + TDT | 5,62 | CC BY 4.0 | Hugging Face (ArgusLabsAI) |
| Parakeet TDT 0.6B v3 | ~0,6B | FastConformer + TDT | 6,51 | No disponible en la informacion proporcionada | Hugging Face (nvidia) |
| Parakeet Ultra | No disponible | No disponible | 6,05 | No disponible en la informacion proporcionada | Hugging Face (moondream) |

Argus Dictate mejora a sus dos predecesores en la media de los siete conjuntos publicos y en seis de los siete conjuntos individuales en modo verbatim, con la unica excepcion de SPGISpeech. La comparativa con modelos ASR de otros fabricantes (por ejemplo Whisper) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- Los numeros salen mayoritariamente en palabras ("nineteen ninety", "ten percent"); requiere formateo propio si se necesitan digitos.
- La precision cae con ruido de fondo fuerte, voces cruzadas, acentos poco representados en el entrenamiento y nombres propios o jerga poco comunes; el autor recomienda evaluar con audio similar al de produccion antes de desplegar.
- El modo verbatim incluye muletillas por diseno, lo que puede no ser adecuado para textos destinados a lectura directa.
- El modo clean puede dejar alguna muletilla residual, eliminar alguna palabra intencionada o reconocer una palabra de forma distinta al modo verbatim.
- Ninguno de los dos modos sustituye la revision humana cuando la transcripcion tiene peso legal o clinico.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero los pesos derivan de modelos de NVIDIA y moondream cuyas condiciones no se detallan en la informacion proporcionada; conviene verificar la cadena de licencias antes de un uso comercial.
- Los benchmarks fueron realizados por el autor, no por los mantenedores del leaderboard, por lo que no constituyen una entrada oficial.
- No se detalla la composicion del dataset de entrenamiento ni posibles sesgos; esa informacion no esta disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArgusLabsAI/argus-dictate-0.6b-en
- Modelo base intermedio: https://huggingface.co/moondream/parakeet-ultra
- Modelo base original: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Open ASR Leaderboard: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
- Paper de referencia (arxiv:2304.06795): https://arxiv.org/abs/2304.06795
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
