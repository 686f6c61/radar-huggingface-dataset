# Litoceans/tinyflow-models

## Resumen

TinyFlow Tamil speech models es un repositorio de la organizacion Litoceans que contiene dos modelos de reconocimiento automatico del habla (ASR) en tamil cuantizados a int4 y pensados para su ejecucion en dispositivos moviles. Ambos derivan de `TelegramMessenger/TinyASR` mediante fine-tuning y posterior exportacion al formato propietario `.tzf` que consume la libreria TinyASR. El repositorio no aloja checkpoints de Transformers, sino paquetes binarios de inferencia que la aplicacion Android TinyFlow descarga directamente.

El modelo `ta-native.tzf` transcribe tamil en escritura tamil y esta ajustado para habla conversacional: sobre el conjunto Vaani (716 clips) mejora el error de palabra del 0,571 del modelo base al 0,528 y el error de caracter del 0,218 al 0,168, aunque empeora ligeramente en FLEURS tamil (WER 0,292 frente a 0,244 del base). El segundo paquete, `ta-tanglish.tzf`, es experimental y devuelve tamil transcrito en alfabeto latino para audio con code-switching tamil-ingles.

La relevancia del repositorio es practica: ejemplifica el despliegue de ASR on-device cuantizado a int4 con un peso de repositorio de unos 0,1 GB, licencia Apache-2.0 y requisitos de audio muy concretos (16 kHz, mono). Al estar orientado a un runtime especifico y a un unico idioma, su utilidad fuera de la aplicacion TinyFlow es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base TinyASR; arquitectura interna no detallada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 |
| Idiomas soportados | tamil (codigo `ta`); el paquete `ta-tanglish` genera salida en alfabeto latino |
| Licencia | Apache-2.0 |
| Formato de pesos | `.tzf` (packs de TinyASR, no safetensors ni GGUF) |

Datos adicionales relevantes: tamano del repositorio 0,1 GB, pipeline `automatic-speech-recognition`, libreria `tinyasr`, audio de entrada de 16 kHz mono, y verificacion de integridad mediante el fichero `SHA256SUMS`.

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base `TelegramMessenger/TinyASR`, por lo que no se dispone de informacion sobre numero de capas, atencion, parametros o mecanismos de decodificacion. Lo que si se detalla es el proceso de adaptacion: fine-tuning del modelo base y exportacion a packs `.tzf` cuantizados a int4, consumidos por la libreria TinyASR con el codigo de idioma `ta` para ambos ficheros.

Los datos de entrenamiento citados son Vaani Tamil Transcribed y FLEURS, ambos bajo licencia CC-BY-4.0, complementados con audio sintetico tamil-ingles de code-switching para el paquete `ta-tanglish`. No se indica el numero de horas de audio, la composicion exacta del dataset, ni si se aplico alguna tecnica de alineacion, destilacion o ajuste por refuerzo.

## Capacidades

- Reconocimiento automatico del habla en tamil con entrada de audio a 16 kHz mono.
- Transcripcion en escritura tamil (`ta-native.tzf`), optimizada para habla conversacional.
- Transcripcion de tamil en alfabeto latino (`ta-tanglish.tzf`), orientada a audio con alternancia de codigo tamil-ingles; marcada como experimental.
- Ejecucion on-device mediante cuantizacion int4, con un paquete de pesos del orden de decenas de megas.
- Verificacion de integridad de los ficheros descargados mediante `SHA256SUMS`.
- Integracion directa con la aplicacion Android TinyFlow y con la libreria TinyASR.
- No se documentan capacidades de traduccion, diarizacion, puntuacion, marcas de tiempo ni tool calling.

## Casos de uso

- Transcripcion en movil sin conexion: la aplicacion TinyFlow descarga el pack `.tzf` y ejecuta la inferencia en el propio dispositivo, de modo que audio conversacional en tamil no sale del telefono. Es adecuado por el tamano de 0,1 GB del repositorio y la cuantizacion int4.
- Dictado de notas y mensajes en tamil: el paquete `ta-native.tzf` esta ajustado para habla conversacional, que es el registro tipico de mensajes de voz cortos y dictado informal.
- Subtitulado de grabaciones de voz en tamil: el modelo puede transcribir audios de 16 kHz mono obtenidos de grabadoras o de canales de mensajeria para generar texto indexable.
- Procesamiento de audio con mezcla tamil-ingles: el paquete `ta-tanglish.tzf` cubre el caso de hablantes que alternan tamil e ingles en la misma frase y necesitan la salida en alfabeto latino para busqueda o introduccion en sistemas que no manejan el alfabeto tamil.
- Integracion en pipelines de accesibilidad: transcripcion local de voz a texto para usuarios con dificultades motoras en aplicaciones Android, sin depender de servicios en la nube.
- Evaluacion comparativa de ASR de bajo coste: los datos de WER y CER publicados sobre Vaani y FLEURS permiten usar el modelo como referencia para medir el impacto de la cuantizacion int4 frente al modelo base TelegramMessenger/TinyASR.
- Prototipado de asistentes de voz en tamil: la libreria TinyASR expone una interfaz sencilla (codigo de idioma `ta`, audio 16 kHz mono) que facilita montar un probador de concepto antes de decidir una solucion en produccion.

