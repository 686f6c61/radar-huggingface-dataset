# adventists-ai/Sophon-Realtime-v1

## Resumen

Sophon-Realtime v1 es una familia de modelos de voz full-duplex de extremo a extremo desarrollada por Adventists AI, publicada bajo licencia Apache-2.0. Su rasgo diferencial es que escucha y habla de forma simultanea, como en una llamada telefonica: detecta el turno de palabra, se detiene cuando el usuario interrumpe y responde con entonacion propia, incluyendo risas, suspiros o carraspeos cuando la conversacion lo requiere. Ademas de transcribir contenido, interpreta la prosodia del interlocutor (dudas, enfasis, sarcasmo, risas) y la refleja en su respuesta.

La familia comparte un mismo "cerebro" de 32B parametros que escucha, decide cuando tomar el turno y redacta la respuesta; las tres variantes se diferencian en como convierten esa respuesta en sonido: Tag (etiquetas de sonido interpretadas por un modelo de sintesis expresiva), Flash (sintesis mas ligera y rapida) y E2E (un talker compacto de unos 350M parametros que genera vectores de voz continuos). El repositorio `Sophon-Realtime-v1` contiene los pesos de la variante Tag, recomendada por el autor, con un tamano de 44,6 GB.

El modelo esta pensado para agentes de voz en tiempo real: atencion al cliente, companeros conversacionales, asistentes en vehiculo y demos interactivas. Su relevancia actual radica en que combina comprension paralinguistica de primer nivel entre modelos open full-duplex con latencias de primera respuesta de 0,22-0,45 s y soporte de tool calling en modo full-duplex, todo servible en una unica GPU de 80 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Full-duplex speech-to-speech; cerebro de 32B parametros (escucha, gestion de turno y generacion de respuesta) con modulos de sintesis segun variante (Tag, Flash, E2E con talker de ~350M) |
| Parametros totales | 32B (cerebro compartido); talker E2E ~350M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; despliegue via vLLM-Omni) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio de 44,6 GB); tambien ONNX y vLLM |
| Pipeline | audio-to-audio |
| Libreria de despliegue | vLLM (vLLM-Omni) |
| Tamano del repositorio | 44,6 GB |

## Arquitectura y entrenamiento

La familia Sophon-Realtime v1 se articula en torno a un unico modelo central de 32B parametros que cumple tres funciones: escuchar el audio entrante de forma continua, decidir cuando tomar el turno y redactar la respuesta. Sobre ese cerebro se montan tres estrategias de sintesis. En la variante Tag, el cerebro escribe la respuesta con etiquetas de sonido y un modelo de sintesis expresiva las interpreta; en Flash, la misma respuesta etiquetada la pronuncia un modelo de sintesis mas ligero y rapido; en E2E, un talker compacto de aproximadamente 350M parametros genera directamente vectores de voz continuos, sin tokens de habla intermedios.

El modelo incorpora DuplexJev, un modelo abierto propio de decision de habla que actua como "oidos" del sistema y gestiona la deteccion de turno y la comprension paralinguistica. El diseno es full-duplex real: el sistema escucha mientras habla, anticipa su respuesta durante la intervencion del usuario y se detiene al ser interrumpido para responder a la nueva pregunta. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El articulo tecnico asociado es arXiv:2609.21967.

## Capacidades

- Generacion de voz expresiva con entonacion, risas, suspiros, respiraciones y carraspeos controlados mediante etiquetas de sonido (variantes Tag y Flash).
- Comprension paralinguistica: detecta duda, enfasis, sarcasmo, risas y suspiros en el habla del usuario.
- Conversacion full-duplex: escucha continua, deteccion de turno y gestion de interrupciones (barge-in).
- Tool calling en modo full-duplex, con modo live compatible con la interfaz OpenAI GPT-Live para delegar en un modelo backend mayor.
- Transcripcion auditable de cada respuesta.
- Capacidades multilingues limitadas a chino e ingles.
- Generacion de primera respuesta de audio en aproximadamente 0,22 s (Flash), 0,25 s (E2E) y 0,45 s (Tag) con un solo usuario.
- Despliegue en una unica GPU de 80 GB con hasta 16 usuarios concurrentes (Tag, E2E) o 40 (Flash).

## Casos de uso

