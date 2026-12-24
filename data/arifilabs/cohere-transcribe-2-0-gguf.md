# ArifiLabs/Cohere-Transcribe-2.0-GGUF

## Resumen

Cohere Transcribe 2.0 (GGUF) es la conversion a formato GGUF del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0, un modelo ASR de 2.147 millones de parametros (2B) desarrollado por Cohere Labs y distribuido bajo licencia Apache-2.0. La conversion la mantiene ArifiLabs y esta pensada para ejecutarse en el runtime nativo en C++20 llama-voice.cpp con backend ggml-vulkan, sin dependencias de Python.

El modelo resuelve transcripcion de voz a texto en 14 idiomas (ingles, frances, aleman, italiano, espanol, portugues, griego, neerlandes, polaco, arabe, vietnamita, chino, japones y coreano) con marcas de tiempo a nivel de palabra. Su relevancia reside en que ofrece inferencia local muy rapida: el autor reporta 57,7x tiempo real en modo batch con Vulkan y 40,0x en modo single, con un unico fichero Q5_0 de 1,40 GiB.

La ficha describe la version cuantizada en GGUF; los datos de arquitectura interna y entrenamiento del modelo original no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; runtime C++20 ggml-vulkan) |
| Parametros totales | 2.147.056.119 (2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_0 (1,40 GiB, recomendada); Q8_0 (2,2 GiB) |
| Idiomas soportados | en, fr, de, it, es, pt, el, nl, pl, ar, vi, zh, ja, ko (14) |
| Licencia | Apache-2.0 (pesos); runtime y scripts de conversion MITNC-1.0 |
| Formato de pesos | GGUF (`cohere-transcribe-2.0-q5_0.gguf`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo original CohereLabs/cohere-transcribe-2.0 en la informacion proporcionada. La model card de la version GGUF unicamente indica que se trata de un modelo ASR de 2B parametros, que la conversion se ha realizado con el runtime llama-voice.cpp (C++20 con backend ggml-vulkan) y que soporta decodificacion CTC con marcas de tiempo dispersas a nivel de palabra (10 ms de resolucion). El fichero cuantizado Q5_0 ocupa 1,40 GiB y, segun el autor, alcanza 57,7x tiempo real en modo batch con Vulkan y 40,0x en modo single (193,6 ms para 7,75 s de audio).

No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas del modelo original. Tampoco se detalla el esquema de cuantizacion mas alla de las variantes Q5_0 y Q8_0 mencionadas.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) en 14 idiomas.
- Marcas de tiempo a nivel de palabra con resolucion de 10 ms mediante CTC disperso.
- Transcripcion por lotes (batch-4) con aceleracion GPU via Vulkan.
- Ejecucion sin runtime de Python (binario nativo C++20).
- Inferencia local en CPU y GPU con ggml-vulkan.
- Deteccion de nombres propios personalizados (el autor reporta 3,4 % de error en nombres personalizados).
- No se mencionan capacidades de traduccion, diarizacion de hablantes ni tool calling.

## Casos de uso

- Dictado en escritorio: el modelo Q5_0 de 1,40 GiB cabe en memoria y se ejecuta en tiempo real (40x RT), lo que permite dictado continuo sin conexion en portatiles y estaciones de trabajo.
- Transcripcion de reuniones: el soporte de marcas de tiempo a nivel de palabra (10 ms) y el modo batch permiten generar actas con segmentacion precisa en grabaciones largas.
- Subtitulado automatico: las marcas de tiempo por palabra permiten alinear subtitulos con precision en 14 idiomas sin herramientas externas de forced alignment.
- Sistemas de atencion al cliente en local: transcripcion de llamadas en tiempo real sin enviar audio a servicios en la nube, con despliegue en C++ sobre el runtime llama-voice.cpp.
- Aplicaciones de domotica y asistentes siempre activos: el modelo Nano hermano cubre servidores de bajo consumo, pero la variante 2B es adecuada para servidores con GPU integrada donde prima la precision.
- Pipeline de generacion de contenido: transcripcion de podcasts y videos en multiples idiomas para indexacion o generacion de articulos, con throughput de 57,7x RT en batch con Vulkan.
- Transcripcion multilingue en centros de documentacion: cubre 14 idiomas con un unico modelo, lo que simplifica despliegues que antes requerian modelos separados por idioma.

## Benchmarks y rendimiento

| Metrica | Valor reportado | Condiciones |
|---|---|---|
| Velocidad single | 40,0x tiempo real (193,6 ms / 7,75 s) | llama-voice.cpp v0.7.3, Q5_0 |
| Velocidad batch-4 GPU | 52,3x tiempo real | Vulkan, batch-4 |
| Velocidad batch Vulkan | 57,7x tiempo real | Vulkan, Q5_0 |
| WER | 0,0 % (verificado) | Conjunto de verificacion del autor |
| WER general | 6,5 % | Reportado por el autor |
| Error en nombres personalizados | 3,4 % | Reportado por el autor |
| Memoria residente (RSS) | 176,8 MB | Verificado en v0.7.3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, LibriSpeech WER, FLEURS, etc.) en la informacion disponible. Las cifras anteriores proceden exclusivamente de la model card del autor y no estan contrastadas de forma independiente.

