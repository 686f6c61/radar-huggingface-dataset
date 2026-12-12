# mlx-community/ACE-Music-V1-Flash-4bit

## Resumen

ACE Music V1 Flash es un modelo generativo de musica a partir de texto desarrollado por TimeDomain, Inc. (acemusic.ai). Este repositorio concreto es una conversion no oficial realizada por mlx-community para Apple Silicon, que pre-cuantiza a 4 bits el modelo de lenguaje interno del sistema, de modo que el programa oficial `acemusic` no tenga que cuantizarlo en cada carga. El resultado es una descarga mas pequena y un pico de memoria menor sin alterar la salida musical.

El sistema completo no es un unico transformer: combina un modelo de lenguaje (derivado de Qwen3.5-2B-Base, 24 capas fisicas antes de expandirse al layout "looped"), un drafter DSpark para decodificacion especulativa, un DiT (diffusion transformer) y un decoder de audio. Genera canciones completas con letra y estructura por secciones a partir de una caption textual y una letra, con salida WAV estereo a 48 kHz. El titulo del paper asociado, "Loop Is All You Need for SOTA Music Generation", sugiere que la innovacion central es una arquitectura en bucle sobre el modelo de lenguaje.

La relevancia de esta ficha radica en que es una de las primeras distribuciones de un modelo de generacion de canciones de pesos abiertos con backend MLX, lo que permite ejecutarlo en Macs con Apple Silicon. La conversion esta verificada bit a bit contra el modelo original: mismos 924 parametros, mismos logits y canciones identicas byte a byte para el mismo prompt y semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema multi-componente: modelo de lenguaje (base Qwen3.5, 24 capas fisicas, layout "looped"), drafter DSpark, DiT y decoder de audio |
| Parametros totales | no disponible (el modelo de lenguaje deriva de Qwen3.5-2B-Base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (afin, group size 64, via `nn.quantize` de MLX); existe variante de 8 bits |
| Idiomas soportados | en, zh, ja, ko, es, pt, fr, de, ru, it, th, vi, id, sv, pl, ms, uk, ro, tl, hu, tr, da, cs, hi, nl, sr, af, bg, no, el |
| Licencia | ACE Music v1 Flash Community License Agreement (con Acceptable Use Policy); pesos LM derivados de Qwen3.5-2B-Base bajo Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantizados a 4 bits |

## Arquitectura y entrenamiento

El sistema ACE Music V1 Flash se compone de cuatro carpetas de pesos: `lm/` (modelo de lenguaje, aqui a 1,13 GB en 4 bits frente a 3,93 GB en BF16), `drafter/` (DSpark, para decodificacion especulativa), `dit/` (diffusion transformer) y `decoder/` (decoder de audio). El modelo de lenguaje parte de Qwen3.5-2B-Base y, segun la model card, se expande a un layout "looped" dentro de `acemusic`; el paper asociado se titula precisamente "Loop Is All You Need for SOTA Music Generation", lo que apunta a una arquitectura recurrente o en bucle como contribucion principal. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

Esta conversion concreta no reentrena nada: cuantiza una sola vez el modelo de lenguaje con la misma llamada MLX que ejecuta `acemusic` en cada carga, y copia sin modificar `drafter/`, `dit/` y `decoder/`. El drafter no puede pre-cuantizarse porque el loader oficial solo lee la version BF16 y lo ajusta al ancho del modelo de lenguaje en tiempo de carga. La verificacion se hizo con `acemusic` en el commit `54cc099`, MLX 0.32.5, mlx-lm 0.32.2 y mlx-dspark 0.21.3 sobre un Apple M4 Pro de 64 GB.

## Capacidades

- Generacion de canciones completas a partir de una caption descriptiva (estilo, instrumentacion, tipo de voz) y una letra con estructura por secciones (`[verse]`, `[chorus]`, etc.).
- Control de duracion de la pieza mediante el parametro `--duration`.
- Reproducibilidad determinista: misma caption, letra y semilla producen audio identico byte a byte.
- Salida de audio estereo a 48 kHz en formato WAV.
- Cobertura multilingue amplia en las letras: 30 idiomas, incluidos espanol, ingles, chino, japones, coreano, portugues, frances, aleman, ruso, italiano, hindi, arabe implicito por lista de tags, entre otros.
- Decodificacion especulativa mediante el drafter DSpark, orientada a reducir latencia.
- Backend MLX nativo para Apple Silicon.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Prototipado musical rapido: un compositor escribe una caption y una letra y obtiene en segundos una maqueta de 30 segundos en WAV a 48 kHz, util para validar ideas antes de entrar en estudio.
- Generacion de jingles y musica de fondo para video: la caption permite fijar genero, instrumentacion y estado de animo, y la duracion se ajusta a la pieza audiovisual.
- Localizacion de canciones a varios idiomas: el soporte de 30 idiomas en las letras permite producir versiones en espanol, portugues, japones o hindi a partir de la misma estructura musical.
- Investigacion en generacion musical: al ser pesos abiertos y con conversion MLX verificada, sirve para estudiar arquitecturas "looped" y decodificacion especulativa en tareas de audio.
- Desarrollo de herramientas creativas en Mac: integrable en aplicaciones de escritorio para Apple Silicon a traves del backend MLX de `acemusic`, con un pico de memoria de 1,23 GiB durante la carga del modelo de lenguaje.
- Educacion y demos: el caracter determinista (misma semilla, mismo audio) facilita reproducir ejemplos en clase o en articulos tecnicos.
- Generacion por lotes en un equipo de sobremesa: la reduccion de 13,7 GB a 10,9 GB de carga total y de 4,06 GiB a 1,23 GiB de pico permite encadenar generaciones en Macs de 32-64 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta verificaciones de equivalencia con el modelo original:

| Metrica | Este repo (4 bits) | Carpeta oficial (BF16, cuantizada al cargar) |
|---|---|---|
| Modelo de lenguaje (`lm/`) | 1,13 GB, 4 bits | 3,93 GB, BF16 |
| Carga total en el Mac (`lm`, `drafter`, `dit`, `decoder`) | 10,9 GB | 13,7 GB |
| Pico de memoria durante la carga del LM | 1,23 GiB | 4,06 GiB |
| Cancion con mismo prompt y semilla | identica bit a bit | referencia |

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (probado en Apple M4 Pro con 64 GB de memoria unificada).
- Memoria: la carga total del sistema ronda los 10,9 GB; se recomienda al menos 16 GB de memoria unificada, y 32 GB o mas para trabajar con holgura junto al resto del sistema.
- No esta pensado para GPU NVIDIA ni CUDA: el formato es MLX y el backend es exclusivo de Apple Silicon.
- Despliegue: programa `acemusic` instalado desde fuente con el extra MLX (`uv sync --extra mlx`), o como servicio con `acemusic service start --models models-mlx-4bit --backend mlx --bits 4`.
- Parametro critico: hay que pasar `--bits 4`; otro valor no cambia los pesos del LM pero hace que `acemusic` use otro ancho para el drafter.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Alternativa de mayor precision: `mlx-community/ACE-Music-V1-Flash-8bit`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ACE Music V1 Flash (este repo, MLX 4 bits) | LM derivado de Qwen3.5-2B | no disponible | Community License (uso como servicio requiere licencia aparte) | Hugging Face, MLX | Conversion no oficial, verificada bit a bit |
| ACE Music V1 Flash (oficial, BF16) | LM derivado de Qwen3.5-2B | no disponible | Community License | Hugging Face, `acemusic` | Referencia oficial, cuantiza al cargar |
| ACE Music V1 Flash 8 bits (mlx-community) | LM derivado de Qwen3.5-2B | no disponible | Community License | Hugging Face, MLX | Mayor precision, mayor tamano |

No se dispone en la informacion proporcionada de datos de otros modelos de generacion de musica de pesos abiertos para establecer una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- Conversion no oficial: no esta hecha, respaldada ni validada por ACE Music / TimeDomain, Inc.
- Los kernels de cuantizacion de MLX pueden cambiar entre versiones; otra version de MLX puede no reproducir exactamente los mismos bytes.
- El drafter no puede pre-cuantizarse sin modificar `acemusic`; usar un `--bits` distinto de 4 provoca inconsistencia entre el ancho reportado y el real del drafter.
- Licencia restrictiva: es una Community License con Acceptable Use Policy. Cualquier producto o servicio construido sobre los pesos debe mostrar "ACE Music" enlazado a https://acemusic.ai (seccion 3), y ofrecer generacion de musica como servicio requiere una licencia separada de ACE Music (seccion 4.3).
- Riesgo de alucinacion y de letras mal pronunciadas o desalineadas con la melodia: no se documentan tasas de error en la informacion disponible.
- Cobertura de idiomas declarada para las letras, pero sin datos de calidad por idioma.
- Longitud de contexto no publicada; la duracion practica de las canciones puede estar limitada por el diseno del sistema.
- Dependencia de un unico backend (MLX) y de un programa externo (`acemusic`); no hay soporte CUDA ni vLLM documentado.
- El comando de servicio (`acemusic service start`) no fue probado por el autor de la conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/ACE-Music-V1-Flash-4bit
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Variante 8 bits: https://huggingface.co/mlx-community/ACE-Music-V1-Flash-8bit
- Repositorio oficial y programa `acemusic`: https://github.com/ACE-Music/ACE-Music-V1-Flash
- Guia de instalacion: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/INSTALL.md
- Sitio web: https://acemusic.ai
- Licencia (LICENSE): https://huggingface.co/mlx-community/ACE-Music-V1-Flash-4bit/blob/main/LICENSE
- NOTICE de modificaciones: https://huggingface.co/mlx-community/ACE-Music-V1-Flash-4bit/blob/main/NOTICE
- Licencia Apache 2.0 del LM base: https://huggingface.co/mlx-community/ACE-Music-V1-Flash-4bit/blob/main/LICENSE-APACHE-2.0.txt
