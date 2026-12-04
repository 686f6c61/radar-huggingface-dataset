# adventists-ai/Sophon-Realtime-4B-Flash

## Resumen

Sophon-Realtime-4B-Flash es un modelo de voz full-duplex de 4.000 millones de parámetros desarrollado por adventists-ai, diseñado para mantener conversaciones habladas en tiempo real: escucha mientras el usuario habla, respeta las pausas a mitad de frase, responde con un primer audio en torno a 0,2 segundos y se detiene en el momento en que el usuario interrumpe. Se distribuye bajo licencia Apache-2.0 y está pensado para ejecutarse en local, con un único GPU de 24 GB (consume aproximadamente 21 GB) o en un Mac con 16 GB o más mediante la build MLX.

El modelo forma parte de la familia Sophon-Realtime, que comparte un "cerebro" de 4B (DuplexJev-4B-Para, un modelo de habla con un adaptador de escritura de etiquetas fusionado) y se ofrece en tres variantes: Tag, Flash y E2E. La variante Flash que nos ocupa emplea un modelo de voz más ligero y rápido que pronuncia la respuesta etiquetada en un único forward pass por trama de 80 ms, lo que la sitúa como la opción de menor latencia (0,21 s hasta el primer audio) y menor huella de memoria del trío.

Su relevancia actual radica en que ofrece conversación de voz full-duplex —turn-taking natural, barge-in, back-channels, clonación de voz en tiempo real y habla expresiva con etiquetas de sonido— en un tamaño que cabe en hardware de consumo profesional, con una API compatible con OpenAI Realtime y soporte para LiveKit y Pipecat. Está optimizado para chino e inglés, con uso aceptable en francés, español, italiano, alemán y japonés para conversación cotidiana.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de voz full-duplex; cerebro de habla de 4B (DuplexJev-4B-Para) con adaptador de escritura de etiquetas fusionado, acoplado a un modelo de voz ligero que sintetiza la respuesta etiquetada (un forward pass por trama de 80 ms) |
| Parámetros totales | 4B (cerebro); el componente de voz es un modelo aparte no cuantificado en la información disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | chino y inglés (mejor rendimiento); francés, español, italiano, alemán y japonés (conversación cotidiana) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería vllm; build MLX disponible por separado) |

## Arquitectura y entrenamiento

Sophon-Realtime-4B-Flash es un sistema de speech-to-speech full-duplex construido sobre un cerebro de habla de 4B, DuplexJev-4B-Para, al que se le ha fusionado un adaptador de escritura de etiquetas. El cerebro se encarga del entendimiento del habla, la decisión de turno y la generación de la respuesta en forma de texto etiquetado; la variante Flash delega la síntesis a un modelo de voz más ligero y rápido que convierte esa respuesta etiquetada en audio en un único forward pass por trama de 80 ms. Esta separación es la que permite la baja latencia de la build Flash (0,21 s hasta el primer audio en una RTX PRO 6000) frente a los 0,4 s de la build Tag y los 0,31 s de la E2E.

El modelo está diseñado para el diálogo hablado en tiempo real: procesa el audio del usuario de forma continua, decide cuándo ha terminado el turno respetando pausas a mitad de frase, emite back-channels, gestiona el barge-in y produce habla expresiva mediante etiquetas de sonido (risas, suspiros, énfasis). La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; tampoco se especifican innovaciones de atención más allá del esquema full-duplex descrito. El modelo es solo de voz: el cerebro de 4B no tiene visión.

## Capacidades