## Requisitos de hardware

- VRAM/RAM estimada: Q5_0 1,40 GiB de pesos (1,5 GB de repo completo); Q8_0 2,2 GiB con cache KV en F16.
- GPU recomendadas: cualquier GPU compatible con Vulkan (ggml-vulkan); el autor no especifica modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, por el tamano de 1,40 GiB es apto para GPU de gama media y para integradas compatibles con Vulkan; el autor remite a la variante Nano para portatiles de 8-16 GB y domotica.
- Opciones de despliegue: llama-voice.cpp v0.7.3 (C++20, ggml-vulkan), CLI con `--word-timestamps`; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 193,6 ms para 7,75 s de audio (40x RT) en single; 52,3x RT en batch-4 GPU; 57,7x RT en batch Vulkan.
- Huella de memoria verificada: 176,8 MB RSS en la ejecucion de verificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 (GGUF, este) | 2B | no disponible | 57,7x RT batch, 6,5 % WER reportado | Apache-2.0 (pesos) | GGUF, runtime C++20 |
| Cohere Transcribe 2.0 Nano (GGUF) | no disponible | no disponible | no disponible | Apache-2.0 | GGUF, runtime C++20 |
| Whisper (variantes) | no disponible en esta ficha | no disponible | no disponible | MIT/Apache-2.0 (segun variante) | igualmente disponible |
| Otros modelos ASR del catalogo de ArifiLabs (26 en total) | no disponible | no disponible | comparador live disponible | no disponible | GGUF |

No se dispone de datos de benchmarks comparativos verificados frente a Whisper u otros modelos ASR en la informacion proporcionada; el autor enlaza un comparador de audio en vivo con 25 modelos, pero no se incluyen cifras en la ficha.

## Limitaciones y advertencias

- Los unicos datos de rendimiento provienen del propio autor de la conversion (ArifiLabs); no hay evaluacion independiente.
- El WER de 0,0 % verificado corresponde a un conjunto de pruebas propio del autor; el WER general reportado es 6,5 %, lo que indica variabilidad segun el dominio.
- No se dispone de informacion sobre sesgos del modelo original ni sobre su comportamiento en acentos, ruido o audio telefonico.
- Soporte de 14 idiomas; no se mencionan idiomas adicionales como hindi, turco o variantes regionales del espanol.
- La licencia Apache-2.0 cubre los pesos originales, pero el runtime y los scripts de conversion de ArifiLabs usan MITNC-1.0, una licencia no estandar que conviene revisar antes de uso comercial.
- El runtime requerido es llama-voice.cpp (version verificada v0.7.3) con backend ggml-vulkan; la compatibilidad con otros runtimes GGUF (llama.cpp, Ollama) no esta garantizada ni documentada.
- Al estar basado en CTC, la salida incluye marcas de tiempo deterministas, pero no se documentan mecanismos de correccion contextual o puntuacion.
- La model card incluye el termino "16000 Hz" solo implicitamente via marcas de tiempo; no se especifica la frecuencia de muestreo de entrada ni el formato de audio soportado.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio del runtime: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space de demostracion: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Coleccion completa GGUF: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
- Sibling model Nano: Cohere-Transcribe-2.0-Nano-GGUF (enlace no proporcionado en la informacion)
