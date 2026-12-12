# cguldogan/ACE-Music-V1-Flash-MLX-8bit

## Resumen

ACE Music V1 Flash MLX 8-bit es una conversión no oficial del modelo de generación de música y canciones ACE Music V1 Flash, desarrollado por TimeDomain, Inc. (acemusic.ai), adaptada para ejecutarse en Apple Silicon mediante el framework MLX. El repositorio, publicado por el usuario cguldogan, contiene los pesos del modelo de lenguaje ya cuantizados a 8 bits, de modo que el programa oficial `acemusic` no tenga que cuantizarlos en cada carga. El objetivo es reducir el tamano de descarga (1,8 GB menos) y el pico de memoria del modelo de lenguaje, manteniendo canciones bit a bit idénticas a las del repositorio oficial.

El modelo base es un sistema de generación texto-a-audio que produce canciones completas a 48 kHz estéreo a partir de una descripción textual (caption) y una letra con etiquetas de estructura como verso y estribillo. Internamente combina un modelo de lenguaje derivado de Qwen3.5-2B-Base (24 capas físicas, ampliado a una disposición en bucle), un drafter DSpark para decodificación especulativa, un modelo DiT y un decodificador de audio. Soporta 30 idiomas y una ventana de generación controlada por el parámetro de duración.

Esta ficha es relevante para desarrolladores que quieran ejecutar generación musical local en Macs con Apple Silicon sin depender de servicios en la nube, y para quienes necesiten evaluar el coste de memoria y los requisitos de licencia antes de integrar el modelo en un producto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje tipo transformer (Qwen3.5-2B-Base, 24 capas físicas en disposición en bucle) + drafter DSpark + DiT + decodificador de audio |
| Parámetros totales | no disponible (el modelo de lenguaje derivado de Qwen3.5-2B-Base; el total del sistema no se especifica) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits (afín, group size 64); existe variante de 4 bits en cguldogan/ACE-Music-V1-Flash-MLX-4bit |
| Idiomas soportados | en, zh, ja, ko, es, pt, fr, de, ru, it, th, vi, id, sv, pl, ms, uk, ro, tl, hu, tr, da, cs, hi, nl, sr, af, bg, no, el (30 idiomas) |
| Licencia | ace-music-v1-flash-community-license (ACE Music v1 Flash Community License Agreement, Copyright © 2026 TimeDomain, Inc.) |
| Formato de pesos | safetensors (MLX), cuantizados a 8 bits; drafter, DiT y decoder en BF16 sin modificar |

## Arquitectura y entrenamiento

El sistema completo se compone de cuatro bloques: un modelo de lenguaje (`lm/`) que genera tokens musicales, un drafter DSpark (`drafter/`) para decodificación especulativa, un modelo DiT (`dit/`) y un decodificador de audio (`decoder/`) que produce la onda final a 48 kHz estéreo. El modelo de lenguaje deriva de Qwen3.5-2B-Base y se expande a una disposición en bucle ("Loop Is All You Need", según el título del artículo de referencia), una innovación que el autor del modelo base presenta como clave para el estado del arte en generación musical.

Esta conversión concreta solo modifica el modelo de lenguaje: lo cuantiza una vez con la misma llamada MLX que ejecuta `acemusic` (`nn.quantize`, afín, group size 64) en lugar de cuantizarlo en cada carga. El resto de archivos (drafter, DiT, decoder, `config.json`) son copias sin cambios del repositorio oficial. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de canciones completas a partir de texto: acepta una caption descriptiva y letras con etiquetas de estructura (por ejemplo `[verse]`, `[chorus]`).
- Salida de audio a 48 kHz estéreo en formato WAV.
- Control de duración mediante el parámetro `--duration` y de semilla mediante `--seed` para reproducibilidad.
- Decodificación especulativa mediante el drafter DSpark, que puede desactivarse con `--draft-text 0 --draft-music 0`.
- Soporte multilingüe en 30 idiomas, incluyendo español, inglés, chino, japonés, coreano, portugués, francés, alemán, ruso, italiano, hindi y neerlandés, entre otros.
- Ejecución local en Apple Silicon mediante el backend MLX del programa `acemusic`.
- No se documentan capacidades de tool calling, agentes ni visión en la información disponible.

## Casos de uso

- Producción musical local en Mac: un compositor puede generar maquetas de canciones de 30 segundos o más con una caption y letras propias, ejecutando todo en un Apple M4 Pro sin enviar datos a la nube.
- Prototipado rápido de ideas musicales: con `--seed` fijo se obtienen resultados reproducibles, lo que permite iterar sobre variaciones de caption y letra manteniendo coherencia entre versiones.
- Generación de música de fondo para vídeo o pódcast: el control de duración y la salida estéreo a 48 kHz permiten integrar las pistas directamente en flujos de postproducción.
- Investigación en generación musical: al ser una conversión verificada bit a bit contra el modelo oficial, sirve como referencia para estudiar el efecto de la cuantización en modelos de audio.
- Desarrollo de aplicaciones de karaoke o educación musical: las etiquetas de estructura en las letras permiten generar secciones diferenciadas (verso, estribillo) y trabajar con letras multilingües en 30 idiomas.
- Evaluación de despliegue en hardware de consumo: con drafting desactivado, el modelo de lenguaje solo ocupa 2,13 GiB de pico, lo que permite probar el sistema en Macs con memoria unificada moderada.
- Integración en un servicio local: el programa `acemusic` puede arrancarse como servicio (`acemusic service start --backend mlx --bits 8`), aunque el autor indica que ese comando no fue probado en esta conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente documenta verificaciones de equivalencia:

