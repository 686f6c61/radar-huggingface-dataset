# mlx-community/ACE-Music-V1-Flash-4bit

## Resumen

ACE Music V1 Flash es un modelo open-weight de generacion de canciones (texto a musica con letra y voz) desarrollado por ACE Music / TimeDomain, Inc. La ficha que nos ocupa es la conversion no oficial a formato MLX en cuantizacion de 4 bits realizada por la comunidad `mlx-community`, pensada para ejecutarse en Apple Silicon a traves del backend MLX del programa oficial `acemusic`. El modelo base combina un modelo de lenguaje derivado de Qwen3.5-2B-Base (con 24 capas fisicas antes de expandirse a un diseno en bucle), un drafter DSpark para decodificacion especulativa, un DiT y un decoder de audio que produce WAV estereo a 48 kHz.

La relevancia de esta variante es practica: el repositorio oficial distribuye el modelo de lenguaje en BF16 (3,93 GB) y lo cuantiza en cada carga, mientras que esta copia ya viene cuantizada a 4 bits con la misma llamada de MLX (`nn.quantize`, afin, group size 64), reduciendo el total que carga un Mac de 13,7 GB a 10,9 GB sin alterar el resultado (canciones identicas bit a bit para el mismo prompt y semilla). Soporta 30 idiomas, incluido el castellano, y su licencia es una licencia comunitaria propia con obligaciones de atribucion y restricciones para ofrecer generacion musical como servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje tipo transformer derivado de Qwen3.5-2B-Base (24 capas fisicas, expandido a diseno en bucle) + drafter DSpark + DiT + decoder de audio |
| Parametros totales | No disponible (el modelo de lenguaje tiene 924 parametros en el forward pass verificado; el conteo total de parametros no se indica) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (afin, group size 64); existe variante 8-bit en `mlx-community/ACE-Music-V1-Flash-8bit` |
| Idiomas soportados | 30: en, zh, ja, ko, es, pt, fr, de, ru, it, th, vi, id, sv, pl, ms, uk, ro, tl, hu, tr, da, cs, hi, nl, sr, af, bg, no, el |
| Licencia | ACE Music v1 Flash Community License Agreement (con Acceptable Use Policy, Exhibit A); el modelo de lenguaje deriva de Qwen3.5-2B-Base bajo Apache 2.0 |
| Formato de pesos | safetensors (carpeta MLX con subcarpetas `lm/`, `drafter/`, `dit/`, `decoder/`) |

## Arquitectura y entrenamiento

El modelo base ACE Music V1 Flash se describe en su cita como "Loop Is All You Need for SOTA Music Generation", lo que apunta a un diseno en bucle sobre el modelo de lenguaje. La conversion de `mlx-community` parte del modelo stock de mlx-lm Qwen3.5 (24 capas fisicas, antes de que `acemusic` lo expanda al layout en bucle) y cuantiza unicamente el modelo de lenguaje a 4 bits; el resto de componentes (`drafter/`, `dit/` y `decoder/`) son copias sin modificar de los archivos oficiales. El drafter DSpark se cuantiza al ancho del modelo de lenguaje en tiempo de carga, por lo que no puede pre-cuantizarse sin modificar `acemusic`.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable en esta variante es la cuantizacion previa con la misma llamada de MLX que usa el runtime oficial, que reduce el tamano de descarga y de carga sin modificar las salidas: se verifico que los 924 parametros y los logits de un forward pass coinciden con el original, y que la generacion de una cancion de 24,2 s (605 tokens musicales) produce un `audio.f32` y un `music.wav` identicos byte a byte. La decodificacion especulativa mediante el drafter DSpark es parte del pipeline oficial.

## Capacidades

- Generacion de canciones completas a partir de un prompt de texto (caption) y una letra con estructura de secciones (`[verse]`, `[chorus]`), con salida WAV estereo a 48 kHz.
- Generacion de musica instrumental y con voz cantada, segun el caption.
- Control de duracion (parametro `--duration`) y de semilla (`--seed`) para reproducibilidad.
- Soporte multilingue en 30 idiomas, incluido el castellano, para letras y prompts.
- Pipeline con decodificacion especulativa (drafter DSpark) para acelerar la generacion de tokens musicales.
- Integracion con el programa oficial `acemusic` en modo CLI y modo servicio (`acemusic service start --backend mlx`).
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Prototipado musical en Mac: un compositor o productor puede generar maquetas de 30 s con letra y voz desde la linea de comandos en un Apple Silicon, usando el backend MLX y el ahorro de 2,8 GB de descarga frente al repositorio oficial.
- Generacion de jingles y sintonias: el control de duracion y el prompt de estilo permiten producir piezas cortas y reproducibles (misma semilla, misma salida) para pruebas A/B de campanas.
- Aplicaciones de karaoke o demos interactivas: el modelo acepta letras estructuradas por secciones, lo que facilita generar versiones con estrofa y estribillo para entornos de ocio.
- Investigacion en generacion musical: al ser pesos abiertos y con salida bit-identica a la version oficial cuantizada en carga, sirve como referencia reproducible para comparar metodos de cuantizacion o de decodificacion especulativa.
- Localizacion de canciones: con soporte de 30 idiomas, se pueden generar versiones en castellano, catalan no disponible, pero si es, pt, fr, de, etc., a partir de letras traducidas.
- Educacion y talleres: en aulas con Macs de gama alta (por ejemplo M4 Pro de 64 GB) se puede demostrar el pipeline completo texto-letra-audio sin depender de la nube.
- Integracion en servicios: el modo servicio de `acemusic` permite exponer la generacion como API interna, siempre que se cumplan las condiciones de licencia (atribucion y licencia separada para ofrecer el servicio).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion reportada es de equivalencia numerica: coincidencia de los 924 parametros y de los logits de un forward pass entre el repositorio oficial en BF16 cuantizado en carga y esta copia 4-bit, y generacion bit-identica de una cancion de 24,2 s (605 tokens musicales) con el mismo prompt y semilla.

