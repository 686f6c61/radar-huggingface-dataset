# adventists-ai/Sophon-Realtime-32B-Flash

## Resumen

Sophon-Realtime-32B-Flash es un modelo de voz a voz (speech-to-speech) full-duplex desarrollado por adventists-ai, publicado bajo licencia Apache 2.0. Se sirve como un único modelo en vLLM-Omni: escucha al usuario de forma continua, redacta la respuesta (opcionalmente con etiquetas de sonido como `[laughter]`, `[cough]`, `[sigh]` o `[breath]`) y habla mientras escribe, emitiendo un frame de audio cada 80 ms. El modelo comparte el "cerebro" de 32B con el resto de la familia Sophon-Realtime v1 (builds Tag y E2E); la diferencia entre Flash y Tag reside únicamente en la etapa de voz, que en Flash es autorregresiva con un único forward pass por paso.

La propuesta de valor de Flash dentro de la familia es la escalabilidad: alcanza 0,22 s hasta el primer audio con un solo usuario y soporta hasta 40 usuarios concurrentes por GPU de 80 GB, frente a los 16 de Tag y E2E. A cambio, la calidad expresiva de la etapa de voz es menor (NVV-SuperBench 0,63 en inglés y 0,77 en chino, frente a 0,80/0,86 de Tag). Es relevante ahora porque combina full-duplex real, comprensión paralingüística y tool calling en un único artefacto desplegable con licencia permisiva, algo poco habitual entre los modelos abiertos de esta categoría.

