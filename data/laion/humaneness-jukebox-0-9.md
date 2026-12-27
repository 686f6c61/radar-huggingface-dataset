# laion/Humaneness-Jukebox-0.9

## Resumen

Humaneness-Jukebox 0.9 es un modelo de generacion de musica completa a partir de texto desarrollado por LAION, publicado el 27 de diciembre de 2026 en Hugging Face. Se trata de un sistema de dos componentes que se apoya en ACE-Step 1.5: un Diffusion Transformer de 4,17 mil millones de parametros y un "Composer LM" de 4,2 mil millones que opera a 5 Hz, ambos afinados sobre la version previa Humaneness-Jukebox 0.7. El modelo genera canciones completas de hasta 60 segundos, con letra y voz cantada, en 19 idiomas.

El problema que aborda es la calidad perceptiva y la coherencia lirica de la generacion musical de codigo abierto: el autor aplica una recompensa perceptiva de doble columna vertebral (AudioBox WavLM, SongEval MuQ, CLAP2-M con 497 subgeneros y un guardia de masterizacion de estudio con reconocimiento de genero) y optimizacion por RL (MixGRPO online en el DiT y DPO on-policy en el LM). Es relevante porque la propia model card reporta mejoras medibles en WER lirico (de 21,6% a 9,9% en 16 pistas de referencia) y en metricas de evaluacion musical, con pesos abiertos y licencia MITNC-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Doble columna vertebral: Diffusion Transformer (DiT) + Composer LM de 5 Hz, ambos derivados de ACE-Step 1.5 |
| Parametros totales | DiT: ~4,17B; Composer LM: ~4,2B (combinados, ~8,4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Canciones completas de hasta 60 segundos de audio; ventana de contexto en tokens no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 19: en, de, fr, es, nl, ru, uk, vi, ja, zh, ko, pt, it, pl, ro, cs, el, th, id |
| Licencia | MITNC-1.1 (MIT + No Capture License), `SPDX-License-Identifier: LicenseRef-MITNC-1.1` |
| Formato de pesos | safetensors (tamano del repo: 18,3 GB) |

## Arquitectura y entrenamiento

El sistema combina un Diffusion Transformer de 4,17B parametros, que sintetiza el audio, y un Composer LM de 4,2B que planifica la estructura de la cancion a una tasa de 5 Hz. El DiT se optimiza con "Clean-Start Goldilocks Online MixGRPO" con un `kl_ema` de 0,227 y 19.200 rollouts sin descartes, partiendo directamente del DiT de la segunda iteracion de DPO en lugar de pasar por SFT: segun la model card, un ablation controlado demostro que el SFT multiplicaba por 10 el ruido de crujido (metrica `Kurt6k` de 58 a 596). El Composer LM se entrena con DPO on-policy sobre canciones completas de 60 segundos (18.432 canciones, 8.863 pares), con `G=8` rollouts decodificados por el DiT y filtrados por Whisper-WER, y con `embed_tokens` y `lm_head` congelados.

La innovacion principal es la pila de recompensa perceptiva de doble columna vertebral: AudioBox WavLM, SongEval MuQ (capa 6 de `OpenMuQ/MuQ-large-msd-iter`), CLAP2-M con estetica de 497 subgeneros y un guardia de masterizacion de estudio consciente del genero. Este guardia clasifica los 497 subgeneros en distorsionados (222), acusticos (123) y electronicos (152), desactiva el antihiss en metal, rock, EDM y rap, aplica antihiss en ventanas de 4 segundos al 30% de silencio en generos acusticos, elimina el comb filtering fuera del jazz vocal seco y sustituye el recorte CNN por `true_clip_pct` prenormalizado en rap y EDM con 808.

## Capacidades

- Generacion de texto-a-musica de canciones completas de hasta 60 segundos, con voz cantada y letra.
- Soporte multilingue en 19 idiomas, incluidos castellano, aleman, frances, japones, coreano o chino.
- Control por prompt con estilo y genero: el espacio de espacio de generos cubre 497 subgeneros con estetica CLAP2-M.
- Prompting avanzado mediante el "Cookbook" del autor (prompts expertos y CFG doble negativo).
- Generacion con semillas reproducibles y recetas listas para usar (61 pistas en `recipes.jsonl`).
- No disponible: tool calling, function calling, modo agente, razonamiento multi-paso o capacidad de vision.

## Casos de uso

- Produccion musical asistida: el modelo genera demos completas con letra y estilo a partir de un prompt y una semilla, y la salida a 60 segundos sirve como maqueta para orquestacion o edicion posterior en DAW.
- Generacion de canciones multilingues para distribucion regional: con 19 idiomas soportados y un WER lirico reportado de 9,9% en las pistas de referencia, es adecuado para adaptar tonalidades y letras a mercados concretos sin reentrenar.
- Prototipado rapido de bandas sonoras: produccion de temas de 60 segundos para juegos, trailers o podcasts, con masterizacion controlada por genero que evita el siseo en acusticos y mantiene el impacto en metal o EDM.
- Investigacion en RL para generacion multimodal: la documentacion (`TRAINING_HOWTO.md`) permite reproducir el pipeline completo de MixGRPO y DPO on-policy, util como caso de estudio de alineacion de recompensas perceptivas.
- Fine-tuning con licencia abierta: al distribuirse bajo MITNC-1.1 con pesos safetensors de 18,3 GB, permite derivar modelos especializados en generos o idiomas concretos siempre que se respeten las restricciones de la licencia.
- Benchmarking y evaluacion musical automatizada: las metricas del propio autor (SongEval, AudioBox CE y PQ, CLAP2-M 497-AES, Whisper WER) permiten construir harnesses de comparacion entre modelos text-to-music.

## Benchmarks y rendimiento

La model card proporciona una comparativa interna entre versiones del propio modelo (16 pistas de referencia: 10 en ingles y aleman y 5 moods). No hay benchmarks contra modelos de terceros.

| Sistema | JB12_100 | JB12_R | LM_R | 497-AES | SongEval | AudioBox PQ | AudioBox CE | Studio Body | Noise Floor | Kurt6k | Whisper WER |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jukebox 0.8 (v0.8 LM + Iter-2 DiT) | 78,39 | 0,6731 | 0,6529 | 3,674 | 3,508 | 8,067 | 7,412 | +12,19 dB | -35,60 dB | 29,2 | 21,6% |
| v0.8 LM + JB1.2 Goldilocks DiT | 79,63 | 0,6955 | 0,6764 | 3,772 | 3,552 | 8,030 | 7,404 | +15,68 dB | -36,13 dB | 26,2 | 18,7% |
| JB1.2 LM-A (4.608 canciones) + DiT | 77,31 | 0,6841 | 0,6562 | 3,566 | 3,523 | 8,034 | 7,447 | +15,44 dB | -36,02 dB | 28,2 | 17,1% |
| Jukebox 0.9 (LM-B 18.432 canciones + DiT) | 78,29 | 0,7320 | 0,7011 | 3,614 | 3,559 | 8,062 | 7,448 | +15,10 dB | -36,37 dB | 26,2 | 9,9% |

Otros resultados reportados por el autor:

- Contraste de 5 moods con `seed=201`: `JB12_R` sube de 0,5671 a 0,7658; `LM_R` de 0,5131 a 0,6980; `PQ` de 8,322 a 8,353; `CE` de 7,553 a 7,570; WER de 43,8% a 6,2% ("9,08/10 Carbon Mean", "9,20/10 Cleanliness").
- Generalizacion multilingue de 18 idiomas con una sola semilla: `JB12_R` medio de 0,5393 a 0,5757; SongEval medio de 3,355 a 3,418; Body dB medio de +8,21 a +11,59; WER medio de 41,3% a 34,4%.
- Duelo ciego de masterizacion (v0.9 frente a v0.8, 11 generos nucleares): victoria de Jukebox 1.2 por 8 a 3 (8,01 frente a 7,97 global).
- Referencia a la version 1.0 descrita en la cabecera: 7,95/10 Blind Overall, 8,32/10 Cleanliness y 8,53/10 Genre Auth, frente a 7,24 de JB 0.9 Simple y 7,13 de JB 0.9 Expert+DualNeg.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio pesa 18,3 GB y combina un DiT de 4,17B y un LM de 4,2B, lo que sugiere huella elevada en precision completa, pero no hay cifras oficiales de VRAM por cuantizacion.
- GPU recomendadas: no disponible. No se publican requisitos minimos ni perfiles de GPU (A100, H100, RTX 4090, etc.).
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el autor no documenta backends de inferencia (vLLM, llama.cpp, Ollama, TGI, etc.) en la informacion suministrada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Humaneness-Jukebox 0.9 | ~4,17B DiT + ~4,2B LM | Hasta 60 s de audio | JB12_R 0,7320; SongEval 3,559; WER 9,9% (16 pistas) | MITNC-1.1 | Abierto, Hugging Face |
| Humaneness-Jukebox 0.7 | No disponible | No disponible | No disponible (version precedente) | MITNC-1.1 | Abierto, Hugging Face |
| ACE-Step 1.5 (modelo base) | No disponible | No disponible | No disponible | No disponible | Abierto, Hugging Face |
| Humaneness-Jukebox 1.0 | No disponible | No disponible | 7,95/10 Blind Overall; 8,53/10 Genre Auth (segun cabecera) | MITNC-1.1 | Abierto, Hugging Face |

No se han publicado en la informacion disponible comparaciones con modelos text-to-music de terceros (por ejemplo, familias MusicGen o Stable Audio); los unicos datos comparativos son internos entre versiones del propio Jukebox.

## Limitaciones y advertencias

- La ficha de Hugging Face muestra 0 descargas y 0 likes en el momento de la consulta: el modelo es muy reciente y carece de validacion por parte de la comunidad.
- Todos los benchmarks proceden del propio autor, con prompts y semillas seleccionados internamente y sin evaluacion independiente.
- La licencia MITNC-1.1 incluye clausula "No Capture" (no captura): no es un MIT puro y puede imponer restricciones de uso a terceros que permitan recoger datos o destilar el modelo; debe revisarse el fichero `LICENSE` verbatim antes de uso comercial.
- La cabecera de la model card indica que existe una version posterior, Humaneness-Jukebox 1.0, con mejores metricas declaradas; conviene evaluar esa version en lugar de 0.9 para nuevos despliegues.
- El WER lirico medio en 18 idiomas no ingleses es de 34,4% segun el propio autor: la transcripcion y el contenido cantado pueden ser defectuosos, especialmente fuera del ingles y del aleman.
- La generacion se limita a 60 segundos por cancion; las piezas mas largas requieren composicion concatenada.
- Riesgo de sesgos del dataset musical subyacente (estetica y generos dominantes no auditados en la informacion disponible) y de alucinacion de estilo ante prompts ambiguos.
- No se documenta el uso de cuantizaciones para memoria reducida ni requisitos de hardware, lo que complica su despliegue en produccion sin medir el consumo real.
- La etiqueta `license: other` y el identificador no estandar `LicenseRef-MITNC-1.1` pueden no ser reconocidos por herramientas automaticas de cumplimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/Humaneness-Jukebox-0.9
- Espacio interactivo (galeria y comparativa A/B): https://huggingface.co/spaces/laion/humaneness-jukebox
- Prompting Cookbook: https://huggingface.co/laion/Humaneness-Jukebox-0.9/blob/main/PROMPTING_COOKBOOK.md
- Manual de entrenamiento e inferencia: https://huggingface.co/laion/Humaneness-Jukebox-0.9/blob/main/TRAINING_HOWTO.md
- Recetas de ejemplo: https://huggingface.co/laion/Humaneness-Jukebox-0.9/blob/main/recipes.jsonl
- Version previa: https://huggingface.co/laion/Humaneness-Jukebox-0.7
- Version posterior: https://huggingface.co/laion/Humaneness-Jukebox-1.0
- Modelo base: https://huggingface.co/ACE-Music/Ace-Step1.5
- Licencia: https://huggingface.co/laion/Humaneness-Jukebox-0.9/blob/main/LICENSE
