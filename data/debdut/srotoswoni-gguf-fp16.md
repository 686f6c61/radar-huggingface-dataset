# debdut/srotoswoni-gguf-fp16

## Resumen

Srotoswoni 116M (GGUF FP16) es un modelo de reconocimiento automatico del habla (ASR) en formato GGUF derivado del modelo upstream `kazalbrur/Bangla-asr-fastconformer-116m-dialects`. Se trata de un FastConformer-CTC de 116 millones de parametros orientado a transcribir bengali (`bn`) y sus dialectos regionales, empaquetado para su uso con el motor `transcribe-cpp`.

El modelo resuelve la transcripcion de audio en bengali con un coste computacional moderado: el repositorio ocupa 0,2 GB (233,4 MB en disco) y declara un RTFx de 19,5, lo que indica que puede transcribir audio aproximadamente 19,5 veces mas rapido que en tiempo real en el entorno de referencia del autor. Su relevancia practica radica en que ofrece una alternativa ligera y portable (GGUF) para un idioma con relativamente pocos recursos ASR en comparacion con el ingles.

La informacion publicada por el autor es escasa: no se documentan datos de entrenamiento, licencia, idiomas fuera del bengali ni resultados de benchmarks comparativos con otros modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-CTC |
| Parametros totales | 115.618.817 (aproximadamente 116M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (GGUF) |
| Idiomas soportados | Bengalí (`bn`) y dialectos regionales |
| Licencia | no disponible |
| Formato de pesos | GGUF (F16) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura FastConformer con cabecera CTC (Connectionist Temporal Classification), segun indica la model card. FastConformer es una variante del Conformer que reduce el coste computacional mediante subsampling agresivo en las capas iniciales, lo que explica el RTFx de 19,5 reportado.

No se dispone de informacion sobre el numero de tokens o horas de audio de entrenamiento, la composicion del dataset, el uso de tecnicas de aumento de datos ni si hubo etapas de ajuste fino o regularizacion especificas. El autor solo documenta que el modelo upstream es `kazalbrur/Bangla-asr-fastconformer-116m-dialects`, sin detallar su proceso de entrenamiento. Tampoco se describe ninguna innovacion tecnica adicional mas alla de la propia arquitectura FastConformer y el empaquetado en GGUF para `transcribe-cpp`.

## Capacidades

- Reconocimiento automatico del habla en bengali (`bn`) y dialectos regionales.
- Transcripcion de audio a texto mediante decodificacion CTC.
- Ejecucion en el motor `transcribe-cpp` a partir de un archivo GGUF.
- Inferencia rapida: RTFx de 19,5 segun la medicion del autor.
- Carga rapida: 0,20 s de tiempo de carga reportado.
- No se documentan capacidades de traduccion, diarizacion, puntuacion, marcas de tiempo, tool calling ni agentes.
- No se documentan capacidades multimodales mas alla del audio de entrada.

## Casos de uso

- Transcripcion de reuniones y llamadas en bengali: el modelo convierte audio multi-hablante en texto con un coste de memoria bajo (233,4 MB en disco), adecuado para procesar grabaciones largas en servidores modestos.
- Subtitulado de contenido audiovisual bengali: con un RTFx de 19,5, un video de una hora puede transcribirse en pocos minutos, lo que facilita generar subtitulos para plataformas de video.
- Atencion al cliente por voz en bengali: integrado en un pipeline de telefonia, el modelo transcribe las intervenciones del usuario para alimentar un sistema de respuestas o de registro de incidencias.
- Archivado y busqueda de audio historico: digitalizar grabaciones en bengali y dialectos regionales para indexarlas y hacerlas consultables por texto.
- Investigacion linguistica y sociolinguistica: analizar variacion dialectal del bengali a partir de transcripciones automaticas de corpus de audio.
- Prototipado de asistentes de voz locales: al ser un GGUF ejecutable con `transcribe-cpp`, permite desplegar ASR en entornos sin GPU y sin dependencias de servicios en la nube.
- Evaluacion comparativa de ASR en lenguas de bajos recursos: sirve como linea base reproducible para medir WER y CER en bengali frente a otros modelos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Metrica | Valor |
|---|---|
| Tamano en disco | 233,4 MB |
| Memoria pico | no disponible |
| Tiempo de carga | 0,20 s |
| RTFx | 19,5 |
| WER global | 21,05 % |
| CER global | 6,31 % |
| WER/CER por idioma (`bn`) | 21,05 % WER / 6,31 % CER |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones frente a otros modelos ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el peso en disco es de 233,4 MB en F16, por lo que la huella en memoria deberia ser del orden de unos cientos de MB, aunque el autor no publica la memoria pico.
- GPU recomendadas: no disponible; el autor no especifica hardware de referencia para el RTFx de 19,5.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano del modelo (116M de parametros), aunque no hay confirmacion en la documentacion.
- Opciones de despliegue: `transcribe-cpp` (formato GGUF), segun el ejemplo de uso de la model card.
- Latencia y throughput: RTFx de 19,5 y tiempo de carga de 0,20 s reportados por el autor; no se detallan condiciones de medicion (CPU/GPU, hilos, hardware).

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia cualitativa, el modelo upstream es `kazalbrur/Bangla-asr-fastconformer-116m-dialects`, del que este GGUF es una conversion de formato; no se documentan otros modelos ASR en bengali comparables en la informacion disponible.

| Modelo | Parametros | Contexto | WER (`bn`) | Licencia | Formato |
|---|---|---|---|---|---|
| Srotoswoni 116M (GGUF FP16) | 115,6M | no disponible | 21,05 % | no disponible | GGUF F16 |
| `kazalbrur/Bangla-asr-fastconformer-116m-dialects` | 116M (upstream) | no disponible | no disponible | no disponible | no disponible |
| Otros modelos ASR en bengali | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no esta declarada, lo que impide confirmar si se permite el uso comercial; debe consultarse con el autor o el modelo upstream antes de usarlo en produccion.
- El WER global es del 21,05 %, relativamente alto; en aplicaciones sensibles a errores de transcripcion conviene validar con datos propios.
- Solo se documenta soporte para bengali y dialectos regionales; no hay evidencia de funcionamiento en otros idiomas.
- No se especifica la longitud maxima de audio admitida ni el comportamiento con audios muy largos.
- No se documentan sesgos conocidos ni la composicion del dataset de entrenamiento, por lo que no es posible evaluar sesgos dialectales o de genero.
- La model card no indica condiciones de medicion del RTFx ni el hardware empleado, por lo que el rendimiento real puede variar.
- El autor no publica pipeline, idiomas ni metadatos de licencia en el Hub; el modelo tiene 0 descargas y 0 likes, sin validacion externa conocida.
- El ejemplo de uso hace referencia a una ruta local (`/tmp/bench_gguf`) y a una descarga desde un `HF_ENDPOINT` local, lo que sugiere que la publicacion es un artefacto de pruebas y no un modelo con soporte estable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/debdut/srotoswoni-gguf-fp16
- Modelo upstream: `kazalbrur/Bangla-asr-fastconformer-116m-dialects` (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- Motor `transcribe-cpp`: mencionado en la model card; no se proporciona URL en la informacion disponible
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
