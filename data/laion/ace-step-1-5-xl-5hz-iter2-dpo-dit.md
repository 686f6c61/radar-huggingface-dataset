# laion/ACE-Step-1.5-XL-5Hz-Iter2-DPO-DiT

## Resumen

ACE-Step-1.5-XL-5Hz-Iter2-DPO-DiT es la segunda iteración ("Iter-2") del Diffusion Transformer (DiT) de 4.200 millones de parámetros (4,17B en BF16) perteneciente a la familia ACE-Step 1.5 XL de LAION, un modelo de generación de música a partir de texto (text-to-music) que utiliza una arquitectura de difusión con flow matching operando a una frecuencia nativa de 5 Hz. Se trata de un ajuste fino con DPO en la política (on-policy) sobre el checkpoint base `ACE-Step-1.5-XL-5Hz-Native-Baseline-DPO`, combinado con adaptadores DoRA de rango 128, cuyo objetivo es alinear la generación de audio con preferencias humanas y métricas estéticas automáticas.

El modelo resuelve el problema específico de la calidad perceptual y la adherencia a la instrucción en la generación musical de larga duración: la model card documenta una evaluación ciega a 76 segundos sobre 12 pistas estéreo a 192 kHz con 5 ejes de crítica de productor y masterización, donde las variantes Iter-2 superan a Iter-1 en 3 de 4 géneros (victoria 3-1) con incrementos de +1,37 a +1,42 puntos sobre 10. Es relevante porque ilustra un pipeline completo de auto-mejora on-policy con recompensa compuesta de cuatro pilares (estética de género, adherencia a prompt y género vocal, calidad AudioBox y limpieza espectral), y porque muestra correcciones medibles en problemas concretos como el inicio en frío (`t=0`) y los errores de género vocal.

