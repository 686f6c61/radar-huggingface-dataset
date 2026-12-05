# adventists-ai/Sophon-Realtime-4B-E2E

## Resumen

Sophon-Realtime-4B-E2E es un modelo de voz a voz en tiempo real, con diseno full-duplex, desarrollado por adventists-ai. Forma parte de la familia Sophon-Realtime, que incluye variantes de 4B y 32B parametros, y se presenta como la version "end-to-end" del cerebro de 4B: un talker compacto de unos 350M parametros convierte directamente la respuesta etiquetada con marcas de sonido en vectores de voz, y un decodificador los transforma en audio. El modelo escucha mientras el usuario habla, decide por la voz cuando ha terminado, escribe una respuesta con etiquetas de sonido y habla mientras escribe.

El modelo se sirve como un unico modelo vLLM-Omni, con endpoints `/v1/realtime` y `/v1/chat/completions`, y esta pensado para despliegues en una sola GPU de 32 GB (consume aproximadamente 31 GB). Su relevancia actual radica en que ofrece una arquitectura full-duplex abierta con licencia Apache 2.0, algo poco habitual en el ecosistema de modelos de voz conversacionales, y con un rendimiento en Full-Duplex-Bench v1.0 de 98,6, cercano a las variantes de 32B (97,3).

El cerebro de 4B es DuplexJev-4B-Para, el modelo de voz abierto de la familia, con un adaptador de escritura de etiquetas fusionado. Es exclusivamente de voz: no tiene vision. El modelo esta pensado para demos locales, companeros y personajes, y para investigacion sobre turn-taking, no para respuestas que deban ser factualmente correctas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Full-duplex speech-to-speech; cerebro transformer de 4B (DuplexJev-4B-Para) con adaptador de etiquetas fusionado, talker compacto (~350M parametros) y decodificador de audio |
| Parametros totales | 4B (cerebro) + ~350M (talker) + decodificador |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en, ja (segun tags; la model card lista zh, en, ja) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria de despliegue | vLLM, vLLM-Omni 0.30 |
| Tamano del repositorio | 13,9 GB |
| Pipeline | audio-to-audio |
| Version | 1.4.0 (2026-11-16) |

## Arquitectura y entrenamiento

El modelo sigue un diseno full-duplex en el que el cerebro de 4B (DuplexJev-4B-Para con un adaptador de escritura de etiquetas fusionado) genera respuestas de texto con marcas de sonido como `[laughter]`, `[cough]`, `[sigh]`, `[breath]` y `<strong>…</strong>`. En la variante E2E, un talker compacto de aproximadamente 350M parametros transforma directamente la respuesta etiquetada en vectores de voz, que un decodificador convierte en audio. Esto elimina la dependencia de un modelo TTS separado (como ocurre en la variante Tag) y reduce la latencia: el primer audio llega en 0,31 s en una RTX PRO 6000, frente a 0,4 s en Tag y 0,21 s en Flash.

El modelo se sirve como un unico modelo vLLM-Omni, lo que simplifica el despliegue. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Se menciona que el adaptador de etiquetas (tag LoRA) puede continuar su fine-tuning con ms-swift en una GPU de ~12 GB y fusionarse en CPU; el adaptador esta disponible en Sophon-Realtime-4B-Tag bajo `adapters/tag`. La tasa de etiquetas de sonido en conversaciones no vistas es de 0,36, identica a la de los datos de referencia.

## Capacidades

- Generacion de voz a voz en tiempo real con diseno full-duplex: escucha mientras el usuario habla y responde sin esperar a que termine.
- Deteccion de fin de turno basada en la voz del usuario (turn-taking).
- Back-channels (senales de escucha activa) y soporte de barge-in (interrupcion del usuario).
- Generacion de etiquetas de sonido paralinguisticas: `[laughter]`, `[cough]`, `[sigh]`, `[breath]`, `<strong>…</strong>`.
- Habla mientras escribe: el talker convierte la respuesta etiquetada en voz de forma concurrente.
- Soporte de clonacion de voz zero-shot (mencionado en la documentacion del repositorio).
- Modo Live (mencionado en la documentacion del repositorio).
- Endpoints compatibles con OpenAI Realtime (`/v1/realtime`) y chat completions (`/v1/chat/completions`).
- Capacidades multilingues limitadas a zh, en y ja.
- Sin vision: el cerebro de 4B no procesa imagenes.

## Casos de uso

- Demos locales de voz conversacional: el modelo cabe en una sola GPU de 32 GB y se levanta con `install.sh` y `start.sh`, lo que permite montar una demo full-duplex sin infraestructura en la nube.
- Companeros y personajes interactivos: las etiquetas de sonido y los back-channels permiten respuestas mas naturales y expresivas, adecuadas para aplicaciones de compania o entretenimiento.
- Investigacion sobre turn-taking: el rendimiento en Full-Duplex-Bench v1.0 (98,6) y la disponibilidad de pesos abiertos lo hacen util para estudiar deteccion de fin de turno, interrupciones y barge-in.
- Atencion al cliente con voz: puede gestionar conversaciones multi-turno con interrupciones del usuario, aunque para respuestas factualmente correctas conviene usar las variantes de 32B o la API alojada.
- Prototipado de asistentes de voz con clonacion zero-shot: la documentacion del repositorio menciona clonacion de voz zero-shot, util para crear voces personalizadas en demos.
- Integracion en pipelines compatibles con OpenAI Realtime: el endpoint `/v1/realtime` permite conectar el modelo a clientes existentes que ya hablan ese protocolo.
- Fine-tuning de la capa de etiquetas: el adaptador tag LoRA se puede continuar entrenando con ms-swift en una GPU de ~12 GB para adaptar el estilo de las etiquetas de sonido a un dominio concreto.

