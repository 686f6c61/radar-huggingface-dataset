# Maxkuo/Qwen3-ASR-0.6B-zh-TW-llama.cpp-GGUF

## Resumen

Qwen3-ASR-0.6B-zh-TW-llama.cpp-GGUF es la version cuantizada en formato GGUF del modelo de reconocimiento automatico del habla Maxkuo/Qwen3-ASR-0.6B-zh-TW, un ajuste fino de Qwen3-ASR-0.6B orientado al mandarin de Taiwan y a la alternancia de codigo mandarin-ingles. Lo publica el usuario Maxkuo y esta pensado para ejecutarse con llama.cpp y Ollama, lo que permite transcripcion local en hardware modesto sin depender de servicios en la nube.

El modelo resuelve un problema concreto: los sistemas genericos de ASR cometen mas errores con el acento y las expresiones propias de Taiwan, especialmente cuando se intercalan terminos en ingles (clases universitarias, reuniones tecnicas, intervenciones parlamentarias). Segun la model card, reduce la tasa de error un 40 % en grabaciones de clase con terminos en ingles respecto al Qwen3-ASR-0.6B original (9,66 % frente a 5,78 % en NTUML2021).

El repositorio ocupa 4,1 GB e incluye varias cuantizaciones (BF16, Q8_0, Q6_K, Q5_K_M) junto con el codificador de audio en formato `mmproj`, obligatorio para la inferencia. La licencia es CC BY-SA 4.0 y el modelo tiene 751.632.384 parametros segun los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR basado en Qwen3-ASR; el codificador de audio se distribuye como `mmproj` GGUF) |
| Parametros totales | 751.632.384 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (en los ejemplos de uso se configura `-c 4096`) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M |
| Idiomas soportados | zh (mandarin de Taiwan), en; soporta alternancia de codigo mandarin-ingles |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (llama.cpp); requiere archivo `mmproj` adicional para el codificador de audio |

## Arquitectura y entrenamiento

No se proporcionan detalles de arquitectura interna en la informacion disponible: el modelo deriva de Qwen3-ASR-0.6B y se distribuye en GGUF para llama.cpp, con un codificador de audio separado (`mmproj`). El ajuste fino se realizo sobre el modelo base Maxkuo/Qwen3-ASR-0.6B-zh-TW, especializado en mandarin de Taiwan y en habla con alternancia mandarin-ingles, orientado a caracteres tradicionales.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se indica que la conversion a GGUF se evaluo frente a una version MLX 8-bit, midiendo la variacion de la tasa de error por cuantizacion. Los archivos BF16 y Q8_0 mantienen practicamente la precision del original, mientras que Q6_K y Q5_K_M conservan la precision en mandarin pero degradan el ingles.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) en mandarin de Taiwan y en ingles.
- Manejo de alternancia de codigo mandarin-ingles, con mejora notable en terminos tecnicos en ingles.
- Transcripcion de habla parlamentaria, clases y reuniones.
- Soporte de servidor compatible con la API de transcripciones (`/v1/audio/transcriptions`) en llama.cpp y Ollama.
- Conversacional segun los tags del Hub, aunque su pipeline declarado es automatic-speech-recognition.
- No incluye capacidades de generacion de texto libre, vision, tool calling ni agentes: es un modelo de transcripcion.

## Casos de uso

- Transcripcion de clases universitarias en Taiwan: el modelo reduce la tasa de error en grabaciones con terminos tecnicos en ingles (5,78 % frente a 9,66 % del modelo base en NTUML2021), lo que lo hace adecuado para apuntes automaticos de asignaturas impartidas en mandarin con vocabulario en ingles.
- Actas de sesiones parlamentarias: en el conjunto Legislative Yuan IVOD obtiene una tasa de sustituciones y eliminaciones del 6,59 % con Q8_0, apto para transcripcion de intervenciones multiples con revision posterior.
- Subtitulado de reuniones corporativas bilingues: la alternancia de codigo integrada permite transcribir reuniones donde se mezclan mandarin e ingles sin cambiar de modelo.
- Dictado local en escritorio: con la cuantizacion Q8_0 (1,02 GB) se puede ejecutar en un portatil y servir como backend de dictado sin conexion.
- Ejecucion en servidor domestico o Raspberry con Ollama: el Modelfile propuesto permite exponer el modelo via API local de Ollama para integrarlo en aplicaciones propias.
- Analisis de llamadas o entrevistas en atencion al cliente en Taiwan: procesado por lotes con llama-server, siempre que los audios se corten en intervalos cortos (la model card indica pruebas con fragmentos de hasta 22 segundos).
- Investigacion linguistica sobre alternancia de codigo: el conjunto ASCEND (9,49 % con Q8_0) permite usar el modelo para estudios de code-switching mandarin-ingles.

## Benchmarks y rendimiento

Tasa de error en porcentaje (menor es mejor), segun la model card del modelo base (vLLM, fp8) comparando con Qwen3-ASR-0.6B original:

