# adventists-ai/Sophon-Realtime-v2-29B

## Resumen

Sophon-Realtime-v2-29B es un modelo de voz full-duplex (audio-a-audio) de 29.000 millones de parametros desarrollado por adventists-ai. Su propuesta central es que el modelo "piensa mientras habla": mantiene un flujo de razonamiento paralelo que guia cada frase emitida, de modo que puede empezar a responder aproximadamente 0,25 segundos despues de que el usuario termine de hablar sin sacrificar coherencia en respuestas largas. Se distribuye bajo licencia Apache-2.0 y esta pensado para agentes de voz en tiempo real.

El modelo se construye sobre adventists-ai/DuplexJev-27B como modelo base y se publica con pesos en safetensors, ademas de builds cuantizados en 4 bits, MLX para Apple Silicon y GGUF para llama.cpp. La libreria de referencia es vLLM y el pipeline declarado es audio-to-audio. El repositorio principal ocupa 64,2 GB, lo que corresponde a los pesos en precision completa (80 GB de VRAM en inferencia segun el autor).

Su relevancia actual radica en que compite directamente con los modelos de voz en tiempo real de OpenAI en benchmarks publicos de full-duplex, con la diferencia de ser abierto y desplegable en una sola GPU. El modelo cubre 14 idiomas en su model card (en, zh, ja, ko, de, fr, es, ru, it, pt, vi, th, ar, yue), aunque el campo de idiomas del repositorio solo declara en y zh.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de voz full-duplex audio-a-audio con flujo de razonamiento paralelo; detalles de la arquitectura no especificados) |
| Parametros totales | 29B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | full precision (80 GB VRAM), 4-bit (32 GB), MLX para Apple Silicon (~23 GB), GGUF para llama.cpp |
| Idiomas soportados | en, zh, ja, ko, de, fr, es, ru, it, pt, vi, th, ar, yue (14 idiomas segun la model card; el campo de idiomas del repo solo lista en y zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX, GGUF, MLX |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del transformer ni la composicion del dataset de entrenamiento. Lo que si se documenta es el diseno funcional: un modelo full-duplex con dos flujos acoplados, un flujo de voz que emite audio y un flujo de pensamiento paralelo que razona y condiciona cada frase. Este diseno permite iniciar la respuesta con una latencia de 0,25 s en una H100 mientras el razonamiento continua en segundo plano.

El modelo parte de adventists-ai/DuplexJev-27B y se ha refinado hasta los 29B. La model card menciona dos articulos en arXiv (2612.12517 y 2612.14317) que probablemente contienen los detalles de entrenamiento, pero su contenido no esta incluido en la informacion proporcionada. Tampoco se especifican el numero de tokens de entrenamiento, la presencia de RLHF/DPO ni innovaciones como decodificacion especulativa o atencion lineal. Los benchmarks publicados se han ejecutado con thinking y voz en la misma GPU, lo que sugiere que ambos flujos comparten el mismo modelo y no son modulos separados.

## Capacidades

- Generacion de voz en tiempo real con modo full-duplex: escucha y habla de forma simultanea, sin turnos estrictos.
- Flujo de razonamiento paralelo ("thinking stream") que guia la respuesta hablada y puede visualizarse en la demo.
- Comprension paralinguistica: interpreta tono, enfasis y pausas (51,5 en 11 datasets publicos).
- Gestion de interrupciones: se detiene y responde en el 100% de las interrupciones segun el autor.
- Deteccion de turno robusta: no se autoimpone cuando el usuario solo dice "mm-hm" (0% de intromisiones) ni ante pausas reales (3,2%).
- Tool calling / function calling en conversacion hablada (49% Pass@1 en Full-Duplex-Bench v3).
- Razonamiento multi-paso orientado a agentes de voz.
- Capacidades multilingues en 14 idiomas segun la model card.
- Respuestas habladas a preguntas de conocimiento (VoiceBench BBH, MMSU, OpenBookQA).

## Casos de uso

- Agentes de atencion al cliente por voz: el modelo gestiona conversaciones multi-turno con interrupciones naturales y deteccion de turno fiable, lo que evita que el agente hable encima del cliente en llamadas telefonicas o chat de voz web.
- Asistentes de voz para soporte tecnico con tool calling: puede invocar funciones (consultar estado de pedido, abrir ticket) mientras mantiene la conversacion hablada, adecuado para integrarse en sistemas de telefonia con backend de APIs.
- Entrevistas y encuestas automatizadas: la comprension paralinguistica permite adaptar el tono de la respuesta al estado emocional del interlocutor, util en investigacion de mercado o triaje sanitario telefonico.
- Tutoria de idiomas conversacional: con 14 idiomas declarados y latencia de 0,25 s, sirve para practicar conversacion con correccion en tiempo real y sin sensacion de retardo.
- Asistentes embebidos en entornos de baja latencia: el build GGUF y el de 4 bits (32 GB) permiten desplegar en una sola GPU de gama profesional o en un Mac con Apple Silicon (~23 GB) para prototipos y demos locales.
- Recepcionista virtual para clinicas o comercios: gestion de llamadas entrantes con razonamiento en segundo plano para consultar disponibilidad y confirmar citas mediante tool calling.
- Moderacion y analisis de conversaciones en vivo: el flujo de pensamiento paralelo puede registrarse para auditar por que el agente respondio de una determinada manera, util en entornos regulados.

## Benchmarks y rendimiento

| Metrica | Sophon-Realtime v2 | Mejor modelo de voz de OpenAI | Sophon-Realtime v1 |
|---|---:|---:|---:|
| Big Bench Audio (respuestas habladas) | 97,1 | 96,6 (GPT-Realtime-2 High) | 81,8 |
| Comprension paralinguistica (11 datasets) | 51,5 | 40,9 (GPT-audio-1.5) | 50,2 |
| Full-Duplex-Bench v1.0 (media de 4 tareas) | 98,2 | no disponible | 84,3 |
| Intromision cuando el usuario solo dice "mm-hm" (menor es mejor) | 0% | no disponible | 34,5% |
| Intromision ante pausa real / sintetica (menor es mejor) | 3,2% / 0% | no disponible | 35,2% / 22,6% |
| Se detiene y responde ante interrupcion | 100% | no disponible | 97,5% |
| Tool calling, Full-Duplex-Bench v3 Pass@1 | 49% | no disponible | 43% |
| VoiceBench BBH / MMSU / OpenBookQA | 88,5 / 82,3 / 93,6 | no disponible | 77,5 / 74,4 / 92,1 |
| Latencia fin de turno a primera palabra (H100) | 0,25 s | no disponible | no disponible |

Los datos de Big Bench Audio de otros modelos provienen del leaderboard de speech-to-speech de Artificial Analysis segun el autor. El resto de resultados son autoevaluados en una sola H100 con thinking y voz en la misma GPU.

## Requisitos de hardware

- VRAM en precision completa: 80 GB (una H100 o A100 de 80 GB).
- VRAM en 4 bits: 32 GB, segun el build oficial Sophon-Realtime-v2-29B-4bit.
- Apple Silicon: build MLX con aproximadamente 23 GB, apto para Mac con memoria unificada de 32 GB o superior.
- GPU consumer: el build de 4 bits no cabe en GPUs de 24 GB (RTX 4090); el build GGUF podria permitir cuantizaciones mas agresivas, pero no se especifican requisitos por debajo de 23 GB.
- Despliegue: vLLM es la libreria de referencia; tambien hay soporte para llama.cpp (GGUF) y MLX. Tambien se publica un export ONNX.
- Latencia: 0,25 s de fin de turno a primera palabra en una H100; no se publican cifras de throughput (tokens o frames de audio por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Big Bench Audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sophon-Realtime-v2-29B | 29B | no disponible | 97,1 | Apache-2.0 | Pesos abiertos en HF, ModelScope, GGUF, MLX, 4-bit |
| GPT-Realtime-2 (High) | no disponible | no disponible | 96,6 | propietaria | Solo API |
| GPT-Realtime-2.1 (High) | no disponible | no disponible | 95,8 | propietaria | Solo API |
| GPT-Live-1 | no disponible | no disponible | 90,1 | propietaria | Solo API |
| Sophon-Realtime v1 | no disponible | no disponible | 81,8 | Apache-2.0 | Pesos abiertos |

La comparativa se limita a los datos de Big Bench Audio publicados por el autor; no hay informacion sobre parametros ni contexto de los modelos de OpenAI, ni sobre otros modelos abiertos full-duplex mas alla del predecesor v1.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de seguridad o toxicidad en la informacion disponible.
- Riesgo de alucinacion en respuestas habladas: los benchmarks de conocimiento (VoiceBench) muestran precision alta pero no perfecta (MMSU 82,3), por lo que no es adecuado como fuente de verdad sin verificacion.
- La model card declara 14 idiomas, pero el campo de idiomas del repositorio solo lista ingles y chino; el soporte real del resto de idiomas no esta verificado con benchmarks publicos.
- No se especifica la longitud de contexto ni el comportamiento en conversaciones muy largas.
- Los benchmarks son autoevaluados por el autor; los de Big Bench Audio se puntuan con GPT-4.1 como juez, lo que introduce dependencia de otro modelo propietario.
- Aunque la licencia es Apache-2.0, conviene revisar los terminos de los datasets de audio empleados en el entrenamiento, no detallados en la informacion disponible.
- El requisito de 80 GB en precision completa limita el despliegue en produccion a GPUs de gama alta; el build de 4 bits (32 GB) no cabe en GPUs consumer de 24 GB.
- No hay datos publicados sobre latencia en hardware distinto de la H100 ni sobre throughput en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B
- Build 4 bits: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B-4bit
- Build MLX para Mac: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B-MLX
- Build GGUF para llama.cpp: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B-GGUF
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/adventists-ai/Sophon-Realtime-v2
- Repositorio GitHub: https://github.com/adventists-ai/sophon-realtime
- ModelScope: https://www.modelscope.cn/models/AdventistsAI/Sophon-Realtime-v2-29B
- Paper arXiv 2612.12517: https://arxiv.org/abs/2612.12517
- Paper arXiv 2612.14317: https://arxiv.org/abs/2612.14317
- Modelo base DuplexJev-27B: https://huggingface.co/adventists-ai/DuplexJev-27B
