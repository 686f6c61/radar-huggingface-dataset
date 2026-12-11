# ACE-Music/ACE-Music-V1-Flash

## Resumen

ACE Music V1 Flash es un modelo de generacion de musica a partir de texto desarrollado por ACE-Music, una edicion de su modelo ACE Music v1 optimizada especificamente para inferencia local. El modelo parte de Qwen3.5 2B (Qwen/Qwen3.5-2B-Base), que ha sido modificado para convertirse en un transformer con bucles (looped transformer), una arquitectura que reutiliza bloques de atencion de forma iterativa para aumentar la capacidad efectiva sin incrementar el numero de parametros. El repositorio ocupa 23,3 GB y contiene los pesos en formato safetensors.

El modelo genera canciones completas de hasta 10 minutos en estereo a 48 kHz, con voz cantada o instrumentales, a partir de una descripcion textual y letras opcionales. Segun la model card, es el modelo de pesos abiertos con mayor indice global en WildSongBench (83,28) y el que produce el primer audio mas rapido, con 4,4 segundos en una RTX 5090 y 10,7 segundos en un M5 Max. Una cancion de 3 minutos y 40 segundos se completa en 55 segundos en la GPU citada.

La relevancia actual del modelo reside en que combina calidad de generacion musical de nivel estado del arte entre modelos abiertos con requisitos de hardware moderados (desde 8 GB de VRAM y unos 13 GB de disco), ademas de capacidades de edicion de partitura en notacion ABC y cobertura de 30 idiomas para las letras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) sobre Qwen3.5 2B |
| Parametros totales | 2B (heredados del modelo base Qwen3.5-2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 30 idiomas: en, zh, ja, ko, es, pt, fr, de, ru, it, th, vi, id, sv, pl, ms, uk, ro, tl, hu, tr, da, cs, hi, nl, sr, af, bg, no, el |
| Licencia | ace-music-v1-flash-community-license (licencia propia, categoria "other") |
| Formato de pesos | safetensors |
| Tamano del repositorio | 23,3 GB |
| Frecuencia de muestreo de audio | 48 kHz estereo |
| Duracion maxima de generacion | Hasta 10 minutos por cancion |

## Arquitectura y entrenamiento

ACE Music V1 Flash se construye sobre Qwen3.5 2B, un modelo de lenguaje de 2.000 millones de parametros, que el equipo de ACE-Music ha transformado en un looped transformer. En esta arquitectura, los bloques de atencion se aplican de forma iterativa (en bucle) sobre la misma representacion, lo que incrementa la profundidad efectiva de computo sin anadir parametros nuevos. El modelo resultante se encarga de la generacion de audio musical condicionada por texto y letras, incluyendo la sintesis de voz cantada en 30 idiomas.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco especifica el esquema exacto de decodificacion de audio ni el vocoder o decodificador utilizado para convertir las representaciones internas en audio estereo a 48 kHz. La innovacion tecnica destacable, segun el propio autor, es el uso del bucle ("Loop Is All You Need for SOTA Music Generation") como mecanismo para alcanzar calidad estado del arte con un modelo de solo 2B parametros.

## Capacidades

- Generacion de canciones completas de hasta 10 minutos en estereo a 48 kHz a partir de una descripcion textual.
- Generacion de voz cantada en 30 idiomas o modo instrumental.
- Aceptacion de letras opcionales como entrada adicional al prompt descriptivo.
- Generacion y edicion de partitura en notacion ABC (melodia y acordes) antes de la sintesis de audio, permitiendo al usuario modificar la composicion.
- Capacidad de "cover": generar una version de una cancion proporcionada por el usuario.
- Inferencia en streaming: el audio se reproduce mientras se genera.
- Ejecucion local en Apple Silicon, NVIDIA, AMD, Vulkan y CPU, con soporte desde GPU de 8 GB.
- Interfaz multiple: aplicacion de escritorio, pagina web local, linea de comandos, servicio en segundo plano con API HTTP y skill para agentes.
- 200 ejemplos integrados para generacion rapida.

## Casos de uso

- Produccion musical asistida: un compositor puede describir el estilo, la instrumentacion y el estado de animo deseados, generar una maqueta completa de hasta 10 minutos y editar la partitura en notacion ABC para ajustar melodia y armonia antes de la sintesis final.
- Creacion de bandas sonoras para video: el modelo genera pistas instrumentales en estereo a 48 kHz adecuadas para montaje, con la ventaja de que la generacion es mas rapida que la reproduccion (hasta 8 veces en una RTX 5090), lo que permite iterar rapidamente sobre distintas versiones.
- Localizacion de canciones multilingues: con soporte para 30 idiomas, un mismo tema puede adaptarse a letras en espanol, japones, arabe o hindi manteniendo la melodia, util para sellos discograficos y creadores de contenido internacional.
- Prototipado rapido en estudios pequenos: al ejecutarse en GPU de consumo desde 8 GB de VRAM y ocupar unos 13 GB de disco, un estudio domestico puede generar maquetas sin depender de servicios en la nube ni de costes por llamada.
- Docencia y experimentacion musical: la salida en notacion ABC y la posibilidad de editar la partitura permiten usar el modelo como herramienta pedagogica para explorar relaciones entre descripcion textual, armonia y melodia.
- Integracion en pipelines automatizados: la API HTTP y el modo servicio en segundo plano permiten conectar el modelo a flujos de generacion de contenido, como la creacion automatica de jingles o musica de fondo para videos de forma programatica.
- Generacion de covers y variaciones: la capacidad de tomar una cancion existente y producir una nueva version facilita la creacion de arreglos alternativos o adaptaciones de estilo.

## Benchmarks y rendimiento

| Benchmark / metrica | ACE Music V1 Flash | Referencia comparada |
|---|---|---|
| WildSongBench indice global | 83,28 | Mureka 9: 83,94 (unico superior, hosted) |
| WildSongBench SongBench (calidad) | 6,582 | YuE2: 6,494 |
| WildSongBench Q3O (adherencia al prompt) | 4,791 | YuE2: 4,682 |
| Tiempo hasta primer audio (RTX 5090) | 4,4 s | No disponible para comparativas |
| Tiempo hasta primer audio (M5 Max) | 10,7 s | No disponible para comparativas |
| Duracion de cancion de 3 min 40 s | 55 s (RTX 5090) | No disponible para comparativas |
| Velocidad relativa de generacion | 8x en RTX 5090; 1,2x en Radeon de 16 GB | No disponible para comparativas |
| Artificial Analysis vocal leaderboard | ACE Music v1 (hosted): Elo 1158, primero (3 dic 2026) | No disponible para comparativas |

Los datos de WildSongBench y Q3O provienen de la model card y de las tablas del paper de YuE2. El liderato en el ranking de voces de Artificial Analysis corresponde a la version hosted de ACE Music v1, no necesariamente a la edicion Flash.

## Requisitos de hardware

- VRAM estimada: desde 8 GB de GPU para la configuracion minima soportada; el instalador selecciona automaticamente la configuracion segun la GPU detectada.
- Disco: aproximadamente 13 GB necesarios para el programa y los modelos.
- GPU compatibles: NVIDIA (RTX 5090 medida con 4,4 s hasta primer audio), AMD (Radeon de 16 GB medida con generacion 1,2 veces mas rapida que la reproduccion), Apple Silicon (M5 Max con 10,7 s hasta primer audio), Vulkan y CPU.
- Cabe en GPU de consumo: si, desde 8 GB de VRAM.
- Opciones de despliegue: aplicacion de escritorio (macOS, Windows, Linux), pagina web local en http://127.0.0.1:23765, linea de comandos `acemusic`, servicio en segundo plano con API HTTP y skill para agentes. No se mencionan integraciones con vLLM, llama.cpp ni TGI.
- Latencia y throughput: primer audio en 4,4 s (RTX 5090) y 10,7 s (M5 Max); cancion de 3 min 40 s completada en 55 s; generacion entre 8x y 1,2x mas rapida que la reproduccion segun el hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (SongBench) | Adherencia (Q3O) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ACE Music V1 Flash | 2B | No disponible | 6,582 | 4,791 | ace-music-v1-flash-community-license | Pesos abiertos en HF + app local |
| YuE2 | No disponible | No disponible | 6,494 | 4,682 | No disponible | Pesos abiertos (referencia del paper) |
| Mureka 9 | No disponible | No disponible | No disponible (indice global 83,94) | No disponible | No disponible | Solo hosted |

La model card compara principalmente con YuE2 y Mureka 9. No se dispone de datos de parametros, contexto ni licencia de los competidores en la informacion proporcionada. El indice global de WildSongBench situa a Flash por delante de todos los modelos de pesos abiertos evaluados y solo por detras de Mureka 9, que es un servicio hosted con 16 s hasta el primer audio.

## Limitaciones y advertencias

- La licencia es propia (ace-music-v1-flash-community-license) y no es una licencia open source estandar; es necesario revisar el archivo LICENSE del repositorio para conocer las restricciones exactas de uso comercial.
- No se detallan sesgos conocidos ni la composicion del dataset de entrenamiento, por lo que no es posible evaluar sesgos culturales o de representacion musical.
- Riesgo de alucinacion en el sentido de generar audio que no se ajuste fielmente al prompt o a las letras proporcionadas, aunque los benchmarks de adherencia (Q3O 4,791) indican un buen comportamiento relativo.
- La longitud de contexto no esta publicada, lo que dificulta planificar prompts o letras de gran extension.
- No se especifican los tipos de cuantizacion soportados ni el impacto de cada una en la calidad del audio.
- La calidad y velocidad se han medido en hardware concreto (RTX 5090, M5 Max, Radeon de 16 GB); en equipos inferiores el rendimiento puede no superar la velocidad de reproduccion.
- El liderato en el ranking de voces de Artificial Analysis corresponde a la version hosted de ACE Music v1, no a la edicion Flash, por lo que no debe atribuirse directamente a estos pesos.
- No hay informacion sobre el vocoder o decodificador de audio, lo que limita el analisis tecnico de la cadena de sintesis.

## Enlaces

- Hugging Face: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Repositorio de codigo: https://github.com/ACE-Music/ACE-Music-V1-Flash
- Pagina del proyecto: https://acemusic.ai/acemusic-v1-flash/
- Sitio principal: https://acemusic.ai
- ModelScope: https://modelscope.cn/models/acemusic/ACE-Music-V1-Flash
- Discord: https://discord.gg/PeWDxrkdj7
- Leaderboard de voces de Artificial Analysis: https://artificialanalysis.ai/music/leaderboard/vocals
- Dataset WildSongBench: https://huggingface.co/datasets/m-a-p/WildSongBench
- Resultados ASB: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/RESULTS.md#ace-song-bench-asb
- Guia de instalacion: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/INSTALL.md
- Ultima release: https://github.com/ACE-Music/ACE-Music-V1-Flash/releases/latest
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
