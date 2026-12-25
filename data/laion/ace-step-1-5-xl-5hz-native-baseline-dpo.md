# laion/ACE-Step-1.5-XL-5Hz-Native-Baseline-DPO

## Resumen

ACE-Step-1.5-XL-5Hz-Native-Baseline-DPO es un checkpoint de generacion de musica texto-a-musica desarrollado por LAION, publicado como ajuste fino (fine-tune) del modelo base ACE-Step/Ace-Step1.5 y distribuido bajo licencia Apache 2.0. El modelo eleva el Diffusion Transformer (DiT) de 4.17B de parametros en precision BF16 a traves de un pipeline reproducible de dos etapas: primero un SFT completo limpio sobre datos nativos a 5 Hz y despues un alineamiento DPO con LoRA/DoRA sobre pares de preferencia musicales.

La propuesta tecnica que diferencia a este checkpoint es deliberada y cientifica: mantiene intactos el codec semantico nativo de 5 Hz y el compositor preentrenado `ACE-Step/acestep-5Hz-lm-4B`, y demuestra que la calidad de masterizacion de estudio puede alcanzarse ajustando unicamente el DiT. Segun la model card, en una audicion A/B ciega y emparejada en bitrate (192k estereo), este baseline nativo a 5 Hz supero a la variante 25-Hz Stage-4 DiT del mismo equipo por 3-1 (media 8.48/10 frente a 7.78/10), con una mejora de +1.03 en limpieza de mezcla.

