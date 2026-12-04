# adventists-ai/Sophon-Realtime-4B-Flash-MLX

## Resumen

Sophon-Realtime-4B-Flash-MLX es la version cuantizada a 8 bits y adaptada a MLX del modelo de voz full-duplex Sophon-Realtime-4B-Flash, desarrollado por adventists-ai. Se trata de un modelo de audio-a-audio que escucha, decide por si mismo cuando el interlocutor ha terminado de hablar y responde con su propia voz, todo localmente en un Mac con Apple Silicon y sin ningun paso intermedio de speech-to-text ni dependencia de la nube.

El modelo resuelve el problema de la conversacion por voz en tiempo real con turn-taking natural: gestiona interrupciones (barge-in), back-channels como "mm-hmm" y etiquetas de sonido, y mantiene la conversacion en curso sin cortar al usuario. La arquitectura combina un "thinker" (modelo de lenguaje de 4B parametros con una torre de audio y un proyector) y un "talker" o etapa de voz que genera el audio de salida.

Esta variante MLX esta pensada para ejecutarse en Macs con 16 GB o mas de memoria unificada, con un consumo aproximado de 11 GB durante la conversacion y una latencia de 0,3-0,5 s desde que el usuario deja de hablar hasta que el modelo empieza a responder en un M4 Max. Es relevante porque lleva un modelo de voz full-duplex a hardware de consumo Apple sin GPU dedicada, a costa de sacrificar capacidad de conocimiento y razonamiento frente a la version de 32B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Full-duplex speech-to-speech con "thinker" (modelo de lenguaje + torre de audio y proyector) y "talker" (etapa de voz) |
| Parametros totales | 4B (modelo de lenguaje "thinker"); resto de componentes no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits del modelo de lenguaje via mlx_lm (group size 64); torre de audio, proyector y etapa de voz en los mismos pesos que la build CUDA |
| Idiomas soportados | chino (zh), ingles (en); la model card tambien lista japones (ja) en metadatos |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | safetensors para MLX (libreria mlx); carpetas thinker_mlx/, ear/, talker/, voices/ |

## Arquitectura y entrenamiento

El modelo es un sistema de voz full-duplex compuesto por dos etapas. El "thinker" integra un modelo de lenguaje de 4B parametros con una torre de audio y un proyector que procesan la entrada de voz; el "talker" es la etapa de voz que sintetiza la respuesta hablada con voces integradas y etiquetas de sonido. La escucha, el turn-taking y la sintesis se ejecutan en la GPU del Mac mediante MLX, sin transcripcion intermedia.

En esta build MLX solo se cuantiza el modelo de lenguaje del thinker a 8 bits con mlx_lm (group 64); la torre de audio, el proyector y la etapa de voz conservan los mismos pesos que la build CUDA original. El turn-taking se resuelve con una pregunta de cuatro opciones ("finished / still talking / back-channel / hesitating") formulada en un prompt corto propio del modelo, seleccionable mediante el parametro `turn_question` del `config.json`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Conversacion de voz full-duplex: escucha y habla de forma simultanea, sin pipeline de STT separado.
- Turn-taking automatico: decide por si mismo cuando el usuario ha terminado, con opcion de esperar hasta 2 s de silencio si no esta seguro.
- Gestion de interrupciones (barge-in): se detiene cuando el usuario lo interrumpe y retoma cuando este emite back-channels como "mm-hmm".
- Respuestas con voz propia y etiquetas de sonido (sound tags).
- Cancelacion de eco integrada (AEC) para uso con altavoces.
- Soporte de conversacion en chino e ingles mediante el flag `--lang`; japones aparece en los metadatos de idioma.
- Seleccion de voz integrada mediante la opcion `--voice`.
- No incluye en la version Mac: entrada de camara, tool calling ni clonacion de voz zero-shot (solo voces integradas).

## Casos de uso

- Demos locales de voz en Apple Silicon: un desarrollador puede clonar el repositorio, ejecutar `mac/install.sh` y mantener una conversacion hablada en un Mac de 16 GB sin GPU dedicada ni conexion a la nube, gracias a los aproximadamente 9 GB de descarga y 11 GB de memoria en uso.
- Companeros y personajes conversacionales: la model card lo orienta explicitamente a demos locales, companeros y personajes, donde priman el turn-taking, los back-channels y las etiquetas de sonido por encima de la exactitud factual.
- Prototipado de interfaces de voz para apps: permite validar flujos de conversacion manos libres con interrupciones e cancelacion de eco antes de migrar a la build CUDA o a la API alojada.
- Asistentes de escritorio en macOS: al ejecutarse integramente en el Mac y sin cloud, encaja en escenarios de privacidad donde la voz no debe salir del dispositivo.
- Evaluacion de turn-taking en investigacion: el modelo expone una pregunta de cuatro opciones y metricas de precision y AUC sobre el conjunto de test de Smart Turn v3.2, util para estudiar deteccion de fin de turno en ingles y chino.
- Chat de voz con interrupcion para accesibilidad: la gestion de barge-in y back-channels permite conversaciones naturales para usuarios que necesitan interrumpir o confirmar sin pulsar botones.
- Integracion via API compatible con OpenAI Realtime: para produccion con requisitos de exactitud, la model card recomienda la API alojada de adventists.ai (3 horas gratuitas) o la build de 32B.