- Conversación de voz full-duplex en tiempo real con turn-taking natural: espera pausas a mitad de frase, responde con un primer audio en torno a 0,2 s y se detiene cuando el usuario interrumpe.
- Clonación de voz en tiempo real a partir de unos pocos segundos de audio (disponible en las builds Flash y Tag).
- Habla expresiva mediante etiquetas de sonido: risas, suspiros y énfasis en palabras cuando encaja.
- Percepción paralingüística: interpreta el tono, la emoción y el acento del usuario, no solo las palabras.
- Back-channels y gestión de barge-in durante la conversación.
- Capacidades multilingües: chino e inglés como idiomas principales; francés, español, italiano, alemán y japonés para conversación cotidiana.
- Servidor drop-in compatible con OpenAI Realtime, con integración en LiveKit y Pipecat.
- Ajuste fino mediante LoRA con ms-swift en un único GPU (aproximadamente 12 GB) y fusión en CPU.
- Limitaciones declaradas: la build de 4B no llama a herramientas y su conocimiento es mucho menor que el de las builds de 32B de la familia.

## Casos de uso

- Atención al cliente por voz: el modelo puede gestionar conversaciones habladas multi-turno con turn-taking natural y barge-in, de modo que el usuario puede interrumpir y corregir sin que el sistema se solape; encaja en centralitas y agentes telefónicos compatibles con OpenAI Realtime.
- Asistentes de voz embebidos en local: al caber en un único GPU de 24 GB (unos 21 GB) o en un Mac de 16 GB o más con la build MLX, permite desplegar un asistente conversacional sin depender de la nube, útil en entornos con requisitos de privacidad.
- Práctica de conversación idiomática: con soporte de chino, inglés, francés, español, italiano, alemán y japonés para conversación cotidiana, sirve como compañero de práctica oral que reacciona al tono y al acento del estudiante.
- Clonación de voz para locuciones y avatares: a partir de unos segundos de audio, el modelo reproduce una voz concreta en tiempo real, aplicable a doblaje, narración interactiva o personajes de avatar.
- Agentes de voz en pipelines de LiveKit o Pipecat: el servidor drop-in compatible con OpenAI Realtime permite integrar el modelo en infraestructuras de comunicación en tiempo real existentes sin reescribir la capa de transporte.
- Prototipado e investigación en interacción full-duplex: la licencia Apache-2.0 y la posibilidad de ajuste fino con LoRA en un solo GPU facilitan experimentar con políticas de turn-taking, back-channels y habla expresiva sobre datos propios.
- Demos interactivas y experiencias telefónicas: el modelo puede atenderse mediante el espacio de Hugging Face, la API alojada o una llamada telefónica, lo que simplifica la validación con usuarios antes de un despliegue propio.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, comparando con Haru-4B, PersonaPlex-7B y Moshi-7B sobre las mismas preguntas habladas y el mismo pipeline:

| Prueba | Sophon-Realtime-4B | Haru-4B | PersonaPlex-7B | Moshi-7B |
|---|---|---|---|---|
| QA abierta · VoiceBench AlpacaEval (1–5) | 4,30 | 1,81 | 3,20 | 2,62 |
| QA cotidiana · VoiceBench CommonEval (1–5) | 3,57 | 1,84 | 2,57 | 2,15 |
| QA de conocimiento · VoiceBench SD-QA (US) | 42,1 % | 13,7 % | 25,7 % | 30,0 % |
| Razonamiento hablado · Big Bench Audio | 45,4 % | 15,8 % | 24,8 % | 27,8 % |
| Turn-taking · Full-Duplex-Bench v1.0 | 96,3 | 64,7 | 68,7 | 49,4 |

Comparativa interna de la familia 4B frente a 32B:

