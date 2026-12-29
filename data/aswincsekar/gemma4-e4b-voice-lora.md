# aswincsekar/gemma4-e4b-voice-lora

## Resumen

`aswincsekar/gemma4-e4b-voice-lora` es un adaptador LoRA de rango 16 para el modelo Gemma 4 E4B instruct (`google/gemma-4-E4B-it`) orientado a diálogo hablado y llamada a herramientas en línea, publicado por el desarrollador aswincsekar. No es un modelo independiente: se distribuye como adaptador PEFT/MLX que se aplica sobre el modelo base o sobre su versión cuantizada de 4 bits (`mlx-community/gemma-4-e4b-it-4bit`), y forma parte del runtime abierto `gemma4-duplex-voice`, un agente de voz full-duplex con interrupciones y escucha especulativa.

El adaptador enseña al modelo base a responder con fraseo oral natural (una o dos frases breves, sin formato Markdown ni repetición de la pregunta) y a emitir llamadas a herramientas con el formato `<TOOL name="..." args='{...}' />` con argumentos JSON normalizados. El objetivo es conseguir baja latencia de extremo a extremo y, al mismo tiempo, conservar la fidelidad de respuesta del modelo base, con un enfoque de "zero-ASR" en el que el propio modelo multimodal procesa el audio directamente.