## Benchmarks y rendimiento

Datos de turn-taking publicados en la model card sobre una muestra del conjunto de test de Smart Turn v3.2 (300 clips por idioma, la mitad terminados, ultimos 8 s de cada uno):

| Modelo | Ingles (precision / AUC) | Chino (precision / AUC) |
|---|---|---|
| 4B, esta build MLX | 90,0 / 0,961 | 89,7 / 0,954 |
| 4B con la pregunta corta de la build 32B | 72,3 / 0,888 | 74,0 / 0,851 |
| Build Mac de 32B (misma muestra) | 91,7 / 0,961 | 92,7 / 0,973 |

Otros datos de rendimiento:

| Metrica | Valor |
|---|---|
| Latencia fin de habla a inicio de respuesta (M4 Max) | 0,3-0,5 s (4B); 0,9-1,1 s (32B) |
| VoiceBench (build CUDA del 4B) | 62,4 |
| VoiceBench (build de 32B) | 82,8 |
| Memoria pico en conversacion (MLX limitado a 10,5 GB) | 11,3 GB |

No se han publicado en la informacion disponible resultados de benchmarks de conocimiento general (MMLU, HumanEval, GSM8K) para esta build.

## Requisitos de hardware

- Memoria unificada: 16 GB como minimo (unos 11 GB en uso durante la conversacion); se recomiendan 24 GB o mas. Con 16 GB hay que cerrar otras aplicaciones.
- Hardware: Apple Silicon M1 o posterior, macOS 14 o posterior.
- Descarga: aproximadamente 9 GB.
- Almacenamiento: las builds de 4B y 32B pueden instalarse en paralelo (unos 24 GB la de 32B).
- Perifericos: microfono obligatorio (Mac Studio y Mac mini no lo llevan integrado); altavoces validos gracias a la cancelacion de eco integrada.
- GPU dedicadas (A100, H100, RTX 4090): no aplican a esta build MLX; para CUDA existe la build Sophon-Realtime-4B-Flash.
- Despliegue: libreria MLX mediante el repositorio sophon-realtime (script `mac/install.sh`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Estado de validacion: probado en un M4 Max (36 GB) con audio simulado en tiempo real y con la memoria MLX limitada a 10,5 GB; no probado aun en un Mac fisico de 16 GB. Una conversacion a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sophon-Realtime-4B-Flash-MLX (esta ficha) | 4B | no disponible | VoiceBench 62,4; turn-taking 90,0 / 89,7 | Apache-2.0 | Hugging Face (MLX) |
| Sophon-Realtime-32B-Flash-4bit-MLX | 32B | no disponible | VoiceBench 82,8; turn-taking 91,7 / 92,7 | Apache-2.0 | Hugging Face (MLX) |
| Sophon-Realtime-4B-Flash (CUDA) | 4B | no disponible | VoiceBench 62,4 | Apache-2.0 | Hugging Face (CUDA) |

No se dispone en la informacion proporcionada de datos de otros modelos de voz full-duplex de terceros para una comparativa cruzada.

## Limitaciones y advertencias

- Conocimiento y razonamiento debiles: la model card advierte que el 4B "sabe y razona mucho menos" y puede afirmar hechos erroneos con seguridad; para respuestas que deban ser correctas recomienda la build de 32B o la API alojada.
- Riesgo de alucinacion factual elevado, coherente con su VoiceBench de 62,4 frente a 82,8 del 32B.
- Una sola conversacion a la vez; no apto para servir multiples usuarios concurrentes.
- Sin entrada de camara, sin tool calling y sin clonacion de voz zero-shot en la version Mac (solo voces integradas).
- Turn-taking dependiente de la pregunta correcta: usar la pregunta corta de la build 32B degrada la precision del 4B a 72,3 / 74,0.
- Espera de hasta 2 s de silencio cuando el modelo no esta seguro de que el usuario haya terminado, lo que puede percibirse como lentitud.
- Validacion incompleta: probado en M4 Max con audio simulado y memoria limitada, pero no en un Mac fisico de 16 GB.
- Idiomas: chino e ingles documentados; japones solo en metadatos, sin detalle de soporte.
- Licencia Apache-2.0 para codigo y pesos, con un archivo NOTICE que lista las fuentes; conviene revisarlo antes de uso comercial.
- No se detallan sesgos conocidos ni limitaciones de contexto en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash-MLX
- Modelo base CUDA: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Build Mac de 32B: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash-4bit-MLX
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/adventists-ai/Sophon-Realtime
- Repositorio de codigo: https://github.com/adventists-ai/sophon-realtime
- Codigo para Mac: https://github.com/adventists-ai/sophon-realtime/tree/main/mac
- Changelog: https://github.com/adventists-ai/sophon-realtime/blob/main/CHANGELOG.md
- Issue de pruebas en Mac de 16 GB: https://github.com/adventists-ai/sophon-realtime/issues/1
- API alojada: https://api.adventists.ai/console/
- Documentacion de la API: https://api.adventists.ai/console/docs
- README en chino: `README_CN.md` (en el repositorio del modelo)
