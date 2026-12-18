# MusicForge/ace-music-v1-flash-mlx-4bit

## Resumen

ACE Music v1 Flash MLX 4-bit es una conversión no oficial del modelo de generación de música y canciones ACE Music v1 Flash, desarrollado por TimeDomain, Inc. (acemusic.ai). El modelo original es un sistema de pesos abiertos para text-to-music y song-generation que combina un modelo de lenguaje derivado de Qwen3.5-2B-Base con un drafter DSpark, un DiT y un decoder de audio, y produce audio estéreo a 48 kHz. Esta variante, publicada por MusicForge, cuantiza el modelo de lenguaje a 4 bits con MLX para ejecutarse en Apple Silicon.

La relevancia de esta conversión es práctica: el repositorio oficial distribuye el modelo de lenguaje en BF16 (3,93 GB) y la herramienta `acemusic` lo cuantiza en cada carga; esta copia lo entrega ya cuantizado (1,13 GB), reduciendo la descarga total de 13,7 GB a 10,9 GB sin cambiar la salida. La cuantización se realizó con la misma llamada de MLX (`nn.quantize`, affine, group size 64) que usa `acemusic`, y el autor reporta canciones bit-idénticas para el mismo prompt y semilla.

El modelo soporta 30 idiomas, se distribuye bajo la ACE Music v1 Flash Community License Agreement y está pensado para generación de canciones con letra y estilo descritos en texto, con control de duración y semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje Qwen3.5 (24 capas físicas, expandido a layout looped) + drafter DSpark + DiT + decoder de audio |
| Parametros totales | No disponible (924 parámetros en el modelo de lenguaje según la verificación del autor; el total del sistema no se detalla) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX affine, group size 64); existe versión 8-bit en mlx-community |
| Idiomas soportados | 30: en, zh, ja, ko, es, pt, fr, de, ru, it, th, vi, id, sv, pl, ms, uk, ro, tl, hu, tr, da, cs, hi, nl, sr, af, bg, no, el |
| Licencia | ace-music-v1-flash-community-license (ACE Music v1 Flash Community License Agreement, Copyright © 2026 TimeDomain, Inc.) |
| Formato de pesos | safetensors (MLX), cuantizados a 4 bits |
| Tamano del repositorio | 10,9 GB |
| Modelo base | ACE-Music/ACE-Music-V1-Flash (revisión 5d871e9) |
| Pipeline | text-to-audio |
| Librería | mlx |

## Arquitectura y entrenamiento

El sistema completo combina cuatro componentes: un modelo de lenguaje (`lm/`) basado en Qwen3.5-2B-Base con 24 capas físicas antes de que `acemusic` lo expanda a un layout looped; un drafter DSpark (`drafter/`) para decodificación especulativa; un DiT (`dit/`) y un decoder de audio (`decoder/`). El modelo de lenguaje genera tokens de música (el autor reporta 605 tokens para una canción de 24,2 s) que se convierten en audio estéreo a 48 kHz. La conversión cuantiza únicamente el modelo de lenguaje; `drafter/`, `dit/`, `decoder/` y `config.json` son copias sin modificar de los archivos oficiales.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es el enfoque "loop" del modelo base (título del paper: "Loop Is All You Need for SOTA Music Generation") y el uso de decodificación especulativa mediante el drafter DSpark, que `acemusic` cuantiza al ancho del modelo de lenguaje durante la carga.

## Capacidades

- Generación de música y canciones a partir de una descripción textual (caption) y letra opcional con estructura de versos y estribillos.
- Generación de audio estéreo a 48 kHz con control de duración y semilla para reproducibilidad.
- Soporte multilingüe en 30 idiomas, incluyendo español, inglés, chino, japonés, coreano, portugués, francés, alemán, ruso, italiano, tailandés, vietnamita, indonesio, sueco, polaco, malayo, ucraniano, rumano, tagalo, húngaro, turco, danés, checo, hindi, neerlandés, serbio, afrikáans, búlgaro, noruego y griego.
- Decodificación especulativa con drafter DSpark (activable o desactivable mediante `--draft-text` y `--draft-music`).
- Ejecución en Apple Silicon mediante el backend MLX de la herramienta `acemusic`.
- No se mencionan capacidades de tool calling, agentes, visión ni audio de entrada en la información disponible.

## Casos de uso

