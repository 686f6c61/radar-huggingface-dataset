# charcot-ai/marimba

## Resumen

Marimba es un modelo de clasificación de audio orientado a la toma de decisiones tipadas sobre ventanas cortas de audio (ocho segundos). Lo desarrolla Charcot y se distribuye como un adaptador sobre el backbone congelado Qwen3-ASR-0.6B. En lugar de transcribir audio, responde preguntas concretas: si alguien está hablando, si un turno ha terminado, qué idioma se habla, si se ha pronunciado un término o cuántos hablantes hay en la ventana. Una sola pasada del encoder se comparte entre todas las preguntas formuladas sobre la misma ventana, lo que reduce el coste computacional.

El modelo resuelve un problema específico de los sistemas de voz conversacionales: la gestión de turnos (turn-taking) y el enrutado de decisiones en tiempo casi real. Es relevante porque ofrece latencias bajas (13-16 ms para detección de actividad de voz y fin de turno en una NVIDIA L4) con un modelo de 0,6 mil millones de parámetros, muy por debajo de los audio LLM de 7 a 30 mil millones que se usan habitualmente para tareas similares.

La arquitectura combina un encoder de audio congelado con cabezas de lectura (readouts) entrenadas específicamente para cada tipo de pregunta. Solo se puntúan los últimos ocho segundos de audio. La licencia es Apache 2.0 y el repositorio ocupa 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre backbone congelado Qwen3-ASR-0.6B con cabezas de lectura por tarea |
| Parametros totales | 0,6 mil millones (backbone congelado) mas readouts del adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de audio de 8 segundos (solo se puntuan los ultimos 8 s) |
| Tipos de cuantizacion | no disponible (el ejemplo usa float32; se menciona bf16 en benchmarks) |
| Idiomas soportados | en, pt, es (30 idiomas en la tarea de identificacion de idioma) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio safetensors, libreria marimba) |

## Arquitectura y entrenamiento

Marimba utiliza el encoder de Qwen3-ASR-0.6B como backbone congelado. Sobre él se añaden cabezas de lectura ligeras que transforman la representación del audio en decisiones tipadas. El modelo soporta tres tipos de salida: `noul` (sí/no con umbral), `score` (probabilidad numérica) y `choice` (selección entre opciones suministradas). Una sola pasada del encoder se comparte entre todas las preguntas de una misma ventana de audio, lo que amortiza el coste.

El entrenamiento se realizó sobre el dataset `pipecat-ai/smart-turn-data-v3.2-train`. No se detalla en la información disponible el número de tokens de audio, la composición exacta del dataset ni si hubo RLHF o DPO. La innovación principal es el enfoque de "decisiones tipadas": en lugar de generar texto libre, el modelo produce decisiones estructuradas con probabilidades, umbrales y marcas de tiempo de ventana, lo que facilita su integración en pipelines de producción. El audio se mezcla a mono, se remuestrea a 16 kHz y se recorta a los últimos ocho segundos; los clips más cortos se rellenan por la izquierda con una máscara de validez.

## Capacidades

- Detección de actividad de voz (VAD): determina si alguien está hablando en la ventana.
- Detección de fin de turno (turn end): puntúa la probabilidad de que el hablante haya terminado su turno.
- Identificación de idioma en conjunto cerrado: 30 idiomas soportados, con opción de agregar "Other" para agrupar el resto.
- Detección de términos (keyword spotting): responde si se ha pronunciado un término concreto.
- Comparación de mismo hablante: compara dos mitades de cuatro segundos para decidir si es la misma persona.
- Detección de cambio de hablante: compara los últimos dos segundos con los seis anteriores.
- Recuento de hablantes: clasifica en 0, 1, 2 o 3+ hablantes por ventana.
- Detección de información personal (experimental): requiere un detector de PII de texto externo, no incluido.
- Salidas estructuradas JSON-safe con `task`, `kind`, `status`, `value`, probabilidades, `threshold`, marcas de tiempo de ventana, `latency_ms` y `calibrated`.
- No realiza transcripción, diarización con línea temporal ni identificación de personas concretas.

