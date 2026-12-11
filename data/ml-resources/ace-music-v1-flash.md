# ml-resources/ACE-Music-V1-Flash

## Resumen

ACE Music V1 Flash es un modelo de generación de música a partir de texto desarrollado por ACE Music, publicado bajo el identificador `ml-resources/ACE-Music-V1-Flash`. Se trata de la edición de ACE Music v1 optimizada para inferencia local: parte de Qwen3.5 2B Base, transformado en un transformer con bucles (looped transformer), y es capaz de generar canciones completas de hasta 10 minutos en estéreo a 48 kHz, con voz cantada en 30 idiomas o en versión instrumental, a partir de una descripción textual y letras opcionales.

El modelo está pensado para ejecutarse en hardware de consumo: según el autor, arranca en Apple Silicon, NVIDIA, AMD, Vulkan o CPU, con un mínimo de 8 GB de VRAM y unos 13 GB de disco. Su propuesta diferencial es la velocidad de streaming: la primera audio llega a los 4,4 s en una RTX 5090 y a los 10,7 s en un M5 Max, y una canción de 3 min 40 s se completa en 55 s, de modo que el usuario escucha la pieza mientras se está generando.

La relevancia actual del modelo radica en que, según la model card, ocupa el primer puesto entre los modelos de pesos abiertos en WildSongBench con un índice global de 83,28, y obtiene la mejor puntuación de calidad (6,582 en SongBench) y de adherencia al prompt (4,791 en Q3O) de su categoría. Además, puede escribir la melodía y los acordes en notación ABC antes de generar el audio, lo que permite editarlos y cubrir canciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer sobre Qwen3.5 2B Base |
| Parametros totales | no disponible (modelo base de 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 30 idiomas: en, zh, ja, ko, es, pt, fr, de, ru, it, th, vi, id, sv, pl, ms, uk, ro, tl, hu, tr, da, cs, hi, nl, sr, af, bg, no, el |
| Licencia | ace-music-v1-flash-community-license (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACE Music V1 Flash se construye sobre Qwen3.5 2B Base, un modelo de lenguaje de 2.000 millones de parámetros, que el autor modifica para convertirlo en un looped transformer. Esta arquitectura repite el mismo bloque de capas varias veces, lo que permite aumentar la profundidad efectiva del cómputo sin incrementar proporcionalmente el número de parámetros. El resultado es un modelo de generación de audio condicionado por texto que produce directamente audio estéreo a 48 kHz.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí se indica que el modelo puede generar primero una representación simbólica en notación ABC (melodía y acordes) antes de sintetizar el audio, lo que constituye una innovación destacable en el control y la editabilidad del resultado. La generación es en streaming, con una latencia de primera audio muy baja, y el repositorio de pesos ocupa 23,3 GB.

## Capacidades

- Generación de canciones completas de hasta 10 minutos en estéreo a 48 kHz a partir de una descripción textual.
- Voz cantada en 30 idiomas o generación puramente instrumental.
- Aceptación de letras opcionales proporcionadas por el usuario junto con la descripción.
- Generación de partitura simbólica en notación ABC (melodía y acordes) antes del audio, editable por el usuario.
- Capacidad de seguir modificaciones sobre esa partitura simbólica.
- Función de cover: puede versionar una canción existente que se le proporcione.
- Generación en streaming: el audio se reproduce mientras se escribe.
- Interfaz múltiple a través del programa `acemusic`: aplicación de escritorio, página web, línea de comandos, servicio en segundo plano con API HTTP y skill para agentes.
- 200 ejemplos integrados listos para usar.

## Casos de uso

- Producción musical rápida en local: un compositor puede describir la canción deseada y obtener una maqueta completa de hasta 10 minutos en menos de un minuto en una GPU de consumo, lo que acelera la iteración creativa.
- Generación de bandas sonoras para vídeo y juegos: el modelo produce audio estéreo a 48 kHz con control sobre el estilo y la duración, adecuado para prototipos de música de fondo adaptada a una escena concreta.
- Edición simbólica de melodía y armonía: al escribir primero la partitura en notación ABC, el usuario puede corregir acordes o melodías y regenerar el audio, lo que resulta útil en arreglos musicales asistidos.
- Creación de covers: la función de cover permite versionar una canción existente con un estilo descrito, útil para demos y experimentación.
- Localización multilingüe de canciones: con 30 idiomas soportados, se puede generar la misma pieza cantada en distintos idiomas para mercados internacionales.
- Integración en flujos de agentes: la skill para agentes y la API HTTP permiten que un sistema automatizado solicite canciones bajo demanda, por ejemplo para generar contenido personalizado en una aplicación.
- Despliegue en hardware modesto: con 8 GB de VRAM mínimos y soporte para CPU, Vulkan, AMD y Apple Silicon, es viable en portátiles y estaciones sin GPU dedicada de gama alta.

## Benchmarks y rendimiento

| Benchmark | Métrica | ACE Music V1 Flash | Referencia comparable |
|---|---|---|---|
| WildSongBench (índice global) | Índice global | 83,28 | Mureka 9: 83,94 (no abierto) |
| WildSongBench | SongBench (calidad) | 6,582 | YuE2: 6,494 |
| WildSongBench | Q3O (adherencia al prompt) | 4,791 | YuE2: 4,682 |
| Artificial Analysis (voz) | Elo | 1158 (versión alojada ACE Music v1) | no disponible |
| Latencia | Primera audio | 4,4 s (RTX 5090) / 10,7 s (M5 Max) | no disponible |
| Latencia | Canción de 3 min 40 s | 55 s | no disponible |

## Requisitos de hardware

- VRAM mínima estimada: 8 GB de GPU, según el autor.
- Disco: aproximadamente 13 GB para el programa y los modelos.
- GPU compatibles: NVIDIA, AMD, Apple Silicon, Vulkan y CPU.
- Cabe en GPU de consumo: sí, desde una portátil con 8 GB de VRAM; se han publicado cifras en RTX 5090 y Apple M5 Max.
- Opciones de despliegue: aplicación de escritorio (macOS, Windows, Linux), página web local en `http://127.0.0.1:23765`, línea de comandos `acemusic`, servicio en segundo plano con API HTTP y skill para agentes. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primera audio en 4,4 s (RTX 5090) y 10,7 s (M5 Max); canción de 3 min 40 s completada en 55 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WildSongBench (índice) | SongBench | Q3O | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| ACE Music V1 Flash | 2B (base) | no disponible | 83,28 | 6,582 | 4,791 | community license | Pesos abiertos en HF |
| YuE2 | no disponible | no disponible | no disponible | 6,494 | 4,682 | no disponible | no disponible |
| Mureka 9 | no disponible | no disponible | 83,94 | no disponible | no disponible | propietaria | Solo servicio alojado |

## Limitaciones y advertencias

- La licencia `ace-music-v1-flash-community-license` es de tipo "other"; deben revisarse sus términos antes de cualquier uso comercial, ya que puede imponer restricciones.
- No se detallan en la información disponible los sesgos conocidos del modelo ni su comportamiento en dominios musicales concretos.
- Riesgo de alucinación y de resultados inconsistentes en descripciones ambiguas o letras mal formadas; no se documenta una evaluación específica de robustez.
- Los benchmarks de calidad y adherencia provienen del propio autor y de WildSongBench, el benchmark del paper de YuE2; conviene contrastarlos con evaluaciones independientes.
- El rendimiento en idiomas distintos del inglés no está cuantificado en la model card, pese a declarar 30 idiomas.
- La longitud de contexto no está especificada, lo que limita la planificación de prompts largos o letras extensas.
- Requiere instalar el programa `acemusic` del repositorio de código; los pesos por sí solos no bastan para la inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/ml-resources/ACE-Music-V1-Flash
- Repositorio de código: https://github.com/ACE-Music/ACE-Music-V1-Flash
- Space de demostración: https://huggingface.co/spaces/ACE-Music/ACE-Music-V1-Flash
- Sitio del proyecto: https://acemusic.ai
- Página del proyecto Flash: https://acemusic.ai/acemusic-v1-flash/
- ModelScope: https://modelscope.cn/models/acemusic/ACE-Music-V1-Flash
- Discord: https://discord.gg/PeWDxrkdj7
- WildSongBench: https://huggingface.co/datasets/m-a-p/WildSongBench
- Resultados ASB: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/RESULTS.md#ace-song-bench-asb
- Guía de instalación: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/INSTALL.md
- Leaderboard de Artificial Analysis (voz): https://artificialanalysis.ai/music/leaderboard/vocals
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
