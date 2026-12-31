# amesianx/ACE-Music-V1-Flash

## Resumen

ACE Music V1 Flash es un modelo de generacion de musica texto-a-audio desarrollado por amesianx, presentado como la variante optimizada para inferencia local de la familia ACE Music v1. Convierte una descripcion textual y, opcionalmente, una letra en canciones completas de hasta 10 minutos en audio estereo a 48 kHz, cantadas en 30 idiomas o en version instrumental. Deriva del modelo de lenguaje Qwen3.5 2B Base, transformado en un transformer con bucles (looped transformer), lo que le permite mantener un coste de parametros bajo mientras genera secuencias musicales largas de forma autoregresiva.

El punto diferencial del modelo es la velocidad de generacion con streaming: genera audio mientras lo emite, con un tiempo hasta el primer audio de 4,4 s en una RTX 5090 y 10,7 s en un M5 Max, y completa una cancion de 3 min 40 s en 55 s. Segun la model card, ocupa la mejor posicion entre los modelos de pesos abiertos en WildSongBench y ASB (SongBench 6,582; Q3O 4,791), y la version alojada de ACE Music v1 figura primera en la clasificacion de voces de Artificial Analysis con Elo 1158 (a 3 de diciembre de 2026).

Ademas de la generacion en audio, el modelo puede escribir primero la melodia y los acordes en notacion ABC, lo que permite editar la partitura y respetar cambios del usuario. El repositorio contiene los pesos; el programa de ejecucion (aplicacion de escritorio, web, CLI, servicio HTTP y skill de agente) se distribuye aparte, y soporta Apple Silicon, NVIDIA, AMD, Vulkan y CPU desde 8 GB de memoria de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer derivado de Qwen/Qwen3.5-2B-Base |
| Parametros totales | 2B (modelo base Qwen3.5 2B Base; el repo pesa 26,5 GB) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 30: en, zh, ja, ko, es, pt, fr, de, ru, it, th, vi, id, sv, pl, ms, uk, ro, tl, hu, tr, da, cs, hi, nl, sr, af, bg, no, el |
| Licencia | ace-music-v1-flash-community-license (etiquetada como "other") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5 2B Base, un transformer de lenguaje de 2.000 millones de parametros, y lo modifica en un looped transformer: la misma pila de capas se recorre repetidamente en lugar de apilar un mayor numero de capas, lo que aumenta la profundidad efectiva de computo sin incrementar el numero de parametros. El lema de la model card, "Loop Is All You Need for SOTA Music Generation", incide precisamente en esta decision de arquitectura como clave de la calidad obtenida. La salida es audio texto-a-audio (pipeline `text-to-audio`), con generacion en streaming de canciones completas a 48 kHz en estereo.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otros ajustes por preferencias. Tampoco se detallan innovaciones de inferencia como decodificacion especulativa. La libreria de ejecucion es `ace-music` (programa `acemusic`), distribuida en un repositorio de codigo independiente del repositorio de pesos.

## Capacidades

- Generacion texto-a-musica: canciones completas de hasta 10 minutos en estereo a 48 kHz a partir de una descripcion y letras opcionales.
- Generacion vocal en 30 idiomas e instrumental sin voz.
- Streaming de audio: emite el primer audio a los 4,4 s en RTX 5090 y 10,7 s en M5 Max, y termina una cancion de 3 min 40 s en 55 s.
- Control por partitura: escribe primero melodia y acordes en notacion ABC, sigue las ediciones del usuario y puede hacer una version ("cover") de una cancion dada.
- Multiples interfaces de ejecucion: aplicacion de escritorio (macOS, Windows, Linux), pagina web local, linea de comandos, servicio en segundo plano con API HTTP y skill de agente.
- Compatibilidad de hardware amplia: Apple Silicon, NVIDIA, AMD, Vulkan y CPU, hasta GPUs de portatil de 8 GB.
- 200 ejemplos integrados en la aplicacion para probar la generacion.
- Capacidades de agente: la distribucion incluye una "agent skill" para integrar el modelo en flujos automatizados.

## Casos de uso

- Composicion rapida de canciones completas para maquetas: un compositor escribe una descripcion y una letra y obtiene una pista de hasta 10 minutos en 48 kHz estereo en menos de un minuto en una RTX 5090, lo que permite iterar sobre varias versiones en una misma sesion.
- Generacion de musica de fondo instrumental para video y podcast: el modo instrumental a 48 kHz estereo cubre la franja necesaria para produccion audiovisual sin necesidad de grabacion adicional, usando el streaming para previsualizar el resultado mientras se genera.
- Edicion musical asistida por notacion ABC: al generar primero melodia y acordes en ABC, el usuario puede modificar los acordes o la linea melodica y regenerar, lo que resulta adecuado para docentes o arreglistas que necesitan controlar el contenido armonico.
- Localizacion de canciones a 30 idiomas: la ventana de idiomas cubre, entre otros, espanol, ingles, chino, japones, coreano, hindu, turco y africanos maioritarios, permitiendo crear versiones vocales de un mismo tema en distintos mercados.
- Prototipado en equipos con hardware modesto: con 8 GB de memoria de GPU y unos 13 GB de disco, un portatil con GPU dedicada o un equipo Apple puede ejecutar la generacion, llevando la prueba de concepto a maquinas de desarrollador.
- Integracion en productos mediante API HTTP: el servicio en segundo plano expone un endpoint HTTP y una skill de agente, lo que permite conectar la generacion musical a pipelines automatizados de contenido o a asistentes que crean música a peticion.
- Creacion de covers: el modelo puede versionar una cancion proporcionada por el usuario, util para practicas de arreglo o para generar variantes de un tema propio antes de un lanzamiento.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y comparan con modelos de pesos abiertos en WildSongBench y ASB.

