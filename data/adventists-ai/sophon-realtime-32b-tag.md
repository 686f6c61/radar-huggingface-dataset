# adventists-ai/Sophon-Realtime-32B-Tag

## Resumen

Sophon-Realtime-32B-Tag es un modelo de audio-a-audio en tiempo real y full-duplex desarrollado por adventists-ai. Su componente principal es un "cerebro" de 32B parámetros que escucha al usuario de forma continua, decide cuándo tomar el turno y redacta la respuesta junto con etiquetas de sonido en línea (risa, suspiro, respiración, énfasis), que un modelo de voz en streaming interpreta sin leerlas en voz alta. El sistema completo se sirve como un único modelo de vLLM-Omni (pensador, hablante tag-tts, vocoder flow e HiFT) sobre una sola GPU de 80 GB.

El modelo resuelve el problema de la conversación por voz natural: turn-taking real, barge-in (interrupción) y backchannel, junto con comprensión paralingüística del tono, la emoción y el énfasis del hablante. Es relevante porque combina un cerebro de 32B con licencia Apache-2.0, lo que permite uso comercial y ajuste fino de persona y dominio con ms-swift.

La versión documentada es la 1.2.0 (13 de noviembre de 2026). Forma parte de la familia Sophon-Realtime v1, que comparte el mismo cerebro de 32B y difiere en la forma de convertir la respuesta en sonido: Tag (esta ficha), Flash (más ligera y rápida, hasta 40 usuarios por GPU) y E2E (hablante compacto de unos 350M parámetros). El repositorio ocupa 52,5 GB y acumula 1473 descargas y 15 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema full-duplex compuesto: pensador de 32B, hablante tag-tts, vocoder flow + HiFT, servido con vLLM-Omni |
| Parametros totales | 32B (pensador); el hablante tag-tts y el vocoder no detallan recuento |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh) e ingles (en); para japones se recomienda la build Flash |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (etiquetas del repositorio) |

## Arquitectura y entrenamiento

El sistema se organiza en tres etapas encadenadas dentro de un mismo modelo de vLLM-Omni: un pensador de 32B que procesa el audio entrante y genera la respuesta textual con etiquetas de sonido incrustadas; un hablante tag-tts que sintetiza voz en streaming mientras la respuesta aún se está escribiendo; y un vocoder basado en flow más HiFT que produce la forma de onda final. Las etiquetas nunca se leen en voz alta y se eliminan del flujo de texto. El motor subyacente es DuplexJev, y el despliegue requiere vLLM 0.30 y vLLM-Omni 0.30 sobre Python 3.12.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí se documenta la innovación clave: el modo full-duplex real, en el que el modelo escucha durante toda la intervención del usuario y redacta la respuesta de forma anticipada, gestionando turn-taking, barge-in y backchannel. La versión 1.1 incorporó clonación de voz zero-shot a partir de un clip corto, y la 1.2.0 es la versión documentada actualmente.

## Capacidades

- Conversación de voz full-duplex: escucha continua, detección de fin de turno, interrupción y respuesta a señales de continuidad como "mm-hm".
- Comprensión paralingüística: emoción, énfasis, sarcasmo, risa y suspiros directamente desde la voz del usuario.
- Generación de voz expresiva: decide cuándo reír, suspirar, respirar, carraspear o enfatizar una palabra, con etiquetas de sonido interpretadas por el hablante.
- Clonación de voz zero-shot a partir de un clip corto de cualquier voz (desde la versión 1.1).
- Tool calling en modo full-duplex: compatible con la interfaz OpenAI GPT-Live.
- APIs compatibles con OpenAI Realtime: WebSocket `ws://HOST:8000/v1/realtime` y `POST /v1/chat/completions` (audio de entrada, texto y audio en streaming).
- Voces predefinidas: `chelsie` (por defecto, con variantes `chelsie_zh` y `chelsie_en`), `vivian_zh`, `ryan_en`, `brand_zh` y `brand_en`.
- Capacidades multilingües limitadas a chino e inglés.

## Casos de uso

- Atención al cliente por voz: el modelo mantiene conversaciones multi-turno con interrupciones naturales y responde con un tono adecuado al estado emocional del cliente, gracias a su comprensión paralingüística y a la gestión de turnos en tiempo real.
- Asistentes de voz para dispositivos: con una sola GPU de 80 GB se atienden hasta 16 usuarios concurrentes con unos 0,45 s hasta el primer audio, lo que permite desplegar asistentes conversacionales en entornos controlados.
- Agentes telefónicos con tool calling: el soporte de function calling en modo full-duplex permite consultar sistemas internos (pedidos, reservas, incidencias) mientras la conversación sigue activa, con una tasa de respuesta del 100 % según la model card.
- Pruebas de usabilidad y entrevistas moderadas: la clonación de voz zero-shot y la expresividad permiten generar interlocutores sintéticos con voces concretas para simulaciones de investigación.
- Accesibilidad: conversión de voz a voz con matices emocionales para personas con dificultades del habla, preservando la intención y el tono del mensaje original.
- Doblaje y producción de audio: las etiquetas de sonido (risa, suspiro, énfasis) permiten generar actuaciones vocales expresivas a partir de texto, útiles en prototipos de contenido y localización entre chino e inglés.
- Evaluación de sistemas conversacionales: las APIs compatibles con OpenAI Realtime facilitan integrar el modelo como referencia en bancos de prueba de diálogo por voz.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| VoiceBench | 82,8 |
| Big Bench Audio | 81,8 % |
| Comprensión paralingüística (LISTEN, StressTest, MSPB) | 48,6 |
| NVV-SuperBench (ingles / chino) | 0,80 / 0,86 |
| Full-Duplex-Bench v3 tool calling, Pass@1 | 48 % (tasa de respuesta del 100 %) |
| Primer audio, un usuario | ~0,45 s |
| Usuarios concurrentes por GPU de 80 GB | 16 |