| Métrica | 4B | 32B |
|---|---|---|
| VoiceBench overall | 62,4 | 82,8 |
| Big Bench Audio (respuesta hablada, transcrita) | 44,3 % | 81,8 % |
| Full-Duplex-Bench v1.0, build Flash (media de 2 tareas de pausa, turn-taking e interrupción) | 96,3 | 97,3 |
| Tasa de etiquetas de sonido en conversaciones reservadas (referencia: 0,36) | 0,36 | — |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 21 GB en la build Flash, que cabe en un único GPU de 24 GB.
- GPU recomendadas: una GPU de 24 GB para la build Flash; el autor reporta latencias de primer audio sobre RTX PRO 6000 (0,21 s en Flash). Las builds Tag y E2E requieren un GPU de 32 GB (unos 27 GB y 31 GB respectivamente).
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB; también en un Mac con 16 GB o más mediante la build MLX.
- Opciones de despliegue: vLLM (librería del modelo), servidor propio del repositorio con endpoint compatible con OpenAI Realtime (ws://127.0.0.1:8000/v1/realtime), integración con LiveKit y Pipecat, y build MLX para Apple Silicon.
- Latencia y throughput: primer audio de 0,21 s en la build Flash sobre RTX PRO 6000; el resto de cifras de throughput no están disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Full-Duplex-Bench v1.0 | VoiceBench AlpacaEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sophon-Realtime-4B-Flash | 4B | no disponible | 96,3 | 4,30 | Apache-2.0 | Hugging Face, ModelScope, API alojada, demo |
| Haru-4B | 4B | no disponible | 64,7 | 1,81 | no disponible | no disponible |
| PersonaPlex-7B | 7B | no disponible | 68,7 | 3,20 | no disponible | no disponible |
| Moshi-7B | 7B | no disponible | 49,4 | 2,62 | no disponible | no disponible |

## Limitaciones y advertencias

- La build de 4B no llama a herramientas (sin tool calling ni function calling) y su conocimiento es mucho menor que el de las builds de 32B de la familia; el autor recomienda estas últimas cuando las respuestas deben ser correctas.
- El cerebro de 4B es solo de voz: no tiene capacidades de visión.
- El rendimiento lingüístico es claramente mejor en chino e inglés; francés, español, italiano, alemán y japonés están indicados solo para conversación cotidiana, no para usos técnicos o de alta precisión.
- Riesgo de alucinación en preguntas de conocimiento: los resultados de SD-QA (42,1 %) y Big Bench Audio (45,4 %) muestran una precisión limitada, por lo que no es adecuado como fuente de verdad factual.
- La clonación de voz en tiempo real plantea riesgos de suplantación y uso indebido; aunque la licencia es Apache-2.0, conviene aplicar controles de consentimiento y verificación en producción.
- La información disponible no detalla sesgos conocidos, composición del dataset de entrenamiento ni longitud de contexto, lo que dificulta evaluar su comportamiento en dominios sensibles.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre exactitud factual ni sobre el cumplimiento normativo en jurisdicciones con reglas específicas sobre síntesis de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Modelo en ModelScope: https://www.modelscope.cn/models/AdventistsAI/Sophon-Realtime-4B-Flash
- Repositorio GitHub: https://github.com/adventists-ai/sophon-realtime
- Guía de ajuste fino: https://github.com/adventists-ai/sophon-realtime/blob/main/finetune/README.md#7-4b-builds-sophon-realtime-4b-tag---flash---e2e
- Changelog: https://github.com/adventists-ai/sophon-realtime/blob/main/CHANGELOG.md
- Comparativa de la familia: https://www.adventists.ai/research/sophon-4b-compare/
- Dataset con todas las respuestas de la comparativa: https://huggingface.co/datasets/adventists-ai/sophon-realtime-4b-compare
- Espacio de demostración: https://huggingface.co/spaces/adventists-ai/Sophon-Realtime?mode=rt4b
- Demo ZeroGPU: https://huggingface.co/spaces/adventists-ai/sophon-realtime-4b-flash
- API alojada: https://api.adventists.ai/console/
- Build MLX: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash-MLX
- Build Tag: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Tag
- Build E2E: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-E2E
- Build 32B Tag: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Tag
- Build 32B Flash: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash
- Build 32B E2E: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-E2E
- Cerebro base DuplexJev-4B-Para: https://huggingface.co/adventists-ai/DuplexJev-4B-Para
- Visión general de la familia: https://huggingface.co/adventists-ai/Sophon-Realtime-v1
