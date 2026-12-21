# audarai/Audar-ASR-V2-Edge

## Resumen

Audar-ASR-V2-Edge es un modelo de reconocimiento automático del habla (ASR) en árabe desarrollado por Audar AI, distribuido en Hugging Face bajo el identificador `audarai/Audar-ASR-V2-Edge`. Está diseñado para funcionar en dispositivo (edge) sobre Apple Silicon, con un artefacto de 1,73 GiB, y cubre árabe estándar, dialectos del Golfo (emiratí y saudí) y vocabulario clínico-médico. El autor lo presenta como el primer puesto en el Open Universal Arabic ASR Leaderboard de diciembre de 2026 con un WER macro del 17,60 % sobre 46.848 clips.

El modelo se publica en formato MLX/safetensors y se acompaña de un servidor nativo en C++20 con Metal (`audar_edge_server`) para inferencia local sin Python. Su relevancia actual radica en que compite con modelos de 4 a 67 GB en precisión sobre árabe dialectal y clínico, manteniendo un tamaño apto para portátiles y equipos de escritorio con chip de Apple. La licencia es `restricted-research`, lo que condiciona su uso comercial.

La información disponible no detalla la arquitectura interna, el número de parámetros ni la longitud de contexto, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en MLX/safetensors; el artefacto ocupa 1,73 GiB) |
| Idiomas soportados | ar, en |
| Licencia | restricted-research (campo `license: other` en la model card) |
| Formato de pesos | MLX safetensors |
| Pipeline | automatic-speech-recognition |
| Tamano del repositorio | 1,9 GB |
| Runtime | `sglang_omni_mlx/native` (servidor C++20 con Metal, binario de 1,7 MB) |

## Arquitectura y entrenamiento

La model card no publica detalles sobre la arquitectura interna (tipo de encoder/decoder, número de capas, dimensión de los estados ocultos) ni sobre el proceso de entrenamiento: no se indica el volumen de tokens o horas de audio, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas más allá de la integración con MLX y el servidor nativo en C++20 con Metal.

Los únicos datos operativos publicados son de despliegue: el artefacto ocupa 1,73 GiB, el servidor nativo arranca en frío en 1,26 s, consume 1,81 GB de RAM activa y 0,08 GB en reposo, y alcanza entre 6,3 y 10,5 veces tiempo real en Apple Silicon. En el escenario clínico se reporta 5,1 veces tiempo real en dispositivo.

## Capacidades

- Reconocimiento automático del habla en árabe estándar y dialectal (emiratí, saudí, jordano, palestino y egipcio, según los benchmarks declarados).
- Reconocimiento de vocabulario clínico-médico en árabe del Golfo sin adaptación previa (zero-shot) sobre conversaciones de clínicas de Emiratos Árabes Unidos y Riad.
- Evaluación multi-dialecto sin pistas externas de dialecto (zero external dialect hints).
- Inferencia local en dispositivo sobre Apple Silicon mediante MLX y servidor nativo C++20/Metal.
- Soporte de idioma inglés declarado en los metadatos (`ar`, `en`), aunque los benchmarks publicados son exclusivamente de árabe.
- No se documentan capacidades de traducción, diarización de hablantes, puntuación, marcas de tiempo ni tool calling.

## Casos de uso

- Transcripción clínica en consulta: el modelo obtiene un 10,15 % de WER en conversaciones de 10 clínicas emiratíes y un 11,45 % en Riad Najdi, lo que permite transcribir turnos de conversación médico-paciente en local sin enviar audio sensible a la nube.
- Dictado médico en portátil: con 1,73 GiB de artefacto y 1,81 GB de RAM activa, puede ejecutarse en un MacBook para dictar notas clínicas en árabe dialectal con latencia de tiempo real (5,1× RT reportado en escenario clínico).
- Atención al cliente en árabe del Golfo: el WER del 16,31 % en emiratí (Casablanca UAE) y del 26,89 % en saudí (SADA) lo hace apto para transcribir llamadas o mensajes de voz de usuarios de la región.
- Subtitulado y actas de reuniones en árabe dialectal: el rendimiento en Casablanca (33,86 % WER agregado en 8 dialectos) permite generar transcripciones automáticas de reuniones internas en empresas del Golfo.
- Procesamiento por lotes de audio histórico: el servidor nativo con 6,3–10,5× tiempo real permite transcribir archivos de audio pregrabados (entrevistas, encuestas) en un equipo de escritorio sin GPU dedicada.
- Evaluación e investigación en ASR árabe: al publicar resultados sobre el leaderboard Open Universal Arabic ASR y sobre Casablanca y SADA, sirve como línea base reproducible para comparar sistemas de reconocimiento en árabe dialectal.
- Integración en aplicaciones macOS nativas: el binario `audar_edge_server` de 1,7 MB y arranque en frío de 1,26 s facilita incrustar transcripción en apps de escritorio sin dependencias de Python.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados, `verified: false` en el model-index):