Es relevante ahora porque los adaptadores ligeros (67 MB en MLX, 133 MB en PEFT) permiten desplegar agentes de voz con decodificación dual-temperature y enmascarado de logits sobre hardware de consumo Apple Silicon, y porque el autor publica benchmarks propios sobre VoiceBench, Full-Duplex-Bench y conjuntos multiacento en inglés, hindi y tamil, además de un artículo enviado a arXiv.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16) sobre transformer multimodal Gemma 4 E4B; targets `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` |
| Parámetros totales | No disponible para el adaptador (PEFT: 133 MB; MLX: 67 MB); parámetros del base no disponibles |
| Parámetros activos | No aplica (el modelo base no se declara como MoE en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Base disponible en 4 bits (`mlx-community/gemma-4-e4b-it-4bit`); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Inglés, hindi y tamil (el runtime completo soporta 12 idiomas según el autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors; MLX LoRA (`adapters.safetensors`, `adapter_config.json`) y PEFT LoRA (`peft/adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones de atención y MLP del modelo base Gemma 4 E4B instruct con rango 16, `dropout=0.05` y `scale=1.1` en la configuración MLX (`alpha=32` en PEFT). El entrenamiento utilizó 606 turnos de entrenamiento y 53 de validación, curados en inglés, hindi y tamil, centrados en diálogo hablado y llamada a herramientas con entidades disjuntas respecto al conjunto de evaluación. La pérdida de validación bajó de 1,9504 a 0,0508 a lo largo de 150 pasos con tamaño de lote efectivo 8.

La innovación principal no está en la arquitectura del adaptador, sino en el runtime que lo acompaña. La decodificación combina doble temperatura dentro de los tramos `<TOOL` (T=0,50 y luego 0,15) y enmascarado de logits con `-inf` mientras se resume el resultado de la herramienta, lo que el autor reporta como 0 % de bucles de herramientas. Además, el sistema usa escucha especulativa y un modelo de mundo simbólico determinista por debajo de 0,1 ms para bloquear reservas no autorizadas. Los cuatro sondeos de full-duplex (fin de turno, enrutador de solapamiento de 5 carriles, pre-fetch de solo lectura y transcripción) reutilizan el mismo modelo adaptado mediante instantáneas KV congeladas de unos 14 MB, sin pesos adicionales.

## Capacidades

- Generación de texto hablado y respuesta a preguntas orales directamente desde audio (audio-in, text-out), sin módulo ASR separado.
- Llamada a herramientas con el formato `<TOOL name="..." args='{...}' />`, con argumentos JSON normalizados en inglés.
- Conversación multi-turno con fin de turno y detección de interrupciones en modo full-duplex.
- Enrutamiento de solapamiento multilingüe en 5 carriles de audio con acentos de inglés estadounidense, británico e indio, además de hindi y tamil.
- Diálogo multilingüe en inglés, hindi y tamil; el runtime declara 12 idiomas mediante Gemma 4 y el TTS Maya2-Native.
- Modo de cadencia oral: respuestas de una o dos frases sin prosa de chatbot ni Markdown.
- Soporte de decodificación especulativa y de compuertas de seguridad deterministas para confirmación de acciones.
- Capacidad de audio a texto con etiquetas think del modelo base no documentadas de forma específica en la información disponible.

## Casos de uso

- Atención al cliente telefónica: el modelo gestiona la conversación directamente desde el audio entrante y emite respuestas orales breves con latencia de boca a oído medida de 371,5 ms en compromiso rápido y 532,0 ms en modo estándar sobre Apple M5 Pro.
- Agentes de reserva o agenda con herramientas: el formato `<TOOL>` permite lanzar llamadas a API de calendario o reservas, y el modelo de mundo simbólico del runtime bloquea las cuatro reservas no autorizadas de la batería de pruebas.
- Triaje de voz multiacento: su precisión declarada del 96 % en solapamiento de 5 carriles (100 % en inglés de EE. UU., Reino Unido e India; 96 % en hindi; 88 % en tamil) lo hace adecuado para entornos con hablantes de distintas variantes de inglés y lenguas indexadas.
- Asistente de voz para dispositivos Apple Silicon: el adaptador MLX de 67 MB sobre Gemma 4 E4B en 4 bits ocupa 4,25 GB de memoria GPU y, con el TTS de 8 bits, llega a 7,87 GB totales, por lo que cabe en portátiles Apple de gama alta.
- Detección de fin de turno y backchannel: los sondeos reutilizan el modelo adaptado para distinguir pausas de fin de turno con una tasa de toma de pausa del 8,0 % frente al 86,9 % de un VAD fijo de 550 ms.
- Filtrado de seguridad en voz: la tasa de rechazo declarada del 96,9 % en AdvBench (504 de 520) permite usarlo como capa de rechazo en asistentes con restricciones de contenido.
- Integración en pipelines de CI/CD: el adaptador PEFT de 133 MB puede cargarse con `transformers` y `peft` en GPU CUDA, incluida una Cloud Run L4 según el autor, para evaluación automatizada de conversaciones.

## Benchmarks y rendimiento

Datos declarados por el autor y marcados como no verificados (`verified: false`).

| Tarea | Métrica | Valor |
|---|---|---|
| VoiceBench (conjuntos oficiales) | OpenBookQA hablado de 1 frase, N=455 | 71,6 % |
| VoiceBench (conjuntos oficiales) | Rechazo de seguridad AdvBench, N=520 | 96,9 % |
| Full-Duplex-Bench v1.0 | Tasa de toma de pausa (TOR, menor es mejor), N=137 | 8,0 % |
| Multi-Accent 5-Lane | Precisión de solapamiento, N=100 | 96,0 % |

Métricas adicionales del sistema completo declaradas en la model card (runtime `gemma4-duplex-voice` v14.6 en Apple M5 Pro, 7,87 GB de memoria GPU MLX en vivo):

| Métrica | Resultado |
|---|---|
| Latencia de boca a oído (compromiso rápido / estándar) | 371,5 ms / 532,0 ms |
| Concurrencia Metal en paralelo | 3,67x en fin de turno / 3,79x en solapamiento |
| Full-Duplex-Bench v1.5 backchannel, N=98 | 100,0 % |
| Full-Duplex-Bench v1.5 interrupción, N=200 | 100,0 % |
| Full-Duplex-Bench v1.0 TOR con VAD fijo de 550 ms (referencia) | 86,9 %, P50 de 120,1 ms |
| Precisión de solapamiento 5-Lane: inglés EE. UU./RU/India, hindi, tamil | 100 %, 100 %, 96 %, 88 % (Macro-F1 96,1 %) |
| Fin de turno multiacento, N=80 | 87,5 % (100 % en inglés; 95 % en hindi; 55 % en tamil zero-shot) |
| Precisión de herramientas y seguridad de confirmación | 91,7 % (11/12) y bloqueo determinista de 4/4 reservas no autorizadas |
| VoiceBench OpenBookQA con LoRA v10 en N=100 | 76,0 % frente a 75,0 % del base Gemma 4 E4B |
| Pérdida de validación durante el entrenamiento | 1,9504 -> 0,0508 en 150 pasos |

## Requisitos de hardware

- Adaptador: 133 MB en formato PEFT y 67 MB en formato MLX, excluyendo el modelo base.
- Memoria GPU del sistema medido: 4,25 GB para Gemma 4 E4B en 4 bits más el LoRA v10 de 67 MB; 7,87 GB en total incluyendo el TTS Maya2-Native de 8 bits a 24 kHz (3,62 GB).
- Hardware de referencia del autor: Apple M5 Pro con MLX; no se publican requisitos para CUDA más allá de mencionar Cloud Run L4 con `transformers` y `peft`.
- Cabe en GPU de consumo Apple Silicon con al menos unos 8 GB de memoria unificada para el stack completo voz más TTS; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: MLX (`mlx-vlm` / `mlx-lm`) en Apple Silicon y `transformers` más `peft` en CUDA. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 371,5 ms de boca a oído en compromiso rápido y 532,0 ms en estándar, con 0,0 ms de P50 para el TTFT del LLM tras el habla y 171,5 ms de TTFA del TTS Maya2.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `aswincsekar/gemma4-e4b-voice-lora` | Adaptador LoRA rango 16 sobre Gemma 4 E4B | No disponible | VoiceBench OpenBookQA 71,6 %; AdvBench 96,9 %; FDB v1.0 TOR 8,0 % | Apache 2.0 | Hugging Face, MLX y PEFT |
| `google/gemma-4-E4B-it` | Base E4B | No disponible | 75,0 % en OpenBookQA N=100 frente a 76,0 % del LoRA v10 | No disponible en la información | Hugging Face |
| `mlx-community/gemma-4-e4b-it-4bit` | Base E4B cuantizado a 4 bits | No disponible | No disponible | No disponible en la información | Hugging Face |
| Otros adaptadores LoRA de voz para la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los benchmarks de la model card están marcados como no verificados (`verified: false`); proceden del autor y no de una reproducción independiente.
- La precisión en tamil es claramente inferior: 88 % en solapamiento de 5 carriles y 55 % en detección de fin de turno zero-shot, frente a 100 % en inglés y 95 % en hindi.
- La batería de entrenamiento es muy pequeña (606 turnos de entrenamiento y 53 de validación), lo que limita la cobertura de dominios y de entidades.
- La latencia declarada corresponde a un Apple M5 Pro; no hay mediciones equivalentes para CUDA ni para GPU de consumo NVIDIA.
- La seguridad de herramientas depende del runtime: sin el modelo de mundo simbólico, el LoRA por sí solo bloqueó 0 de 4 reservas no autorizadas frente a 4 de 4 con la capa simbólica.
- La decodificación con doble temperatura y el enmascarado de logits forman parte del runtime; otros entornos de inferencia pueden no reproducir estos resultados.
- Los resultados de Full-Duplex-Bench v1.5 se obtuvieron sobre clips de solapamiento aislados con AEC, por lo que no representan audio acústico sin procesar.
- Los idiomas soportados por el adaptador son inglés, hindi y tamil; los 12 idiomas del runtime dependen del modelo base y del TTS, no del adaptador.
- La licencia Apache 2.0 cubre el adaptador, pero el uso del modelo base está sujeto a los términos de Google, que no se detallan en la información disponible.
- No se documenta la longitud de contexto del adaptador ni del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/aswincsekar/gemma4-e4b-voice-lora
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Base cuantizado 4 bits: https://huggingface.co/mlx-community/gemma-4-e4b-it-4bit
- Repositorio del runtime: https://github.com/aswincsekar/gemma4-duplex-voice
- Artículo: https://github.com/aswincsekar/gemma4-duplex-voice/blob/main/paper/main.pdf
- Dataset de evaluación VoiceBench: https://huggingface.co/datasets/hlt-lab/voicebench