## Casos de uso

- Gestión de turnos en asistentes de voz: el modelo decide en 13 ms (p95 en L4) si el usuario ha terminado de hablar, lo que permite respuestas conversacionales naturales sin esperas artificiales.
- Detección de actividad de voz en pipelines de streaming: con AUROC 0.995 en AMI y 0.9996 en VoxConverse, se usa como puerta de entrada para activar la transcripción solo cuando hay habla, ahorrando cómputo.
- Enrutado multilingüe en atención al cliente: la identificación de idioma en conjunto cerrado (100% en FLEURS, 93% en Common Voice) permite derivar la llamada al agente o modelo adecuado antes de transcribir.
- Keyword spotting en centros de llamadas: la detección de términos (AUROC 0.92-0.97) permite marcar conversaciones que mencionan palabras clave como nombres de producto o alertas de cumplimiento.
- Análisis de reuniones: el recuento de hablantes y la detección de cambio de hablante (AUROC 0.966-0.998) permiten segmentar intervenciones sin necesidad de diarización completa.
- Moderación y privacidad: la detección experimental de información personal (F1 0.904 en clips sintéticos pt-BR con detector propio) sirve como primera capa para señalizar audio que requiera revisión.
- Sistemas de voz embebidos: al ser un adaptador de 0,6B sobre backbone congelado, puede desplegarse en GPU de consumo y en CPU con latencias aceptables para VAD y fin de turno.

## Benchmarks y rendimiento

| Tarea | Salida | Estado | Resultado reportado |
|---|---|---|---|
| Fin de turno | score | validado | AUROC 0.930 en Smart Turn v3.2 test (Smart Turn v3.2: 0.982, in-distribution); 0.716 vs 0.712 en reuniones ICSI (empate) |
| Actividad de voz | noul | validado | AUROC 0.995 en AMI, 0.9996 en VoxConverse |
| Idioma | choice | validado | 30 idiomas; accuracy 100% en FLEURS, 93% en Common Voice (300 clips cada uno) |
| Término | noul | validado | AUROC 0.92 en Common Voice, 0.97 en FLEURS; puntuaciones sin calibrar |
| Mismo hablante | noul/score | validado | AUROC 0.998 en AMI, 0.996 en VoxConverse; ECAPA 0.985, 0.995 |
| Cambio de hablante | noul/score | validado | AUROC 0.966 en AMI, 0.980 en VoxConverse; ECAPA 0.924, 0.962 |
| Recuento de hablantes (0/1/2/3+) | choice | validado | Accuracy 0.778 en AMI, 0.859 en VoxConverse; pyannote 3.1: 0.738, 0.836; subestima 3+ |
| Información personal | noul | experimental | Requiere detector de PII de texto externo; F1 0.904 en 200 clips sintéticos pt-BR |

Comparación con audio LLM en 1.000 preguntas públicas fijas (zero-shot para los LLM, puntuando cada opción por suma de log-probabilidad):

| Slice | n | Métrica | Marimba | Qwen3-Omni-30B-A3B | Qwen2-Audio-7B | FireRedAudio |
|---|---:|---|---:|---:|---:|---:|
| Idioma Common Voice | 52 | accuracy | 0.904 | 1.000 | 0.846 | 0.962 |
| Idioma FLEURS | 200 | accuracy | 1.000 | 1.000 | 0.840 | 0.865 |

Latencia p95 por pregunta en una NVIDIA L4 (bf16, batch size 1): 13 ms para fin de turno, 16 ms para actividad de voz, 161 ms para idioma y 2,35 s para detección de términos.

## Requisitos de hardware

