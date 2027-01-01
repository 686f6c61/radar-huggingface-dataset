# metalteca-tech/ACE-Music-V1-Flash

## Resumen

ACE Music V1 Flash es un modelo de generacion de musica texto-a-audio desarrollado por metalteca-tech, afinado sobre Qwen3.5-2B-Base y transformado en un transformer con bucles (looped transformer). Genera canciones completas de hasta 10 minutos en estereo a 48 kHz, con voz cantada en 30 idiomas o en version instrumental, a partir de una descripcion textual y, opcionalmente, una letra. La model card lo situa como la edicion de ACE Music v1 optimizada para inferencia local, con la primera senal de audio a los 4,4 s en una RTX 5090 y una cancion de 3 min 40 s completada en 55 s.

El modelo combina la base linguistica de Qwen3.5 2B con un cabezal de audio que permite streaming: el usuario escucha la cancion mientras se genera. Ademas, puede generar primero la partitura (melodia y acordes en notacion ABC), respetar ediciones del usuario sobre esa partitura y hacer covers de canciones proporcionadas. La distribucion incluye una aplicacion de escritorio, interfaz web, CLI, API HTTP y una skill de agente.

Su relevancia reside en que ocupa la primera posicion entre los modelos de pesos abiertos en WildSongBench (indice global 83,28) y en adherencia a prompt (4,791 en Q3O), superando a YuE2, y en que puede ejecutarse en hardware de consumo desde 8 GB de VRAM. El repositorio de pesos ocupa 26,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer derivado de Qwen3.5-2B-Base |
| Parametros totales | No disponible (base de 2B; total de pesos de audio no indicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 30 idiomas: en, zh, ja, ko, es, pt, fr, de, ru, it, th, vi, id, sv, pl, ms, uk, ro, tl, hu, tr, da, cs, hi, nl, sr, af, bg, no, el |
| Licencia | ace-music-v1-flash-community-license (categoria "other") |
| Formato de pesos | safetensors (biblioteca ace-music) |
| Pipeline | text-to-audio |
| Tamano del repositorio | 26,5 GB |
| Requisitos de disco | Aproximadamente 13 GB en instalacion |

## Arquitectura y entrenamiento

ACE Music V1 Flash parte de Qwen/Qwen3.5-2B-Base y lo modifica en un looped transformer, es decir, una arquitectura que reutiliza bloques del transformer en varias pasadas en lugar de apilar capas independientes. La model card no detalla el numero de bucles ni la configuracion exacta de atencion. El modelo produce audio estereo a 48 kHz y puede emitir de forma intermedia una representacion simbolica en notacion ABC (melodia y acordes) que condiciona la generacion de audio.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF o DPO. Tampoco se documentan innovaciones de decodificacion especulativa ni atencion lineal. La model card menciona que existen benchmarks propios (WildSongBench y ACE Song Bench) y que ACE Music v1 en su version alojada lidera la tabla de vocales de Artificial Analysis con Elo 1158 a 3 de diciembre de 2026; no hay informacion sobre el procedimiento de entrenamiento de la edicion Flash.

## Capacidades

- Generacion de canciones completas de hasta 10 minutos en estereo a 48 kHz a partir de texto.
- Voz cantada en 30 idiomas o modo instrumental.
- Acepta letra opcional junto con la descripcion textual.
- Generacion de partitura en notacion ABC (melodia y acordes) antes del audio, editable por el usuario.
- Seguimiento de ediciones sobre la partitura generada.
- Funcionalidad de cover: reutilizar una cancion dada como base.
- Streaming de audio: primera senal a los 4,4 s en RTX 5090 y 10,7 s en M5 Max.
- Ejecucion en Apple silicon, NVIDIA, AMD, Vulkan y CPU, con minimo de 8 GB de GPU.
- Interfaces: aplicacion de escritorio, web local (puerto 23765), linea de comandos y API HTTP en segundo plano.
- Integracion como skill de agente.
- 200 ejemplos integrados en el programa `acemusic`.

## Casos de uso

- Prototipado musical rapido: generar una cancion de prueba con letra y estilo concretos en menos de un minuto en una GPU de gama alta, lo que permite iterar sobre arreglos antes de entrar en un DAW.
- Composicion asistida por partitura: pedir al modelo la melodia y los acordes en ABC, editarlos manualmente y regenerar el audio respetando los cambios; util para compositores que quieren control simbolico.
- Covers personalizados: usar una cancion existente como referencia y regenerarla con otra voz o estilo, aprovechando la funcionalidad de cover documentada.
- Generacion de bandas sonoras para videojuegos o audiovisuales: produccir piezas instrumentales de varios minutos en estereo a 48 kHz sin depender de servicios en la nube, integrables mediante la API HTTP local.
- Aplicaciones de karaoke o demos multilingues: generar la misma cancion en varios de los 30 idiomas soportados para pruebas de localizacion o contenido educativo.
- Investigacion en generacion musical: evaluar y comparar el modelo sobre WildSongBench y ASB con los scripts y resultados publicados en el repositorio de codigo.
- Integracion en agentes: usar la skill de agente para que un asistente genere canciones a peticion dentro de un flujo automatizado.

## Benchmarks y rendimiento

| Metrica | ACE Music V1 Flash | Referencia comparada |
|---|---|---|
| WildSongBench indice global | 83,28 | Mureka 9: 83,94 (16 s hasta primer audio) |
| WildSongBench SongBench (calidad) | 6,582 | YuE2: 6,494 |
| WildSongBench Q3O (adherencia al prompt) | 4,791 | YuE2: 4,682 |
| Artificial Analysis vocal leaderboard (ACE Music v1 alojado) | Elo 1158 (1.º, 3 dic. 2026) | No disponible para Flash local |
| Tiempo hasta primer audio | 4,4 s (RTX 5090), 10,7 s (M5 Max) | Mureka 9: 16 s |
| Duracion de generacion | Cancion de 3 min 40 s en 55 s | No disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo es de generacion de audio y no de texto.

## Requisitos de hardware

- VRAM minima: 8 GB de GPU segun la model card.
- GPU recomendadas: RTX 5090 (primera senal en 4,4 s), Apple M5 Max (10,7 s); compatible con NVIDIA, AMD, Apple silicon y Vulkan, ademas de CPU.
- Cabe en GPU de consumo: si, desde una GPU de portatil con 8 GB.
- Almacenamiento: aproximadamente 13 GB de disco para el programa y los modelos.
- Opciones de despliegue: aplicacion de escritorio (macOS, Windows, Linux), CLI `acemusic`, servicio en segundo plano con API HTTP en http://127.0.0.1:23765, instalacion via script oficial; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primera senal a 4,4 s en RTX 5090 y 10,7 s en M5 Max; cancion de 3 min 40 s generada en 55 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WildSongBench global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE Music V1 Flash | Base 2B (looped transformer) | No disponible | 83,28 | ace-music-v1-flash-community-license | Pesos en HF, codigo en GitHub |
| YuE2 | No disponible | No disponible | Inferior segun la model card (SongBench 6,494; Q3O 4,682) | No disponible | No disponible |
| Mureka 9 | No disponible | No disponible | 83,94 (16 s hasta primer audio) | No disponible | No disponible |

La model card compara explicitamente con YuE2 (referencia de WildSongBench) y con Mureka 9 (unico sistema con indice global superior), pero no aporta parametros ni contexto de esos modelos. No se dispone de comparativa con otros modelos de generacion musical de pesos abiertos.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo de generacion musical, puede reproducir estilos, voces o letras estereotipadas o sensibles.
- Riesgo de alucinacion en el sentido de letras o descripciones inconsistentes con el prompt, aunque la metrica Q3O indica buena adherencia; no hay estudios publicados sobre tasas de error.
- La longitud de contexto y la cuantizacion no estan documentadas, lo que dificulta planificar despliegues de bajo presupuesto.
- La licencia es "ace-music-v1-flash-community-license" (categoria "other"): es imprescindible revisar LICENSE antes de un uso comercial; las condiciones exactas no aparecen en la informacion proporcionada.
- Los derechos sobre las voces sintetizadas y sobre las canciones usadas como referencia en covers deben verificarse legalmente antes de publicar.
- El rendimiento depende de la GPU; los tiempos citados (4,4 s) corresponden a una RTX 5090 y no son representativos de hardware inferior.
- No hay datos sobre estabilidad en generaciones de 10 minutos ni sobre el consumo de VRAM pico durante esas generaciones.
- El modelo base Qwen3.5-2B incorpora capacidades de lenguaje, pero la model card no especifica si se conservan tras el ajuste a generacion musical.

## Enlaces

- Hugging Face: https://huggingface.co/metalteca-tech/ACE-Music-V1-Flash
- Repositorio de codigo: https://github.com/ACE-Music/ACE-Music-V1-Flash
- Hugging Face Space: https://huggingface.co/spaces/ACE-Music/ACE-Music-V1-Flash
- Web oficial: https://acemusic.ai
- Pagina del proyecto: https://acemusic.ai/acemusic-v1-flash/
- ModelScope: https://modelscope.cn/models/acemusic/ACE-Music-V1-Flash
- Discord: https://discord.gg/PeWDxrkdj7
- WildSongBench: https://huggingface.co/datasets/m-a-p/WildSongBench
- Resultados ACE Song Bench: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/RESULTS.md#ace-song-bench-asb
- Guia de instalacion: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/INSTALL.md
- Ultima release: https://github.com/ACE-Music/ACE-Music-V1-Flash/releases/latest
- Leaderboard Artificial Analysis (vocales): https://artificialanalysis.ai/music/leaderboard/vocals
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
