# cguldogan/ACE-Music-V1-Flash-MLX-4bit

## Resumen

ACE Music v1 Flash es un modelo de generación de música y canciones a partir de texto, desarrollado por TimeDomain, Inc. y publicado a través de acemusic.ai. Este repositorio concreto es una conversión no oficial a formato MLX de 4 bits, realizada por el usuario cguldogan, pensada para ejecutarse en Apple Silicon mediante el backend MLX del programa oficial `acemusic`. El modelo base recibe una descripción textual (caption) y una letra opcional con estructura de secciones, y genera audio estéreo a 48 kHz.

El sistema combina varios componentes: un modelo de lenguaje (derivado de Qwen3.5-2B-Base) que produce tokens musicales, un drafter DSpark para decodificación especulativa, un modelo DiT (diffusion transformer) y un decoder de audio. La innovación central que reivindica el paper asociado es el uso de una arquitectura en bucle ("loop is all you need"), donde el modelo de lenguaje, de 24 capas físicas, se expande en una disposición repetida para aumentar la profundidad efectiva sin incrementar el número de parámetros.

La relevancia de esta conversión es práctica: reduce el modelo de lenguaje de 3,93 GB en BF16 a 1,13 GB en 4 bits, y el total cargado en memoria en un Mac de 13,7 GB a 10,9 GB, manteniendo canciones bit-idénticas respecto al original cuantizado en carga. Está pensado para desarrolladores que quieran generar música localmente en equipos Apple sin renunciar a la fidelidad de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema multi-componente: modelo de lenguaje tipo Qwen3.5 (24 capas físicas, expandido en disposición en bucle), drafter DSpark, DiT y decoder de audio |
| Parametros totales | no disponible (el modelo de lenguaje deriva de Qwen3.5-2B-Base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (afinada, group size 64) sobre el modelo de lenguaje; existe versión 8 bits separada |
| Idiomas soportados | en, zh, ja, ko, es, pt, fr, de, ru, it, th, vi, id, sv, pl, ms, uk, ro, tl, hu, tr, da, cs, hi, nl, sr, af, bg, no, el |
| Licencia | ace-music-v1-flash-community-license (Model Derivative; uso comercial con condiciones) |
| Formato de pesos | safetensors (MLX), cuantizado 4 bits |

## Arquitectura y entrenamiento

El sistema no es un transformer único, sino un pipeline de varios modelos. El componente de lenguaje está basado en Qwen3.5-2B-Base (licencia Apache 2.0) y se estructura en 24 capas físicas que `acemusic` expande en una disposición en bucle; el título del paper asociado ("Loop Is All You Need for SOTA Music Generation") sugiere que esa repetición de capas es la clave del rendimiento. A partir del caption y la letra, el modelo de lenguaje genera tokens musicales (en el ejemplo de la model card, 605 tokens para una pieza de 24,2 s), que después pasan por un DiT y un decoder de audio para producir la onda final.

La conversión de este repositorio aplica `nn.quantize` de MLX (cuantización afinada, group size 64) sobre el modelo de lenguaje, replicando exactamente la operación que `acemusic` ejecuta en carga sobre los pesos BF16 oficiales. El drafter, el DiT y el decoder se copian sin cambios, porque el loader de `acemusic` solo lee el drafter en BF16 y lo cuantiza él mismo al ancho del modelo de lenguaje. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de canciones completas a partir de texto: acepta un caption descriptivo (estilo, instrumentación, tipo de voz) y letras con etiquetas de sección como `[verse]` y `[chorus]`.
- Control de duración y semilla: parámetros `--duration` y `--seed` para reproducibilidad; con la misma semilla y prompt la salida es determinista.
- Salida de audio estéreo a 48 kHz en formato WAV.
- Generación de tokens musicales mediante un modelo de lenguaje, seguida de síntesis con DiT y decoder.
- Decodificación especulativa mediante el drafter DSpark, que acelera la generación de tokens.
- Soporte multilingüe en 30 idiomas para el texto de entrada (caption y letras), incluyendo español, inglés, chino, japonés, coreano, francés, alemán y otros.
- Integración con el programa oficial `acemusic` tanto en modo CLI (`python -m acemusic.generate`) como en modo servicio (`acemusic service start`).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Prototipado musical local en Mac: un compositor puede generar maquetas de 30 segundos con estructura verso-estribillo en un Apple M4 Pro con 64 GB, usando el backend MLX y sin conexión a servicios externos.
- Generación de bandas sonoras para vídeo y juegos: el control de caption permite fijar género e instrumentación, y la salida a 48 kHz estéreo es directamente utilizable en montaje.
- Iteración creativa con semillas reproducibles: al ser determinista con la misma semilla, un equipo puede comparar variantes de letra manteniendo el resto de parámetros fijos.
- Investigación en generación musical: el repositorio permite estudiar el efecto de la cuantización 4 bits frente a BF16 con salidas bit-idénticas, útil para analizar robustez de cuantización en pipelines multimodelo.
- Despliegue en estaciones de trabajo Apple Silicon: el menor pico de memoria al cargar el modelo de lenguaje (1,23 GiB frente a 4,06 GiB) facilita ejecutar el sistema en equipos con RAM limitada.
- Creación de contenido multilingüe: las letras pueden escribirse en cualquiera de los 30 idiomas soportados, lo que sirve para adaptar canciones a mercados locales.
- Educación y demos: el modo servicio de `acemusic` permite exponer una API local para talleres o demostraciones de generación de música por texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta verificaciones de equivalencia técnica:

| Metrica | Este repo (4 bits) | Carpeta oficial (BF16, cuantizada en carga) |
|---|---|---|
| Modelo de lenguaje (`lm/`) | 1,13 GB | 3,93 GB |
| Total cargado en el Mac | 10,9 GB | 13,7 GB |
| Pico de memoria al cargar el LM | 1,23 GiB | 4,06 GiB |
| Canción con mismo prompt y semilla | bit-idéntica | referencia |
| Parámetros comparados en forward pass | 924 iguales | referencia |

## Requisitos de hardware

- Plataforma: exclusivamente Apple Silicon (backend MLX); no funciona en GPU NVIDIA ni en CPU x86 con este repositorio.
- Memoria: el sistema completo ocupa 10,9 GB en disco y requiere cargar en memoria el modelo de lenguaje, el drafter, el DiT y el decoder; se probó en un Apple M4 Pro con 64 GB de RAM unificada.
- VRAM/RAM estimada: no se especifica un mínimo oficial; por el tamaño total (10,9 GB) y el pico de carga del LM (1,23 GiB), se necesita un Mac con al menos 16 GB de memoria unificada, aunque no está validado.
- GPU recomendadas: Apple M-series (M4 Pro validado); no hay datos para M1, M2, M3 ni para chips Ultra.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon; no aplica a RTX 4090 ni A100/H100 con este formato.
- Opciones de despliegue: programa oficial `acemusic` (CLI y modo servicio) con backend MLX; requiere instalar desde fuente con `uv sync --extra mlx`.
- Versiones validadas: MLX 0.32.5, mlx-lm 0.32.2, mlx-dspark 0.21.3, `acemusic` en el commit 54cc099.
- Latencia y throughput: no disponibles; la model card no reporta tiempos de generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE Music v1 Flash MLX 4-bit (este repo) | LM derivado de Qwen3.5-2B; total no disponible | no disponible | MLX safetensors 4 bits | ace-music-v1-flash-community-license | Hugging Face, conversión no oficial |
| ACE Music v1 Flash MLX 8-bit | LM derivado de Qwen3.5-2B; total no disponible | no disponible | MLX safetensors 8 bits | ace-music-v1-flash-community-license | Hugging Face (cguldogan) |
| ACE Music v1 Flash oficial (BF16) | LM derivado de Qwen3.5-2B; total no disponible | no disponible | safetensors BF16 | ace-music-v1-flash-community-license | Hugging Face (ACE-Music) |

No se dispone de información sobre otros modelos de generación de música comparables (como alternativas de otros proveedores) en la documentación proporcionada, por lo que no se incluyen en la tabla.

## Limitaciones y advertencias

- Conversión no oficial: no está hecha, respaldada ni validada por ACE Music / TimeDomain, Inc.; el soporte y la garantía de calidad recaen en el autor de la conversión.
- Solo Apple Silicon: el formato MLX no es portable a CUDA ni a CPU genérica; limita el despliegue en servidores tradicionales.
- Licencia restrictiva: los pesos son un Model Derivative bajo la ACE Music v1 Flash Community License; un producto o servicio construido sobre ellos debe mostrar "ACE Music" enlazado a https://acemusic.ai, y ofrecer generación de música como servicio requiere una licencia separada de ACE Music (sección 4.3).
- Dependencia de versiones: los kernels de cuantización de MLX pueden cambiar entre releases, por lo que otra versión de MLX podría no reproducir los bytes exactos de salida.
- Parámetro `--bits 4` obligatorio: si se pasa otro valor, el modelo de lenguaje permanece en 4 bits pero `acemusic` usaría otro ancho para el drafter, alterando el comportamiento.
- El drafter no puede pre-cuantizarse: el loader de `acemusic` solo lee el drafter en BF16, lo que impide reducir más el peso del sistema sin modificar el programa.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo generativo de audio, puede producir letras o estructuras no solicitadas.
- Idiomas: aunque se listan 30 idiomas, no hay evaluación publicada de calidad por idioma, por lo que el rendimiento en lenguas menos representadas es incierto.
- Modo servicio no probado: la model card indica que el comando `acemusic service start` no fue testeado en esta conversión.
- Sin benchmarks: no hay métricas objetivas de calidad musical, fidelidad al prompt ni latencia, lo que dificulta comparaciones rigurosas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cguldogan/ACE-Music-V1-Flash-MLX-4bit
- Versión 8 bits: https://huggingface.co/cguldogan/ACE-Music-V1-Flash-MLX-8bit
- Modelo base oficial: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Repositorio GitHub oficial: https://github.com/ACE-Music/ACE-Music-V1-Flash
- Guía de instalación: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/INSTALL.md
- Sitio web: https://acemusic.ai
- Licencia: LICENSE (en el repositorio)
- Aviso de modificaciones: NOTICE (en el repositorio)
- Licencia Apache 2.0 del LM base: LICENSE-APACHE-2.0.txt (en el repositorio)
