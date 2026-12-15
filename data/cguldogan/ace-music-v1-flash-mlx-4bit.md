# cguldogan/ACE-Music-V1-Flash-MLX-4bit

## Resumen

ACE Music V1 Flash MLX 4-bit es una conversión no oficial del modelo de generación de música y canciones ACE Music V1 Flash, publicada por el usuario cguldogan. El modelo original lo desarrolla ACE Music (TimeDomain, Inc.) y se distribuye como pesos abiertos; esta versión está cuantizada a 4 bits y empaquetada en el formato MLX para su uso en Apple Silicon. El repositorio funciona como carpeta de modelos para el backend MLX del programa oficial `acemusic`.

Se trata de un sistema text-to-audio especializado en generar canciones completas a partir de una descripción textual (caption) y una letra opcional. Incorpora un modelo de lenguaje derivado de Qwen3.5-2B-Base, un drafter DSpark, un DiT y un decoder de audio, con una ventana de contexto del modelo de lenguaje que no se detalla en la información disponible. La cuantización a 4 bits reduce el tamaño del modelo de lenguaje de 3,93 GB en BF16 a 1,13 GB, y el total cargado en Mac de 13,7 GB a 10,9 GB, manteniendo canciones bit-idénticas.

Su relevancia actual radica en que permite ejecutar generación musical de calidad en equipos Apple Silicon con memoria unificada, sin necesidad de cuantizar el modelo en cada carga, y con soporte para 30 idiomas en las letras y descripciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje Qwen3.5 (24 capas físicas, expandido a layout en bucle) + drafter DSpark + DiT + decoder de audio |
| Parámetros totales | No disponible (el modelo de lenguaje deriva de Qwen3.5-2B-Base) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit affine, group size 64 (MLX `nn.quantize`); existe versión 8-bit en cguldogan/ACE-Music-V1-Flash-MLX-8bit |
| Idiomas soportados | en, zh, ja, ko, es, pt, fr, de, ru, it, th, vi, id, sv, pl, ms, uk, ro, tl, hu, tr, da, cs, hi, nl, sr, af, bg, no, el (30 idiomas) |
| Licencia | ace-music-v1-flash-community-license (Model Derivative); el modelo de lenguaje deriva de Qwen3.5-2B-Base bajo Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantización 4-bit pre-aplicada |

## Arquitectura y entrenamiento

El sistema combina varios componentes: un modelo de lenguaje basado en Qwen3.5 (24 capas físicas antes de que `acemusic` lo expanda a un layout en bucle), un drafter DSpark para decodificación especulativa, un DiT (Diffusion Transformer) y un decoder de audio. El modelo de lenguaje se encarga de generar tokens musicales, que el DiT y el decoder convierten en audio estéreo a 48 kHz. El drafter DSpark se cuantiza dinámicamente al ancho del modelo de lenguaje durante la carga.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a 4 bits se realizó con la misma llamada MLX (`nn.quantize`, affine, group size 64) que ejecuta `acemusic` al cargar el modelo oficial en BF16, de modo que la salida es bit-idéntica a la del modelo oficial cuantizado en carga. Se verificó la igualdad de los 924 parámetros y de los logits de una pasada forward, así como la generación de los mismos 605 tokens musicales y un archivo de audio byte-idéntico.

## Capacidades

- Generación de canciones completas a partir de una descripción textual (caption) y letra opcional (lyrics).
- Generación de música instrumental text-to-music.
- Soporte multilingüe en 30 idiomas para letras y descripciones.
- Control de duración de la canción mediante el parámetro `--duration`.
- Control de semilla (`--seed`) para reproducibilidad.
- Decodificación especulativa mediante el drafter DSpark (opcional, se puede desactivar con `--draft-text 0 --draft-music 0`).
- Salida en audio estéreo a 48 kHz (WAV).
- No se documenta soporte de tool calling, agentes, visión ni modo de razonamiento.

## Casos de uso

