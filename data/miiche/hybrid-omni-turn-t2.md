# Miiche/hybrid-omni-turn-t2

## Resumen

Hybrid Omni-Modal Turn-Taking (T2) es una familia de cabezales de decisión de turno (turn-decision heads) entrenados sobre el modelo base Qwen3-Omni-30B-A3B-Instruct, en concreto sobre su componente Thinker de 48 capas. El objetivo no es generar texto, sino decidir en tiempo real si el interlocutor ha terminado de hablar (end-of-turn), si su turno está incompleto, si se trata de un backchannel o si debe esperar, además de detectar intención de interrupción y si el audio contiene voz. Lo desarrolla el usuario Miiche y se publica bajo el paraguas del proyecto Hybrid-Omni-Modal-Turn-Taking-and-Reasoning-Model, tarea T2.

La innovación principal es el early-exit: la decisión se lee en una capa intermedia k del Thinker (de 1 a 48), de modo que una decisión completa cuesta una fracción del tiempo del modelo completo. Con k=24 se mantiene un AUC de 0,980 en eot-bench al 58 % del tiempo de cómputo, y con k=16 se obtiene 0,972-0,973 al 44-45 %. Esto lo hace relevante para sistemas de voz full-duplex, donde la latencia de detección de fin de turno es crítica para una conversación natural.

El repositorio ocupa 75,7 GB e incluye 36 ejecuciones de entrenamiento con distintos puntos de salida temprana, cabezales (LoRA + MLP o backbone congelado + block head) y variantes con o sin vídeo (VoxTurn frente a VoxTurn-V).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-Omni-30B-A3B-Instruct, componente Thinker de 48 capas) con cabezal de decisión de turno acoplado a una capa temprana k |
| Parametros totales | 30B (modelo base, MoE) |
| Parametros activos | 3B (modelo base, MoE) |
| Longitud de contexto | No disponible de forma explícita; los experimentos de streaming usan una KV cache de 8.192 tokens y 1.024 tokens de historial |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (los datos de evaluación son en inglés: eot-bench English validation) |
| Licencia | other (mixed-training-data), enlazada en https://huggingface.co/datasets/Miiche/VoxTurn-V/blob/main/LICENSES.md |
| Formato de pesos | PyTorch (.pt): `trainable.pt`, checkpoints `snapshot-*.pt` |

## Arquitectura y entrenamiento

El modelo reutiliza el Thinker de Qwen3-Omni-30B-A3B-Instruct (revisión `26291f793822fb6be9555850f06dfe95f2d7e695`), un transformer MoE multimodal con 48 capas. Sobre él se acopla un cabezal de decisión que lee el estado oculto en una capa k arbitraria y emite las respuestas a varias preguntas sobre el turno: fin de turno (eot), estado de Easy Turn (complete / incomplete / backchannel / wait), intención de interrupción y si el sonido es voz. Se exploran dos configuraciones de cabezal: LoRA + MLP y backbone congelado + block head. La variante con backbone congelado permite colocar el cabezal sobre el modelo sin modificar sus pesos hasta k=16 con calidad prácticamente equivalente a LoRA.

El entrenamiento sigue la receta de conversación de Junyan Li: 300.000 puntos de decisión, batch de 128 y 2.344 pasos. La conversación se formatea en el chat de Qwen3-Omni (turnos anteriores como texto, el turno actual del usuario como audio y, en las ejecuciones VoxTurn-V, también vídeo). Los datos provienen de Miiche/VoxTurn (mezcla de 7 fuentes, audio y texto) y Miiche/VoxTurn-V (lo mismo más vídeo de la cámara de cada participante en Seamless Interaction). Los experimentos de streaming con KV cache de 8.192 tokens muestran que las capas solas cuestan 13,4 ms hasta k=8, 26,3 ms hasta k=16 y 77,1 ms hasta k=48, de modo que el ahorro en streaming es mayor (17 % y 34 % de la profundidad completa). Parte de la latencia (unos 7 ms por decisión, 5,9 ms de ellos el encoder de audio) queda fuera de las capas, con un coste de 0,89 ms por capa.

## Capacidades

- Decisión de fin de turno (end-of-turn) en audio y texto, con salida continua (AUC) y umbral operable.
- Clasificación del estado del turno según Easy Turn: complete, incomplete, backchannel o wait.
- Detección de intención de interrupción del usuario.
- Detección de voz frente a no voz en la señal de audio.
- Procesamiento multimodal: audio y texto en todas las ejecuciones; vídeo en las variantes `-video` entrenadas con VoxTurn-V.
- Decisión con early-exit configurable (k de 1 a 48), permitiendo intercambiar latencia por precisión.
- Modo streaming con KV cache para decisiones incrementales de 134 tokens.
- No es un modelo generativo de texto: no produce respuestas conversacionales, solo etiquetas de decisión de turno.

## Casos de uso

