# Infinix-io/ZONOS3-Small

## Resumen

ZONOS3-Small es un modelo omni modal de audio y lenguaje desarrollado por Zyphra, publicado en el ecosistema de Hugging Face bajo el identificador Infinix-io/ZONOS3-Small. Se trata de un modelo Mixture-of-Experts (MoE) con 61.000 millones de parametros totales y 3.900 millones activos, construido sobre un backbone hibrido de 48 capas que combina Gated DeltaNet con atencion global en formato latente MoE, junto al codec de audio Zyphra Audio Codec 1 (ZAC 1) a 44,1 kHz, 15 fps y 10 libros de codigos.

El modelo unifica en una sola arquitectura generacion de voz (TTS), reconocimiento automatico del habla (ASR) y comprension general de audio (Omni), cubriendo mas de 100 idiomas de habla y 195 idiomas de traduccion. Incluye clonacion de voz zero-shot, diseno de voz por descripcion textual, dialogos multi-hablante, etiquetado de eventos no verbales y traduccion de habla. Su relevancia radica en que es un modelo any-to-any de codigo abierto con licencia Apache 2.0 que integra tareas que habitualmente requieren varios modelos especializados (TTS, ASR, traduccion de audio, captioning y QA de audio).

Los pesos se distribuyen en safetensors y GGUF, y el repositorio ocupa 499,4 GB. El proyecto incluye motor de inferencia nativo (`zonos3-serve`), libreria Python, interfaz Studio, API alojada en Zyphra Inference Cloud y datasets de entrenamiento publicos (ZONOS3-dataset y ZONOS3-Omni-Atlas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts sobre backbone hibrido Gated DeltaNet + atencion global (48 capas, latente MoE) con codec ZAC 1 |
| Parametros totales | 61.000 millones (61B) |
| Parametros activos | 3.900 millones (3,9B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (repo con safetensors y GGUF); formatos concretos no disponibles |
| Idiomas soportados | Mas de 100 idiomas de habla; 195 idiomas de traduccion; lista extensa de idiomas en la metadata (es, en, fr, de, it, pt, ru, zh, ja, ar, hi, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

ZONOS3-Small emplea un backbone transformer hibrido de 48 capas que alterna capas Gated DeltaNet (mecanismo de atencion lineal por estado) con capas de atencion global. El bloque es un Mixture-of-Experts en formato latente, con 61.000 millones de parametros totales y 3.900 millones activos por token, lo que permite reducir el coste de inferencia frente a un modelo denso del mismo tamano mientras mantiene capacidad. El modelo acopla un codificador de audio basado en Zyphra Audio Codec 1 (ZAC 1), que opera a 44,1 kHz con 15 frames por segundo y 10 libros de codigos, y una representacion textual compartida para tareas de lenguaje.

El entrenamiento se apoya en dos datasets publicos: Zyphra/ZONOS3-dataset (audio de habla y etiquetas de ASR) y Zyphra/ZONOS3-Omni-Atlas (etiquetas de tareas de chat). El numero de tokens de entrenamiento, la composicion detallada del dataset y si se aplicaron etapas de RLHF o DPO no estan disponibles en la informacion proporcionada. Como innovaciones tecnicas documentadas destacan la unificacion de TTS, ASR y Omni en un solo modelo, la capacidad de controlar la salida mediante prompt en lenguaje natural (formato de transcripcion, estilo de habla, etiquetas inline de eventos no verbales como `[laughs]` o `[dog barking in the background]`) y la generacion de dialogos multi-hablante con etiquetas `[speaker:1]`, `[speaker:2]`.

## Capacidades

- Generacion de voz (TTS) con control de estilo y entorno de grabacion mediante system prompt o campo `instructions`.
- Clonacion de voz zero-shot a partir de uno o varios fragmentos de referencia de hasta 240 segundos en total, con o sin transcripcion.
- Diseno de voz a partir de una descripcion escrita (voice design).
- Etiquetas inline en lenguaje natural para eventos no verbales (`[laughs]`, `[clears throat and pauses]`, etc.), 65 eventos de sonido no verbal canonicos y pausas temporizadas `[pause:x]`.
- Generacion de dialogos y escenas multi-hablante con `[speaker:1]`, `[speaker:2]`, cada uno con su propia referencia o descripcion.
- Reconocimiento automatico del habla (ASR) controlado por prompt: transcripcion limpia, turnos de hablante, etiquetado de cambios de idioma, tarjetas estructuradas en YAML/JSON o ASR descriptivo enriquecido.
- Traduccion de habla a 195 idiomas objetivo.
- Comprension general de audio (Omni): descripcion libre de eventos, hablantes y entorno de grabacion, y respuesta a preguntas abiertas sobre audio.
- Generacion de paisajes sonoros no verbales y continuacion de clips de audio.
- Soporte de salidas estructuradas y de audio tool use en el formato OpenAI de tool use.
- Capacidades multilingues extensas (mas de 100 idiomas de habla, 195 de traduccion).

## Casos de uso

- Atencion al cliente con voz sintetica: usar TTS con clonacion de voz y control de estilo para generar respuestas habladas con la voz corporativa, ajustando tono y entorno via prompt sin reentrenar el modelo.
- Audiolibros y narracion multihablante: generar dialogos con etiquetas `[speaker:1]`/`[speaker:2]`, diseno de voz por descripcion y pausas temporizadas para escenas completas en un unico pase.
- Transcripcion y minutas de reuniones: ASR descriptivo que etiqueta turnos de hablante, emocion, respiraciones y sonido de fondo, con salida estructurada en JSON o YAML para integrarla en herramientas de actas.
- Traduccion de habla en tiempo cuasi real para soporte internacional: el modelo traduce habla a cualquiera de los 195 idiomas objetivo manteniendo la voz clonada del hablante original.
- Accesibilidad y subtitulado enriquecido: ASR con descripcion de eventos no verbales y cambios de idioma, util para subtitulos para personas sordas o con discapacidad auditiva.
- Analisis de contenido de audio para moderacion o archivo: QA de audio y captioning detallado de clips para catalogar entorno, eventos y hablantes.
- Generacion de efectos y paisajes sonoros para produccion audiovisual: texto a sonido no verbal y continuacion de clips de audio existentes.
- Integracion en agentes conversacionales con tool use: el modelo soporta salidas estructuradas y audio tool use en formato OpenAI, adecuado para pipelines donde el agente debe invocar funciones a partir de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo tiene 61.000 millones de parametros totales y 3.900 millones activos, por lo que el requisito real depende fuertemente de la cuantizacion y del codec de audio; no se ofrecen cifras oficiales en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano de pesos (repositorio de 499,4 GB en safetensors y GGUF), el despliegue en precision completa exige hardware de centro de datos (clase A100/H100 o superior); no se especifica oficialmente.
- Cabe en GPU de consumo: no disponible como afirmacion oficial. La model card recomienda ZONOS3-Mini con runtimes WebGPU y GGML para navegadores, telefonos y portatiles, lo que indica que ZONOS3-Small no esta pensado para esos entornos.
- Opciones de despliegue: motor de inferencia nativo `zonos3-serve`, libreria Python y UI Studio del repositorio github.com/Zyphra/ZONOS3-Small; pesos en GGUF (compatible con runtimes GGML); API alojada en Zyphra Inference Cloud. Soporte de vLLM, llama.cpp o TGI no se menciona en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZONOS3-Small | 61B totales / 3,9B activos (MoE) | No disponible | TTS, ASR, Omni, traduccion de habla, generacion de sonido | Apache 2.0 | Hugging Face (Infinix-io/ZONOS3-Small), GitHub, API Zyphra |
| ZONOS3-Mini (mismo autor) | No disponible | No disponible | TTS y ASR en navegador, movil y portatil | No disponible en esta ficha | Recomendado por la model card para WebGPU y GGML |
| Otros modelos omni de audio de codigo abierto | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye modelos comparables de terceros con datos verificables, por lo que la comparativa se limita al modelo hermano de la misma familia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse con datasets publicos de habla y etiquetas de chat, es esperable el sesgo inherente a esos datos.
- Riesgo de alucinacion: el modelo puede generar descripciones o transcripciones plausibles pero incorrectas en audio con ruido, solapamiento de hablantes o idiomas poco representados; no se han publicado tasas de error en la informacion disponible.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible, por lo que no se puede garantizar el manejo de clips de audio muy largos; aunque se listan mas de 100 idiomas de habla y 195 de traduccion, el rendimiento relativo por idioma no esta documentado.
- Restricciones de licencia: la licencia es Apache 2.0, permisiva para uso comercial con atribucion y sin obligacion de compartir derivados; aun asi, debe revisarse el cumplimiento de las licencias de los datasets de entrenamiento (Zyphra/ZONOS3-dataset, Zyphra/ZONOS3-Omni-Atlas) para casos de uso sensibles.
- Clonacion de voz: la capacidad zero-shot de clonacion con hasta 240 segundos de referencia exige controles de consentimiento y de identificacion de hablantes sinteticos por posibles usos fraudulentos; la model card no detalla mecanismos de seguridad activos.
- Caveats para produccion: el repositorio ocupa 499,4 GB y no hay datos oficiales de latencia ni de requisitos de VRAM; el soporte de frameworks maduros como vLLM o TGI no esta confirmado, lo que puede condicionar la integracion en infraestructura existente.
- Para entornos de navegador, movil o portatil la model card recomienda ZONOS3-Mini, no ZONOS3-Small.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Infinix-io/ZONOS3-Small
- Blog de lanzamiento: https://www.zyphra.com/our-work/zonos3-small
- Repositorio GitHub: https://github.com/Zyphra/ZONOS3-Small
- API alojada Zyphra Inference Cloud: https://platform.zyphra.com/
- Dataset de audio y ASR: https://huggingface.co/datasets/Zyphra/ZONOS3-dataset
- Discord de la comunidad: https://discord.gg/gTW9JwST8q
