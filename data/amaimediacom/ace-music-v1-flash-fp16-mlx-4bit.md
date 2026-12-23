# AMAImediacom/ACE-Music-V1-Flash-FP16-MLX-4bit

## Resumen

ACE Music V1 Flash es un modelo de generacion de musica y canciones a partir de texto desarrollado por ACE Music (AMAImedia), construido sobre una arquitectura de transformer con bucles ("looped transformer") derivada de Qwen3.5-2B-Base. El modelo integra cuatro componentes diferenciados —lm, drafter, dit y decoder— y esta disenado especificamente para inferencia local, combinando velocidad con calidad vocal. Esta ficha corresponde a una conversion cuantizada a 4 bits en formato MLX-FP16 realizada por AMAImedia para ejecucion en Apple Silicon (macOS/Metal).

La relevancia de esta variante concreta reside en que permite ejecutar un modelo de generacion musical de 10,5 GB de repositorio en equipos con chips de la serie M de Apple, manteniendo los pesos no cuantizados en FP16 y aplicando cuantizacion afin de grupo 64 solo al componente de lenguaje. El modelo soporta 29 idiomas, incluyendo espanol, y se distribuye bajo una licencia comunitaria propia (ACE Music v1 Flash Community License Agreement) que no es de codigo abierto estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer derivada de Qwen3.5-2B-Base (componentes: lm, drafter, dit, decoder) |
| Parametros totales | No disponible (modelo base de 2B; el paquete completo no declara el total) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine group (group size 64) para el componente lm; FP16 para el resto |
| Idiomas soportados | 29: en, zh, ja, ko, es, pt, fr, de, ru, it, th, vi, id, sv, pl, ms, uk, ro, tl, hu, tr, da, cs, hi, nl, sr, af, bg, no, el |
| Licencia | ace-music-v1-flash-community-license (other) |
| Formato de pesos | safetensors (5 shards), libreria MLX |

## Arquitectura y entrenamiento

ACE Music V1 Flash emplea una arquitectura de "looped transformer", una variante en la que el bloque transformer se aplica de forma iterativa para incrementar la profundidad efectiva sin aumentar proporcionalmente el numero de parametros. El modelo se descompone en cuatro modulos especializados: un modelo de lenguaje (lm) con pesos cuantizados a 4 bits, un drafter para generacion rapida (probablemente decodificacion especulativa), un DiT (diffusion transformer) para la sintesis de audio y un decoder que convierte las representaciones latentes en la senal de audio final.

El modelo parte de Qwen3.5-2B-Base como backbone linguistico y ha sido entrenado especificamente para generacion de musica y canciones a partir de texto, con soporte multilingue en 29 idiomas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La variante aqui descrita es una conversion FP16/4-bit MLX realizada por AMAImedia para su plataforma NOESIS de doblaje multilingue, con verificacion de precision: 1.653 tensores en FP16 y 187 en U32 (4-bit affine group), sin BF16, F32 ni U8 en ningun shard.

## Capacidades

- Generacion de musica a partir de texto ("text-to-music") y generacion de canciones completas con voz ("song-generation").
- Generacion de audio condicionada por descripcion textual en 29 idiomas, incluido el espanol.
- Componente drafter integrado para acelerar la generacion (decodificacion especulativa).
- Arquitectura looped transformer que permite mayor profundidad efectiva con menos parametros.
- Inferencia local en Apple Silicon via MLX/Metal.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explicito.

## Casos de uso

