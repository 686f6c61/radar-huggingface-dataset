# adventists-ai/Sophon-Realtime-4B-Tag

## Resumen

Sophon-Realtime-4B-Tag es un modelo de voz a voz (speech-to-speech) en modo full-duplex desarrollado por adventists-ai, diseñado para mantener conversaciones habladas en tiempo real. A diferencia de los pipelines clasicos de ASR + LLM + TTS, este modelo escucha mientras el usuario habla, decide a partir de la prosodia y el contenido de la voz cuando el interlocutor ha terminado, y genera una respuesta con etiquetas de sonido paralinguistico (`[laughter]`, `[cough]`, `[sigh]`, `[breath]`) que un modelo TTS expresivo (tag-tts) interpreta. Se sirve como un unico modelo en vLLM-Omni con endpoints `/v1/realtime` y `/v1/chat/completions`.

El modelo pertenece a la familia Sophon-Realtime, que cuenta con variantes de 4B y 32B y tres modos de sintesis (Tag, Flash y E2E). Esta build concreta, Tag, parte del cerebro de 4B denominado DuplexJev-4B-Para, al que se le ha fusionado un adaptador LoRA especializado en la escritura de etiquetas de sonido. Esta pensada para ejecutarse en una unica GPU de 32 GB (consumo aproximado de 27 GB) y esta disponible bajo licencia Apache 2.0, lo que facilita su uso comercial y su investigacion.

Su relevancia actual radica en que aborda el problema del turn-taking en conversaciones habladas: la deteccion de fin de turno basada en la voz, los back-channels y la gestion de interrupciones (barge-in). Con una puntuacion de 98.2 en Full-Duplex-Bench v1.0, se situa muy cerca de las builds de 32B del mismo fabricante (97.3), aunque con capacidades de razonamiento notablemente inferiores, lo que lo posiciona como una opcion para demos locales, companeros conversacionales e investigacion sobre interaccion oral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Full-duplex speech-to-speech basada en el modelo de voz DuplexJev-4B-Para con adaptador LoRA de etiquetas de sonido fusionado; sintesis mediante tag-tts |
| Parametros totales | 4B (cerebro); el componente tag-tts se sirve junto al modelo |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en esta build; existe una variante W4 de 4 bits (Sophon-Realtime-4B-Tag-W4) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX; libreria vLLM / vLLM-Omni |
| Tamano del repositorio | 16.8 GB |
| Pipeline | audio-to-audio |
| Hardware de referencia | una GPU de 32 GB (uso aproximado de 27 GB) |
| Version | 1.4.0 (2026-11-16) |

## Arquitectura y entrenamiento

Sophon-Realtime-4B-Tag se construye sobre DuplexJev-4B-Para, un modelo de voz abierto de 4B parametros, al que se le ha fusionado un adaptador LoRA entrenado para insertar etiquetas de sonido paralinguistico en las respuestas generadas. La arquitectura es full-duplex: el modelo procesa el audio de entrada de forma continua mientras genera la salida, lo que permite escuchar y hablar de manera simultanea sin una segmentacion rigida por turnos. La sintesis final la realiza un modelo TTS expresivo (tag-tts) que interpreta las etiquetas escritas por el cerebro, de modo que la respuesta hablada incluye risas, toses, suspiros y respiraciones con una prosodia natural.

El entrenamiento parte del modelo base DuplexJev-4B-Para y anade el adaptador de etiquetas mediante LoRA, que puede continuarse con ms-swift en una sola GPU de aproximadamente 12 GB y fusionarse posteriormente en CPU; el adaptador se distribuye en el repositorio bajo `adapters/tag`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es la integracion de la deteccion de fin de turno basada en la voz y la generacion de etiquetas de sonido dentro de un unico modelo servido por vLLM-Omni, con endpoints compatibles con la API Realtime de OpenAI.

## Capacidades

- Generacion de voz a voz en tiempo real con diseno full-duplex: escucha mientras el usuario habla y responde sin esperar a una senal explicita de fin de turno.
- Deteccion de fin de turno basada en la voz del interlocutor (prosodia y contenido), con soporte de back-channels.
- Gestion de interrupciones (barge-in): el usuario puede interrumpir al modelo durante su respuesta.
- Generacion de etiquetas de sonido paralinguistico: `[laughter]`, `[cough]`, `[sigh]`, `[breath]` y enfasis mediante `<strong>...</strong>`, interpretadas por el modelo tag-tts.
- Conversacion multi-turno en chino e ingles.
- Servido mediante vLLM-Omni con endpoints `/v1/realtime` y `/v1/chat/completions`, compatible con la API Realtime de OpenAI.
- Capacidad de ajuste fino: el adaptador LoRA de etiquetas puede continuarse con ms-swift en una GPU de aproximadamente 12 GB.
- Sin capacidades de vision: el cerebro de 4B es exclusivamente de voz.

