# HoppouAI/Runo-Models

## Resumen

Runo-Models es un repositorio de pesos en formato GGUF que reúne todos los modelos necesarios para ejecutar Runo y runo.cpp, un stack de generación musical por IA desarrollado por HoppouAI. No es un modelo único, sino una colección de componentes: el planificador/compositor ACE Music v1 Flash (en variantes de 16, 8 y 4 bits), el modelo de renderizado DiT, el decodificador de audio, el sistema YuE2 para generar partituras cantadas, modelos de escucha (transcripción, tokenización y alineado de letras) y divisores de pistas (stem splitters) basados en BS-RoFormer.

Su relevancia radica en que agrupa en un solo lugar los pesos convertidos específicamente para runo.cpp, incluyendo fine-tunes propios de ACE-Step 1.5 XL y traductores de latentes entre YuE2 y Flash. El repositorio ocupa 117,7 GB y está pensado para descargarse de forma selectiva por carpetas (`flash/`, `yue2/`, `common/` y raíz), de modo que el usuario solo obtiene los componentes que necesita.

La licencia es mixta ("mixed"), ya que cada componente proviene de un proyecto con condiciones distintas (ACE-Step, ACE Music, YuE2, BS-RoFormer y contribuciones de terceros). No se declaran idiomas soportados ni pipeline estándar de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixta: LM compositor (transformer) + DiT + decoder de audio + VAE + modelos de escucha (SheetSage2, MERT, CTC) + BS-RoFormer para separación de pistas |
| Parametros totales | No disponible (el repositorio contiene múltiples modelos; YuE2 3B y FTW 4.6B son los tamaños explícitos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF en F16, Q8_0 y Q4_K_M (según componente); safetensors para el LoRA audiotok |
| Idiomas soportados | No disponible |
| Licencia | Mixta ("mixed", license: other) |
| Formato de pesos | GGUF (mayoría), safetensors (audiotok-lora) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo propio desde cero, sino que convierte y empaqueta modelos existentes para el motor runo.cpp. El componente central, ACE Music v1 Flash, se divide en un compositor LM (que planifica la canción, escribe la partitura y genera los tokens musicales), un modelo DiT que renderiza esos tokens y un decoder que transforma el latente renderizado en audio. Se ofrecen variantes del compositor en 16, 8 y 4 bits, además de un drafter Q8_0 para decodificación especulativa (composición más rápida), un LoRA audiotok que permite al compositor "escuchar" audio y dos compositores alternativos (King Balance y King Diverse) derivados de post-entrenamientos de la comunidad.

YuE2 sigue un esquema distinto: escribe una partitura (lead sheet) y la canta, apoyándose en un VAE para la síntesis. La carpeta `common/` contiene los modelos de escucha compartidos: SheetSage2 y SheetSage2-Refined para transcribir canciones a partitura, tokenizadores de audio (MERT estándar, Wannabe V3 y un tokenizador afinado propio de Flash) y un alineador CTC de letras que marca los tiempos de cada línea para letras sincronizadas. La raíz incluye fine-tunes XL de ACE-Step 1.5 (HoppouAI Fast V1, V1, V2 y Turbo Studio) y cinco modelos BS-RoFormer para separación de pistas (voces/instrumental, karaoke, 6 stems, dereverb y MVSEP mega).

No se detallan en la información disponible los volúmenes de datos de entrenamiento, la composición de los datasets ni si hubo RLHF o DPO en los modelos originales.

## Capacidades

- Generación de música a partir de texto (text-to-music) mediante ACE Music v1 Flash y ACE-Step 1.5.
- Planificación de canción completa: estructura, partitura y tokens musicales antes del renderizado.
- Canto con letra mediante YuE2 y su fine-tune FTW 4.6B.
- Transcripción de audio a partitura con SheetSage2 y SheetSage2-Refined.
- Tokenización de audio para comprensión de canciones (MERT, Wannabe V3, Flash tokenizer).
- Alineado temporal de letras para letras sincronizadas (lyrics-ctc).
- Separación de pistas: voces/instrumental, karaoke, 6 stems, eliminación de reverberación y separación mega (BS-RoFormer).
- Covers y referencias: el encoder MS2 convierte una canción real en latentes de Flash.
- Traducción de latentes entre YuE2 y Flash.
- Decodificación especulativa mediante drafter para acelerar la composición.
- Filtro opcional de siseo (hiss filter) sobre canciones terminadas.
- Modo "escucha": el LoRA audiotok permite al compositor procesar audio de entrada.

## Casos de uso

- Generación de canciones completas desde una descripción textual: usando el compositor LM (lm-Q8_0 o lm-Q4_K_M), el DiT y el decoder, Flash planifica la estructura, escribe la partitura y renderiza el audio final; es el flujo principal del stack Runo.
- Creación de covers: el encoder MS2 convierte una canción existente en latentes de Flash, que luego se re-renderizan con el DiT para producir una versión nueva manteniendo la referencia melódica.
- Canciones cantadas con letra: YuE2 (3B o FTW 4.6B) escribe la partitura y la interpreta vocalmente, útil para prototipos de temas con letra antes de una producción real.
- Transcripción musical automática: SheetSage2-Refined convierte una grabación en partitura, lo que permite digitalizar ideas, generar tablaturas o alimentar pipelines de análisis musical.
- Generación de letras sincronizadas: lyrics-ctc marca el tiempo de cada línea, adecuado para karaoke, subtítulos o visualizadores de letras.
- Separación de pistas para producción: los modelos BS-RoFormer permiten extraer voces, instrumental, 6 stems o eliminar reverberación de una mezcla, integrable en flujos de remezcla o masterización.
- Aceleración de la composición en producción: el drafter Q8_0 habilita decodificación especulativa para reducir el tiempo de generación de tokens musicales en servidores con presupuesto de latencia ajustado.
- Experimentación con variantes de compositor: King Balance y King Diverse ofrecen estilos de planificación alternativos sin cambiar el resto del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada, pero por componente se puede acotar: el compositor LM ocupa entre 1,6 GB (Q4_K_M) y 4,1 GB (16 bits); el DiT 5,9 GB; el decoder 0,7 GB; YuE2 3B Q8_0 3,8 GB y FTW 4,6B Q8_0 4,9 GB; los modelos de escucha entre 0,9 y 1,4 GB cada uno; los fine-tunes XL de ACE-Step 1.5 Q8_0 5,3 GB cada uno; los splitters BS-RoFormer entre 0,10 y 1,4 GB.
- Un flujo mínimo de Flash (compositor Q4 + DiT + decoder) suma aproximadamente 8,2 GB de pesos, por lo que cabe en GPUs consumer de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) con margen para activaciones.
- Un flujo completo con compositor de 16 bits, DiT, decoder, drafter y modelos de escucha supera con facilidad los 16-20 GB, lo que recomienda GPUs de 24 GB (RTX 4090, RTX 3090) o profesionales (A100, H100) para pipelines completos.
- Opciones de despliegue: el stack está diseñado para runo.cpp; los pesos GGUF son específicos de ese motor y no cargan en otras implementaciones GGUF de YuE2 o Flash (el autor lo advierte explícitamente). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el drafter sugiere que la decodificación especulativa se usa para mejorar el rendimiento de composición, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Runo-Models (HoppouAI) | Colección GGUF para generación musical (Flash, YuE2, splitters, escucha) | Múltiples (YuE2 3B y FTW 4.6B explícitos) | No disponible | Mixta | Hugging Face, 117,7 GB |
| Serveurperso/ACE-Step-1.5-GGUF | Conversiones GGUF de ACE-Step 1.5 (turbo, sft, base, XL, composers, text encoder, VAE) | No disponible | No disponible | Según ACE-Step | Hugging Face |
| ACE-Step 1.5 (original) | Modelo de generación musical | No disponible | No disponible | Según proyecto ACE-Step | GitHub y Hugging Face |
| YuE2 (original) | Modelo text-to-music con canto | 3B (y fine-tune FTW 4.6B) | No disponible | Según proyecto YuE2 | Hugging Face |

