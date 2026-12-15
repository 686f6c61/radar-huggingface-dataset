# mohamed40/ACE-Music-V1-Flash

## Resumen

ACE Music V1 Flash es un modelo de generación de música y canciones a partir de texto, desarrollado por el equipo ACE Music (repositorio publicado bajo el usuario `mohamed40` en Hugging Face). Se trata de una variante de la familia ACE Music v1 entrenada específicamente para inferencia local, y su propuesta técnica central es la conversión de un modelo de lenguaje Qwen3.5 2B Base en un **looped transformer**, una arquitectura en la que el mismo bloque se aplica repetidamente para generar audio de forma eficiente y en streaming.

El modelo resuelve el problema de generar canciones completas (hasta 10 minutos de audio estéreo a 48 kHz, con voz cantada o instrumental) a partir de una descripción textual y, opcionalmente, una letra. Su relevancia actual radica en que combina calidad competitiva con tiempos de generación más rápidos que la reproducción del propio audio: según la model card, el primer audio llega en 4,4 s en una RTX 5090 y una canción de 3 min 40 s se completa en 55 s, con soporte desde GPU de 8 GB de VRAM.

El modelo se distribuye con pesos en formato safetensors (tamaño del repositorio: 26,5 GB) y una licencia comunitaria propia (`ace-music-v1-flash-community-license`). Soporta 30 idiomas para la letra cantada y se integra en una aplicación de escritorio, CLI, servicio HTTP y skill de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer derivado de Qwen3.5 2B Base |
| Parametros totales | no disponible (modelo base de 2B; el repositorio ocupa 26,5 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el instalador selecciona la configuración según la GPU) |
| Idiomas soportados | 30: en, zh, ja, ko, es, pt, fr, de, ru, it, th, vi, id, sv, pl, ms, uk, ro, tl, hu, tr, da, cs, hi, nl, sr, af, bg, no, el |
| Licencia | ace-music-v1-flash-community-license (licencia "other" con enlace a LICENSE) |
| Formato de pesos | safetensors |
| Pipeline | text-to-audio (text-to-music, song-generation) |
| Frecuencia de salida | 48 kHz estéreo |
| Duracion maxima | hasta 10 minutos |
| Modelo base | Qwen/Qwen3.5-2B-Base |
| Libreria | ace-music |

## Arquitectura y entrenamiento

ACE Music V1 Flash parte de Qwen3.5 2B Base, un modelo de lenguaje transformer, y lo modifica en un **looped transformer**: en lugar de apilar capas distintas, el mismo bloque se ejecuta en bucle, lo que permite reutilizar parámetros y reducir el coste computacional por paso de generación. Esta arquitectura es la que habilita la generación en streaming de audio de larga duración (hasta 10 minutos) con latencia baja.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. Sí indica que el modelo puede escribir primero la melodía y los acordes en notación ABC, seguir las ediciones del usuario sobre esa partitura y realizar *covers* de canciones proporcionadas. El modelo se entrenó como edición específica de ACE Music v1 para inferencia local, y la familia ACE Music v1 figura en primer puesto del leaderboard de voces de Artificial Analysis con Elo 1158 (según la captura citada en la model card, fechada el 3 de diciembre de 2026).

## Capacidades

- Generación de canciones completas a partir de una descripción textual y, opcionalmente, una letra.
- Audio estéreo a 48 kHz con duración de hasta 10 minutos.
- Voz cantada en 30 idiomas o modo instrumental.
- Generación en streaming: el audio se reproduce mientras se genera.
- Escritura de melodía y acordes en notación ABC, editable por el usuario, y capacidad de seguir esas modificaciones.
- *Cover* de canciones existentes proporcionadas por el usuario.
- Integración como aplicación de escritorio, página web, línea de comandos, servicio en segundo plano con API HTTP y skill de agente.
- 200 ejemplos integrados para arrancar la generación.

## Casos de uso