| Metrica | ACE Music V1 Flash | Referencia comparada | Notas |
|---|---|---|---|
| Indice global WildSongBench | 83,28 | Mureka 9: 83,94 | Flash es el mejor de pesos abiertos; Mureka 9 tarda 16 s en arrancar |
| Calidad (SongBench) en WildSongBench | 6,582 | YuE2: 6,494 | Mejor de los modelos de pesos abiertos |
| Control (Q3O, adherencia al prompt) | 4,791 | YuE2: 4,682 | Evaluado por Qwen3-Omni |
| Tiempo hasta el primer audio | 4,4 s (RTX 5090); 10,7 s (M5 Max) | Mureka 9: 16 s | Streaming de audio |
| Canción de 3 min 40 s | 55 s | no disponible | RTX 5090 |
| Artificial Analysis (voces, version alojada ACE Music v1) | Elo 1158, primer puesto (3 dic 2026) | no disponible | Se refiere al modelo alojado ACE Music v1, no necesariamente a Flash |

No se han publicado en la informacion disponible resultados de benchmarks de lenguaje como MMLU, HumanEval o GSM8K, ya que la evaluacion del modelo es de generacion musical.

## Requisitos de hardware

- VRAM estimada: la model card indica que se ejecuta desde 8 GB de memoria de GPU y requiere unos 13 GB de disco. El repositorio de pesos ocupa 26,5 GB, por lo que la instalacion descarga solo lo necesario para la configuracion detectada. Las cuantizaciones concretas no estan disponibles.
- GPU recomendadas: RTX 5090 (referencia en las mediciones), Apple M5 Max (Apple Silicon), GPUs NVIDIA y AMD, y compatibilidad con Vulkan; CPU tambien soportada.
- GPU de consumo: si, segun la documentacion cabe en GPUs de portatil de 8 GB. AMD y Apple Silicon cuentan con soporte explicito.
- Opciones de despliegue: programa `acemusic` (aplicacion de escritorio, web local en http://127.0.0.1:23765, CLI, servicio en segundo plano con API HTTP y skill de agente). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: primer audio a los 4,4 s en RTX 5090 y 10,7 s en M5 Max; cancion de 3 min 40 s completada en 55 s en RTX 5090. Rendimiento de GPU mas baja o CPU no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento musical | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE Music V1 Flash | 2B (base Qwen3.5 2B) | no disponible | WildSongBench 83,28; SongBench 6,582; Q3O 4,791; primer audio 4,4 s (RTX 5090) | ace-music-v1-flash-community-license | Hugging Face, GitHub, ModelScope, web acemusic.ai |
| YuE2 | no disponible | no disponible | SongBench 6,494; Q3O 4,682 | no disponible | comparado en WildSongBench, benchmark de su paper |
| Mureka 9 | no disponible | no disponible | WildSongBench 83,94; primer audio 16 s | no disponible | sistema comparado; no se indica si es de pesos abiertos |

Los modelos de pesos abiertos comparados en WildSongBench son diez en total, pero la informacion proporcionada solo detalla nombres y cifras para YuE2 y Mureka 9. No hay datos suficientes para comparar contexto ni licencia de los alternativos.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos en la informacion disponible; al ser un modelo derivado de Qwen3.5 2B, los sesgos del modelo base pueden propagarse, pero no se detallan.
- Alucinacion: no se discute el riesgo de alucinacion en el modelo de audio; en el plano musical cabe esperar discrepancias entre la descripcion y el resultado, mitigadas parcialmente por la metrica Q3O (4,791) pero no inexistentes.
- Contexto e idiomas: la longitud de contexto no se publica; los idiomas se limitan a los 30 listados.
- Licencia: la licencia es `ace-music-v1-flash-community-license`, distinta de las licencias abiertas estandar (Apache, MIT). Las condiciones de uso comercial no estan detalladas en la informacion proporcionada y deben revisarse en el archivo LICENSE antes de un despliegue en produccion.
- Dependencia de codigo externo: el repositorio de Hugging Face solo contiene pesos; la ejecucion requiere el programa del repositorio de GitHub, con instaladores o script `install.sh`/`install.ps1`. La instalacion de un script desde Internet debe revisarse en entornos corporativos.
- Caveats de produccion: las cifras de latencia se refieren a hardware de gama alta (RTX 5090, M5 Max); el rendimiento en CPU o en GPU de 8 GB no se ha publicado. El ranking de Artificial Analysis corresponde a la version alojada ACE Music v1, no a Flash local.
- Uso de generacion musical: la creacion de covers de canciones ajenas o de voces que imiten artistas reales puede conllevar implicaciones de derechos de autor y de derechos de imagen; conviene verificar las condiciones de la licencia y la legislacion aplicable antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/amesianx/ACE-Music-V1-Flash
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Codigo: https://github.com/ACE-Music/ACE-Music-V1-Flash
- Space de demostracion: https://huggingface.co/spaces/ACE-Music/ACE-Music-V1-Flash
- Sitio web: https://acemusic.ai
- Pagina del proyecto: https://acemusic.ai/acemusic-v1-flash/
- ModelScope: https://modelscope.cn/models/acemusic/ACE-Music-V1-Flash
- Discord: https://discord.gg/PeWDxrkdj7
- Resultados (ASB): https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/RESULTS.md#ace-song-bench-asb
- Guia de instalacion: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/INSTALL.md
- Releases e instaladores: https://github.com/ACE-Music/ACE-Music-V1-Flash/releases/latest
- Dataset WildSongBench: https://huggingface.co/datasets/m-a-p/WildSongBench
- Clasificacion de voces de Artificial Analysis: https://artificialanalysis.ai/music/leaderboard/vocals