- Prototipado musical en local: un desarrollador con un Mac Apple Silicon puede generar canciones de 30 s con letra y estilo definidos mediante un único comando, sin depender de servicios en la nube, gracias a que el modelo completo ocupa 10,9 GB en disco.
- Generación de maquetas para compositores: el control de duración, semilla y estructura de letra (etiquetas de verso y estribillo) permite iterar rápidamente sobre ideas musicales y reproducir exactamente una toma concreta.
- Creación de bandas sonoras para contenido corto: el pipeline text-to-audio con caption descriptivo ("Upbeat indie pop song with bright guitars and a female vocal") encaja en la producción de música de fondo para vídeo, pódcast o juegos.
- Investigación en generación musical: el modelo es de pesos abiertos y la conversión 4-bit permite experimentar con cuantización y decodificación especulativa en hardware de consumo, comparando salidas bit a bit frente al modelo oficial.
- Aplicaciones multilingües: con 30 idiomas soportados, se pueden generar canciones con letras en español, inglés, japonés o hindi desde el mismo modelo, útil para localización de contenido musical.
- Integración en herramientas de escritorio: la herramienta `acemusic` expone un modo servicio (`acemusic service start --backend mlx --bits 4`) que permite integrar la generación en una aplicación local de escritorio.
- Evaluación de eficiencia de cuantización: el repositorio sirve como referencia para medir el ahorro de memoria y disco (1,23 GiB de pico del modelo de lenguaje frente a 4,06 GiB cuantizando al cargar, con drafting desactivado) en flujos MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta verificaciones de equivalencia: los 924 parámetros del modelo de lenguaje y los logits de una pasada forward son iguales entre el modelo oficial cuantizado al cargar y esta copia; para el mismo prompt y semilla se obtienen los mismos 605 tokens de música y un `music.wav` de 24,2 s byte a byte idéntico. También se indica que el pico de memoria durante la carga es de 4,84 GiB en la configuración por defecto (limitado por el drafter BF16) y que el tiempo de carga es de unos 2 s en un Apple M4 Pro con 64 GB.

## Requisitos de hardware

- VRAM/memoria unificada: el modelo completo ocupa 10,9 GB en disco; el pico de memoria en carga es de 4,84 GiB en la configuración por defecto (drafter BF16) y de 1,23 GiB para el modelo de lenguaje solo con drafting desactivado (`--draft-text 0 --draft-music 0`).
- GPU recomendadas: Apple Silicon con backend MLX; la verificación se realizó en un Apple M4 Pro con 64 GB de memoria unificada.
- No hay soporte indicado para GPU NVIDIA ni CUDA en esta conversión; el formato MLX está orientado a Apple Silicon.
- Opciones de despliegue: herramienta `acemusic` con extra MLX (`uv sync --extra mlx`), modo CLI (`python -m acemusic.generate`) y modo servicio (`acemusic service start --backend mlx --bits 4`, no probado por el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica un tiempo de carga de aproximadamente 2 s.
- Es obligatorio pasar `--bits 4` al usar la herramienta, ya que los pesos ya están cuantizados a 4 bits y otro valor afectaría al drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MusicForge/ace-music-v1-flash-mlx-4bit | No disponible (LM de 1,13 GB en 4-bit) | No disponible | MLX safetensors 4-bit | ACE Music v1 Flash Community License | Hugging Face (conversión no oficial) |
| ACE-Music/ACE-Music-V1-Flash (oficial) | No disponible (LM de 3,93 GB en BF16) | No disponible | BF16 | ACE Music v1 Flash Community License | Hugging Face (oficial) |
| mlx-community/ACE-Music-V1-Flash-8bit | No disponible | No disponible | MLX safetensors 8-bit | ACE Music v1 Flash Community License | Hugging Face (conversión comunitaria) |

No se dispone de información sobre otros modelos de generación musical comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está hecha, respaldada ni validada por ACE Music / TimeDomain, Inc.
- Los kernels de cuantización de MLX pueden cambiar entre versiones, por lo que otra versión de MLX podría no reproducir exactamente los mismos bytes.
- El drafter DSpark no puede pre-cuantizarse porque el loader de `acemusic` solo lee el drafter en BF16; por eso el pico de memoria en carga no se reduce en la configuración por defecto.
- Restricciones de licencia: cualquier producto o servicio construido sobre estos pesos debe mostrar "ACE Music" enlazado a https://acemusic.ai (sección 3); ofrecer la generación de música como servicio requiere una licencia separada de ACE Music (sección 4.3). Existe una política de uso aceptable (Exhibit A).
- El modelo de lenguaje deriva de Qwen3.5-2B-Base bajo Apache 2.0, pero los pesos convertidos se distribuyen bajo la licencia comunitaria de ACE Music.
- No se dispone de información sobre sesgos, tasas de alucinación ni limitaciones de contexto; al ser un modelo generativo de audio, la calidad y fidelidad de las canciones no están cuantificadas en benchmarks públicos en la información disponible.
- El modo servicio de `acemusic` no fue probado por el autor de la conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/MusicForge/ace-music-v1-flash-mlx-4bit
- Modelo base oficial: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Repositorio GitHub: https://github.com/ACE-Music/ACE-Music-V1-Flash
- Guía de instalación: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/INSTALL.md
- Versión 8-bit: https://huggingface.co/mlx-community/ACE-Music-V1-Flash-8bit
- Sitio web: https://acemusic.ai