Según la model card, el modelo es el primero entre los modelos full-duplex abiertos en VoiceBench y Big Bench Audio, y está a la altura de GPT-4o-mini-Audio en VoiceBench. En comprensión paralingüística supera a Gemini 3.8 Flash (46,9) y Qwen3-Omni (44,6). En tool calling de Full-Duplex-Bench v3 supera a Grok (43 %). No se detallan los métodos de evaluación en la información disponible.

## Requisitos de hardware

- VRAM estimada: una GPU de 80 GB para el sistema completo; los pesos ocupan unos 42 GB y el repositorio 52,5 GB.
- GPU recomendadas: GPU de 80 GB (por ejemplo, A100 o H100) para servir el modelo con vLLM-Omni.
- GPU de consumo: esta build de 32B no está pensada para GPU de consumo; la build Sophon-Realtime-4B-Flash funciona en una GPU de 24 GB o en un Mac de 16 GB, y la 4B-Tag en una GPU de 32 GB.
- Opciones de despliegue: vLLM 0.30 con vLLM-Omni 0.30 y el plugin de Sophon-Realtime, instalados mediante `install.sh` y arrancados con `start.sh`; también hay API alojada compatible con OpenAI Realtime.
- Latencia y throughput: unos 0,45 s hasta el primer audio con un usuario y hasta 16 usuarios concurrentes por GPU de 80 GB. El primer arranque tarda entre 15 y 20 minutos (compilación de kernels y motores TensorRT); los arranques posteriores, entre 5 y 8 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NVV-SuperBench (en / zh) | Primer audio | Usuarios por GPU de 80 GB | Licencia |
|---|---|---|---|---|---|---|
| Sophon-Realtime-32B-Tag | 32B (pensador) | no disponible | 0,80 / 0,86 | ~0,45 s | 16 | Apache-2.0 |
| Sophon-Realtime-32B-Flash | 32B (pensador) | no disponible | 0,63 / 0,77 | 0,22 s | 40 | Apache-2.0 |
| Sophon-Realtime-32B-E2E | 32B (pensador) + hablante ~350M | no disponible | 0,75 / 0,85 | ~0,25 s | 16 | Apache-2.0 |

Las tres builds comparten el mismo cerebro de 32B y difieren en la síntesis de voz: Tag prioriza expresividad, Flash prioriza usuarios por GPU y E2E prioriza el primer audio con voz expresiva. En benchmarks de referencia, la model card cita a GPT-4o-mini-Audio (VoiceBench), Gemini 3.8 Flash (46,9 en paralingüística) y Qwen3-Omni (44,6), sin detallar sus parámetros ni licencias en la información disponible.

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés; para japonés se recomienda la build Flash.
- No se detallan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto en la información disponible.
- El uso comercial está permitido por la licencia Apache-2.0, pero la clonación de voz zero-shot exige consentimiento explícito de la persona cuya voz se clona y puede estar sujeta a normativa de protección de datos y derechos de imagen.
- El despliegue requiere una GPU de 80 GB, lo que excluye hardware de consumo para esta build.
- El primer arranque tarda entre 15 y 20 minutos por la compilación de kernels y motores TensorRT.
- Los resultados de benchmarks provienen de la model card del autor y no se han verificado de forma independiente con los métodos detallados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Tag
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/adventists-ai/Sophon-Realtime
- Build Flash: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Demo de Flash en ZeroGPU: https://huggingface.co/spaces/adventists-ai/sophon-realtime-4b-flash
- Build 4B-Tag: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Tag
- Colección de builds: https://huggingface.co/collections/adventists-ai/sophon-realtime-6afb357253a3a8905ad758b0
- Repositorio de código y despliegue: https://github.com/adventists-ai/sophon-realtime/tree/main/tag
- Changelog: https://github.com/adventists-ai/sophon-realtime/blob/main/CHANGELOG.md
- Vídeo de demostración v1.1: https://github.com/adventists-ai/sophon-realtime#zero-shot-voice-cloning-new-in-v11
- DuplexJev: https://github.com/adventists-ai/duplexjev
- Voz tag-tts: https://huggingface.co/adventists-ai/tag-tts
- Página de la familia v1: https://huggingface.co/adventists-ai/Sophon-Realtime-v1
- API alojada: https://api.adventists.ai/console/
- Documentación de la API: https://api.adventists.ai/console/docs
- Demo en ModelScope Studio: https://www.modelscope.ai/studios/AdventistsAI/Sophon-Realtime