El modelo es relevante porque ataca un problema conocido de los sistemas de generacion musical autoregresiva: el colapso por sesgo de exposicion al cambiar el codec a mayor frecuencia. Al conservar el codec de 5 Hz y el LM preentrenado sin modificarlos, evita la discrepancia de tokenizador y preserva capacidades emergentes como duetos multi-voz, coros y voicings armonicos de jazz, mientras el DiT afinado y alineado por DPO mejora la calidad de audio final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con flow-matching; codec semantico nativo de 5 Hz |
| Parametros totales | 4.17B (DiT en BF16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | Multilingue; entrenado con canciones de 19 idiomas (model card menciona EN, DE, FR, NL) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer (DiT) que opera con formulacion de flow-matching sobre tokens de audio discretos producidos por un codec semantico a 5 Hz. La arquitectura completa del sistema ACE-Step 1.5 combina un tokenizador/detokenizador de audio (mantenido congelado en este checkpoint) y un LM compositor `acestep-5Hz-lm-4B`, mas el DiT de 4.17B que se ajusta aqui. El LM planifica campos como `keyscale` y `timesignature` mediante razonamiento en etiquetas think y desbloquea la generacion condicionada por texto y por estructura musical.

El entrenamiento se divide en dos etapas reproducibles con codigo sanitizado incluido en el repo (`code/`). La etapa 1 realizo un full fine-tuning del DiT nativo a 5 Hz con FSDP2 en FP32 sobre 32 GPU H100 durante 24.5 minutos: 1.0 epoch sobre ~151.6k canciones equilibradas de 19 idiomas, seguido de 2.0 epochs sobre un subconjunto curado de 10k canciones de alta estetica (670 pasos), con schedule cosine de warmup del 5% y `lr=8.0e-6`, `gbs=256`. La perdida de validacion de flow-matching bajo de 0.9293 a 0.7731 (audio-only), de 0.8499 a 0.7489 (cover+texto) y de 0.8986 a 0.8269 (texto-a-musica puro). La etapa 2 aplico un curriculum de Flow-DPO con DoRA (r=128) sobre 10,964 pares de preferencia multi-fuente: 7,900 pares archivados amplios, 1,528 pares on-policy Cover del LM de 5 Hz y 1,536 negativos duros sinteticos (ruido de cinta, crackle de vinilo, mono), con `sft_weight=0.25` y 2 epochs (43.7 min en 32 H100). La precision DPO en validacion paso de 46.84% a 100.0% en Cover y de 47.14% a 72.44% en texto-a-musica puro; el DoRA se fusiono en BF16 con paridad coseno de 0.998865.

## Capacidades

- Generacion de musica a partir de texto (text-to-music) en estereo con calidad de masterizacion de estudio.
- Generacion condicionada por letra y por estructura musical (cover + texto), con planificacion nativa de tonalidad y compas por parte del LM.
- Sintesis de multiples voces: duetos (baritono masculino + soprano femenino), coros y armonizaciones complejas.
- Cobertura de generos amplia: 497 subgeneros musicales indexados, incluyendo jazz, metal sinfonico, musical de Broadway, J-pop, Neue Deutsche Welle.
- Soporte multilingue con canciones en 19 idiomas (EN, DE, FR, NL entre otros).
- Produccion de audio de 192k estereo en sesiones de hasta 76 segundos en los ejemplos publicados.
- Inferencia en modo "Pure T2M" sin LM y modo con LM compositor (blend `cs=0.50` / `cs=0.65`).
- No es un modelo generativo de texto, codigo ni vision; su dominio es exclusivamente audio musical.

## Casos de uso

- Composicion publicitaria a medida: el modelo genera pistas de 76 segundos en estereo 192k condicionadas por genero, temple y letra, adecuadas para adaptar un jingle a mercados en varios idiomas (EN/DE/FR/NL) sin recolocar productores.
- Bandas sonoras para videojuegos y cine independiente: la planificacion de compas y tonalidad mediante el LM permite alinear la musica con escenas y cambios de estado, evitando el coste de licenciar catalogos.
- Generacion de maquetas vocales para artistas: el modo cover + texto con el LM intacto permite transformar una idea cantada o una letra en arreglos de hasta dos voces (ejemplo de la model card: dueto de musical de Broadway).
- Prototipado rapido en sellos discograficos: el modelo cubre 497 subgeneros con calidad de mezcla (Mix Cleanliness 8.13/10 en la auditoria ciega) para validar direcciones artisticas antes de contratar produccion real.
- Automatizacion de catalogos publicitarios y de e-commerce: generacion de variantes por idioma y por genero para A/B testing de campanas musicales, con WER tan bajo como 2.4% en los ejemplos publicados.
- Educacion musical y demostraciones: el checkpoint sirve como estudio de caso reproducible (codigo de entrenamiento publicado) para investigadores que quieran analizar SFT limpio mas DPO sobre DiT de audio.
- Investigacion sobre alineamiento con preferencias (DPO) aplicado a modelos generativos no textuales, usando los 10,964 pares publicados y las metricas AudioBox PQ, CE y 497-Genre AES.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 28 canciones del showcase Gold (7 generos x EN/DE/FR/NL) con el LM `acestep-5Hz-lm-4B` intacto:

| Brazo | AudioBox PQ ↑ | AudioBox CE ↑ | 497-Genre AES ↑ | Anti-Hiss ↑ | HF16-20 ↓ | Kurt6k ↓ | Stereo SideHF ↑ | Whisper WER ↓ | Lyric Recall ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `lm_cs050_blend` (LM 5-Hz, cs=0.50) | 8.142 | 7.429 | 3.241 | 0.591 | -34.72 dB | 26.20 | 0.0472 | 18.41% | 82.47% |
| `lm_cs065_blend` (LM 5-Hz, cs=0.65) | 8.141 | 7.425 | 3.182 | 0.585 | -34.58 dB | 25.40 | 0.0492 | 19.85% | 80.99% |
| `pure_t2m` (texto-a-musica puro) | 7.991 | 7.383 | 3.313 | 0.748 | -38.00 dB | 23.05 | 0.0661 | 16.66% | 87.26% |

Comparativa adicional (audicion ciega A/B 192k estereo, 3-1 a favor):
- Este baseline 5 Hz: 8.48/10 medio; Mix Cleanliness 8.13.
- Exp-7 (25-Hz Stage-4 DiT del mismo equipo): 7.78/10 medio; Mix Cleanliness 7.10.
- Metal en ingles: Mix 5.2 (Exp-7) frente a 7.8 (baseline).

Ejemplos por genero (auditoria directa del autor):
- `ndw_de`: 9.6/10, WER 4.3%, PQ 8.30, AES 4.41.
- `jpop_en`: 9.5/10, WER 2.4%, PQ 8.41, SideHF 0.102.
- `jazz_de`: 8.9/10 (vocal 9.3, intro 9.2, mix 8.7).
- `metal_en`: 8.8/10.
- `chess_duet_en`: 8.3/10.
- `jazz_en`: 7.9/10, mix 8.4.

## Requisitos de hardware

- El DiT tiene 4.17B parametros en BF16 (~8.34 GB en pesos) y el repo ocupa 9.6 GB; junto con el codec y el LM de 5 Hz el conjunto completo requiere VRAM adicional no especificada, pero un despliegue tipico a BF16 necesita al menos ~16-24 GB de VRAM.
- GPU recomendadas: H100 (el propio autor entreno en 32 H100 con FSDP2); A100 40/80 GB y RTX 4090 (24 GB) son suficientes para inferencia en BF16.
- En consumer GPU: RTX 4090 permite inferencia en BF16; GPUs de 12-16 GB solo viables si se cuantiza (el autor no publica recetas de cuantizacion).
- Opciones de despliegue: no documentadas en la informacion disponible; el formato safetensors permite integracion en frameworks genericos, pero vLLM/llama.cpp/Ollama no son aplicables a un DiT de audio.
- Latencia y throughput: no disponibles; solo se conocen tiempos de entrenamiento (24.5 min y 43.7 min en 32 H100) y que las muestras miden 76 s de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step-1.5-XL-5Hz-Native-Baseline-DPO | 4.17B (DiT) | no disponible | 8.48/10 auditoria ciega; PQ 8.142; WER 16.66% (T2M) | Apache 2.0 | Hugging Face LAION |
| Exp-7 (DiT Stage-4 25 Hz, mismo equipo) | no disponible | no disponible | 7.78/10 auditoria ciega; Mix 7.10 | no disponible | no disponible |
| ACE-Step/Ace-Step1.5 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| ACE-Music/Ace-Step1.5 (origen del fine-tune) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han aportado datos de benchmarks de modelos externos (MusicGen, Stable Audio, Suno); el dato comparable en la informacion disponible es exclusivamente la variante Exp-7 del mismo equipo.

## Limitaciones y advertencias

- Riesgo de fizz neural en 5-14 kHz (cencerros/guitarras) en generos densos, aunque el autor afirma que en este baseline esta mitigado frente a la variante 25 Hz.
- Sensibilidad a anotaciones entre parentesis en la letra: la model card advierte que `(...)` en la introduccion se interpreta como coros cantados y degrada el resultado.
- La planificacion de tonalidad y compas depende del LM `acestep-5Hz-lm-4B`, que debe cargarse intacto; sustituciones del LM no estan validadas.
- La generacion esta limitada a audio musical: no dispone de capacidades de vision, codigo, texto largo ni dynamic tool calling.
- Todos los benchmarks son autoinformados por el autor del checkpoint, sin evaluacion independiente; el repo tiene 0 descargas y 0 likes en el momento de la captura.
- Los sesgos musicales derivan del dataset de ~151.6k canciones de 19 idiomas: el soporte para otros idiomas no esta cuantificado y los generos subrepresentados pueden degradarse.
- La licencia Apache 2.0 permite uso comercial del modelo, pero la cadena de procedencia de los datos de entrenamiento (canciones con copyright) no esta documentada en la informacion disponible y deberia revisarse antes de un despliegue comercial.
- La desactivacion del LM en modo Pure T2M mejora Anti-Hiss y WER pero empeora coherencia musical en algunos generos (ejemplo `jazz_en` 5.0 en el autor); elegir el modo afecta gravemente al resultado.
- No hay datos sobre cuantizacion oficial: cualquier despliegue cuantizado es responsabilidad del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/ACE-Step-1.5-XL-5Hz-Native-Baseline-DPO
- Showcase y benchmark de 7 vias: https://huggingface.co/spaces/laion/acestep-15-25hz-gold-showcase#baseline-5hz-showcase
- Modelo base: https://huggingface.co/ACE-Step/Ace-Step1.5
- LM compositor: https://huggingface.co/ACE-Step/acestep-5Hz-lm-4B
- Ejemplos de audio (rutas relativas del repo): `samples/jazz_de_5hz_baseline_cs065.mp3`, `samples/metal_en_5hz_baseline_cs065.mp3`, `samples/chess_duet_en_5hz_baseline_cs065.mp3`, `samples/ndw_de_5hz_baseline_cs065.mp3`, `samples/jpop_en_5hz_baseline_cs065.mp3`, `samples/jazz_en_5hz_baseline_cs065.mp3`
- Codigo de entrenamiento: directorio `code/` del repo (`15_train_5hz_baseline_dit_sft_mn5.py`, `16a`, `16b`)
- Resultados de la busqueda web: no relevante (los resultados devueltos tratan sobre Ledger, no guardan relacion con este modelo)