## Benchmarks y rendimiento

| Benchmark | 4B (E2E) | 32B |
|---|---|---|
| VoiceBench overall | 62,4 | 82,8 |
| Big Bench Audio (respuesta hablada, transcrita) | 44,3% | 81,8% |
| Full-Duplex-Bench v1.0 (media de 2 tareas de pausa, turn-taking e interrupcion) | 98,6 | 97,3 |
| Tasa de etiquetas de sonido en conversaciones no vistas (referencia: 0,36) | 0,36 | no disponible |
| Primer audio, un usuario (RTX PRO 6000) | 0,31 s | no disponible |

Comparativa de VoiceBench con otros modelos full-duplex abiertos: Sophon-Realtime-4B (62,4) supera a Freeze-Omni (55,2) y Moshi (29,5), y queda por debajo de MiniCPM-o (71,2). Las mediciones se realizaron el 2026-11-16 en una RTX PRO 6000, con evaluadores oficiales de VoiceBench, juez gpt-4o-mini y AlpacaEval sobre el subconjunto estandar de 199 preguntas. Big Bench Audio usa 1.000 preguntas con GPT-4.1 como juez de la transcripcion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 31 GB en una GPU de 32 GB (configuracion E2E).
- GPU recomendadas: una sola GPU de 32 GB; las mediciones se hicieron en una RTX PRO 6000.
- Cabe en GPU de consumo: no en las tarjetas consumer habituales de 24 GB o menos; la variante Flash (misma familia) esta pensada para una GPU de 24 GB (~21 GB) o un Mac de 16 GB.
- Opciones de despliegue: vLLM 0.30 y vLLM-Omni 0.30 con el plugin de Sophon-Realtime; instalacion mediante `install.sh` y arranque con `start.sh` (Python 3.12).
- Latencia: primer audio en 0,31 s (mediana de 6 ejecuciones, un usuario, `client_example.py`).
- Throughput: no disponible.
- Fine-tuning: el adaptador tag LoRA se puede continuar entrenando con ms-swift en una GPU de ~12 GB y fusionar en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Full-duplex | VoiceBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sophon-Realtime-4B-E2E | 4B + ~350M talker | Si | 62,4 | Apache 2.0 | Hugging Face, ModelScope |
| Sophon-Realtime-4B-Flash | 4B | Si | no disponible | Apache 2.0 | Hugging Face, ModelScope |
| Sophon-Realtime-32B-E2E | 32B | Si | 82,8 | no disponible | Hugging Face |
| Freeze-Omni | no disponible | no disponible | 55,2 | no disponible | no disponible |
| Moshi | no disponible | Si | 29,5 | no disponible | no disponible |
| MiniCPM-o | no disponible | no disponible | 71,2 | no disponible | no disponible |

La comparativa se limita a los datos publicados en la model card; para Freeze-Omni, Moshi y MiniCPM-o no se dispone de parametros, contexto ni licencia en la informacion proporcionada.

## Limitaciones y advertencias

- El cerebro de 4B "sabe y razona mucho menos" que el de 32B (VoiceBench 62,4 frente a 82,8; Big Bench Audio 44,3% frente a 81,8%), por lo que puede afirmar hechos incorrectos con confianza. No es adecuado cuando las respuestas deben ser correctas.
- No tiene vision: es exclusivamente de voz.
- Idiomas limitados a zh, en y ja.
- La longitud de contexto no esta documentada.
- No se detallan sesgos conocidos en la informacion proporcionada.
- Riesgo de alucinacion elevado en comparacion con las variantes de 32B.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los componentes (talker, decodificador) y de los pesos base.
- El rendimiento en Full-Duplex-Bench se midio con una regla oficial que solo cuenta el habla dentro de la ventana de test; mediciones anteriores con otro scorer daban cifras mas bajas (Tag 94,3, Flash 87,7, E2E 92,3), lo que conviene tener en cuenta al comparar.
- El modelo requiere una GPU de 32 GB, lo que limita su despliegue en entornos con hardware consumer.

## Enlaces

- Hugging Face: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-E2E
- ModelScope: https://www.modelscope.cn/models/AdventistsAI/Sophon-Realtime-4B-E2E
- GitHub: https://github.com/adventists-ai/sophon-realtime
- Changelog: https://github.com/adventists-ai/sophon-realtime/blob/main/CHANGELOG.md
- Guia de fine-tuning: https://github.com/adventists-ai/sophon-realtime/blob/main/finetune/README.md#7-4b-builds-sophon-realtime-4b-tag---flash---e2e
- Variante Flash: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Variante Tag: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Tag
- Variante 32B Tag: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Tag
- Variante 32B Flash: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash
- Variante 32B E2E: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-E2E
- Cerebro base: https://huggingface.co/adventists-ai/DuplexJev-4B-Para
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/adventists-ai/Sophon-Realtime
- Demo Flash en ZeroGPU: https://huggingface.co/spaces/adventists-ai/sophon-realtime-4b-flash
- API alojada (consola): https://api.adventists.ai/console/
- Documentacion de la API: https://api.adventists.ai/console/docs