- Atencion al cliente automatizada: un agente de voz full-duplex puede mantener conversaciones multi-turno, detectar cuando el cliente duda o se impacienta por la prosodia y responder con entonacion adecuada; la variante Flash permite hasta 40 usuarios concurrentes por GPU de 80 GB, lo que la hace viable para volumenes altos.
- Companeros conversacionales y personajes: la variante Tag, con puntuacion NVV-SuperBench de 0,86 en chino y 0,80 en ingles, permite que el personaje ria, suspire o carraspee de forma natural, lo que resulta adecuado para aplicaciones de entretenimiento y acompanamiento.
- Asistentes en vehiculo: la baja latencia de primera respuesta (0,22 s con Flash) y la gestion de interrupciones permiten al conductor corregir o cortar al asistente sin esperas, en un entorno donde la atencion es limitada.
- Agentes de voz con tool calling: el modelo alcanza Pass@1 del 48% en Full-Duplex-Bench v3, con tasa de respuesta del 100%, y puede integrarse en flujos que consultan APIs, reservan citas o gestionan pedidos mientras conversa.
- Triaje y soporte en centros de llamadas: la transcripcion auditable de cada respuesta facilita el registro y la supervision, y la comprension paralinguistica ayuda a detectar clientes molestos o confundidos para escalar la llamada.
- Demos interactivas y prototipado: el Space publico en Hugging Face y la API compatible con OpenAI Realtime permiten probar el modelo sin GPU y validar casos de uso antes de desplegarlo en infraestructura propia.
- Investigacion en interaccion voz-habla: DuplexJev y las tres variantes de sintesis ofrecen una base abierta (Apache-2.0) para estudiar deteccion de turno, paralinguistica y sintesis expresiva.

## Benchmarks y rendimiento

| Benchmark | Sophon-Realtime v1 (Tag) | Referencia comparada |
|---|---|---|
| VoiceBench | 82,8 | GPT-4o-mini-Audio (nivel similar) |
| Big Bench Audio | 81,8% | no disponible |
| Paralinguistica (LISTEN, StressTest, MSPB) | 48,6 | Gemini 3.8 Flash 46,9; Qwen3-Omni 44,6 |
| NVV-SuperBench (zh / en), Tag | 0,86 / 0,80 | Flash 0,77 / 0,63; E2E 0,85 / 0,75 |
| Full-Duplex-Bench v3 tool calling, Pass@1 | 48% | Grok 43% |
| Tasa de respuesta en tool calling | 100% | no disponible |
| Primera respuesta de audio, un usuario | ~0,45 s (Tag); 0,22 s (Flash); ~0,25 s (E2E) | no disponible |
| Primera respuesta con 40 usuarios por GPU | ~0,33 s (Flash) | no disponible |

## Requisitos de hardware

- VRAM estimada: una GPU de 80 GB sirve cualquiera de las tres variantes; los pesos Tag ocupan aproximadamente 42-45 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o equivalentes con 80 GB de memoria.
- Cabe en GPU de consumo: no para la variante de 32B; el autor remite a Sophon-Realtime-4B-Flash para una unica GPU de 24 GB o un Mac de 16 GB.
- Opciones de despliegue: vLLM-Omni (soporte nativo en upstream en revision, PR #11149), paquete `sophon-realtime` con extra `[trt]` (Python 3.12, Linux, CUDA 13), motor propio para E2E, y API compatible con OpenAI Realtime.
- Latencia y throughput: primera respuesta de ~0,45 s (Tag), 0,22 s (Flash) y ~0,25 s (E2E) con un usuario; hasta 16 usuarios concurrentes por GPU (Tag, E2E) y 40 (Flash); sin TensorRT la voz es aproximadamente 3 veces mas lenta bajo carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Paralinguistica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sophon-Realtime v1 (Tag) | 32B | no disponible | 48,6 | Apache-2.0 | Pesos abiertos, vLLM-Omni, Space y API |
| Qwen3-Omni | no disponible | no disponible | 44,6 | no disponible | no disponible |
| Gemini 3.8 Flash | no disponible | no disponible | 46,9 | propietaria | API cerrada |
| GPT-4o-mini-Audio | no disponible | no disponible | no disponible | propietaria | API cerrada |

## Limitaciones y advertencias

- Solo soporta chino e ingles; no hay soporte declarado de castellano ni de otros idiomas.
- No se han publicado datos sobre sesgos, composicion del dataset ni evaluaciones de robustez fuera de los benchmarks citados.
- Riesgo de alucinacion inherente a un modelo de 32B, especialmente en tool calling, donde el Pass@1 es del 48% y no del 100%.
- Las capacidades expresivas dependen de la variante: Flash sacrifica calidad paralinguistica (0,63 en ingles frente a 0,80 de Tag) a cambio de velocidad y concurrencia.
- El despliegue recomendado exige una GPU de 80 GB; sin TensorRT el rendimiento bajo carga cae aproximadamente 3 veces.
- El soporte nativo en vLLM-Omni esta en revision (PR #11149), por lo que la integracion upstream puede cambiar.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los modelos de sintesis y del articulo asociado antes de un despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/adventists-ai/Sophon-Realtime-v1
- Variante Tag: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Tag
- Variante Flash: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash
- Variante E2E: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-E2E
- Variante ligera: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Space de demostracion: https://huggingface.co/spaces/adventists-ai/Sophon-Realtime
- Space de la variante 4B: https://huggingface.co/spaces/adventists-ai/sophon-realtime-4b-flash
- Repositorio GitHub: https://github.com/adventists-ai/sophon-realtime
- Documentacion del modo live: https://github.com/adventists-ai/sophon-realtime/blob/main/live/README.md
- API hospedada: https://api.adventists.ai/console/
- Documentacion de la API: https://api.adventists.ai/console/docs
- PR de vLLM-Omni: https://github.com/vllm-project/vllm-omni/pull/11149
- Articulo tecnico: arXiv:2609.21967