- Agentes de voz full-duplex: el cabezal decide en 12-30 ms si el usuario ha terminado de hablar, permitiendo que el asistente responda sin pausas artificiales ni cortes prematuros. Con k=24 se logra AUC 0,980 con un 58 % del coste del modelo completo.
- Atención al cliente telefónica automatizada: la detección de backchannels ("ajá", "vale") evita que el bot interrumpa al cliente mientras asiente, y la clasificación incomplete/wait gestiona pausas de duda.
- Sistemas de interrupción (barge-in) en asistentes de voz: la detección de intención de interrupción permite que el usuario corte al asistente a mitad de respuesta sin falsos positivos por ruido de fondo.
- Transcripción y diarización en tiempo real: la detección de voz frente a no voz filtra silencios y ruido antes de invocar el ASR, reduciendo coste computacional.
- Reuniones y videoconferencia con análisis de turnos: las variantes `-video` pueden incorporar señales visuales (aunque en Seamless dev el vídeo no aportó mejora significativa, los modelos frozen + block sí aprendieron a leerlo).
- Evaluación de calidad de agentes conversacionales: el cabezal sirve como métrica objetiva de naturalidad de turnos en pipelines de evaluación continua, con eot-bench y Full-Duplex-Bench v1.5 como referencias.
- Investigación en modelos híbridos de razonamiento y turnos: los 36 checkpoints publicados con curvas de precisión frente a latencia permiten reproducir y extender el estudio de early-exit en modelos MoE multimodales.

## Benchmarks y rendimiento

Evaluación en eot-bench (`livekit/eot-bench-data` @ `ca9d98a`, validación en inglés, 1.250 silencios en 400 turnos de usuario, con historial; AUC a 0,2 s de cada silencio; "cut-off" = turnos cortados con latencia media de 300 ms, menor es mejor). Tiempo medido en una B200 con 8 s de audio y 1.024 tokens de historial, sin frames ni KV cache, mediana de 7 ejecuciones. Referencia: modelo completo de Junyan, AUC 0,981, cut-off 6,8 %.

| Punto de operación | Decisión (ms) | % del completo | AUC a 0,2 s | Cut-off a 300 ms |
|---|---|---|---|---|
| Profundidad completa, LoRA + mlp (k = 48) | 51,1 | 100 % | 0,982 | 5,5 % |
| k = 32, LoRA + mlp | 36,8 | 72 % | 0,980 | 6,5 % |
| k = 24, LoRA + mlp | 29,6 | 58 % | 0,980 | 7,8 % |
| k = 16, LoRA + mlp | 22,4 | 44 % | 0,973 | 8,4 % |
| k = 16, frozen + block | 22,8 | 45 % | 0,972 | 8,9 % |
| k = 12, frozen + block | 19,2 | 38 % | 0,969 | 9,2 % |
| k = 12, LoRA + mlp | 18,8 | 37 % | 0,961 | 12,1 % |
| k = 8, frozen + block | 15,7 | 31 % | 0,967 | 11,6 % |
| k = 4, frozen + block | 12,1 | 24 % | 0,952 | 15,3 % |
| k = 1, LoRA + mlp | 9,1 | 18 % | 0,951 | 16,2 % |

Comparativa VoxTurn frente a VoxTurn-V en eot-bench y Seamless dev:

| Cabezal | k | AUC eot-bench: VoxTurn / VoxTurn-V | Cut-off 300 ms: VoxTurn / VoxTurn-V | Seamless dev AUC: VoxTurn sin vídeo / VoxTurn-V con vídeo |
|---|---|---|---|---|
| frozen + block | 4 | 0,952 / 0,959 | 15,3 % / 13,2 % | 0,772 / 0,783 |
| frozen + block | 8 | 0,967 / 0,965 | 11,6 % / 11,6 % | 0,789 / 0,786 |
| frozen + block | 16 | 0,972 / 0,972 | 8,9 % / 8,2 % | 0,798 / 0,799 |
| frozen + block | 24 | 0,970 / 0,971 | 8,2 % / 8,2 % | 0,799 / 0,803 |
| LoRA + mlp | 8 | 0,965 / 0,965 | 11,9 % / 12,5 % | 0,794 / 0,798 |
| LoRA + mlp | 16 | 0,973 / 0,968 | 8,4 % / 10,6 % | 0,816 / 0,802 |
| LoRA + mlp | 24 | 0,980 / 0,978 | 7,8 % / 7,5 % | 0,802 / 0,802 |
| LoRA + mlp | 48 | 0,982 / 0,981 | 5,5 % / 5,8 % | 0,800 / 0,799 |