## Benchmarks y rendimiento

| Modelo | Conjunto de evaluacion | Clips | WER | CER |
|---|---|---|---|---|
| `ta-native.tzf` | Vaani (habla conversacional) | 716 | 0,528 | 0,168 |
| Modelo base TinyASR | Vaani (habla conversacional) | 716 | 0,571 | 0,218 |
| `ta-native.tzf` | FLEURS tamil | 500 | 0,292 | 0,077 |
| Modelo base TinyASR | FLEURS tamil | 500 | 0,244 | 0,066 |
| `ta-tanglish.tzf` | Test sintetico de code-switching | 109 | 0,485 | 0,183 |
| `ta-tanglish.tzf` | FLEURS transcrito en alfabeto latino | 25 | 0,489 | 0,081 |

No se han publicado mas resultados de benchmarks en la informacion disponible. No hay datos de latencia, throughput ni evaluaciones en otros idiomas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,1 GB y los pesos estan cuantizados a int4, por lo que la huella de memoria es del orden de decenas de megas.
- GPU recomendadas: no se especifican; el publico objetivo es hardware movil Android con ejecucion en CPU o aceleracion de bajo consumo, no tarjetas graficas de datacenter.
- Compatibilidad con GPU de consumo: no documentada. Por tamano, el modelo caberia con holgura en cualquier GPU consumer, pero el runtime `.tzf` esta orientado a dispositivos moviles y no se indica soporte para CUDA.
- Opciones de despliegue: libreria TinyASR (repositorio `dkaraush/tinyasr`) y aplicacion Android TinyFlow. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, dado que no son checkpoints de Transformers.
- Latencia y throughput: no disponibles.
- Requisito de audio: 16 kHz mono, obligatorio segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tamil | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ta-native.tzf` (Litoceans) | no disponible | no disponible | WER 0,528 / CER 0,168 en Vaani; WER 0,292 / CER 0,077 en FLEURS | Apache-2.0 | Hugging Face, formato `.tzf` |
| `ta-tanglish.tzf` (Litoceans) | no disponible | no disponible | WER 0,485 / CER 0,183 en test sintetico de code-switching | Apache-2.0 | Hugging Face, formato `.tzf` |
| `TelegramMessenger/TinyASR` (base, pack `ta-te-kn-ml`) | no disponible | no disponible | WER 0,571 / CER 0,218 en Vaani; WER 0,244 / CER 0,066 en FLEURS | Apache-2.0 | Hugging Face |
| Whisper (OpenAI), variante pequena o media | no disponible en la informacion dada | no disponible | no disponible | MIT | no disponible en la informacion dada |

La comparativa se limita al modelo base y a sus propios packs, ya que la informacion proporcionada no incluye datos de otros sistemas ASR. Conviene senalar que el modelo base obtiene mejor CER en FLEURS tamil que el paquete `ta-native.tzf`, y que la propia model card recomienda el pack base `ta-te-kn-ml` para tamil formal o leido.

## Limitaciones y advertencias

- El paquete `ta-native.tzf` empeora el rendimiento respecto al modelo base en FLEURS tamil (WER 0,292 frente a 0,244), lo que sugiere que el fine-tuning esta sesgado hacia habla conversacional.
- La model card advierte explicitamente de que, para tamil leido o formal, el pack base `ta-te-kn-ml` es mas preciso que `ta-native`.
- `ta-tanglish.tzf` esta marcado como experimental y sus evaluaciones se apoyan en un test sintetico de 109 clips y en solo 25 clips de FLEURS, por lo que las cifras tienen alta varianza.
- Los errores absolutos son elevados: WER de 0,528 en audio conversacional implica que aproximadamente la mitad de las palabras se transcriben mal en ese dominio.
- Formato no estandar: son packs `.tzf` que solo funcionan con la libreria TinyASR; no se pueden cargar con Transformers, llama.cpp ni la mayoria de los servidores de inferencia habituales.
- Cobertura linguistica reducida a tamil; no hay soporte documentado de castellano ni de otros idiomas.
- No hay informacion sobre sesgos, alucinacion, comportamiento con audio ruidoso o con acentos distintos de los presentes en Vaani y FLEURS.
- Requisito estricto de audio 16 kHz mono; el remuestreo incorrecto degradara la transcripcion.
- Licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento (Vaani y FLEURS) son CC-BY-4.0, lo que exige atribucion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la model card no indica validacion externa ni soporte del autor.
- La integridad de los ficheros debe comprobarse con `SHA256SUMS` antes de desplegarlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Litoceans/tinyflow-models
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Libreria TinyASR: https://github.com/dkaraush/tinyasr
- Dataset Vaani Tamil Transcribed: https://huggingface.co/datasets/ragunath-ravi/vaani-tamil-transcribed
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