| Verificación | Resultado |
|---|---|
| Parámetros del modelo de lenguaje (924) | Idénticos entre el repositorio oficial cuantizado en carga y esta conversión |
| Logits de una pasada forward | Idénticos |
| Canción generada (misma caption y semilla) | 739 tokens musicales, `audio.f32` y `music.wav` de 29,6 s byte a byte idénticos |
| Tamano del modelo de lenguaje | 2,11 GB (8 bits) frente a 3,93 GB (BF16 oficial) |
| Total cargado en el Mac | 11,9 GB frente a 13,7 GB |
| Pico de memoria con drafting por defecto | 6,47 GiB (igual en ambos casos, lo fija el drafter BF16) |
| Pico de memoria sin drafting | 2,13 GiB frente a 4,23 GiB |
| Tiempo de carga | Aproximadamente 2 s en ambos casos |

## Requisitos de hardware

- Plataforma: Apple Silicon exclusivamente (backend MLX); no funciona en GPU NVIDIA ni CPU x86 convencional.
- Memoria unificada: el sistema completo con drafting por defecto alcanza un pico de 6,47 GiB; sin drafting, el modelo de lenguaje solo requiere 2,13 GiB.
- Hardware de referencia probado: Apple M4 Pro con 64 GB de memoria unificada.
- Despliegue: programa `acemusic` instalado desde el repositorio oficial con el extra MLX (`uv sync --extra mlx`); versiones probadas: MLX 0.32.5, mlx-lm 0.32.2 y mlx-dspark 0.21.3.
- Latencia y throughput: no disponibles; la model card no reporta tiempos de generación por canción.
- Alternativa de menor tamano: existe una variante de 4 bits en cguldogan/ACE-Music-V1-Flash-MLX-4bit para equipos con menos memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ACE Music V1 Flash MLX 8-bit (esta conversión) | no disponible (LM derivado de Qwen3.5-2B-Base) | no disponible | ace-music-v1-flash-community-license | Hugging Face, solo Apple Silicon | Canciones bit a bit idénticas al oficial; 11,9 GB cargados |
| ACE Music V1 Flash (oficial, BF16) | no disponible (LM derivado de Qwen3.5-2B-Base) | no disponible | ace-music-v1-flash-community-license | Hugging Face | 13,7 GB cargados; cuantiza en cada carga |
| ACE Music V1 Flash MLX 4-bit | no disponible | no disponible | ace-music-v1-flash-community-license | Hugging Face | Variante de menor tamano del mismo autor |
| Otros modelos texto-a-música | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Conversión no oficial: no está hecha, respaldada ni validada por ACE Music ni por TimeDomain, Inc.; el autor lo indica explícitamente.
- Solo Apple Silicon: depende del backend MLX del programa `acemusic`; no es portable a otros entornos sin reconversión.
- Obligación de pasar `--bits 8`: otro valor no cambia los pesos del modelo de lenguaje pero altera cómo `acemusic` reporta y usa el drafter, lo que puede producir resultados distintos.
- Reproducibilidad dependiente de la versión de MLX: los kernels de cuantización pueden cambiar entre versiones, por lo que otra versión de MLX podría no reproducir los mismos bytes.
- Licencia restrictiva: el uso comercial requiere mostrar "ACE Music" enlazado a https://acemusic.ai (sección 3); ofrecer generación musical como servicio exige una licencia separada de ACE Music (sección 4.3).
- Política de uso aceptable: la licencia incluye un Acceptable Use Policy (Exhibit A) que condiciona los usos permitidos.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo generativo de audio, la calidad y adecuación de las letras generadas no está garantizada.
- Sin datos de benchmarks de calidad musical ni de rendimiento por canción en la información proporcionada.
- El comando de servicio (`acemusic service start`) no fue probado por el autor de la conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cguldogan/ACE-Music-V1-Flash-MLX-8bit
- Modelo base oficial: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Variante de 4 bits: https://huggingface.co/cguldogan/ACE-Music-V1-Flash-MLX-4bit
- Repositorio GitHub del programa: https://github.com/ACE-Music/ACE-Music-V1-Flash
- Guía de instalación: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/INSTALL.md
- Sitio web del modelo: https://acemusic.ai
- Licencia del modelo base (Apache 2.0 para el LM derivado de Qwen3.5-2B-Base): https://huggingface.co/cguldogan/ACE-Music-V1-Flash-MLX-8bit/blob/main/LICENSE-APACHE-2.0.txt