La diferencia clave de Runo-Models frente a las conversiones estándar es que sus GGUF usan un layout de tensores propio de runo.cpp, incompatible con otras builds GGUF de YuE2 y Flash. Además, incluye componentes que no aloja nadie más (traductor de latentes, tokenizador afinado de Flash, fine-tunes XL propios y compositores alternativos).

## Limitaciones y advertencias

- Los pesos GGUF están convertidos específicamente para runo.cpp: no cargan en otras implementaciones GGUF de YuE2 o Flash, y viceversa.
- La licencia es mixta y cada componente arrastra condiciones distintas (ACE-Step, ACE Music, YuE2, BS-RoFormer, contribuciones de terceros); es necesario revisar cada licencia antes de uso comercial.
- El repositorio no declara idiomas soportados ni pipeline estándar, lo que complica la integración con herramientas de Hugging Face.
- El tamaño total (117,7 GB) obliga a descargas selectivas por carpeta; descargar todo el repositorio sin filtrar puede ser inviable en muchos entornos.
- No hay benchmarks publicados, por lo que el rendimiento cualitativo frente a alternativas debe evaluarse empíricamente.
- Al tratarse de una colección de modelos de terceros convertidos, la calidad y los sesgos dependen de cada modelo original (ACE Music, YuE2, SheetSage2, BS-RoFormer).
- El autor advierte que el filtro de siseo y otros componentes opcionales son añadidos propios sin validación publicada.
- El repositorio tiene muy pocas descargas (1973) y un solo "like", lo que sugiere una comunidad pequeña y poca validación externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HoppouAI/Runo-Models
- Proyecto Runo: https://github.com/HoppouAI/Runo
- Motor runo.cpp: https://github.com/HoppouAI/runo.cpp
- ACE-Step 1.5: https://github.com/ace-step/ACE-Step-1.5
- Conversiones GGUF de ACE-Step 1.5 por Serveurperso: https://huggingface.co/Serveurperso/ACE-Step-1.5-GGUF
- ACE Music: https://acemusic.ai
- AceSpecEncoderV2 (romananderson): https://huggingface.co/romananderson/ACE-Music-V1-Flash-utils
- MS2 Latent Encoder (mcnameface): https://huggingface.co/mcnameface/ACE-Music-v1-Flash-MS2-Latent-Encoder
- Hissyfilter (mcnameface): https://huggingface.co/mcnameface/ACE-Music-v1-Flash-hissyfilter
- King Balance (longyu1315): https://huggingface.co/longyu1315/king-balance-preview
