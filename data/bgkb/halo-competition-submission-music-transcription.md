# bgkb/halo-competition-submission-music-transcription

## Resumen
Este modelo es un ajuste fino de `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` orientado a la transcripcion automatica de musica (audio a notas MIDI). Lo desarrolla el usuario bgkb como envio a la competicion White Circle Halo (pista `ft-nemotron`), y resuelve el problema de convertir la evidencia ruidosa de un transcriptor acustico ligero (Basic Pitch) en una secuencia limpia de notas con onset, altura y offset. Es relevante porque demuestra que un modelo de lenguaje generalista, sin entrada de audio directa, puede superar al transcriptor acustico original cuando se le presenta su salida como texto estructurado.

El modelo base es un hibrido transformer-Mamba de tipo MoE (arquitectura `nemotron_h`) con 31.577.940.288 parametros totales y aproximadamente 3B activos por token (sufijo A3B). Sobre el se aplico LoRA SFT seguido de dos rondas de GRPO offline, con los pesos finales fusionados en BF16 completos. El repositorio ocupa 189,5 GB e incluye los estados intermedios (`sft/` y `round-01/`).

La propuesta es poco convencional: el prompt contiene 25 fotogramas por segundo de salida de Basic Pitch codificada como texto, y el modelo responde una nota por linea en formato `onset pitch offset`. Con decodificacion voraz y modo thinking desactivado alcanza un F1 de notas de 0,6981 en un conjunto fresco de 1.223 clips, frente a 0,1056 del modelo base y 0,6110 de Basic Pitch por si solo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (hibrida transformer + Mamba, MoE) |
| Parametros totales | 31.577.940.288 (~31,6B) |
| Parametros activos | ~3B (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible (la tarea es simbolica: notas MIDI, no lenguaje natural) |
| Licencia | OpenMDW 1.1 (pesos); datos de entrenamiento con clips derivados de MAESTRO bajo CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (BF16 fusionado) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura `nemotron_h` del base, una combinacion de capas transformer y Mamba con mezcla de expertos. El ajuste se hizo en tres etapas: primero un SFT con LoRA (r 32, alpha 64, aplicado a las proyecciones de atencion, Mamba y expertos) durante 1 epoca sobre 37.163 clips empaquetados en secuencias de 16k tokens, 64 packs por paso, 111 pasos, learning rate 1e-4 con schedule coseno y 2,1 horas en 2x H200 con paralelismo de expertos 2. Despues, dos rondas de GRPO offline: cada ronda muestrea 8 respuestas para 1.024 prompts reservados con el modelo anterior (temperatura 1,0 en la ronda 1 y 0,7 en la 2), las puntua con la recompensa definida y entrena una epoca sobre los grupos (128 pasos de 64 respuestas, learning rate 5e-6, KL 0,04 respecto al modelo de partida de la ronda), con 45-48 minutos por ronda en 2x H200. Los pesos se fusionaron en BF16 completos.

La innovacion tecnica clave no esta en la arquitectura sino en la formulacion de la tarea: la senal acustica se convierte en texto (fotogramas de Basic Pitch con altura, letra de confianza y marca de inicio probable) y el modelo aprende a limpiar esa evidencia (sobretonos, reverb, notas tenues perdidas, inicios falsos) para producir notas correctas. La recompensa de GRPO combina 0,6 de F1 de notas, 0,2 de F1 de offset y 0,2 de F1 de fotograma.

## Capacidades
- Transcripcion de musica a notas MIDI en ventanas de 5 segundos, con salida `onset pitch offset` en fotogramas y altura MIDI.
- Limpieza de la evidencia ruidosa de Basic Pitch: elimina sobretonos, reverb y falsos inicios, y recupera notas tenues cuando la evidencia lo permite.
- Razonamiento simbolico sobre secuencias estructuradas de texto (fotogramas acusticos codificados).
- Modo thinking configurable mediante `chat_template_kwargs: {"enable_thinking": false}`; el uso recomendado es thinking desactivado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas para esta tarea.
- Capacidades multilingues: no aplicables; la salida es un formato simbolico, no lenguaje natural.

## Casos de uso
- Transcripcion de grabaciones de piano y guitarra: el modelo convierte la salida de Basic Pitch en notas limpias, lo que resulta util para digitalizar interpretaciones reales; en 40 interpretaciones completas de MAESTRO obtiene F1 de notas de 0,7548 frente a 0,6964 de Basic Pitch sobre la grabacion completa.
- Generacion de partituras o MIDI para edicion musical: al producir notas con onset y offset en fotogramas, la salida se puede mapear directamente a un piano roll o a un fichero MIDI para su posterior edicion en un DAW.
- Preprocesado de datasets musicales: permite anotar automaticamente grandes volumenes de clips de 5 segundos con notas, reduciendo el trabajo manual de etiquetado en proyectos de investigacion en MIR (music information retrieval).
- Evaluacion comparativa de transcriptores acusticos: sirve como capa de post-proceso sobre Basic Pitch, ya que el modelo aprende a corregir sus errores sistematicos y mejora el F1 de notas en 0,0869 puntos (IC 95% 0,0803-0,0935, emparejado por clips).
- Educacion musical asistida: la transcripcion de fragmentos cortos permite generar ejercicios de lectura o comparar la interpretacion del alumno con las notas detectadas.
- Investigacion en post-entrenamiento con RL: el pipeline SFT + GRPO offline con recompensa compuesta es replicable para otras tareas de secuencia estructurada donde existe un modelo acustico previo y una metrica objetiva.
- Analisis de musica multi-instrumento sintetizada: el entrenamiento cubre musica sintetizada con varios instrumentos, lo que permite transcribir mezclas siempre que Basic Pitch detecte las notas.

## Benchmarks y rendimiento

Evaluacion sobre `eval/fresh.jsonl` (1.223 clips construidos despues del entrenamiento, decodificacion voraz, thinking desactivado, tres ejecuciones por modelo, media ± desviacion tipica muestral):

| Modelo | F1 de notas | Recompensa |
|---|---|---|
| Modelo base | 0,1056 ± 0,0007 | 0,1035 ± 0,0002 |
| Este modelo | 0,6981 ± 0,0008 | 0,5868 ± 0,0007 |
| Basic Pitch solo (su propio decodificador) | 0,6110 | 0,5169 |

El F1 de notas cuenta una nota cuando la altura coincide y el onset esta dentro de 50 ms, segun `mir_eval.transcription`. La recompensa es 0,6 F1 de notas + 0,2 F1 de offset + 0,2 F1 de fotograma. Frente a Basic Pitch, la mejora en F1 de notas es de 0,0869 (IC 95% 0,0803-0,0935, emparejado por clips); el F1 de fotograma es inferior (0,5506 frente a 0,5764). En 40 interpretaciones completas de MAESTRO transcritas ventana a ventana y unidas (4,5 h), el F1 de notas es 0,7548 frente a 0,6964 de Basic Pitch sobre las grabaciones completas, mejor en 36 de las 40.

Comprobacion general frente al modelo base (voraz, thinking desactivado y activado): MMLU (1.000 preguntas) sin cambios en ambos modos; GSM8K (500 problemas) cae 2,2 puntos con thinking desactivado (IC 95% 0,8-3,8) y 0,4 puntos con thinking activado (no significativo).

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 63 GB solo para pesos (31,6B parametros a 2 bytes), mas cache KV y overhead; en la practica requiere GPUs de 80 GB o reparto multi-GPU.
- Cuantizacion: no se publican pesos GGUF ni cuantizaciones oficiales; al ser un modelo de 31,6B, una cuantizacion a 4 bits rondaria los 16-18 GB y podria caber en GPUs de consumo de 24 GB, pero no esta disponible en el repo.
- GPU recomendadas: H200 (usadas en el entrenamiento) y A100/H100 de 80 GB; el script de evaluacion oficial usa una sola GPU con Docker y la imagen publica de vLLM.
- GPU de consumo: en BF16 no cabe en RTX 4090 (24 GB) ni en RTX 3090; requeriria cuantizacion no publicada.
- Despliegue: vLLM (imagen publica `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0`), transformers con `chat_template_kwargs` para desactivar thinking; llama.cpp, Ollama y TGI no estan documentados.
- Latencia y throughput: no disponibles; el entrenamiento uso 2x H200 con paralelismo de expertos 2, y la evaluacion se ejecuta con una sola GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 de notas (fresh) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | ~31,6B (MoE, ~3B activos) | no disponible | 0,6981 | OpenMDW 1.1 | Hugging Face |
| Basic Pitch (Spotify) | modelo acustico pequeno (no disponible el numero exacto) | no aplica | 0,6110 | no disponible en la informacion | GitHub |
| Nemotron 3.5 Lightning base | ~31,6B (MoE, ~3B activos) | no disponible | 0,1056 | OpenMDW 1.1 | Hugging Face |

No se dispone de datos de otros modelos de transcripcion musical comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Solo transcribe ventanas de 5 segundos: una nota que cruza el borde de la ventana se corta, por lo que los scores de offset y fotograma de una grabacion unida nunca alcanzan 1.
- Solo detecta lo que Basic Pitch detecta: una nota que Basic Pitch pierde por completo rara vez se recupera.
- El entrenamiento cubre piano y guitarra reales y musica multi-instrumento sintetizada; no transcribe bateria y no etiqueta instrumentos.
- La salida es simbolica (notas MIDI), no texto en lenguaje natural; no es un modelo conversacional util para otras tareas.
- La evaluacion se hizo una sola vez por ejecucion sobre el conjunto fresco, construido despues del entrenamiento; la seleccion de la ronda 2 uso el split de test, lo que se mitiga con el conjunto fresco pero conviene tenerlo en cuenta.
- Riesgo de alucinacion: el modelo puede inventar notas cuando la evidencia de Basic Pitch es ambigua o incompleta.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia: los pesos siguen OpenMDW 1.1; los datos de entrenamiento incluyen clips derivados de MAESTRO bajo CC BY-NC-SA 4.0, lo que puede restringir el uso comercial de los datos y conviene revisar antes de un despliegue en produccion.
- El repositorio ocupa 189,5 GB e incluye los estados intermedios, lo que complica su descarga y almacenamiento.
- Sin cuantizaciones publicadas, el despliegue en hardware de consumo no es viable en BF16.
- Sin descargas ni likes en el momento de la consulta; es un envio de competicion sin validacion externa de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/bgkb/halo-competition-submission-music-transcription
- Dataset de entrenamiento: https://huggingface.co/datasets/bgkb/halo-competition-submission-music-transcription-data
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio Halo: https://github.com/whitecircle/halo
- Codigo del envio (scripts de transcripcion musical): https://github.com/galkatzh/halo
- Basic Pitch (Spotify): https://github.com/spotify/basic-pitch
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
