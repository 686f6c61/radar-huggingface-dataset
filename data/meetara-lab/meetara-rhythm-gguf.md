# meetara-lab/meetara-rhythm-gguf

## Resumen

meeTARA Rhythm GGUF es un paquete de pesos derivados y cuantizados en formato GGUF del modelo ACE Music v1 Flash, un sistema de generacion de musica y canciones a partir de texto (pipeline text-to-audio). Lo publica meetara-lab como empaquetado autocontenido para el runtime audio.cpp, sin fine-tuning ni entrenamiento adicional: incluye el modelo de lenguaje, el estado de bucle (loop state), los codificadores de texto, el transformer de difusion y el decodificador de forma de onda, todo empaquetado o cuantizado para inferencia nativa en GGUF.

El modelo resuelve la generacion de audio musical completo (instrumental o con letra y voz) a partir de una descripcion textual y, opcionalmente, una letra estructurada. Su relevancia practica esta en que permite ejecutar localmente un sistema de generacion musical de tipo SOTA en CPU o GPU mediante audio.cpp, con tres niveles de cuantizacion (F16, Q8_0 y Q4_0) que van de 9,59 GB a 4,66 GB de descarga, y con soporte declarado para 30 idiomas.

La arquitectura subyacente se describe en la documentacion del proyecto como "looped transformer" (el titulo de la publicacion es "Loop Is All You Need for SOTA Music Generation"), combinada con un LM, codificadores de texto, un transformer de difusion y un decodificador de waveform. El numero de parametros y la longitud de contexto no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer, con LM, loop state, codificadores de texto, transformer de difusion y decodificador de waveform (empaquetado conjunto para audio.cpp) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_0 |
| Idiomas soportados | 30: en, zh, ja, ko, es, pt, fr, de, ru, it, th, vi, id, sv, pl, ms, uk, ro, tl, hu, tr, da, cs, hi, nl, sr, af, bg, no, el |
| Licencia | ace-music-v1-flash-community-license (licencia "other" de ACE Music) |
| Formato de pesos | GGUF |
| Tamano de ficheros | F16: 9,59 GB; Q8_0: 6,45 GB; Q4_0: 4,66 GB |
| Tamano del repositorio | 22,2 GB |
| Modelo base | ACE-Music/ACE-Music-V1-Flash (commit 24af681c6be59f85cca8213a898de2e0b854ea04) |
| Pipeline | text-to-audio |

## Arquitectura y entrenamiento

El paquete es una conversion de pesos derivados, no un modelo entrenado por meetara-lab: la model card indica explicitamente "no fine-tuning or training". Los pesos provienen de ACE Music v1 Flash y se empaquetaron y cuantizaron para inferencia GGUF nativa mediante el runtime audio.cpp (repositorio 0xShug0/audio.cpp). El conjunto empaquetado incluye cinco componentes: modelo de lenguaje, estado de bucle, codificadores de texto, transformer de difusion y decodificador de waveform.

La innovacion tecnica destacada por la documentacion upstream es el uso de un looped transformer como nucleo de la generacion musical. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, ya que la informacion proporcionada no los incluye. Tampoco se detalla el mecanismo de difusion ni la arquitectura exacta del decodificador de waveform.

## Capacidades

- Generacion de musica instrumental a partir de una descripcion textual (text-to-music), con control de duracion (por ejemplo, 30 segundos via `duration_sec`).
- Generacion de canciones con voz y letra: acepta letras estructuradas con etiquetas de seccion como `[Verse]` mediante el parametro `lyrics`.
- Generacion de audio condicionada por semilla (`--seed`) para reproducibilidad.
- Soporte multilingue declarado en 30 idiomas, incluyendo espanol, ingles, chino, japones, coreano, portugues, frances, aleman, ruso, italiano, hindi y arabe, entre otros.
- Ejecucion en backend CPU con control de hilos (`--threads`), y en general en el runtime audio.cpp.
- No se declaran capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio de entrada.

## Casos de uso