- Producción musical asistida: compositores y productores pueden generar borradores de canciones con letra y estilo definidos mediante caption y lyrics, usando el modelo en un Mac con Apple Silicon para iterar rápidamente sin depender de servicios en la nube.
- Generación de bandas sonoras para vídeo y juegos: el modelo produce música instrumental a partir de descripciones textuales, adecuada para prototipado de soundtracks en pipelines de creación de contenido.
- Creación de jingles y música publicitaria: con control de duración y estilo, se pueden generar piezas cortas para anuncios o contenido de marca, siempre que el producto cumpla con la atribución requerida por la licencia.
- Localización de canciones multilingües: el soporte de 30 idiomas permite generar versiones de una canción en distintos idiomas cambiando la letra y el caption.
- Investigación en generación musical: el modelo sirve como base para experimentos de text-to-music, evaluación de métricas de audio o estudio de decodificación especulativa con el drafter DSpark.
- Prototipado en aplicaciones de karaoke o educación musical: generación de pistas con letra sincronizable para demos y herramientas educativas.
- Uso offline en Apple Silicon: al estar empaquetado en MLX 4-bit, permite generar canciones localmente en un Mac sin conexión, con un consumo de memoria de 10,9 GB para todos los componentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 10,9 GB para todos los componentes cargados (lm, drafter, dit, decoder) en el setup por defecto; el pico de memoria durante la carga lo marca el drafter BF16 (4,84 GiB). Con drafting desactivado (`--draft-text 0 --draft-music 0`), el modelo de lenguaje solo alcanza un pico de 1,23 GiB.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; probado en Apple M4 Pro con 64 GB.
- Cabe en GPU consumer: sí, en equipos Apple Silicon con al menos ~11-13 GB de memoria unificada disponibles para el setup completo; con drafting desactivado, el requisito baja a ~1,3 GB para el modelo de lenguaje.
- Opciones de despliegue: `acemusic` (backend MLX, desde el repositorio oficial), con `python -m acemusic.generate` o `acemusic service start --backend mlx --bits 4`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El tiempo de carga es de aproximadamente 2 segundos.
- Entorno verificado: MLX 0.32.5, mlx-lm 0.32.2, mlx-dspark 0.21.3, `acemusic` commit 54cc099, revisión del modelo base 5d871e9.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ACE Music V1 Flash MLX 4-bit (este repo) | No disponible (LM derivado de Qwen3.5-2B-Base) | No disponible | ace-music-v1-flash-community-license | Hugging Face, MLX | 10,9 GB cargados; salida bit-idéntica al oficial |
| ACE Music V1 Flash MLX 8-bit | No disponible | No disponible | ace-music-v1-flash-community-license | Hugging Face, MLX | Mayor tamaño, misma arquitectura |
| ACE Music V1 Flash oficial (BF16) | No disponible | No disponible | ace-music-v1-flash-community-license | Hugging Face | 13,7 GB cargados; cuantiza en cada carga |
| Qwen3.5-2B-Base | ~2B | No disponible | Apache 2.0 | Hugging Face | Modelo de lenguaje base, no es text-to-music |

No se dispone de datos de benchmarks para comparar el rendimiento con alternativas de generación musical.

## Limitaciones y advertencias

- Conversión no oficial: no está hecha, respaldada ni validada por ACE Music / TimeDomain, Inc.
- Licencia restrictiva: un producto o servicio construido sobre estos pesos debe mostrar "ACE Music" enlazado a https://acemusic.ai (Sección 3). Ofrecer generación de música como servicio requiere una licencia separada de ACE Music (Sección 4.3).
- Sujeto a la Acceptable Use Policy (Exhibit A) de la licencia comunitaria.
- Las kernels de cuantización de MLX pueden cambiar entre versiones, por lo que otra versión de MLX podría no reproducir los bytes exactos.
- Es necesario pasar `--bits 4`; otro valor no cambia los pesos pero `acemusic` reportaría y usaría otro ancho para el drafter.
- El drafter DSpark no puede pre-cuantizarse sin modificar `acemusic`, ya que su loader solo lee el drafter en BF16.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible.
- Limitaciones de contexto e idioma: no se detallan; el soporte de 30 idiomas se refiere a letras y descripciones.
- Uso en producción: requiere verificar el cumplimiento de la licencia y la atribución obligatoria; el comando de servicio (`acemusic service start`) no fue probado por el autor de la conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cguldogan/ACE-Music-V1-Flash-MLX-4bit
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Versión 8-bit: https://huggingface.co/cguldogan/ACE-Music-V1-Flash-MLX-8bit
- Repositorio oficial en GitHub: https://github.com/ACE-Music/ACE-Music-V1-Flash
- Guía de instalación: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/INSTALL.md
- Sitio de ACE Music: https://acemusic.ai
- Licencia Apache 2.0 (Qwen3.5-2B-Base): LICENSE-APACHE-2.0.txt en el repositorio
