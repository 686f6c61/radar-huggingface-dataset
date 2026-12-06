# FunAudioLLM/Search-ASR

## Resumen

Search-ASR es un modelo de reconocimiento automático del habla (ASR) desarrollado por FunAudioLLM (equipo vinculado a QwenAudio) que reformula la transcripción como una tarea de agente con acceso a la Web. Partiendo del modelo multimodal Qwen3-Omni-30B-A3B-Instruct, el modelo aprende a escuchar el audio, detectar entidades cuyo deletreo resulta incierto (nombres propios, marcas, términos técnicos) y lanzar búsquedas en la Web para verificar la grafía correcta antes de emitir la transcripción final.

La propuesta resuelve un problema clásico del ASR: la transcripción fonética es ambigua para entidades poco frecuentes, y los sistemas convencionales o bien alucinan una grafía plausible o bien dependen de listas de hotwords predefinidas. Search-ASR sustituye esa dependencia por un bucle de razonamiento con herramientas (tool calling) que combina pistas acústicas, contexto y evidencia recuperada de la Web.

El modelo se publica con licencia Apache-2.0, pesos en BF16 y aproximadamente 31.700 millones de parámetros totales sobre una arquitectura MoE (heredera de Qwen3-Omni), con soporte de inglés y chino. Su relevancia actual radica en que demuestra que un LLM omni puede integrar recuperación externa dentro del propio pipeline de ASR, con una reducción reportada del 53,1 % en WER en inglés y del 25,5 % en CER en chino frente a Qwen3-Omni en el conjunto de evaluación del paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal basada en Qwen3-Omni (qwen3_omni_moe) |
| Parametros totales | 31.719.205.488 (~31,7 mil millones) |
| Parametros activos | no disponible (el modelo base Qwen3-Omni-30B-A3B sugiere ~3 mil millones activos, dato no confirmado en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se publica checkpoint BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 (pesos); codigo acompanante Apache-2.0; benchmarks CC BY 4.0 |
| Formato de pesos | safetensors (BF16), con tokenizer, chat template y configuracion |

## Arquitectura y entrenamiento

Search-ASR es un fine-tuning de Qwen3-Omni-30B-A3B-Instruct, un modelo omni multimodal con arquitectura Mixture-of-Experts que procesa audio y texto y genera texto. El ajuste convierte la tarea de transcripcion en una trayectoria de agente: el modelo recibe el audio, identifica segmentos con entidades ambiguas, formula consultas de busqueda Web, contrasta los resultados y emite la transcripcion final alineada con la evidencia recuperada.

El entrenamiento se apoya en busqueda Web real (Serper en la configuracion de evaluacion), con hasta 7 turnos y un maximo de 3 llamadas por herramienta. La model card indica que los datos de entrenamiento privados, los plugins de recompensa, los pipelines de sintesis y el RAG interno no se distribuyen. El protocolo de evaluacion del paper emplea `MODE=legacy_empty_rag` en servidor y cliente, con RAG vacio, y mide la recuperacion estricta de entidades (`entity_strict_recall`) mediante coincidencia exacta de subcadena tras normalizacion, sin coincidencia difusa ni semantica. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles y chino con foco en entidades nombradas.
- Deteccion de incertidumbre en el deletreo de entidades a partir de pistas acusticas y contexto.
- Busqueda Web mediante tool calling para verificar grafias y terminos.
- Razonamiento multi-turno con herramientas: hasta 7 turnos y 3 llamadas por herramienta en el protocolo del paper.
- Generacion de texto (salida exclusivamente textual).
- Procesamiento de audio de entrada (heredado de Qwen3-Omni).
- Capacidad de verificar y contrastar evidencia recuperada antes de transcribir.
- No se documentan capacidades de vision, audio de salida ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones con nombres propios y marcas: el modelo detecta terminos ambiguos (por ejemplo, nombres de productos o personas) y consulta la Web para fijar la grafia correcta, reduciendo correcciones manuales posteriores.
- Subtitulado de contenido tecnico: en podcasts o videos sobre herramientas y empresas poco conocidas, la busqueda de entidades evita transcripciones erroneas de nombres de productos y siglas.
- Actas y notas de prensa: util para transcribir entrevistas donde aparecen cargos, instituciones y toponimos que el ASR convencional suele deformar.
- Atencion al cliente con grabaciones: transcripcion de llamadas donde se citan numeros de referencia, modelos de producto o nombres de clientes, con verificacion de grafia antes de volcar a un CRM.
- Investigacion en ASR: banco de pruebas para estudiar agentes de busqueda aplicados a reconocimiento del habla y para reproducir el protocolo de evaluacion del paper.
- Localizacion de contenido en ingles y chino: transcripcion bilingue de material audiovisual con entidades cruzadas entre ambos idiomas.
- Generacion de datasets de entrenamiento: uso del modelo para producir transcripciones enriquecidas con entidades verificadas que sirvan como pseudoetiquetas.

## Benchmarks y rendimiento

La model card reporta resultados del paper (no una reevaluacion de esta subida) sobre 498 enunciados en ingles y 395 en chino:

| Metrica | Resultado reportado |
|---|---|
| Reduccion de WER en ingles frente a Qwen3-Omni | 53,1 % menor |
| Reduccion de CER en chino frente a Qwen3-Omni | 25,5 % menor |
| Recuperacion estricta de entidades | medida con `entity_strict_recall` (coincidencia exacta tras normalizacion) |

No se han publicado en la informacion disponible tablas numericas completas de MMLU, HumanEval, GSM8K ni WER/CER absolutos por conjunto. Los sistemas propietarios comparados se evaluaron en septiembre de 2026 segun el paper.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 63,5 GB solo de pesos, mas overhead de activaciones y cache; se recomienda un minimo de 80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200; para cuantizaciones de 8 bits o 4 bits, GPUs con 40-48 GB (A6000, L40S, RTX 6000 Ada).
- No cabe en GPUs de consumo de 24 GB en BF16; requeriria cuantizacion agresiva no documentada por el autor.
- Opciones de despliegue: el repositorio oficial proporciona guia de despliegue con herramientas de busqueda; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la latencia dependera del numero de turnos de busqueda y de la latencia de la API de busqueda (Serper).
- Requiere conectividad a Internet y una clave de Serper para el modo de evaluacion; el arranque realiza una peticion de preflight facturable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Search-ASR | ~31,7 mil millones (MoE) | no disponible | ASR con agente de busqueda Web | Apache-2.0 | Hugging Face |
| Qwen3-Omni-30B-A3B-Instruct | ~30 mil millones (MoE) | no disponible | Omni multimodal (audio, texto) | no disponible en esta ficha | Hugging Face |
| Whisper large-v3 | ~1,55 mil millones | 30 s por ventana | ASR clasico supervisado | MIT | Abierto |
| Sistemas ASR propietarios evaluados en el paper | no disponible | no disponible | ASR comercial | propietaria | API |

La comparacion con Whisper es orientativa por categoria (ASR), no por tamano: Search-ASR es un orden de magnitud mayor y anade busqueda Web, mientras que Whisper es un modelo denso ligero sin tool calling. No se dispone de datos numericos de la comparacion con sistemas propietarios en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo emite texto; no genera audio ni realiza otras tareas multimodales del modelo base.
- Los pesos por si solos no habilitan la busqueda Web: se requiere el codigo de despliegue y una API de busqueda (Serper), con coste asociado.
- Dependencia de resultados de busqueda en vivo: la salida puede variar entre ejecuciones y los resultados pueden ser incorrectos o estar desactualizados.
- Solo se documentan ingles y chino; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion en la verificacion de entidades si la busqueda devuelve evidencia ambigua o contradictoria.
- La evaluacion usa coincidencia exacta estricta de entidades, sin coincidencia difusa ni semantica, lo que puede infravalorar o sobrevalorar resultados segun el caso.
- No se distribuyen datos de entrenamiento, plugins de recompensa ni RAG interno, lo que limita la reproducibilidad completa del entrenamiento.
- Licencia Apache-2.0 permite uso comercial de los pesos, pero los componentes de terceros conservan sus propias licencias y deben revisarse.
- No se documentan sesgos especificos; al heredar el modelo base, es previsible que arrastre sesgos de Qwen3-Omni.
- El checkpoint es BF16 de ~63,5 GB, lo que exige hardware de gama alta para inferencia sin cuantizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FunAudioLLM/Search-ASR
- Repositorio de codigo: https://github.com/QwenAudio/Search-ASR
- Guia de despliegue: https://github.com/QwenAudio/Search-ASR/blob/main/examples/search_asr/README.md
- Guia de evaluacion del paper: https://github.com/QwenAudio/Search-ASR/blob/main/examples/search_asr/evaluation/PAPER_EVAL.md
- Demo interactiva de trayectoria: https://github.com/QwenAudio/Search-ASR/blob/main/examples/search_asr/docs/TRAJECTORY_DEMO.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
