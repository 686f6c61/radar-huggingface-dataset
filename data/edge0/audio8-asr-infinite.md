# Edge0/Audio8-ASR-Infinite

## Resumen

Audio8 ASR Infinite es un modelo de reconocimiento automatico del habla (ASR) nativo en streaming desarrollado por Edge0, disenado para transcripcion en tiempo real con latencia muy baja y operacion continua sin limite de duracion. Hereda la arquitectura de audio en tiempo real de Voxtral y un esquema de streaming estilo DSM, combinando una torre de audio causal inicializada desde Voxtral Realtime 4B con un decoder basado en Qwen2.5-3B-Instruct, para un total de aproximadamente 4.086 millones de parametros en bfloat16.

Su principal innovacion es un Rolling KV Cache que mantiene constantes tanto la memoria como la latencia incluso en operacion 24/7, superando el limite de contexto nativo de 30 segundos del checkpoint. Ofrece un reloj de audio seleccionable (80, 120 o 160 ms) y un retardo de transcripcion configurable entre 240 y 560 ms, lo que permite ajustar el compromiso entre granularidad perceptiva y coste computacional. Ademas incorpora cabezas de VAD semantico capaces de distinguir pausas de pensamiento, tartamudeo y fin real de turno.

Es relevante ahora porque propone una alternativa open source (Apache 2.0) a soluciones propietarias de ASR en streaming, con soporte bilingue chino-ingles y resultados competitivos en benchmarks publicos, aunque en esta preview release el foco esta puesto en la base de transcripcion y no en percepcion semantica completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre de audio causal (Voxtral Realtime 4B) + proyector + decoder Qwen2.5-3B-Instruct, streaming estilo DSM |
| Parametros totales | 4.086.224.640 (~4,09 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 30 s nativos; ilimitada con Rolling KV Cache |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors 8,17 GB + semantic_vad_heads.safetensors), repo de 8,2 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder adaptada a streaming. La torre de audio es causal, con 32 capas, dimension oculta de 1280, 128 bins mel y ventana deslizante de 750, inicializada desde Voxtral Realtime 4B y entrenada. El proyector (inicializacion aleatoria, entrenado) admite un frame length maximo de 8 y proyecta a dimension 10240 con activacion GELU. El decoder es Qwen2.5-3B-Instruct (36 capas, dimension oculta 2048, 16 cabezas de consulta y 2 cabezas KV) con LM Head tambien entrenado; el vocabulario es de 151936 tokens.

El modelo incorpora condicionamiento por frame length (`use_frame_len_embedding: true`) y cabezas de VAD semantico separadas en `semantic_vad_heads.safetensors`, con 8 clases y horizontes de 0,5, 1,0, 2,0 y 3,0 segundos. El esquema de streaming decodifica un token de texto por paso de reloj, con 12,5, 8,3 o 6,25 decisiones por segundo segun el reloj elegido. Se entrenaron combinaciones especificas de frame length y delay como puntos de operacion optimizados (por ejemplo, 80 ms con frame_len 4 y 18 tokens de pad izquierdo, con delays de 240 a 560 ms). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en streaming nativo con decodificacion 12,5 veces por segundo.
- Transcripcion de audio de duracion ilimitada mediante Rolling KV Cache, con memoria y latencia constantes.
- Reloj de audio seleccionable (80, 120 o 160 ms) y retardo de transcripcion configurable (240 a 560 ms).
- VAD semantico para distinguir pausas de pensamiento, tartamudeo y fin real de turno.
- Soporte bilingue chino e ingles.
- Inferencia por lotes en modo streaming simulado con codigo remoto (`trust_remote_code=True`).
- No se mencionan capacidades de tool calling, agentes, vision ni audio generativo en la informacion disponible.

## Casos de uso

- Subtitulado en directo de reuniones o videollamadas: el modelo decodifica 12,5 veces por segundo con retardos de 240 a 560 ms, lo que permite generar subtitulos casi sincronizados en conversaciones bilingues chino-ingles.
- Atencion al cliente por voz: el VAD semantico distingue pausas de pensamiento de fin real de turno, evitando cortes prematuros en sistemas interactivos de respuesta por voz.
- Transcripcion continua 24/7 de streams o retransmisiones: el Rolling KV Cache mantiene memoria y latencia constantes, por lo que se puede procesar audio indefinido sin deriva ni reinicios periodicos.
- Dictado y toma de notas en aplicaciones de escritorio: con reloj de 160 ms y delay de 320 ms se reduce el coste computacional manteniendo una latencia aceptable para escritura asistida.
- Analisis de llamadas grabadas o monitorizacion en tiempo real: el modelo puede procesarse por lotes en modo streaming simulado (`simulated_streaming_greedy_decode_batch`) para transcribir archivos largos con un unico checkpoint.
- Integracion en pipelines de agentes de voz: la salida de texto por paso de reloj encaja con sistemas que necesitan decisiones incrementales (por ejemplo, activar acciones cuando se detecta una intencion en curso).