## Casos de uso

- Demos locales de voz a voz: el modelo cabe en una unica GPU de 32 GB y permite montar una demo interactiva en tiempo real sin depender de servicios en la nube, gracias a su latencia de primera respuesta de 0.4 s en una RTX PRO 6000.
- Companeros conversacionales y personajes: la generacion de etiquetas de sonido (risas, suspiros, respiraciones) aporta expresividad y naturalidad a personajes virtuales, adecuada para prototipos de asistentes con personalidad.
- Investigacion sobre turn-taking: su puntuacion de 98.2 en Full-Duplex-Bench v1.0 y su diseno full-duplex lo convierten en una base para estudiar deteccion de fin de turno, back-channels e interrupciones en conversaciones habladas.
- Atencion al cliente conversacional de bajo riesgo: para flujos guiados y conversaciones multi-turno donde la precision factual no es critica, el modelo puede gestionar la interaccion oral con interrupciones naturales; para respuestas que deban ser correctas se recomienda la build de 32B o la API alojada.
- Integracion en aplicaciones con la API Realtime de OpenAI: al exponer `/v1/realtime`, puede conectarse a clientes existentes compatibles con dicha API, lo que simplifica la sustitucion de proveedores en prototipos.
- Ajuste fino para dominios concretos: el adaptador LoRA puede continuarse con ms-swift en una GPU de 12 GB, lo que permite adaptar el estilo conversacional o el repertorio de etiquetas de sonido a un caso de uso especifico sin reentrenar el modelo completo.
- Pruebas de concepto en entornos con GPU de 24 GB: mediante la variante cuantizada W4 (Sophon-Realtime-4B-Tag-W4), que ocupa aproximadamente 21 GB, es posible desplegar el modelo en tarjetas de 24 GB.

## Benchmarks y rendimiento

| Metrica | 4B (esta build) | 32B (referencia) |
|---|---|---|
| VoiceBench overall | 62.4 | 82.8 |
| Big Bench Audio (respuesta hablada, transcrita) | 44.3% | 81.8% |
| Full-Duplex-Bench v1.0, build Tag (media de 2 tareas de pausa, turn-taking e interrupcion) | 98.2 | 97.3 |
| Tasa de etiquetas de sonido en conversaciones held-out (referencia: 0.36) | 0.36 | no disponible |
| Primera respuesta de audio, un usuario (RTX PRO 6000) | 0.4 s | no disponible |

Comparativa con otros modelos full-duplex abiertos en VoiceBench: Sophon-Realtime-4B-Tag (62.4) supera a Freeze-Omni (55.2) y Moshi (29.5), y queda por debajo de MiniCPM-o (71.2). Las mediciones se realizaron el 2026-11-16 en una RTX PRO 6000, con evaluadores oficiales de VoiceBench y juez gpt-4o-mini sobre el subconjunto estandar de 199 preguntas de AlpacaEval; Big Bench Audio con 1.000 preguntas y GPT-4.1 como juez de la transcripcion; Full-Duplex-Bench v1.0 con la regla oficial de que solo cuenta el habla dentro de la ventana de prueba (desde 2026-11-27).

## Requisitos de hardware