- Generacion de bandas sonoras para videojuegos y prototipos: el modelo puede producir pistas instrumentales de duracion fija (por ejemplo, 30 segundos) a partir de una descripcion de instrumentacion y estilo, lo que permite iterar rapidamente sobre temas de fondo sin depender de servicios en la nube.
- Creacion de maquetas musicales con voz: introduciendo una letra estructurada con secciones `[Verse]` y una descripcion de estilo (por ejemplo, "A cinematic indie-pop duet"), se obtiene una cancion cantada util como demo para compositores y productores.
- Herramientas de creacion musical para usuarios finales: la aplicacion meeTARA y su Space en Hugging Face envuelven el modelo para ofrecer generacion de canciones desde una interfaz; el paquete Q8_0 es el recomendado para calidad de letra.
- Generacion local sin conexion: al ejecutarse con audio.cpp en CPU, el modelo permite generar musica en equipos sin GPU dedicada, con un fichero Q4_0 de 4,66 GB como opcion de menor consumo de memoria.
- Investigacion en generacion musical: el paquete F16 sirve como referencia de precision completa para reproducir resultados y comparar el efecto de la cuantizacion (F16 frente a Q8_0 y Q4_0) en la calidad y la cobertura de la letra.
- Integracion en pipelines de produccion de contenido: mediante la CLI de audio.cpp (`audiocpp_cli --task gen --family ace_music`) se puede automatizar la generacion por lotes de pistas con semillas y duraciones fijas para catalogos, fondos de podcast o anuncios, siempre respetando las obligaciones de atribucion de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria estimada para inferencia: aproximadamente 9,59 GB para el paquete F16, 6,45 GB para Q8_0 y 4,66 GB para Q4_0, segun el tamano de descarga de cada fichero (el consumo real en ejecucion puede ser algo superior).
- El paquete Q4_0 (4,66 GB) es el mas adecuado para GPUs de consumo con 8 GB de VRAM; Q8_0 (6,45 GB) encaja en GPUs de 8-12 GB; F16 requiere al menos 12-16 GB de VRAM o memoria del sistema.
- GPU recomendadas: no se especifican modelos concretos; por tamano, encaja en RTX 3060/4060 de 12 GB o superiores para Q8_0, y en A100/H100 sin problema para F16.
- Ejecucion en CPU: la model card muestra ejemplos con `--backend cpu --threads 8`, por lo que es viable en CPU con suficiente RAM (al menos ~10 GB para F16, ~7 GB para Q8_0, ~5 GB para Q4_0).
- Opciones de despliegue: runtime audio.cpp (CLI `audiocpp_cli`), aplicacion meeTARA y Space de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no es un LLM de texto sino un pipeline de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base sin cuantizar:

| Modelo | Formato | Tamano | Cuantizacion | Licencia |
|---|---|---|---|---|
| ACE Music v1 Flash (base) | Pesos originales (no disponible el formato exacto) | No disponible | No aplica | ace-music-v1-flash-community-license |
| meeTARA Rhythm F16 | GGUF | 9,59 GB | F16 | ace-music-v1-flash-community-license |
| meeTARA Rhythm Q8_0 | GGUF | 6,45 GB | Q8_0 | ace-music-v1-flash-community-license |
| meeTARA Rhythm Q4_0 | GGUF | 4,66 GB | Q4_0 | ace-music-v1-flash-community-license |

## Limitaciones y advertencias

- La licencia ACE Music Community License impone obligaciones: incluir el acuerdo de licencia y `NOTICE.txt`, mostrar "ACE Music" con enlace clicable en pantallas de creacion, reproduccion, creditos, descarga, repositorio y aplicacion, y solicitar permiso escrito separado para ofrecer un servicio o API de generacion musical alojado e independiente.
- El uso comercial solo esta permitido por debajo del umbral de ingresos anuales que fija la licencia; por encima, se requiere autorizacion.
- Prohibida la imitacion de artistas o voces reales sin consentimiento; hay que cumplir la Acceptable Use Policy.
- El paquete Q4_0 no se recomienda para trabajo final sensible a la letra hasta validarlo con los prompts propios; Q8_0 es la opcion cuantizada recomendada.
- Riesgo de alucinacion y de contenido musical o lirico no deseado: no se documentan tasas ni evaluaciones de calidad.
- No se dispone de informacion sobre sesgos, limites de contexto ni calidad por idioma mas alla de la lista de 30 idiomas declarados.
- Al ser pesos derivados sin entrenamiento adicional, cualquier limitacion del modelo base ACE Music v1 Flash se hereda integramente.
- Se recomienda etiquetar la musica generada como generada por IA y revisar derechos de autor, letras y composicion antes de su uso.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/meetara-lab/meetara-rhythm-gguf
- Modelo base ACE Music v1 Flash: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Licencia ACE Music: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/blob/main/LICENSE
- Proyecto ACE Music: https://acemusic.ai
- Repositorio ACE Music (citado en la publicacion): https://github.com/ACE-Music/ACE-Music-V1-Flash
- Runtime audio.cpp: https://github.com/0xShug0/audio.cpp
- Aplicacion meeTARA: https://github.com/rbasina/meetara
- Space meeTARA: https://huggingface.co/spaces/meetara-lab/meetara