Observaciones de los resultados: k=24 conserva AUC 0,980 al 58 % del tiempo; k=16 conserva 0,972-0,973 al 44-45 %. Por debajo de k=8 el tiempo deja de bajar mucho mientras el cut-off sigue subiendo. El backbone congelado + block head sigue a LoRA hasta k=16. El cabezal MLP sobre backbone congelado no es viable (AUC 0,68-0,94). En streaming (KV cache de 8.192 tokens, decisión de 134 tokens, job T1 2057950), las capas cuestan 13,4 ms hasta k=8, 26,3 ms hasta k=16 y 77,1 ms hasta k=48, con un ahorro del 17 % y 34 % de la profundidad completa. El vídeo no aporta mejora significativa en Seamless dev (diferencias de -0,014 a +0,011, dentro del error estándar); un modelo VoxTurn al que se le pasa vídeo que nunca vio empeora (0,674-0,747 para frozen + block).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El modelo base Qwen3-Omni-30B-A3B-Instruct tiene 30B parámetros totales y 3B activos; en precisión bf16 requeriría aproximadamente 60 GB de VRAM para los pesos, más overhead de activaciones y KV cache. El repositorio completo ocupa 75,7 GB, pero cada ejecución individual es mucho menor (solo cabezal, LoRA y proyector de audio).
- GPU recomendadas: los benchmarks se midieron en una NVIDIA B200. Para el modelo base en bf16 se necesitan GPU de datacenter (H100, B200, A100 de 80 GB). Con cuantización agresiva podría caber en GPU consumer de 24 GB, pero no hay datos publicados de cuantización.
- Cabe en consumer GPU: no disponible; depende de la cuantización del modelo base, que no se documenta.
- Opciones de despliegue: no se documentan servidores de inferencia específicos (vLLM, llama.cpp, Ollama, TGI). Los pesos están en formato PyTorch (.pt) y el código de entrenamiento/evaluación no se describe en detalle en la model card.
- Latencia y throughput: una decisión completa del Thinker a k=48 tarda 51,1 ms en B200 (8 s de audio, 1.024 tokens de historial, sin frames ni KV cache); a k=24, 29,6 ms; a k=16, 22,4 ms; a k=8, 15,7 ms. En streaming con KV cache de 8.192 tokens, las capas solas cuestan 13,4 ms (k=8), 26,3 ms (k=16) y 77,1 ms (k=48).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hybrid Omni-Modal Turn-Taking T2 (este) | 30B totales / 3B activos (base) | No disponible (streaming con 8.192 tokens de KV cache) | Decisión de turno multimodal con early-exit | other (mixed-training-data) | Hugging Face, 36 ejecuciones |
| Modelo completo de Junyan Li (referencia) | 30B / 3B (base) | No disponible | Decisión de turno | No disponible | No disponible en la información |
| Easy Turn (referencia de etiquetas) | No disponible | No disponible | Estados de turno (complete/incomplete/backchannel/wait) | No disponible | No disponible en la información |
| Qwen3-Omni-30B-A3B-Instruct (base) | 30B / 3B | No disponible | Modelo omni generativo | No disponible en la información | Hugging Face (Qwen) |

No se dispone de comparativas cuantitativas con modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo no es generativo: solo emite etiquetas de decisión de turno; no puede usarse como asistente conversacional por sí solo.
- La evaluación principal es en inglés (eot-bench English validation); el rendimiento en otros idiomas no está documentado.
- El vídeo no aporta mejora significativa en Seamless dev; los casos que solo la visión puede decidir (mano levantada, mirada apartada) requieren datos de T3, no disponibles aquí.
- Un modelo entrenado con VoxTurn (sin vídeo) empeora notablemente si se le pasa vídeo que nunca vio (AUC 0,674-0,747 en frozen + block).
- El cabezal MLP sobre backbone congelado no es viable (AUC 0,68-0,94); debe usarse LoRA + MLP o frozen + block.
- Por debajo de k=8 el ahorro de tiempo se satura (unos 7 ms de la decisión quedan fuera de las capas) mientras el cut-off sigue aumentando.
- La licencia es "other" con nombre "mixed-training-data" y enlace a LICENSES.md de VoxTurn-V; las restricciones exactas para uso comercial no se detallan en la model card y deben consultarse en ese enlace.
- Un solo seed por punto en la curva de precisión-latencia; el dip de LoRA en k=12 (0,961) probablemente sea ruido de seed, no medido con repeticiones.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí hay riesgo de falsos positivos/negativos en la detección de fin de turno e interrupción, con cut-offs del 5,5 % al 16,2 % según el punto de operación.
- Sesgos conocidos: no documentados en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo de investigación reciente (creado el 2026-12-07) sin validación externa extensa.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Miiche/hybrid-omni-turn-t2
- Dataset VoxTurn: https://huggingface.co/datasets/Miiche/VoxTurn
- Dataset VoxTurn-V: https://huggingface.co/datasets/Miiche/VoxTurn-V
- Licencias de datos de entrenamiento: https://huggingface.co/datasets/Miiche/VoxTurn-V/blob/main/LICENSES.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- eot-bench: https://huggingface.co/datasets/livekit/eot-bench-data (revisión `ca9d98a`)
- Proyecto Hybrid-Omni-Modal-Turn-Taking-and-Reasoning-Model (tarea T2): no disponible como enlace directo en la información