- VRAM estimada: aproximadamente 27 GB para la build Tag en precision completa; aproximadamente 21 GB para la variante W4 de 4 bits.
- GPU recomendadas: una unica GPU de 32 GB (por ejemplo, RTX PRO 6000 o A100 de 40 GB); para la variante W4, una GPU de 24 GB (RTX 4090, L4, A10G).
- Cabe en GPU de consumo: si, en una RTX 4090 de 24 GB mediante la variante W4; la build Tag estandar requiere una tarjeta de 32 GB.
- Opciones de despliegue: vLLM 0.30 con vLLM-Omni 0.30 y el plugin de Sophon-Realtime, instalado mediante `install.sh` y arrancado con `start.sh`; endpoints `/v1/realtime` y `/v1/chat/completions`.
- Latencia: primera respuesta de audio de 0.4 s con un usuario en una RTX PRO 6000 (mediana de 6 ejecuciones con `client_example.py`).
- Throughput: no disponible en la informacion proporcionada.
- Entorno de ejecucion: Python 3.12, vLLM 0.30 y vLLM-Omni 0.30.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | VoiceBench | Full-Duplex-Bench v1.0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sophon-Realtime-4B-Tag | 4B | Full-duplex speech-to-speech con etiquetas de sonido | 62.4 | 98.2 | Apache 2.0 | Hugging Face, ModelScope |
| Sophon-Realtime-4B-Flash | 4B | Full-duplex con TTS mas ligero y rapido | no disponible | 96.3 | Apache 2.0 | Hugging Face, ModelScope |
| Sophon-Realtime-4B-E2E | 4B | Full-duplex con talker de unos 350M parametros | no disponible | 98.6 | Apache 2.0 | Hugging Face, ModelScope |
| MiniCPM-o | no disponible | Modelo multimodal con voz | 71.2 | no disponible | no disponible | no disponible |
| Freeze-Omni | no disponible | Speech-to-speech full-duplex | 55.2 | no disponible | no disponible | no disponible |
| Moshi | no disponible | Speech-to-speech full-duplex | 29.5 | no disponible | no disponible | no disponible |

Dentro de la propia familia, la build Tag prioriza la expresividad mediante tag-tts, la Flash reduce latencia (0.21 s de primera respuesta) y la E2E obtiene la mejor puntuacion en Full-Duplex-Bench (98.6) a costa de mayor consumo de memoria (unos 31 GB). Las builds de 32B ofrecen un razonamiento muy superior (VoiceBench 82.8, Big Bench Audio 81.8%) para aplicaciones donde la correccion factual es critica.

## Limitaciones y advertencias

- Capacidad de razonamiento limitada: con VoiceBench 62.4 y Big Bench Audio 44.3%, el modelo puede afirmar hechos incorrectos con confianza; el propio autor recomienda usar las builds de 32B o la API alojada cuando las respuestas deban ser correctas.
- Solo voz: el cerebro de 4B no tiene vision, por lo que no admite entrada de imagen a pesar de que la demo en Spaces permita activar la camara con otras builds.
- Idiomas: soporte unicamente de chino e ingles; no se garantiza un comportamiento adecuado en castellano.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo conversacional, puede reproducir sesgos presentes en sus datos de entrenamiento.
- Riesgo de alucinacion: elevado en comparacion con las builds de 32B, especialmente en preguntas factuales o de conocimiento general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los componentes auxiliares (tag-tts, DuplexJev-4B-Para) antes de un despliegue en produccion.
- Requisitos de hardware: la build Tag estandar necesita una GPU de 32 GB; en tarjetas de 24 GB es necesario recurrir a la variante W4, que puede degradar la calidad.
- Madurez: el proyecto esta en version 1.4.0 con cambios frecuentes (por ejemplo, la correccion del evaluador de Full-Duplex-Bench en noviembre de 2026), por lo que las cifras y el comportamiento pueden variar entre versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Tag
- Modelo en ModelScope: https://www.modelscope.cn/models/AdventistsAI/Sophon-Realtime-4B-Tag
- Build Flash (24 GB): https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Build E2E: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-E2E
- Variante cuantizada W4: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Tag-W4
- Builds de 32B: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Tag · https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash · https://huggingface.co/adventists-ai/Sophon-Realtime-32B-E2E
- Modelo base: https://huggingface.co/adventists-ai/DuplexJev-4B-Para
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/adventists-ai/Sophon-Realtime
- Demo Flash en ZeroGPU: https://huggingface.co/spaces/adventists-ai/sophon-realtime-4b-flash
- Repositorio GitHub: https://github.com/adventists-ai/sophon-realtime
- Changelog: https://github.com/adventists-ai/sophon-realtime/blob/main/CHANGELOG.md
- Guia de ajuste fino: https://github.com/adventists-ai/sophon-realtime/blob/main/finetune/README.md#7-4b-builds-sophon-realtime-4b-tag---flash---e2e
- API alojada (compatible con OpenAI Realtime): https://api.adventists.ai/console/
- Documentacion de la API: https://api.adventists.ai/console/docs