## Benchmarks y rendimiento

Resultados publicados en la model card para 480 ms de delay y frame length de 80 ms (tasas de error en porcentaje, greedy decode con EOS suprimido):

| Test set | Metrica | Audio8 ASR Infinite | Voxtral-Mini-4B-Realtime-2602 | nemotron-3.5-asr-streaming-0.6b |
|---|---|---|---|---|
| aishell1/test | CER | 1.750 | 16.795 | 12.927@560ms |
| aishell4/test | CER | 2.893 | 16.456 | 14.677@560ms |
| librispeech test.clean | WER | 3.042 | 2.210 | 3.353@560ms |
| librispeech test.other | WER | 6.808 | 5.552 | 7.140@560ms |
| Promedio | | 3.623 | 10.253 (2 sets) | 9.524 |

El modelo destaca en los conjuntos en chino (aishell1 y aishell4), donde reduce el CER en mas de un orden de magnitud frente a las alternativas comparadas. En librispeech (ingles), Voxtral-Mini-4B-Realtime-2602 obtiene mejor WER en test.clean y test.other. La model card indica ausencia de bucles de repeticion y de palabras finales perdidas en la evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8,2 GB de pesos mas overhead de activaciones y cache; con cuantizacion a 8 bits o 4 bits (no publicada oficialmente) se reduciria a rangos de 4-5 GB y 2-3 GB respectivamente.
- GPU recomendadas: A100, H100 o L40S para produccion con lotes; RTX 4090 o RTX 3090 para inferencia en bfloat16 de una sola instancia.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM en bfloat16 (por ejemplo RTX 3060 12 GB, RTX 4070 Ti, RTX 4090); con cuantizacion podria caber en 8 GB.
- Opciones de despliegue: la model card menciona una build adaptada de vLLM para transcripcion ilimitada; tambien es posible usar transformers con `trust_remote_code=True` y el modulo `streaming_inference` incluido. No se mencionan soportes de llama.cpp, Ollama ni TGI.
- Latencia y throughput: retardo de transcripcion configurable de 240 a 560 ms; decodificacion a 12,5, 8,3 o 6,25 decisiones por segundo segun reloj. No se publican cifras de throughput agregado ni latencia por token en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Audio8 ASR Infinite | ~4,09 B | 30 s nativos, ilimitado con Rolling KV Cache | ASR streaming bilingue zh/en | Apache 2.0 | Hugging Face, codigo remoto |
| Voxtral-Mini-4B-Realtime-2602 | ~4 B | No disponible | ASR en tiempo real | No disponible | No disponible |
| nemotron-3.5-asr-streaming-0.6b | ~0,6 B | No disponible | ASR streaming | No disponible | No disponible |

En los benchmarks publicados, Audio8 ASR Infinite supera ampliamente a Voxtral-Mini-4B-Realtime-2602 y a nemotron-3.5-asr-streaming-0.6b en chino (aishell1 y aishell4), mientras que Voxtral obtiene mejor WER en librispeech en ingles. nemotron, con un tamano mucho menor, queda por detras en la mayoria de metricas. No se dispone de datos de licencia ni de contexto para los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Es una preview release: la model card indica que la percepcion semantica en tiempo real esta en desarrollo y que esta version solo cubre la base de transcripcion.
- Solo soporta chino e ingles; no hay evidencia de rendimiento en otros idiomas.
- El contexto nativo es de 30 segundos; la transcripcion ilimitada depende del Rolling KV Cache y de la build adaptada de vLLM o del codigo de streaming incluido.
- Los puntos de operacion optimizados son combinaciones concretas de reloj y delay; otras combinaciones pueden degradar el rendimiento.
- Requiere `trust_remote_code=True` y codigo remoto embebido, lo que implica revisar el codigo antes de usarlo en produccion.
- Riesgo de alucinacion y sesgos no cuantificados en la informacion disponible; no se publican analisis de sesgo ni tasas de alucinacion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar el cumplimiento de las licencias de los modelos base (Voxtral Realtime 4B y Qwen2.5-3B-Instruct) en la medida en que sus terminos puedan afectar a la distribucion.
- No se publican datos de cuantizacion oficial ni benchmarks en otros dominios (audio con ruido, acentos, habla espontanea).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Edge0/Audio8-ASR-Infinite
- Web de Edge0: https://edge0.ai/
- Repositorio GitHub: https://github.com/Edge0-AI/Audio8-ASR-Infinite
- Paper arXiv: anunciado como "coming soon" en la model card, sin enlace disponible
- Demo en video: https://huggingface.co/Edge0/Audio8-ASR-Infinite/resolve/main/Audio8-Asr-Infinite-Demo.mp4
- Licencia: https://github.com/Edge0-AI/Audio8-ASR-Infinite/blob/main/LICENSE