- VRAM estimada: al tratarse de un backbone de 0,6B más readouts ligeros, la inferencia en float32 requiere aproximadamente 2,4 GB; en bf16 unos 1,2 GB (estimación a partir del tamaño de parámetros, no confirmada en la información disponible).
- GPU recomendadas: NVIDIA L4 (mediciones oficiales), A100, H100 para despliegues de alta concurrencia; RTX 4090 y GPUs de consumo con al menos 4 GB de VRAM para float32.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: paquete `marimba-audio[torch]` con backend torch (CPU o GPU); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: p95 de 13-16 ms para VAD y fin de turno, 161 ms para idioma y 2,35 s para términos en L4 con batch size 1. No se garantiza tiempo real en el Space público.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marimba | 0,6B (backbone congelado) | ventana de 8 s | Decisiones tipadas sobre audio (VAD, turnos, idioma, hablante) | Apache 2.0 | Hugging Face, Space, código fuente |
| Qwen3-Omni-30B-A3B | 30B totales (3B activos, MoE) | no disponible | Audio LLM multimodal zero-shot | no disponible | Hugging Face |
| Qwen2-Audio-7B | 7B | no disponible | Audio LLM zero-shot | no disponible | Hugging Face |
| FireRedAudio | no disponible | no disponible | Audio LLM zero-shot | no disponible | Hugging Face |
| ECAPA (referencia) | no disponible | no disponible | Embeddings de hablante | no disponible | no disponible |
| pyannote 3.1 | no disponible | no disponible | Diarización | no disponible | no disponible |

Marimba supera a Qwen2-Audio-7B y FireRedAudio en identificación de idioma en FLEURS (1.000 vs 0.840 y 0.865) y queda por debajo de Qwen3-Omni-30B-A3B en Common Voice (0.904 vs 1.000). Frente a ECAPA y pyannote 3.1, Marimba obtiene AUROC superiores en mismo hablante, cambio de hablante y recuento de hablantes, con un tamaño mucho menor.

## Limitaciones y advertencias

- Solo se puntúan los últimos ocho segundos de audio; los clips más cortos se rellenan por la izquierda y las preguntas de hablante requieren ocho segundos válidos (devuelven `None` en caso contrario).
- Las puntuaciones de detección de términos no están calibradas (fracción bruta de hipótesis greedy más cuatro de beam).
- La identificación de idioma es de conjunto cerrado; añadir "Other" agrupa el resto de idiomas soportados, pero no detecta cualquier idioma desconocido.
- El recuento de hablantes subestima el caso 3+ (accuracy 0.778 en AMI).
- Las preguntas de hablante son decisiones por ventana: no identifican personas ni producen líneas temporales de diarización.
- La detección de información personal es experimental y requiere un detector de PII de texto externo no incluido.
- No se garantiza tiempo real en el Space público; las latencias reportadas son mediciones en L4 con batch size 1 y no constituyen garantías de respuesta.
- No se detallan sesgos conocidos ni composición del dataset de entrenamiento en la información disponible.
- Riesgo de alucinación: al ser un clasificador con salidas tipadas, no genera texto libre, pero las probabilidades de tareas no calibradas (términos) pueden inducir falsos positivos si se usan sin umbral ajustado.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del backbone Qwen3-ASR-0.6B.

## Enlaces

- Hugging Face: https://huggingface.co/charcot-ai/marimba
- Space de demostración: https://huggingface.co/spaces/charcot-ai/marimba
- Paper: https://arxiv.org/abs/2611.18330
- Código fuente: https://github.com/Charcot-AI/marimba-api
- Documentación: https://github.com/Charcot-AI/marimba-api/tree/main/docs
- Documentación de entradas de audio: https://github.com/Charcot-AI/marimba-api/blob/main/docs/audio.md
- Documentación de streaming: https://github.com/Charcot-AI/marimba-api/blob/main/docs/streaming.md
- Protocolo de medición de benchmarks: https://github.com/Charcot-AI/marimba-api/blob/main/docs/benchmarks.md
- Web del autor: https://charcot.ai
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/pipecat-ai/smart-turn-data-v3.2-train