## Requisitos de hardware

- VRAM/memoria unificada: el conjunto que carga un Mac (`lm`, `drafter`, `dit`, `decoder`) ocupa 10,9 GB en esta version 4-bit, frente a 13,7 GB en el repositorio oficial. El pico de memoria en carga por defecto lo marca el drafter en BF16: 4,84 GiB en ambos casos.
- Con drafting desactivado (`--draft-text 0 --draft-music 0`), el modelo de lenguaje solo alcanza un pico de 1,23 GiB en esta version, frente a 4,06 GiB en la version oficial cuantizada en carga.
- Hardware probado: Apple M4 Pro con 64 GB de memoria unificada, MLX 0.32.5, mlx-lm 0.32.2 y mlx-dspark 0.21.3.
- GPU recomendadas: exclusivamente Apple Silicon (el formato MLX no es compatible con CUDA); no se documentan requisitos para GPU NVIDIA ni AMD.
- Cabe en equipos de consumo Apple con memoria unificada suficiente (el pico de 4,84 GiB en carga por defecto sugiere que 16 GB podrian ser ajustados y 32 GB o mas es el escenario comodo; no se confirma oficialmente).
- Opciones de despliegue: programa oficial `acemusic` con extra MLX (CLI `python -m acemusic.generate` o servicio `acemusic service start --backend mlx --bits 4`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el tiempo de carga reportado es de aproximadamente 2 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Music-V1-Flash-4bit (esta ficha) | No disponible (LM derivado de Qwen3.5-2B-Base) | No disponible | 4-bit MLX | ACE Music v1 Flash Community License | Hugging Face, solo Apple Silicon |
| ACE-Music-V1-Flash-8bit | No disponible | No disponible | 8-bit MLX | ACE Music v1 Flash Community License | Hugging Face, solo Apple Silicon |
| ACE-Music/ACE-Music-V1-Flash (oficial) | No disponible | No disponible | BF16, cuantiza en carga | ACE Music v1 Flash Community License | Hugging Face, runtime `acemusic` |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: no esta hecha, respaldada ni validada por ACE Music / TimeDomain, Inc.
- Licencia restrictiva: los pesos son un "Model Derivative" bajo la ACE Music v1 Flash Community License con su Acceptable Use Policy; cualquier producto o servicio debe mostrar "ACE Music" enlazado a https://acemusic.ai (seccion 3), y ofrecer generacion musical como servicio requiere una licencia separada (seccion 4.3).
- Dependencia de version: los kernels de cuantizacion de MLX pueden cambiar entre versiones, por lo que otra version de MLX podria no reproducir los bytes exactos verificados.
- Hay que pasar `--bits 4` al usar `acemusic`: otro valor no cambia los pesos del modelo de lenguaje, pero el runtime reportaria y usaria otro ancho para el drafter.
- El drafter en BF16 sigue marcando el pico de memoria en la configuracion por defecto; para aprovechar la reduccion de memoria hay que desactivar el drafting.
- Solo Apple Silicon: no hay soporte documentado para GPU NVIDIA, AMD ni despliegue en servidores Linux con CUDA.
- No se documentan sesgos, tasas de alucinacion, limites de contexto ni calidad por idioma; la ausencia de benchmarks impide evaluar el rendimiento relativo frente a otros modelos de generacion musical.
- La salida es audio generado; en produccion conviene revisar derechos de autor, contenido de las letras y calidad de la voz antes de publicar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/ACE-Music-V1-Flash-4bit
- Modelo base oficial: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Variante 8-bit: https://huggingface.co/mlx-community/ACE-Music-V1-Flash-8bit
- Repositorio GitHub del runtime: https://github.com/ACE-Music/ACE-Music-V1-Flash
- Guia de instalacion: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/INSTALL.md
- Sitio web: https://acemusic.ai
- Licencia: archivo LICENSE en el repositorio de Hugging Face
- Licencia Apache 2.0 del modelo de lenguaje: archivo LICENSE-APACHE-2.0.txt en el repositorio de Hugging Face
- Nota de modificaciones: archivo NOTICE en el repositorio de Hugging Face