La licencia es Apache 2.0, el repositorio pesa 9,6 GB y el modelo se publicó el 26 de diciembre de 2026. El tag `multilingual` está presente, aunque la model card no declara una lista explícita de idiomas soportados para el modelo en sí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con flow matching y frecuencia nativa de 5 Hz; ajuste con DPO on-policy y adaptadores DoRA (r=128) |
| Parametros totales | 4,17B en BF16 (etiquetado como 4.2B en la model card; el componente LM acompañante es de 4,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; el modelo genera audio de hasta 60-76 segundos de duración con el LM acompañante |
| Tipos de cuantizacion | no disponible en la información proporcionada (los pesos publicados son BF16) |
| Idiomas soportados | No hay lista explícita en el modelo; el pipeline de datos menciona 19 idiomas y 497 subgéneros LAION, y los muestras de evaluación cubren EN, DE, FR y NL |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer que emplea formulación de flow matching y opera en una representación temporal de 5 Hz. La iteración Iter-2 se obtiene mediante ajuste DPO (Direct Preference Optimization) on-policy sobre el checkpoint Iter-1 (`ACE-Step-1.5-XL-5Hz-Native-Baseline-DPO`), con adaptadores DoRA de rango 128 entrenados en FP32 real y luego fusionados (se reporta `merge_parity_cos = 0,999867` y `DoRA_moved = 100%`). El entrenamiento se realizó en 32 GPU H100 en 9,8 minutos, con 2,0 épocas y 216 pasos; la precisión de validación en cobertura 5 Hz pasó del 0% al 100%.

El pipeline on-policy ("Iter-2") generó 1.423 grupos (11.384 canciones completas de 60 s) con el DiT Iter-1 y un LM a 5 Hz sin tocar, cubriendo 497 subgéneros LAION y 19 idiomas, con balance de género vocal entre solista femenina, solista masculina y dúos. Las preferencias se puntuaron con una recompensa compuesta de cuatro pilares: 48% MLP estético por género sobre 497 categorías (`laion/clap2m-music-aesthetics-497`), 20% adherencia a prompt y género vocal/dúo (CLAP2-medium AudioXL + detector de género/mezzos en 4 ventanas con penalización de 0,55 por género incorrecto), 20% estética meta AudioBox (0,55·CE + 0,45·PQ) y 12% limpieza ligera (anti-fizz en 5-14 kHz, control en 16-20 kHz, Kurt6k, SideHF estéreo y guardia de inicio limpio en `t=0`), más una guardia de WER de letras con Whisper. De ahí se minaron 6.947 pares de entrenamiento y 415 de validación para el DiT, con margen medio de estética de +0,634 (2,153 frente a 1,519). El LM acompañante de 4,2B se entrenó con LoRA r=32 sobre canciones completas estructuradas, con `embed_tokens` y `lm_head` congelados al 100% (delta de NLL de 7,1660 a 7,1658).

## Capacidades

- Generación de música a partir de texto (text-to-music) con flow matching a 5 Hz, hasta audio de 60-76 segundos en estéreo a 192 kHz en los muestras de evaluación.
- Control por prompt de género musical y subgénero, dados los 497 subgéneros LAION usados en el entrenamiento de preferencias.
- Adherencia a género vocal (voz femenina, masculina y dúos) con un detector específico; se reporta corrección de un fallo de voz masculina errónea en `metal_en` (de 3,0/10 a 9,6/10).
- Guardia de inicio limpio en `t=0` para evitar arranques en frío abruptos y chasquidos vocales de pre-roll.
- Control de calidad de mezcla: métricas de limpieza espectral (anti-hiss en 16-20 kHz, anti-fizz en 5-14 kHz), estéreo `SideHF` y preservación de contenido en alta frecuencia (`HF16-20`).
- Generación multilingüe: el pipeline de entrenamiento cubre 19 idiomas; los muestras verificados incluyen inglés, alemán, francés y neerlandés.
- Soporte de letras (vocal/lyrics): el pipeline incluye una guardia de WER de letras con Whisper.
- No hay información sobre tool calling, function calling, agentes o razonamiento multi-paso: es un modelo generativo de audio, no un LLM conversacional.
- No se menciona soporte de visión ni de audio de entrada (audio-to-audio) en la información disponible.

## Casos de uso

- Producción musical asistida y generación de borradores: el modelo puede producir pistas completas de 60-76 s en estéreo a 192 kHz a partir de una descripción textual de género, instrumentación y tipo de voz, lo que permite iterar rápidamente sobre ideas antes de pasar a DAW.
- Generación de música de fondo para vídeo y publicidad: con control sobre subgénero y limpieza espectral verificada (anti-hiss, SideHF), es adecuado para bandas sonoras de contenido corto donde la calidad de mezcla y la ausencia de artefactos en alta frecuencia son críticos.
- Prototipado de jingles y canciones con voz cantada en varios idiomas: el pipeline cubre 19 idiomas y evalúa adherencia de género vocal, por lo que sirve para explorar variantes de voz (solista femenina, masculina o dúo) antes de una grabación real.
- Aplicaciones de accesibilidad y terapia ocupacional: generar música personalizada por estado de ánimo o género para usuarios con dificultades para buscar o seleccionar música, aprovechando la ventana de generación de 60 s.
- Investigación en alineamiento de modelos generativos de audio: el checkpoint y el código de entrenamiento DPO/DoRA publicados permiten reproducir el pipeline on-policy y estudiar recompensas compuestas en generación de música.
- Benchmarking de modelos text-to-music: el modelo y su showcase de 28 canciones sirven como referencia cuantitativa para comparar métricas AudioBox PQ/CE, AES top-1, CLAP2-M y limpieza espectral frente a otros sistemas.
- Generación de material para librerías musicales etiquetadas: al estar entrenado sobre 497 subgéneros y 19 idiomas, puede usarse para poblar catálogos sintéticos con etiquetas de género conocidas.

## Benchmarks y rendimiento

La model card publica dos evaluaciones: una audición ciega a 12 pistas completas de 76 s (4 géneros × 3 brazos) con 5 ejes de crítica, y una comparación sobre 28 canciones del showcase (7 géneros × EN/DE/FR/NL).

Audición ciega (puntuación media sobre 10):

| Brazo | jazz_de | metal_en | chess_duet_en | jazz_en | Media 4 canciones | Intro / t=0 | Limpieza de mezcla | Adherencia vocal/género |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Iter-2 Full (DPO LM + DPO DiT, cs=0.65) | 8,54 | 8,14 | 7,42 | 8,48 | 8,15 | 8,73 | 7,70 | 8,00 |
| Iter-2 DiT (LM sin tocar + DPO DiT, cs=0.65) | 7,72 | 8,52 | 6,70 | 9,44 | 8,10 | 7,35 | 8,43 | 8,65 |
| Iter-1 (5Hz-Native-Baseline-DPO) | 5,96 | 6,76 | 7,72 | 6,48 | 6,73 | 6,30 | 7,13 | 6,28 |

Comparativa sobre 28 canciones del showcase:

| Brazo | AudioBox PQ ↑ | AudioBox CE ↑ | 497-AES top1 / tgt ↑ | CLAP2-M Prompt ↑ | Anti-Hiss ↑ | HF16-20 ↓ | Stereo SideHF ↑ | Clean-Start ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Iter-1 (lm_cs065_blend) | 8,141 | 7,425 | 3,182 / — | — | 0,585 | -34,58 dB | 0,0492 | — |
| Iter-2 DiT + LM sin tocar (cs=0.65) | 8,153 | 7,451 | 4,175 / 2,827 | 0,2867 | 0,647 | -40,51 dB | 0,0571 | 0,948 |
| Iter-2 Full (cs=0.65) | 8,201 | 7,496 | 4,171 / 2,874 | 0,2875 | 0,660 | -41,71 dB | 0,0600 | 0,952 |
| Iter-2 Full (cs=0.50) | 8,195 | 7,492 | 4,175 / 2,890 | 0,2874 | 0,662 | -41,51 dB | 0,0579 | 0,957 |

Datos de entrenamiento publicados: cover val acc 5-Hz del 0% al 100,0% en el DiT; exactitud del DPO del LM del 0% al 53,91%; NLL de ventana 7,1660 → 7,1658; paridad de fusión cos = 0,999867 (DiT) y 0,999982 (LM). No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible, por tratarse de un modelo de audio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,17B parámetros en BF16, los pesos ocupan aproximadamente 8,3 GB, más el LM acompañante de 4,2B BF16 (~8,4 GB adicionales), por lo que el pipeline completo puede requerir del orden de 16-20 GB de VRAM o más según los tensores intermedios de difusión.
- GPU recomendadas: el entrenamiento se documenta en 32 GPU H100; para inferencia no se dan recomendaciones específicas en la información disponible.
- Cabe en GPU consumer: probablemente sí en GPU de 24 GB (clase RTX 4090) en BF16 para el DiT solo, aunque los requisitos exactos de memoria para el pipeline con LM no están documentados.
- Opciones de despliegue: no se documentan en la información disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI, que en todo caso no son aplicables de forma directa a un DiT de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step-1.5-XL-5Hz-Iter2-DPO-DiT (este) | 4,17B (DiT) + 4,2B (LM) | 60-76 s de audio a 5 Hz | Media ciega 8,15/10; AudioBox PQ 8,201 | Apache 2.0 | Hugging Face, público |
| ACE-Step-1.5-XL-5Hz-Iter2-DPO-LM-4B | 4,2B (LM, LoRA r=32) | 60 s por canción | Complementario al DiT; exactitud DPO 53,91% | No disponible en la información | Hugging Face, público |
| ACE-Step-1.5-XL-5Hz-Native-Baseline-DPO (Iter-1) | No disponible (mismo linaje, presumiblemente ~4B) | 60-76 s | Media ciega 6,73/10; AudioBox PQ 8,141 | Apache 2.0 (según tags del linaje) | Hugging Face, público |
| Otros modelos text-to-music | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han proporcionado datos de modelos comparables externos (como MusicGen, Stable Audio o similares) en la información disponible.

## Limitaciones y advertencias

- Riesgo de artefactos y alucinación en el sentido de "invención": el modelo puede producir voz masculina cuando se pide femenina (documentado en Iter-1 con `metal_en` a 3,0/10, corregido en Iter-2 hasta 9,6/10), letras incorrectas o desviaciones del prompt; por eso el pipeline incluye guardias de WER de Whisper y de adherencia CLAP.
- Inicio en frío y pre-roll: Iter-1 presentaba arranques abruptos en `t=0` con chasquidos vocales; Iter-2 mejora el `t=0` a 8,73/10 pero no se garantiza la eliminación total del problema.
- Duración limitada: el entrenamiento se realizó sobre canciones completas de 60 s y los muestras de evaluación son de 76 s; no hay datos de generación coherente más allá de esa duración.
- Idiomas: aunque el tag `multilingual` está presente y el pipeline usa 19 idiomas, no hay lista oficial de idiomas soportados ni evaluación detallada por idioma; las pruebas intensivas documentadas cubren solo EN, DE, FR y NL.
- Sesgos de datos: el entrenamiento con recompensa estética sobre 497 subgéneros hereda los sesgos de los modelos evaluadores (CLAP2-M, AudioBox, AES 497) y del dataset de referencia, que no se describe en detalle.
- Licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero la model card no aclara las condiciones de los modelos evaluadores auxiliares ni de los datos de entrenamiento subyacentes.
- Evaluación de rendimiento: las métricas publicadas proceden de la propia model card y de evaluadores automáticos y críticos propios; no hay evaluación independiente ni referencias de terceros.
- Hardware: no hay guías publicadas de inferencia, cuantización ni despliegue optimizado; el pipeline completo combina dos modelos (~8,4B en BF16) y el consumo de VRAM no está documentado.
- Repositorio recién publicado: 0 descargas y 0 likes en la información disponible, sin ecosistema de la comunidad verificado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/laion/ACE-Step-1.5-XL-5Hz-Iter2-DPO-DiT
- Showcase interactivo de 28 canciones y benchmark de 9 vías: https://huggingface.co/spaces/laion/acestep-15-25hz-gold-showcase#iter2-5hz-showcase
- LM acompañante Iter-2 (4,2B + LoRA r=32): https://huggingface.co/laion/ACE-Step-1.5-XL-5Hz-Iter2-DPO-LM-4B
- Checkpoint base Iter-1: https://huggingface.co/laion/ACE-Step-1.5-XL-5Hz-Native-Baseline-DPO
- Evaluador estético por género 497 (referenciado en el pipeline): `laion/clap2m-music-aesthetics-497`
- Evaluadores de prompt y humanidad referenciados: `laion/clap2-medium-audioxl-s1B`, `laion/humaneness-ears-base-medium`
- Muestras de audio de ejemplo (rutas dentro del repositorio): `samples/jazz_en_iter2_dit_untouched_lm_cs065.mp3`, `samples/jazz_en_iter2_full_cs065.mp3`
- Código de entrenamiento incluido en el repositorio (carpeta `code/`): scripts `18a_gen_5hz_iter2_g8_2485_mn5.py`, `18b_train_5hz_iter2_dit_dpo_mn5.py`, `18c_train_5hz_iter2_lm_lora_dpo_mn5.py`
