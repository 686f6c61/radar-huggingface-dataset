# laion/Humaneness-Jukebox-0.7

## Resumen

Humaneness Jukebox 0.7 es un modelo de generacion de musica a partir de texto (text-to-music) publicado por LAION, con pesos abiertos bajo licencia MITNC-1.1 (MIT + No Capture). Se presenta como un archivo de vista previa temprana ("Early Preview Archive") de una familia que ya cuenta con versiones posteriores (0.8, 0.9 y 1.0), por lo que la propia model card recomienda migrar a Humaneness Jukebox 1.0 o inspeccionar la 0.9 en lugar de desplegar la 0.7 en produccion.

El modelo deriva de ACE-Step/Ace-Step1.5 y se distribuye en formato safetensors con un repositorio de 18,4 GB. Su propuesta diferencial es la generacion de canciones completas y multilingues (19 idiomas) con calidad de estudio, cubriendo generos acusticos y electronicos muy diversos: jazz vocal, opera, teatro musical, synth-pop de los 80, rap de la Costa Oeste, piano clasico, bandas sonoras cinematograficas y heavy metal. Incorpora optimizacion mediante DPO (Direct Preference Optimization) orientada a la "humanidad" perceptual del audio.

Su relevancia reside en combinar licencia abierta (MITNC-1.1) con generacion de cancion completa y soporte multilingue amplio, algo poco habitual en modelos de musica abiertos, y en documentar un proceso reproducible de optimizacion estetica por genero con metricas objetivas (estetica condicional al genero, calidad perceptual y limpieza de artefactos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; derivada de ACE-Step/Ace-Step1.5 (familia text-to-audio con DiT y LM segun las versiones posteriores documentadas) |
| Parametros totales | No disponible para v0.7 (la version 0.9 se describe como 4.17B DiT + 4.2B LM, no confirmado para 0.7) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 19: en, de, fr, es, nl, ru, uk, vi, ja, zh, ko, pt, it, pl, ro, cs, el, th, id |
| Licencia | MITNC-1.1 (MIT + No Capture License; `SPDX-License-Identifier: LicenseRef-MITNC-1.1`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la version 0.7. El modelo declara como base ACE-Step/Ace-Step1.5 y el pipeline es text-to-audio, orientado a generacion de canciones completas. Las versiones posteriores de la misma familia (0.9) se describen como una combinacion de un backbone DiT de 4,17B y un LM de 4,2B a 5 Hz con DPO on-policy sobre 18.432 canciones, pero estos datos no se extrapolan a la 0.7 en la informacion disponible.

El entrenamiento de la 0.7 incluye una etapa de optimizacion por preferencias (DPO) etiquetada como "humaneness", orientada a mejorar la perceptibilidad humana del audio. La evolucion a la version 0.8 consistio en una busqueda evolutiva de recetas de prompting en dos generaciones (80 renders en ingles y 31 multilingues) optimizando una funcion compuesta por: estetica condicional al genero LAION 497 (50%), Meta AudioBox PQ/CE (20%), limpieza anti-sibilancia y anti-crackle (20%) y estetica general/memorabilidad LAION (10%). No se especifica el numero de tokens ni la composicion exacta del dataset de entrenamiento.

## Capacidades

- Generacion de canciones completas a partir de prompts de texto en 19 idiomas.
- Cobertura amplia de generos: jazz vocal, opera, teatro musical, synth-pop de los anos 80, hip-hop/rap, piano clasico solista, bandas sonoras de cine, heavy metal, entre otros.
- Generacion de voces solistas, duos vocales y coros con letra en multiples idiomas.
- Control mediante prompts descriptivos de genero e instrumentacion, con recetario especifico (`PROMPTING_COOKBOOK.md`, `recipes.jsonl`).
- Optimizacion DPO orientada a naturalidad y limpieza del audio (menor sibilancia y crackle).
- No se declara soporte de tool calling, agentes, vision ni audio de entrada en la informacion disponible.

## Casos de uso

- Prototipado musical rapido: compositores y productores pueden generar demos completas (letra, voz e instrumentacion) a partir de un prompt textual para evaluar ideas antes de la produccion real, gracias al soporte de generos muy variados y 19 idiomas.
- Localizacion de contenido musical: generacion de versiones en distintos idiomas de una misma pieza (ingles, castellano, aleman, japones, entre otros) util para campanas internacionales y doblaje musical.
- Bandas sonoras para videojuegos y cine independiente: produccion de piezas de estilo cinematografico o piano clasico con coste marginal bajo en comparacion con la contratacion de musicos y licencias.
- Contenido para redes y publicidad: creacion de jingles o pistas de fondo originales libres de problemas de derechos de terceros, dentro de los terminos de MITNC-1.1.
- Investigacion en generacion musical: reproduccion del pipeline de optimizacion estetica documentado (`TRAINING_HOWTO.md`) para estudiar DPO aplicado a audio y metricas de calidad perceptual (AudioBox PQ/CE, LAION 497).
- Educacion musical: generacion de ejemplos de estilos historicos (synth-pop, opera mozartiana, piano clasico) para ilustrar caracteristicas de genero en aulas.
- Archivado comparativo de versiones: la 0.7 sirve como referencia base para evaluar la mejora de las versiones 0.8, 0.9 y 1.0 mediante escucha A/B en el Space de LAION.

## Benchmarks y rendimiento

La model card de la 0.7 no publica resultados propios de la version 0.7, pero si una tabla comparativa v0.7 frente a v0.8 con metricas objetivas (LAION 497 Class-Conditional Genre Aesthetics, FitV11, AudioBox PQ y VocHiss en dB). Los valores de v0.7 que actuan como linea base son:

| Genero | 497-AES (v0.7) | FitV11 (v0.7) |
|---|---:|---:|
| Vocal Jazz | 3.42 | 58.0 |
| Heavy Metal | 3.58 | 53.8 |
| Opera / Classical Solo | 3.06 | 54.9 |
| Musical Theatre Duet | 5.00 | 83.8 |
| 80s Synth-Pop | 3.89 | 74.0 |
| Classic Hip-Hop / Rap | 2.94 | 46.0 |
| Classical Piano (Mozart) | 3.89 | 67.4 |
| Classical Piano (Beethoven) | 3.64 | 60.5 |

Las versiones posteriores reportan mejoras sobre esta base (por ejemplo, v0.8 alcanza 4.69 en vocal jazz y 4.34 en opera; v0.9 declara un resultado 8-3 en escucha ciega de mastering frente a v0.8 y una reduccion del WER de letra de Whisper del 21,6% al 9,9%). No se han publicado resultados de benchmarks de v0.7 en la informacion disponible fuera de esta comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con cifras concretas. El repositorio ocupa 18,4 GB en safetensors, lo que da una referencia del orden de magnitud de memoria total necesaria en precision completa; la VRAM real dependera de la cuantizacion y de si se ejecuta en fp32, fp16 o bf16.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del checkpoint (18,4 GB), es probable que requiera GPUs de gama profesional o de datos center (A100, H100 u similares) en precision completa, pero no hay confirmacion.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: no se documentan en la informacion disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Humaneness Jukebox 0.7 | No disponible (repo 18,4 GB) | No disponible | Linea base v0.7 (ver tabla) | MITNC-1.1 | Hugging Face, abierto |
| Humaneness Jukebox 0.9 | 4,17B DiT + 4,2B LM | No disponible | 8-3 en escucha ciega frente a v0.8; WER 9,9% | MITNC-1.1 | Hugging Face, abierto |
| Humaneness Jukebox 1.0 | No disponible | No disponible | Declarado flagship (Simple-Prompt y Zero-Neg-CFG) | MITNC-1.1 | Hugging Face, abierto |
| ACE-Step/Ace-Step1.5 (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base) |

No se dispone de comparativas con modelos externos a la familia en la informacion proporcionada.

## Limitaciones y advertencias

- Version obsoleta: la propia model card etiqueta la 0.7 como "Early Preview Archive" y recomienda usar la 1.0 o inspeccionar la 0.9, por lo que no es aconsejable desplegarla en produccion.
- La licencia MITNC-1.1 ("MIT + No Capture") anade una clausula de "no captura" al MIT; es necesario revisar el texto verbatim de `LICENSE` para determinar que usos comerciales o de entrenamiento de terceros estan restringidos.
- No se especifican sesgos conocidos del modelo ni evaluaciones de sesgo en la informacion disponible.
- No hay evaluaciones de fidelidad de letra ni de alucinacion de contenido mas alla del WER de Whisper reportado para versiones posteriores.
- El rendimiento por genero es desigual: la linea base v0.7 obtiene 2,94 en hip-hop/rap y 3,06 en opera frente a 5,00 en teatro musical, lo que sugiere calidad inferior en determinados estilos.
- No se documentan requisitos de hardware ni procedimientos de cuantizacion, lo que complica la planificacion de despliegues.
- La model card contiene referencias a versiones posteriores con metricas que no aplican a la 0.7 y no deben atribuirse a este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/Humaneness-Jukebox-0.7
- Version 1.0: https://huggingface.co/laion/Humaneness-Jukebox-1.0
- Version 0.9: https://huggingface.co/laion/Humaneness-Jukebox-0.9
- Space de demostracion: https://huggingface.co/spaces/laion/humaneness-jukebox
- Modelo base: https://huggingface.co/ACE-Step/Ace-Step1.5
- Recetario de prompting: `PROMPTING_COOKBOOK.md` (en el repositorio del modelo)
- Guia de entrenamiento e inferencia: `TRAINING_HOWTO.md` (en el repositorio del modelo)
- Recetas legibles por maquina: `recipes.jsonl` (en el repositorio del modelo)
- Licencia: `LICENSE` (en el repositorio del modelo)
