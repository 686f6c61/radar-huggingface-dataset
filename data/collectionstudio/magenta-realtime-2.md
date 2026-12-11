# CollectionStudio/magenta-realtime-2

## Resumen

Magenta RealTime 2 es un modelo abierto de generacion musical en tiempo real desarrollado por Google DeepMind, disenado para sintesis de audio en streaming de baja latencia directamente en dispositivo. Es la evolucion del modelo Magenta RealTime original y de la API Lyria RealTime, y anade un mayor control expresivo y una latencia inferior. El modelo genera audio musical continuo guiado por prompts de texto, ejemplos de audio y eventos MIDI, lo que lo situa en la categoria de modelos de musica en vivo ("live music models").

La arquitectura combina tres componentes: el codec de audio discreto SpectroStream, que convierte audio estereo a 48 kHz en tokens; MusicCoCa, un modelo entrenado de forma contrastiva que proyecta audio y texto a un espacio de embeddings comun; y un LLM transformer decoder-only que genera los tokens de audio de forma autorregresiva frame a frame. Se distribuye en dos configuraciones, `base` con 2.4B parametros y `small` con 230M parametros, lo que permite cubrir tanto escenarios de alta fidelidad como despliegues con recursos limitados.

Su relevancia actual radica en que traslada la generacion musical generativa desde pipelines por lotes hacia la generacion interactiva en el dispositivo, con control a nivel de frame mediante MIDI y estilo. La licencia CC-BY 4.0 sobre los pesos y Apache 2.0 sobre el codigo facilita su adopcion tanto en investigacion como en productos comerciales, siempre con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only autorregresivo frame a frame + codec SpectroStream + MusicCoCa |
| Parametros totales | 2.4B (`base`) / 230M (`small`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de atencion por capa de 25 frames (1 s) en `base` y 41 frames (~1.6 s) en `small`; campo receptivo efectivo de 20 s |
| Tipos de cuantizacion | no disponible (pesos distribuidos en el repo de 15.7 GB) |
| Idiomas soportados | no disponible (modelo de audio; los prompts de texto dependen de MusicCoCa) |
| Licencia | pesos CC-BY 4.0; codigo Apache 2.0 |
| Formato de pesos | no disponible (libreria `magenta-realtime-2`; tag `tflite` en Hugging Face) |

## Arquitectura y entrenamiento

El sistema se compone de tres bloques. SpectroStream es un codec RVQ que tokeniza audio musical estereo a 48 kHz: produce tokens discretos a 25 Hz con profundidad RVQ de 64, codigos de 10 bits y una tasa de 16 kbps. MusicCoCa genera embeddings conjuntos de texto y audio en un espacio comun de 768 dimensiones, cuantizados a 12 niveles RVQ con codigos de 10 bits; acepta audio mono a 16 kHz o representaciones textuales de estilo (por ejemplo, "heavy metal"). El LLM decoder-only recibe en cada frame los tokens de contexto de SpectroStream, los 12 tokens de estilo de MusicCoCa y un vector multihot de 128 dimensiones que codifica el estado de cada nota MIDI (apagada, sostenida, ataque o sostenida/ataque a decidir por el modelo), y emite un frame con 12 tokens RVQ.

La diferencia principal respecto al Magenta RealTime original es el LLM: pasa de autorregresion por chunks a autorregresion frame a frame, lo que habilita control a nivel de frame y streaming en dispositivo. La configuracion `base` usa 20 capas con ventana de atencion de 25 frames (1 s) por capa; la `small` usa 12 capas con ventana de 41 frames (~1.6 s). Ambas alcanzan un campo receptivo efectivo de 20 segundos. El modelo card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generacion continua de audio musical en streaming con baja latencia, orientada a ejecucion en dispositivo.
- Control por prompt de texto: el estilo musical se especifica mediante lenguaje natural a traves del embedding de MusicCoCa.
- Control por audio de referencia: permite condicionar la generacion con ejemplos de audio en el mismo espacio de embeddings.
- Control por MIDI: vector multihot de 128 dimensiones por frame que permite dirigir notas, sostenidos y ataques en tiempo real.
- Generacion autorregresiva frame a frame con salida de 12 tokens RVQ por frame a 25 Hz.
- Codec de alta fidelidad: audio estereo a 48 kHz codificado con SpectroStream.
- Dos tamanos (`base` 2.4B y `small` 230M) para distintos presupuestos de computo.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada conversacional; el modelo esta especializado en generacion musical.

## Casos de uso

- Interpretacion musical en vivo: el modelo genera acompanamiento continuo controlado por el interprete mediante embeddings de estilo y contexto de audio, gracias a la autorregresion frame a frame y al campo receptivo efectivo de 20 s.
- Creacion musical accesible y musicoterapia: personas sin formacion instrumental o con discapacidades pueden participar en sesiones de improvisacion usando prompts de texto o MIDI simplificado, sin necesidad de tocar un instrumento.
- Bandas sonoras adaptativas en videojuegos: el motor puede generar musica en tiempo real que responde al estado del juego (acciones y entorno) modificando el estilo o el contexto de audio en cada frame.
- Herramientas DAW interactivas: integracion del modelo `small` (230M) en estaciones de audio digital para generar capas musicales de forma local, aprovechando la licencia CC-BY 4.0 y el bajo coste de inferencia.
- Prototipado rapido de ideas musicales: los compositores pueden explorar variaciones de estilo escribiendo prompts de texto o cargando referencias de audio, y refinar el resultado con control MIDI.
- Investigacion en representaciones musicales: reutilizacion de los embeddings de MusicCoCa y del LLM de Magenta RT 2 para tareas de reconocimiento de informacion musical mediante transfer learning.
- Personalizacion de experiencias de audio: generacion de musica adaptada a preferencias del usuario en aplicaciones de bienestar o entornos interactivos, con el modelo `small` desplegado en dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repo ocupa 15.7 GB, lo que sugiere que los pesos `base` (2.4B) en precision completa rondan ese orden de magnitud.
- GPU recomendadas: no disponibles de forma explicita; el enfoque en dispositivo y el tag `tflite` apuntan a despliegue en hardware de consumo y movil, pero no se detallan modelos concretos.
- Cabe en GPU de consumo: probablemente la configuracion `small` (230M), aunque no se confirma en la informacion disponible.
- Opciones de despliegue: libreria `magenta-realtime-2` y repositorio oficial en GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI (el modelo es de audio, no de texto).
- Latencia y throughput estimados: no disponibles; el modelo se describe como de baja latencia y streaming en dispositivo, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Magenta RealTime 2 (`base`) | 2.4B | campo receptivo efectivo 20 s | Generacion musical en streaming frame a frame | CC-BY 4.0 (pesos) / Apache 2.0 (codigo) | Hugging Face y GitHub |
| Magenta RealTime 2 (`small`) | 230M | campo receptivo efectivo 20 s | Generacion musical en streaming frame a frame | CC-BY 4.0 (pesos) / Apache 2.0 (codigo) | Hugging Face y GitHub |
| Magenta RealTime (original) | no disponible | autorregresion por chunks | Generacion musical en streaming | no disponible en la informacion | Hugging Face |
| Lyria RealTime API | no disponible (API propietaria) | no disponible | Generacion musical en tiempo real via API | propietaria | API de Google |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser un modelo musical entrenado con datos posiblemente sesgados hacia generos occidentales, puede reproducir sesgos estilisticos.
- Riesgo de alucinacion: no aplica en el sentido textual, pero puede generar audio incoherente o de baja calidad fuera de la distribucion de estilos entrenados.
- Limitaciones de contexto: la atencion por capa es de 1 s (`base`) o ~1.6 s (`small`), con un campo receptivo efectivo de 20 s; la coherencia a largo plazo mas alla de esa ventana no esta garantizada.
- Idiomas: el modelo card no especifica idiomas soportados; el control por texto depende de MusicCoCa y su cobertura linguistica no se detalla.
- Restricciones de licencia: los pesos estan bajo CC-BY 4.0, que exige atribucion; el codigo bajo Apache 2.0. Google no reclama derechos sobre las salidas, pero el usuario es responsable de no infringir derechos de terceros, incluido contenido con copyright.
- Caveats para produccion: el modelo se distribuye "AS IS" sin garantias; el rendimiento en dispositivo depende de la implementacion TFLite y del hardware; no hay benchmarks publicados que permitan estimar calidad objetiva frente a alternativas.
- Uso responsable: se insta a no generar contenido que infrinja derechos de otros; la responsabilidad sobre las salidas y su uso recae enteramente en el usuario.

## Enlaces

- Hugging Face: https://huggingface.co/CollectionStudio/magenta-realtime-2
- Hugging Face oficial: https://huggingface.co/google/magenta-realtime-2
- Magenta RealTime original: https://huggingface.co/google/magenta-realtime
- Get Started: https://magenta.withgoogle.com/mrt2
- Blog post: https://magenta.withgoogle.com/magenta-realtime-2
- Repositorio GitHub: https://github.com/magenta/magenta-realtime
- Lyria RealTime API: http://goo.gle/lyria-realtime
- Paper live music model: https://arxiv.org/abs/2508.04651
- Paper SpectroStream: https://arxiv.org/abs/2508.05207
- Paper MusicCoCa (Yu+ 22): https://arxiv.org/abs/2205.01917
- Paper MusicCoCa (Huang+ 22): https://arxiv.org/abs/2208.12415
- Licencia Apache 2.0: https://github.com/magenta/magenta-realtime/blob/main/LICENSE
- Licencia CC-BY 4.0: https://creativecommons.org/licenses/by/4.0/legalcode