| Conjunto | Qwen3-ASR-0.6B | Este modelo |
|---|---|---|
| NTUML2021 (mandarin de Taiwan con terminos en ingles) | 9,66 | 5,78 |
| Common Voice 19 (mandarin de Taiwan, lectura) | 5,78 | 4,46 |
| ASCEND (alternancia de codigo mandarin-ingles) | 11,79 | 9,57 |
| Frases en ingles (media de 3 conjuntos) | 18,48 | 16,96 |
| GigaSpeechBench (mandarin general, 12 dominios) | 4,89 | 4,94 |

Resultados de los GGUF medidos con llama-server 1.2.0 en un MacBook con M5, frente a la version MLX 8-bit (subconjuntos de los conjuntos, por lo que difieren de la tabla anterior):

| Conjunto | Enunciados | MLX 8-bit | BF16 | Q8_0 | Q6_K | Q5_K_M |
|---|---|---|---|---|---|---|
| Common Voice 19 zh-TW | 400 | 4,98 | 4,81 | 4,75 | 4,85 | 4,85 |
| Legislative Yuan IVOD (sustituciones + eliminaciones) | 288 | 6,66 | 6,52 | 6,59 | 6,59 | 6,58 |
| NTUML2021, mandarin | 209 | 4,85 | 5,30 | 5,30 | 5,20 | 5,25 |
| NTUML2021, alternancia de codigo | 188 | 7,48 | 7,54 | 7,65 | 7,71 | 7,71 |
| ASCEND (alternancia de codigo, Hong Kong) | 439 | 9,41 | 9,59 | 9,49 | no disponible | no disponible |

La model card recomienda Q8_0 como opcion por defecto (variacion de +0,09 puntos en mandarin de Taiwan y code-switching, -0,06 en ingles). Q5_K_M penaliza el ingles en +1,04 puntos.

## Requisitos de hardware

- Tamanos de archivo: BF16 1,89 GB (modelo + mmproj), Q8_0 1,02 GB, Q6_K 0,84 GB, Q5_K_M 0,77 GB (todos con mmproj Q8_0).
- Cabe en cualquier GPU consumer moderna (RTX 3060 o superior) e incluso puede ejecutarse en CPU, ya que el peso completo en Q8_0 ronda 1 GB.
- Evaluado en un MacBook con chip M5 usando llama-server 1.2.0; los resultados demuestran ejecucion viable en hardware Apple Silicon.
- Opciones de despliegue: llama.cpp (llama-server), Ollama (0.40.16 probado) y, segun la model card, tambien existe una version GGUF distinta para Handy y transcribe.cpp. LM Studio 0.4.28 carga el modelo pero no admite audio en su API.
- Latencia y throughput: no disponibles como metricas numericas; la evaluacion se realizo procesando un enunciado cada vez.
- Configuracion recomendada de servidor: `-ngl 99 -c 4096 -np 1 -n 448 --temp 0 --cache-ram 0`. Es importante mantener `--cache-ram 0` para evitar fugas de memoria (se observo un crecimiento hasta aprox. 9 GB tras unas 550 peticiones).
- Los audios deben ser de corta duracion: las pruebas usaron grabaciones de hasta 22 segundos; los audios largos deben cortarse en pausas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B (original) | 0.6B | no disponible | ASR general, mandarin e ingles | no disponible en la informacion | Hugging Face |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW (fp) | 751.632.384 | no disponible | Mandarin de Taiwan + code-switching | cc-by-sa-4.0 | Hugging Face |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8 | no disponible | no disponible | Igual, formato MLX 8-bit para Apple Silicon | cc-by-sa-4.0 | Hugging Face |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW-GGUF | no disponible | no disponible | Igual, orientado a Handy y transcribe.cpp | cc-by-sa-4.0 | Hugging Face |

Existe tambien una version de 1,7B del mismo proyecto con demo en Hugging Face Spaces, aunque la demo no ejecuta este modelo de 0,6B.

## Limitaciones y advertencias

- Riesgo de alucinacion o errores en pasajes con ruido, acento no taiwanes o terminologia muy especifica; las tasas de error en ingles son notablemente superiores a las del mandarin (16,96 % frente a 4,46 % en lectura).
- El modelo puede emitir caracteres simplificados en algunas entradas; si se necesita chino tradicional, hay que aplicar OpenCC (`s2tw`) como posproceso.
- Restriccion de licencia: CC BY-SA 4.0 exige atribucion y compartir-igual; el uso comercial es posible pero las obras derivadas deben mantener la misma licencia.
- Requiere distribuir siempre dos archivos (modelo y `mmproj`); olvidar el codificador de audio impide la funcionalidad ASR.
- Limitacion practica en la duracion de audio (pruebas hasta 22 segundos); audios mas largos deben segmentarse previamente.
- Fuga de memoria conocida en llama-server si no se desactiva la cache en RAM (`--cache-ram 0`).
- LM Studio no es compatible actualmente para audio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion muy reciente (creada el 27 de diciembre de 2026) y sin validacion comunitaria.
- No se documentan sesgos demograficos ni evaluaciones de robustez sobre audio con ruido o multiples hablantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-llama.cpp-GGUF
- Modelo base (fp): https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Version GGUF para Handy / transcribe.cpp: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-GGUF
- Version MLX 8-bit: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8
- Demo de la version 1.7B: https://huggingface.co/spaces/Maxkuo/taiwan-mandarin-asr-comparison
- llama.cpp: https://github.com/ggml-org/llama.cpp