El modelo está pensado para despliegues con muchos usuarios simultáneos, como atención al cliente o asistentes embebidos en vehículo, donde la latencia del primer audio y el coste por GPU son críticos. La versión publicada es la 1.2.0 (13 de noviembre de 2026), con pesos en safetensors y pensador cuantizado en FP8 (existe una variante BF16 separada de aproximadamente 64 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Full-duplex speech-to-speech con pensador LLM de 32B y etapa de voz autorregresiva (un forward pass por paso); servido en vLLM-Omni |
| Parametros totales | 32B en el pensador (parametros de la etapa de voz no disponibles) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (build principal); BF16 disponible en Sophon-Realtime-32B-Flash-BF16 |
| Idiomas soportados | chino (zh), ingles (en); la model card declara tambien japones (ja) en el campo language |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Sophon-Realtime-32B-Flash se organiza en dos etapas dentro de un único modelo servido por vLLM-Omni. La primera es un pensador de 32B que escucha la entrada de voz, decide los turnos de conversación y redacta la respuesta en texto, incluyendo etiquetas de sonido opcionales que se interpretan como actuación vocal y nunca se leen en voz alta. La segunda es una etapa de voz autorregresiva que convierte esa respuesta etiquetada en audio, emitiendo un frame cada 80 ms. El diseño full-duplex implica que el modelo escucha durante toda la intervención del usuario y va preparando su respuesta en paralelo, de modo que retoma la palabra cuando el usuario termina, se detiene si le interrumpen y continúa si el usuario emite señales de continuidad como "mm-hm".

Flash comparte el pensador con el build Tag; solo cambia la etapa de voz, que en Flash es más ligera y rápida (un solo forward pass por paso), lo que reduce el tiempo hasta el primer audio y multiplica la concurrencia. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card menciona que el modelo se puede afinar en persona, tono y conocimiento de dominio con ms-swift.

## Capacidades

- Generación de voz a voz full-duplex: escucha continua, turn-taking, interrupciones y solapamiento conversacional.
- Comprensión paralingüística: emoción, énfasis, sarcasmo, risas y suspiros a partir de la voz del usuario.
- Producción de etiquetas de sonido performativas (`[laughter]`, `[cough]`, `[sigh]`, `[breath]`, `<laughter>…</laughter>`, `<strong>…</strong>`) que se actúan y no se leen.
- Tool calling en modo full-duplex (Full-Duplex-Bench v3, Pass@1 48%).
- Compatibilidad con la interfaz OpenAI GPT-Live en modo live.
- Clonación de voz zero-shot (introducida en la v1.1).
- Capacidades multimodales parciales: la demo permite activar la cámara, aunque la model card no detalla el alcance de la visión.
- Multilingüe en chino, inglés y, según el campo language, japonés.
- Afinado de persona, tono y dominio mediante ms-swift.

## Casos de uso

- Atención al cliente telefónica: el modelo gestiona conversaciones multi-turno con interrupciones reales y hasta 40 usuarios concurrentes por GPU de 80 GB, lo que reduce el coste por sesión frente a builds con menor concurrencia.
- Asistente embebido en vehículo: la latencia de 0,22 s hasta el primer audio y la capacidad de detenerse cuando el conductor interrumpe lo hacen adecuado para diálogo manos libres en tiempo real.
- Agentes de voz con tool calling: con Pass@1 del 48% en Full-Duplex-Bench v3 y compatibilidad con la interfaz GPT-Live, puede invocar APIs (reservas, consultas de estado) mientras mantiene la conversación.
- Triaje y soporte con detección emocional: la comprensión paralingüística permite detectar frustración o sarcasmo y adaptar la respuesta o escalar a un humano.
- Demo interactiva y prototipado: disponible en Hugging Face Spaces sin GPU ni registro, útil para evaluar la experiencia antes de invertir en infraestructura.
- Investigación en interacción hablada: al ser Apache 2.0 y afinable con ms-swift, sirve como base para estudiar turn-taking, solapamiento y actuación vocal en modelos abiertos.
- Aplicaciones de accesibilidad: conversación por voz natural con pausas e interrupciones para usuarios que dependen de interfaces habladas.

## Benchmarks y rendimiento

| Benchmark | Sophon-Realtime-32B-Flash | Referencia |
|---|---|---|
| VoiceBench | 82,8 (pensador compartido con la familia) | Nivel de GPT-4o-mini-Audio según el autor |
| Big Bench Audio | 81,8% | No disponible para comparativa directa |
| Paralinguistic understanding (LISTEN, StressTest, MSPB) | 48,6 | Gemini 3.8 Flash: 46,9; Qwen3-Omni: 44,6 |
| NVV-SuperBench en / zh | 0,63 / 0,77 | Tag: 0,80 / 0,86; E2E: 0,75 / 0,85 |
| Full-Duplex-Bench v3 tool calling (Pass@1) | 48% | Grok: 43% |

Rendimiento de servicio en una H100 80 GB con pensador FP8 (voz del usuario hasta primer chunk de audio):

| Carga | Primer audio mediana / P90 | Stall (mediana) |
|---|---|---|
| 1 stream | 0,22 / 0,23 s | 0 |
| 20 streams | 0,29 / 0,31 s | 0 |
| 40 streams | 0,33 / 0,37 s | 0,01 s |
| 64 streams | 0,46 / 0,66 s | 0,13 s (6 de 64 se retrasaron más de 0,3 s) |

Medido el 29 de noviembre de 2026 con la release 1.6.3, CUDA MPS y TensorRT activados. En el lanzamiento: 0,31 s para un stream y 0,58/0,67 s para 40.

## Requisitos de hardware

- VRAM estimada: aproximadamente 55 GB por instancia en el build FP8; el build BF16 ocupa unos 64 GB y suele requerir dos dispositivos.
- GPU recomendadas: una H100 80 GB por instancia; también válida cualquier GPU de 80 GB. Para más de 40 streams, una instancia por GPU detrás de un balanceador.
- GPU de consumo: el build de 32B no cabe en GPU de consumo; la alternativa oficial es Sophon-Realtime-4B-Flash, que funciona en una GPU de 24 GB.
- Despliegue: vLLM-Omni (librería declarada del modelo), con CUDA MPS y TensorRT según `start.sh`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,22 s hasta el primer audio con un usuario; 0,33 s de mediana con 40 streams; hasta 40 concurrentes por GPU de 80 GB.
- Arranque: la primera vez compila kernels (unos 10 minutos); los arranques posteriores tardan 5-8 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de voz (NVV-SuperBench en/zh) | Primer audio | Usuarios por GPU 80 GB | Licencia |
|---|---|---|---|---|---|---|
| Sophon-Realtime-32B-Flash | 32B | no disponible | 0,63 / 0,77 | 0,22 s | 40 | Apache 2.0 |
| Sophon-Realtime-32B-Tag | 32B | no disponible | 0,80 / 0,86 | ~0,45 s | 16 | Apache 2.0 |
| Sophon-Realtime-32B-E2E | 32B (talker de ~350M) | no disponible | 0,75 / 0,85 | ~0,25 s | 16 | Apache 2.0 |
| Sophon-Realtime-4B-Flash | 4B | no disponible | no disponible | no disponible | no disponible | Apache 2.0 |

Frente a modelos propietarios, el autor sitúa el pensador a la altura de GPT-4o-mini-Audio en VoiceBench y por delante de Gemini 3.8 Flash y Qwen3-Omni en comprensión paralingüística, y a Flash por delante de Grok en tool calling full-duplex (48% frente a 43%).

## Limitaciones y advertencias

- La etapa de voz de Flash es menos expresiva que la de Tag: NVV-SuperBench cae de 0,80/0,86 a 0,63/0,77 en inglés/chino.
- El rendimiento se degrada con carga: a 64 streams, 6 de 64 se retrasaron más de 0,3 s.
- El contexto máximo no está documentado; no se puede planificar en función de él.
- Idiomas declarados: chino, inglés y japonés en el campo language, pero la model card solo detalla evaluaciones en chino e inglés.
- No se han publicado detalles sobre sesgos, dataset de entrenamiento ni tasas de alucinación.
- El tool calling en full-duplex alcanza Pass@1 del 48%, insuficiente para flujos críticos sin validación adicional.
- El build FP8 requiere hardware compatible con FP8; sin él hay que usar la variante BF16 de ~64 GB.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de voz y de la clonación zero-shot en el contexto regulatorio aplicable.
- El primer arranque tarda unos 10 minutos por compilación de kernels, lo que afecta a despliegues con autoescalado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash
- Variante BF16: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash-BF16
- Build Tag: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Tag
- Build E2E: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-E2E
- Build 4B: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Colección de la familia: https://huggingface.co/collections/adventists-ai/sophon-realtime-6afb357253a3a8905ad758b0
- Página de la familia v1: https://huggingface.co/adventists-ai/Sophon-Realtime-v1
- Repositorio GitHub: https://github.com/adventists-ai/sophon-realtime
- Changelog: https://github.com/adventists-ai/sophon-realtime/blob/main/CHANGELOG.md
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/adventists-ai/Sophon-Realtime
- Demo en ModelScope Studio: https://www.modelscope.ai/studios/AdventistsAI/Sophon-Realtime
- API hospedada: https://api.adventists.ai/console/
- Documentación de la API: https://api.adventists.ai/console/docs