- **Creación musical rápida para prototipado**: un desarrollador puede generar una canción de 3 minutos a partir de un prompt y una letra en menos de un minuto en una RTX 5090, lo que permite iterar sobre ideas musicales sin salir del equipo local.
- **Producción de bandas sonoras para vídeo y juegos**: el modelo genera hasta 10 minutos de audio estéreo a 48 kHz, adecuado para pistas de fondo o temas completos en pipelines de contenido audiovisual.
- **Generación de jingles y música publicitaria multilingüe**: con soporte para 30 idiomas, se pueden crear versiones cantadas de un mismo tema en distintos mercados cambiando la letra y el idioma del prompt.
- **Integración en servicios backend mediante API HTTP**: el modo servicio en segundo plano expone un endpoint local (http://127.0.0.1:23765) que permite a otras aplicaciones solicitar canciones bajo demanda.
- **Edición musical asistida por partitura**: al escribir melodía y acordes en notación ABC, el usuario puede modificar la partitura y regenerar la canción respetando los cambios, lo que sirve para composición asistida.
- **Covers personalizados**: el modelo puede tomar una canción existente y producir una versión cover, útil para demos, versiones alternativas o adaptaciones.
- **Automatización con agentes**: la skill de agente permite que un sistema automatizado solicite canciones como parte de un flujo mayor (por ejemplo, generar una sintonía para un boletín o un podcast).
- **Ejecución en portátiles y equipos sin GPU dedicada**: con soporte para Apple silicon, NVIDIA, AMD, Vulkan y CPU, y requisitos desde 8 GB de VRAM, es viable en estaciones de trabajo modestas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Comparativa |
|---|---|---|
| WildSongBench (índice global) | 83,28 | Mejor entre modelos open-weight; solo Mureka 9 (83,94) queda por encima, con 16 s hasta el primer audio |
| WildSongBench (SongBench, calidad) | 6,582 | Por delante de YuE2 (6,494) |
| WildSongBench (Q3O, adherencia al prompt) | 4,791 | Por delante de YuE2 (4,682) |
| Artificial Analysis (leaderboard de voces) | Elo 1158 (ACE Music v1 alojado) | Primer puesto según la model card |

Datos de latencia y throughput declarados en la model card:

| Metrica | Valor |
|---|---|
| Tiempo hasta el primer audio (RTX 5090) | 4,4 s |
| Tiempo hasta el primer audio (Apple M5 Max) | 10,7 s |
| Tiempo total para una canción de 3 min 40 s | 55 s |

## Requisitos de hardware

- **VRAM mínima**: desde 8 GB de GPU, según el instalador oficial.
- **Espacio en disco**: aproximadamente 13 GB para el programa y los modelos.
- **GPU recomendadas**: RTX 5090 (referencia de rendimiento en la model card), Apple silicon (M5 Max como referencia), NVIDIA, AMD, Vulkan y CPU.
- **Cabe en GPU de consumo**: sí, desde GPU de portátil con 8 GB de VRAM.
- **Opciones de despliegue**: aplicación de escritorio (macOS, Windows, Linux), instalación por terminal (`install.sh` / `install.ps1`), CLI (`acemusic run`), servicio en segundo plano con API HTTP en el puerto 23765 y skill de agente.
- **Latencia y throughput**: primer audio en 4,4 s (RTX 5090) y 10,7 s (M5 Max); canción de 3 min 40 s completada en 55 s.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento WildSongBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ACE Music V1 Flash | Looped transformer (base Qwen3.5 2B) | no disponible (base 2B) | no disponible | Índice 83,28; SongBench 6,582; Q3O 4,791 | ace-music-v1-flash-community-license | Pesos en Hugging Face; app y CLI en GitHub |
| YuE2 | no disponible | no disponible | no disponible | SongBench 6,494; Q3O 4,682 | no disponible | no disponible |
| Mureka 9 | no disponible | no disponible | no disponible | Índice 83,94; 16 s hasta el primer audio | no disponible | no disponible |

Los datos de YuE2 y Mureka 9 provienen únicamente de las comparativas citadas en la model card de ACE Music V1 Flash; no se dispone de sus fichas técnicas completas en la información proporcionada.

## Limitaciones y advertencias

- **Licencia comunitaria**: la licencia `ace-music-v1-flash-community-license` es de tipo "other" con un archivo LICENSE propio; es necesario revisar sus términos antes de cualquier uso comercial.
- **Datos de entrenamiento no publicados**: no se especifican el número de tokens, la composición del dataset ni el uso de RLHF/DPO, lo que dificulta evaluar sesgos y procedencia de los datos.
- **Sesgos**: no se documentan sesgos conocidos en la información disponible; al ser un modelo de generación musical entrenado sobre datos no descritos, pueden aparecer sesgos culturales y lingüísticos en la voz y el estilo.
- **Alucinación y adherencia**: aunque la adherencia al prompt es alta según Q3O (4,791), no hay garantía de que el resultado respete todos los detalles de descripciones muy específicas.
- **Idiomas**: se declaran 30 idiomas, pero no se aportan métricas por idioma; la calidad puede variar entre ellos.
- **Dependencia del ecosistema `acemusic`**: los pesos se distribuyen en safetensors, pero la ejecución depende del programa oficial del repositorio de código; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- **Contexto**: no se especifica la longitud de contexto del modelo base modificado, lo que limita planificar prompts muy largos.
- **Repositorio recién creado**: el modelo figura con 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es todavía inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/mohamed40/ACE-Music-V1-Flash
- Repositorio de código: https://github.com/ACE-Music/ACE-Music-V1-Flash
- Hugging Face Space (demo): https://huggingface.co/spaces/ACE-Music/ACE-Music-V1-Flash
- Página del proyecto: https://acemusic.ai/acemusic-v1-flash/
- Sitio oficial: https://acemusic.ai
- ModelScope: https://modelscope.cn/models/acemusic/ACE-Music-V1-Flash
- Discord: https://discord.gg/PeWDxrkdj7
- Guía de instalación: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/INSTALL.md
- Resultados (RESULTS.md): https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/RESULTS.md
- Dataset WildSongBench: https://huggingface.co/datasets/m-a-p/WildSongBench
- Leaderboard de voces de Artificial Analysis: https://artificialanalysis.ai/music/leaderboard/vocals
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Última release (instaladores): https://github.com/ACE-Music/ACE-Music-V1-Flash/releases/latest
