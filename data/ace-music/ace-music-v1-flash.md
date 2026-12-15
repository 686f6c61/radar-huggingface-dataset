# ACE-Music/ACE-Music-V1-Flash

## Resumen

ACE Music V1 Flash es un modelo de generacion de musica texto-a-audio desarrollado por ACE-Music, disenado especificamente para inferencia local. Se construye sobre Qwen3.5 2B Base, modificado como un transformer con bucles (looped transformer), y es capaz de generar canciones completas de hasta 10 minutos en estereo a 48 kHz, con voz cantada en 30 idiomas o instrumental, a partir de una descripcion textual y letras opcionales.

El modelo destaca por su velocidad y eficiencia: genera el primer audio en 4,4 segundos en una RTX 5090 y completa una cancion de 3 minutos 40 segundos en 55 segundos, funcionando en hardware de consumo desde 8 GB de VRAM. Segun la model card, ACE Music v1 lidera el ranking de vocales de Artificial Analysis (Elo 1158) y Flash obtiene los mejores resultados entre modelos de pesos abiertos en WildSongBench (indice global 83,28) y ASB.

La relevancia actual radica en que ofrece generacion musical de alta calidad en local, con control editable de melodia y acordes en notacion ABC, y multiples interfaces de uso (aplicacion de escritorio, web, CLI, API HTTP y skill para agentes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (basado en Qwen3.5 2B Base) |
| Parametros totales | 2B (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 30 idiomas: en, zh, ja, ko, es, pt, fr, de, ru, it, th, vi, id, sv, pl, ms, uk, ro, tl, hu, tr, da, cs, hi, nl, sr, af, bg, no, el |
| Licencia | ace-music-v1-flash-community-license (other) |
| Formato de pesos | safetensors |
| Tamano del repo | 26,5 GB |
| Pipeline | text-to-audio |
| Duracion maxima de audio | Hasta 10 minutos, 48 kHz estereo |

## Arquitectura y entrenamiento

ACE Music V1 Flash parte de Qwen3.5 2B Base y lo transforma en un looped transformer, una arquitectura en la que el modelo aplica iterativamente sus capas para generar audio de forma progresiva. Esta aproximacion permite la generacion en streaming, de modo que el audio se reproduce mientras se esta escribiendo. El modelo genera audio texto-a-audio con soporte para voz cantada e instrumental, y puede producir primero la partitura en notacion ABC (melodia y acordes) antes de sintetizar el audio, lo que permite al usuario editar el resultado.

No se han proporcionado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona que el modelo es la edicion de ACE Music v1 entrenada especificamente para inferencia local, combinando velocidad con calidad de cancion y adherencia al prompt.

## Capacidades

- Generacion de canciones completas de hasta 10 minutos en estereo a 48 kHz a partir de una descripcion textual y letras opcionales.
- Voz cantada en 30 idiomas o generacion instrumental.
- Generacion en streaming: el audio se reproduce mientras se genera.
- Escritura previa de melodia y acordes en notacion ABC, editable por el usuario.
- Capacidad de versionar o hacer cover de una cancion proporcionada.
- Control de adherencia al prompt (alta puntuacion en Q3O).
- Multiples interfaces: aplicacion de escritorio, pagina web local, linea de comandos, servicio en segundo plano con API HTTP y skill para agentes.
- 200 ejemplos integrados para generacion rapida.

## Casos de uso

- **Creacion musical en local para artistas y productores**: el modelo permite generar canciones completas desde una descripcion y letras, con la posibilidad de editar la partitura en notacion ABC antes de sintetizar, lo que facilita iterar sobre melodia y armonia sin depender de servicios en la nube.
- **Prototipado rapido de bandas sonoras**: gracias a la generacion en streaming (primer audio en 4,4 s en RTX 5090), se pueden evaluar ideas musicales de forma casi inmediata, completando una cancion de 3 min 40 s en 55 s.
- **Generacion de musica multilingue**: el soporte de 30 idiomas permite crear canciones cantadas en espanol, ingles, japones, coreano, etc., util para contenido localizado o proyectos internacionales.
- **Integracion en pipelines automatizados**: la API HTTP y la CLI permiten incorporar la generacion musical en flujos de produccion de contenido, como la creacion automatica de fondos musicales para videos o podcasts.
- **Uso como skill para agentes**: el modelo puede integrarse como habilidad de un agente que genere musica bajo demanda a partir de instrucciones en lenguaje natural, por ejemplo en asistentes creativos.
- **Generacion de covers y versiones**: la capacidad de cubrir una cancion existente permite crear versiones alternativas con otro estilo o instrumentacion, util en produccion musical y experimentacion.
- **Educacion musical**: la salida en notacion ABC y la posibilidad de editar la partitura facilitan el uso como herramienta didactica para explorar armonia y melodia.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| WildSongBench (indice global) | 83,28 | Mejor entre modelos de pesos abiertos; solo Mureka 9 (83,94) supera, con 16 s de inicio |
| WildSongBench SongBench (calidad) | 6,582 | Mejor entre modelos de pesos abiertos; YuE2 segundo con 6,494 |
| WildSongBench Q3O (adherencia al prompt) | 4,791 | Mejor entre modelos de pesos abiertos; YuE2 segundo con 4,682 |
| Artificial Analysis vocal leaderboard | Elo 1158 | ACE Music v1 (alojado) primero, a 3 de diciembre de 2026 |
| Tiempo hasta primer audio | 4,4 s (RTX 5090) / 10,7 s (M5 Max) | Generacion en streaming |
| Tiempo de finalizacion | 55 s para cancion de 3 min 40 s | RTX 5090 |

## Requisitos de hardware

- **VRAM estimada**: desde 8 GB de GPU para inferencia (segun la model card, "down to an 8 GB laptop GPU").
- **GPU recomendadas**: NVIDIA (RTX 5090 mencionada para 4,4 s de primer audio), Apple silicon (M5 Max con 10,7 s), AMD, Vulkan o CPU.
- **Consumer GPU**: si, cabe en GPU de portatil con 8 GB.
- **Opciones de despliegue**: aplicacion de escritorio (macOS, Windows, Linux), CLI `acemusic`, servicio en segundo plano con API HTTP en http://127.0.0.1:23765, skill para agentes. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Almacenamiento**: aproximadamente 13 GB de disco.
- **Latencia y throughput**: primer audio en 4,4 s (RTX 5090) y 10,7 s (M5 Max); cancion de 3 min 40 s completada en 55 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WildSongBench (indice) | SongBench | Q3O | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| ACE Music V1 Flash | 2B (base Qwen3.5) | No disponible | 83,28 | 6,582 | 4,791 | ace-music-v1-flash-community-license | Pesos abiertos en HF |
| YuE2 | No disponible | No disponible | No disponible | 6,494 | 4,682 | No disponible | No disponible |
| Mureka 9 | No disponible | No disponible | 83,94 | No disponible | No disponible | No disponible | No disponible (16 s de inicio) |

Segun la model card, Flash es el modelo de pesos abiertos con mejor indice global en WildSongBench, mejor SongBench y mejor Q3O; solo Mureka 9 lo supera en indice global, pero con mayor tiempo de inicio (16 s frente a 4,4 s).

## Limitaciones y advertencias

- La licencia es `ace-music-v1-flash-community-license` (categoria "other"); no se detallan en la informacion proporcionada las restricciones concretas para uso comercial, por lo que debe revisarse el archivo LICENSE antes de usarlo en produccion.
- No se han publicado datos sobre sesgos del modelo, riesgo de alucinacion en la generacion musical ni limitaciones especificas de contexto o idioma mas alla de los 30 idiomas listados.
- La longitud de contexto y los tipos de cuantizacion no estan disponibles en la informacion proporcionada.
- El modelo requiere aproximadamente 13 GB de disco y al menos 8 GB de VRAM; en hardware inferior puede no ser viable.
- La generacion de audio de hasta 10 minutos implica requisitos de memoria y tiempo que pueden variar segun el hardware.
- La informacion sobre benchmarks proviene de la model card del autor; no se han verificado de forma independiente en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Repositorio de codigo: https://github.com/ACE-Music/ACE-Music-V1-Flash
- Space de demostracion: https://huggingface.co/spaces/ACE-Music/ACE-Music-V1-Flash
- Sitio web: https://acemusic.ai
- Pagina del proyecto: https://acemusic.ai/acemusic-v1-flash/
- ModelScope: https://modelscope.cn/models/acemusic/ACE-Music-V1-Flash
- Discord: https://discord.gg/PeWDxrkdj7
- WildSongBench: https://huggingface.co/datasets/m-a-p/WildSongBench
- Resultados ASB: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/RESULTS.md#ace-song-bench-asb
- Guia de instalacion: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/INSTALL.md
- Leaderboard de vocales de Artificial Analysis: https://artificialanalysis.ai/music/leaderboard/vocals
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