| Conjunto de evaluacion | Metrica | Valor |
|---|---|---|
| Open Universal Arabic ASR Leaderboard (6-Set Macro, 46.848 clips) | WER macro (%) | 17,60 |
| Open Universal Arabic ASR Leaderboard (6-Set Avg) | CER medio (%) | 6,84 |
| Open Universal Arabic ASR Leaderboard (6-Set no_ta_ya) | WER (%) | 16,09 |
| Casablanca UAE (813 clips) | WER (%) | 16,31 |
| Casablanca UAE (813 clips) | CER (%) | 5,08 |
| SADA Official Test (6.188 clips) | WER (%) | 26,89 |
| SADA Official Test (6.188 clips) | CER (%) | 12,23 |
| SullyHQ/open-clinical-conversations-ar (10 clinicas UAE, turnos en arabe) | WER (%) | 10,15 |

Otros resultados mencionados en la model card, sin entrada estructurada en el model-index: Casablanca agregado 8 dialectos 33,86 % WER; Jordania 14,97 % WER (4,10 % CER); Palestina 20,16 % WER; Egipto 21,78 % WER; Riad Najdi 11,45 % WER. El autor compara estos valores con Deepgram Nova-3 (19,22 % en clínicas UAE; 26,90 % en Riad) y Sully API (20,85 % en clínicas UAE), afirmando 11 de 11 clínicas ganadas.

## Requisitos de hardware

- VRAM/RAM: el artefacto ocupa 1,73 GiB; el servidor nativo reporta 1,81 GB de RAM activa y 0,08 GB en reposo.
- Plataforma objetivo: Apple Silicon (MLX y Metal). No se documenta soporte para GPU NVIDIA, AMD ni CPU x86.
- Cabe en equipos de consumo con chip de Apple (MacBook, Mac mini, Mac Studio); no se especifican modelos mínimos ni generaciones concretas de chip.
- Despliegue: librería `mlx` y servidor nativo `audar_edge_server` (C++20/Metal, binario de 1,7 MB, arranque en frío de 1,26 s). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 6,3×–10,5× tiempo real en Apple Silicon según la model card; 5,1× tiempo real en el escenario clínico en dispositivo.

## Comparativa con modelos similares

Datos tomados de las afirmaciones de la model card del autor (WER macro en el Open Universal Arabic ASR Leaderboard y tamaño del artefacto):

| Modelo | WER macro (%) | Tamano | Licencia |
|---|---|---|---|
| Audar-ASR-V2-Edge | 17,60 | 1,73 GiB | restricted-research |
| AI71ai/Sirocco-ASR-v1 | 19,34 | 4,27 GB | no disponible |
| CohereLabs/cohere-transcribe-2.0 | 19,96 | 4,29 GB | no disponible |
| CohereLabs/cohere-transcribe-2.0-nano | 22,29 | 0,91 GB | no disponible |
| IFM/Jais-ASR | 22,82 | 11,4 GB | no disponible |
| Audar-ASR-V1-Turbo | 23,17 | 7,31 GB | no disponible |
| CohereLabs/cohere-transcribe-arabic-07-2026 | 24,19 | 4,13 GB | no disponible |
| OmniASR-LLM-7B | 28,32 | 14,0 GB | no disponible |
| Qwen3-Omni-30B | 30,71 | 60,0 GB | no disponible |
| Voxtral-Small-24B | 34,47 | 48,0 GB | no disponible |
| Whisper-Large-v3 | 36,86 | 3,1 GB | no disponible |
| NVIDIA-Nemotron-3.5-Transcribe-30B | 37,55 | 67,5 GB | no disponible |

Las cifras de los modelos comparados proceden exclusivamente de la model card de Audar y no se han contrastado con fuentes independientes.

## Limitaciones y advertencias

- Licencia `restricted-research`: el uso comercial, la redistribución y la producción requieren revisar los términos del archivo LICENSE; no se garantiza permiso para uso comercial.
- Resultados no verificados: todas las métricas del model-index figuran con `verified: false` y proceden del propio autor.
- Sesgo dialectal: el rendimiento varía notablemente entre dialectos (16,31 % en emiratí frente a 26,89 % en saudí y 33,86 % agregado en Casablanca), por lo que la precisión en árabe magrebí o egipcio es inferior.
- Riesgo de alucinación y errores de transcripción: al ser un modelo ASR, puede insertar u omitir palabras, especialmente en audio con ruido, solapamiento de hablantes o vocabulario especializado fuera del dominio clínico entrenado.
- Cobertura de idiomas: aunque los metadatos declaran `ar` y `en`, no se publican resultados de evaluación en inglés; no hay evidencia de rendimiento fuera del árabe.
- Plataforma: el despliegue documentado es exclusivo de Apple Silicon (MLX/Metal); no hay soporte documentado para CUDA, ROCm ni CPU genérica.
- Contexto y arquitectura no documentados: no se indica longitud máxima de audio procesable, ni si existe segmentación automática para audios largos.
- Ausencia de funcionalidades auxiliares: no se documentan diarización, marcas de tiempo, puntuación ni detección de idioma.
- Repositorio recién creado (diciembre de 2026) con 0 descargas y 0 likes: no hay evidencia de adopción ni de reproducción independiente más allá de la sección de reproducción del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/audarai/Audar-ASR-V2-Edge
- Licencia (referenciada en la model card): archivo `LICENSE` del repositorio de Hugging Face
- No se han encontrado otros enlaces (paper, blog, repositorio de código o demo) en la información disponible.