- Generacion de bandas sonoras para video: el modelo puede producir musica de fondo a partir de una descripcion textual, adecuado para prototipado rapido de contenido audiovisual en local.
- Creacion de canciones con voz en varios idiomas: gracias a sus 29 idiomas soportados, permite generar canciones en espanol, ingles, japones, etc., util para demos musicales o contenido multilingue.
- Doblaje y localizacion automatizada: el modelo se integra en la plataforma NOESIS de AMAImedia para automatizacion de doblaje multilingue, generando pistas musicales y vocales adaptadas por idioma.
- Prototipado musical en estaciones de trabajo locales: al ejecutarse en Apple Silicon con MLX, permite a productores generar ideas musicales sin depender de la nube.
- Generacion de jingles y contenido publicitario: la generacion texto-a-musica permite crear piezas cortas personalizadas para anuncios o redes sociales.
- Investigacion en generacion musical: el modelo y su codigo publico permiten experimentar con arquitecturas looped transformer aplicadas a audio.
- Educacion y demos interactivas: el espacio de Hugging Face y el runtime MLX facilitan demostraciones en vivo de generacion musical.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados en la informacion disponible. La model card menciona que ACE Music v1 ocupa el primer puesto en la clasificatoria de vocales de Artificial Analysis (AA) y que la edicion Flash combina inferencia rapida con las puntuaciones mas altas en canciones, pero no se proporcionan cifras concretas de MMLU, HumanEval, GSM8K ni metricas de audio como FAD o CLAP en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo ocupa 9,783 GiB (10.504.392.319 bytes, 29 archivos); con cuantizacion 4-bit del componente lm y FP16 del resto, se recomienda al menos 12-16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon M1 Max y posteriores (M1, M2, M3, M4 y variantes Pro/Max/Ultra). La model card indica explicitamente M1 Max como objetivo.
- Cabe en GPU consumer: si, en chips Apple Silicon con memoria unificada suficiente; no esta pensado para GPUs NVIDIA en este formato (MLX/Metal).
- Opciones de despliegue: runtime MLX/Metal con el repositorio de codigo de ACE Music V1 Flash (github.com/ACE-Music/ACE-Music-V1-Flash); no se requiere GGUF ni una segunda copia del modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ACE Music V1 Flash (esta variante MLX 4-bit) | Base 2B (total no disponible) | No disponible | ace-music-v1-flash-community-license | safetensors MLX | Hugging Face (AMAImediacom) |
| ACE Music V1 Flash (upstream) | Base 2B (total no disponible) | No disponible | ace-music-v1-flash-community-license | safetensors | Hugging Face (ACE-Music) |
| Qwen3.5-2B-Base | 2B | No disponible | No disponible | safetensors | Hugging Face (Qwen) |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de generacion musical como MusicGen, Stable Audio o Suno.

## Limitaciones y advertencias

- Licencia restrictiva: la ACE Music v1 Flash Community License Agreement no es una licencia de codigo abierto estandar; es necesario revisar el archivo LICENSE para conocer las restricciones de uso comercial.
- Conversion no oficial: esta variante MLX 4-bit ha sido producida por AMAImedia, no por los autores originales del modelo; los autores originales retienen todos los derechos sobre los pesos y la arquitectura.
- Cuantizacion 4-bit: aunque el componente lm usa cuantizacion afin de grupo 64, puede haber perdida de calidad respecto al modelo original en FP16/BF16.
- Plataforma limitada: el formato MLX solo es compatible con Apple Silicon (macOS/Metal); no es directamente utilizable en GPUs NVIDIA ni en Linux sin conversion adicional.
- Riesgo de alucinacion y sesgos: no se documentan analisis de sesgos ni evaluaciones de fidelidad de la generacion musical en la informacion disponible.
- Longitud de contexto no documentada: se desconoce la ventana maxima de texto de entrada, lo que limita el diseno de prompts largos.
- Sin benchmarks publicados: no hay metricas objetivas de calidad de audio (FAD, CLAP, MOS) en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de usuarios muy limitado, lo que implica menor soporte comunitario.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/AMAImediacom/ACE-Music-V1-Flash-FP16-MLX-4bit
- Repositorio original: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Codigo en GitHub: https://github.com/ACE-Music/ACE-Music-V1-Flash
- Hugging Face Space: https://huggingface.co/spaces/ACE-Music/ACE-Music-V1-Flash
- Sitio web: https://acemusic.ai
- Pagina del proyecto: https://acemusic.ai/acemusic-v1-flash/
- ModelScope: https://modelscope.cn/models/acemusic/ACE-Music-V1-Flash
- Discord: https://discord.gg/PeWDxrkdj7
- Sitio del empaquetador: https://www.amaimedia.com
