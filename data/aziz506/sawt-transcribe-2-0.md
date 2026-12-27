# aziz506/sawt-transcribe-2.0

## Resumen

Sawt Transcribe 2.0 es una distribucion empaquetada del modelo de reconocimiento automatico del habla (ASR) CohereLabs/cohere-transcribe-2.0, publicada por el usuario aziz506. El paquete incluye los pesos originales en safetensors (2.147 millones de parametros, aproximadamente 2B) y dos cuantizaciones GGUF (Q4_K_M de 1,40 GB y Q8_0 de 2,35 GB) preparadas para ejecutarse sin Python mediante el motor transcribe.cpp y la aplicacion de escritorio Sawt Flow (Windows, macOS, Linux y Android).

Su principal valor anadido es el enfoque en arabe saudita y del Golfo con deteccion automatica de 14 idiomas y cambio de codigo arabe-ingles sin especificar el idioma de antemano. El autor reporta 32,37 % de WER en una prueba de referencia de 270 segmentos saudies con cambio de codigo y 3,21 % de WER en ingles puro. Incluye marcas de tiempo por palabra con precision de 10 ms, utiles para generar subtitulos SRT/VTT.

El modelo resulta relevante por ofrecer una alternativa offline y con licencia Apache 2.0 a Whisper en entornos de transcripcion local, con un tamano de 2B que cabe en GPU de consumo de 8 GB o mas y que, segun el autor, alcanza 16-25x tiempo real en Tesla T4 y RTX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete deriva de CohereLabs/cohere-transcribe-2.0; la model card no detalla la arquitectura interna) |
| Parametros totales | 2.147.302.279 (aproximadamente 2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (1,40 GB) y Q8_0 (2,35 GB); pesos originales en safetensors |
| Idiomas soportados | 14: arabe, ingles, frances, aleman, espanol, italiano, portugues, neerlandes, polaco, japones, coreano, chino, vietnamita y griego; variantes destacadas: arabe saudita y del Golfo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |
| Tarea (pipeline) | automatic-speech-recognition |
| Tamano del repositorio | 8,1 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni los datos de entrenamiento del modelo base; el identificador `cohere_asr_v2` y el prompt de CohereLabs/cohere-transcribe-2.0 indican que se trata de un modelo ASR de Cohere Labs de aproximadamente 2B de parametros, pero no se ofrece informacion sobre capas, atencion, datos de entrenamiento, numero de tokens de audio o tecnicas de ajuste como RLHF o DPO.

Lo que si documenta el autor es el proceso de distribucion y evaluacion: empaquetado en safetensors y en dos GGUF (Q4_K_M y Q8_0) para ejecucion local con transcribe.cpp y Sawt Flow; soporte de deteccion automatica de idioma entre 14 lenguas; salida con marcas de tiempo por palabra de 10 ms; y una evaluacion propia sobre 270 segmentos saudies con mezcla de ingles (32,37 % WER) y sobre ingles puro (3,21 % WER). No se publican otros detalles tecnicos de arquitectura o entrenamiento en la informacion disponible.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas con deteccion automatica de idioma (modo Auto), sin necesidad de indicar el idioma previamente.
- Reconocimiento especifico de arabe saudita y arabe del Golfo, segun la model card.
- Cambio de codigo (code-switching) arabe-ingles dentro de una misma locucion.
- Marcas de tiempo por palabra con precision de 10 ms, pensadas para generar SRT/VTT y para audicion con salto por palabra.
- Ejecucion 100 % offline en local (safetensors o GGUF).
- Integracion con el motor transcribe.cpp y con la aplicacion Sawt Flow en Windows, macOS, Linux y Android.
- Modo de dictado de escritorio tipo Wispr Flow (atajo Ctrl + Win) y overlay flotante en Android con botones de deshacer y copiar.
- Transcribe archivos largos, segun la model card (podcasts y reuniones extensas).
- No se documentan capacidades de traduccion, diarizacion de hablantes, vision, audio-audio ni tool calling.

## Casos de uso

- Subtitulado y archivos SRT/VTT: las marcas de tiempo por palabra de 10 ms permiten generar subtitulos alineados a nivel de palabra para video y podcast, con salto de reproduccion por termino pulsado.
- Transcripcion de podcasts en arabe saudita y del Golfo: es el escenario atestiguado por el propio autor (32,37 % de WER en un conjunto de 270 segmentos con cambio de codigo) y el que motiva el empaquetado.
- Dictado por voz en escritorio: Sawt Flow ofrece un atajo (Ctrl + Win) y entrada offline en cualquier aplicacion, como alternativa a Wispr Flow sin enviar audio a un servidor.
- Dictado en movil para mensajeria: el overlay flotante de Android funciona sobre WhatsApp y otras apps con deshacer y copia, util para borradores de mensajes en arabe e ingles.
- Transcribir reuniones y notas de voz largas en local: la ejecucion 100 % offline en GGUF evita fuga de datos a servicios en la nube, con un modelo de 2B que cabe en GPU de 8 GB.
- Procesamiento de audio en entornos sin GPU: los GGUF Q4_K_M (1,40 GB) y Q8_0 (2,35 GB) se pueden ejecutar mediante transcribe.cpp en equipos con poca memoria, incluido equipos Apple con 16 GB o mas segun la propia model card.
- Indices y busqueda sobre audio archivado: la salida con marcas de tiempo por palabra permite construir un indice alineado de conversaciones grabadas y enlazar segmentos.

## Benchmarks y rendimiento

La model card no incluye tablas comparativas con otros modelos, solo dos medidas de WER de la prueba de referencia del autor:

| Prueba | Resultado |
|---|---|
| Conjunto de referencia de 270 segmentos saudies con cambio de codigo ingles (Auto) | 32,37 % WER |
| Ingles puro (Auto) | 3,21 % WER |
| Rendimiento en inferencia (GPU Tesla T4 / RTX) | 16-25x tiempo real |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, LibriSpeech, FLEURS, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 4-5 GB en peso fp16/bf16 para el modelo de 2B con overhead de inferencia; aproximadamente 1,40 GB para GGUF Q4_K_M y 2,35 GB para GGUF Q8_0.
- GPU recomendadas por el autor: Tesla T4 o RTX en el rango de 8 GB o mas; la model card indica como destino principal equipos con GPU de 8 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas (por ejemplo, RTX 3060/3070/4060/4070/4080/4090) con los GGUF; en 8 GB con Q8_0 hay margen limitado y Q4_K_M es la opcion recomendada.
- Mac: el autor menciona Mac con 16 GB de memoria o mas.
- Opciones de despliegue: transcribe.cpp, aplicacion Sawt Flow (Windows, macOS, Linux, Android), libreria transformers con los safetensors; no se documenta soporte explicito de vLLM, llama.cpp, Ollama ni TGI (el formato GGUF es compatible con transcribe.cpp, no se indica compatibilidad con llama.cpp).
- Latencia y throughput: 16-25x tiempo real en GPU Tesla T4 o RTX, segun la model card; no se publican datos para CPU ni para cuantizacion Q4 frente a Q8.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Sawt Transcribe 2.0 | aprox. 2B | 14, con enfasis en arabe saudita y del Golfo y cambio de codigo | Apache 2.0 | ASR offline, GGUF + transcribe.cpp, timestamps de 10 ms | Hugging Face, GitHub Releases, app de escritorio y Android |
| Whisper (OpenAI, familia) | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | ASR generalista | no disponible en esta ficha |
| CohereLabs/cohere-transcribe-2.0 | aprox. 2B (modelo base) | segun identificador, 14 idiomas en esta distribucion | Apache 2.0 | ASR base sin empaquetado GGUF ni app | Hugging Face |

La comparativa detallada con whisper, Wav2Vec2 o modelos ASR de tamanos similares no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El 32,37 % de WER en arabe saudita con cambio de codigo es un resultado alto para produccion con requisitos estrictos de precision; conviene medir con datos propios antes de usar en transcripcion critica.
- No se han publicado datos de sesgo, alucinacion ni robustez del modelo base; los modelos ASR pueden inventar texto en silencios, ruido o audio con musica.
- La arquitectura, la longitud de contexto y los datos de entrenamiento no estan documentados en la model card, lo que dificulta evaluar el modelo mas alla de la evaluacion del autor.
- El rendimiento en los 14 idiomas anunciados, salvo arabe saudita, ingles y cambio de codigo, no esta documentado con metricas.
- La licencia Apache 2.0 permite uso comercial; comprobar igualmente las licencias de la aplicacion Sawt Flow y de transcribe.cpp por separado, ya que son proyectos distintos del modelo.
- Las cifras de velocidad (16-25x tiempo real) son del autor y no incluyen detalles de CPU, memoria, batch ni tamaño de audio.
- El repositorio tiene un tamaño de 8,1 GB por la inclusion simultanea de safetensors y GGUF; en despliegues limitados conviene descargar solo el archivo GGUF o safetensors necesario.

## Enlaces

- Hugging Face: https://huggingface.co/aziz506/sawt-transcribe-2.0
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Demo interactiva: https://huggingface.co/spaces/aziz506/sawt-studio
- Repositorio de la aplicacion Sawt Studio: https://github.com/aziz-506/sawt-studio
- Descargas de Sawt Flow: https://github.com/aziz-506/sawt-studio/releases
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
