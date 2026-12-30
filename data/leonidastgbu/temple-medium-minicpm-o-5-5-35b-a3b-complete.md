# LeonidasTGBU/Temple-Medium-MiniCPM-o-5.5-35B-A3B-Complete

## Resumen

Temple-Medium-MiniCPM-o-5.5-35B-A3B-Complete es una publicacion de terceros (usuario LeonidasTGBU) que empaqueta y redistribuye pesos de MiniCPM-o 5.5, un modelo multimodal "any-to-any" desarrollado por OpenBMB. La arquitectura declarada es un mezcla de expertos (MoE) de 35B parametros totales con 3B activos, disenada para interaccion full-duplex en tiempo real con flujos continuos de video y audio, generacion de voz, razonamiento y ejecucion de herramientas sobre una unica linea temporal.

El modelo destaca por ser una propuesta de agente omni-modal nativo full-duplex: percibe y habla simultaneamente mientras ejecuta acciones, usando multiplexacion por division temporal (TDM) para intercalar percepcion, sintesis de voz y llamadas a herramientas. La model card reporta resultados SOTA en modelos omni-modales por debajo de 100B parametros (76,6 en Omni-StreamingEval, 86,4 en FDB v1.5 y 60,0 en FDB v3).

Es relevante ahora porque combina licencia Apache 2.0 con soporte declarado en vLLM, SGLang-Omni, llama.cpp y aceleradores como Huawei Ascend, Intel, MetaX y Houmo AI, lo que lo hace investigable y desplegable en infraestructura heterogenea. La publicacion concreta analizada tiene 0 descargas y 0 likes, y un tamano de repositorio de 71,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE ("any-to-any"), con full-duplex y OmniAgent-Flow sobre TDM |
| Parametros totales | 35B (denominacion 35B-A3B; recuento de parametros sin verificar) |
| Parametros activos | 3B (denominacion A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se mencionan optimizaciones de cuantizacion para despliegue on-device) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | any-to-any |
| Tamano del repositorio | 71,9 GB |
| Biblioteca | transformers (requiere custom_code) |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-30 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 35B parametros totales y 3B activos por token, orientada a inferencia de baja latencia. Sobre esa base se anaden torres multimodales para video, imagen y audio, junto con sintesis de voz y mecanismos de interaccion full-duplex: el modelo puede percibir audio y video en streaming mientras genera voz y ejecuta herramientas. Tecnicamente introduce OmniAgent-Flow, que extiende Omni-Flow mediante multiplexacion por division temporal (TDM) para intercalar percepcion continua, generacion de habla, razonamiento de longitud variable y ejecucion de herramientas en una sola linea temporal, adaptandose a interrupciones del usuario (barge-in).

En el plano de despliegue, la model card describe Lookahead Expert Scheduling 2.0 (LES 2.0), que aplica planificacion de expertos con adelanto entre capas tambien durante la fase de prefill. Segun el autor, esto reduce la huella de memoria un 82 % (de 42,4 a 7,58 GiB) y la latencia P95 de decision por fotograma de 2,28 s a 0,88 s, permitiendo interaccion full-duplex local en un iPad con chip M4. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO; esos datos no estan disponibles.

## Capacidades

- Generacion de texto, razonamiento y respuesta conversacional en ingles y chino.
- Comprension multimodal any-to-any: entrada y salida de texto, imagen, video y audio.
- Percepcion de video y audio en streaming de forma continua y simultanea a la generacion.
- Generacion de voz (speech) integrada en el mismo modelo.
- Llamada nativa a herramientas (tool calling) en modo full-duplex, con ejecucion intercalada en la linea temporal.
- Razonamiento de longitud variable (no se menciona un modo think explicito ni etiquetas think en la informacion disponible).
- Gestion de turnos e interrupciones del usuario en tiempo real (barge-in).
- Soporte de agentes multi-paso y ejecucion en primer plano y en segundo plano (CPM-o Desktop con AgentBus y memoria compartida).
- Integracion con agentes externos de programacion como Codex y Claude Code.
- Paradigma DuFlex para configurar con arneses ligeros que observar, cuando hablar o actuar y en que formato de salida (voz o UI estructurada).
- Capacidades fundamentales de vision-lenguaje y razonamiento, segun la model card, sin sacrificar el rendimiento full-duplex.

## Casos de uso

- Atencion al cliente en tiempo real con voz: el modelo mantiene una conversacion hablada full-duplex, escucha y responde a la vez, y puede interrumpirse por el usuario sin esperar a terminar la frase. Es adecuado por su capacidad de barge-in y percepcion continua.
- Asistencia asociada a videollamadas o soporte remoto: interpreta el video en streaming mientras responde con voz y consulta sistemas internos mediante tool calling, sin bloquear la conversacion.
- Agente de escritorio autonomo: con CPM-o Desktop, despacha tareas largas a agentes de fondo (por ejemplo Codex o Claude Code), actualiza su estado y las cancela sin interrumpir la interaccion en primer plano. Riesgo principal: depender de integraciones externas no verificadas en esta publicacion.
- Robotica e interaccion con entorno fisico: el modelo percibe camara y microfono en tiempo real, decide acciones de herramientas y verbaliza el estado, gracias a su esquema full-duplex y su baja latencia declarada (0,88 s P95 por fotograma).
- Transcripcion y analisis multimodal de reuniones: consume audio y video, produce resumenes y llamadas a servicios externos, con soporte de chino e ingles.
- Control de aplicaciones por voz con salida de UI estructurada: mediante DuFlex se define que el modelo monitorice pantalla y audio, decida cuando actuar y devuelva voz o una accion de interfaz; util para automatizacion accesible.
- Prototipado de agentes omni-modales en investigacion: licencia Apache 2.0 y soporte en vLLM-Omni, SGLang-Omni y llama.cpp-omni facilitan la comparacion experimental de politicas de turno y accion.
- Inferencia local en dispositivos: la reduccion declarada de memoria a 7,58 GiB y la latencia P95 de 0,88 s permiten experimentar con interaccion local en hardware como iPad M4, siempre que se apliquen las optimizaciones y cuantizacion correspondientes.

## Benchmarks y rendimiento

Datos publicados en la model card (solo para interaccion full-duplex; las tablas de vision-lenguaje y lenguaje se presentan como imagenes sin transcripcion disponible):

| Benchmark | MiniCPM-o 5.5 | Comparativa citada |
|---|---|---|
| Omni-StreamingEval | 76,6 | no disponible por modelo |
| FDB v1.5 | 86,4 | no disponible por modelo |
| FDB v3 | 60,0 | Doubao-Seed-Realtime-1.0: 61,5; GPT-Live-1: 80,1; Gemini 4 Live: 59,0 |

La model card afirma SOTA en modelos omni-modales por debajo de 100B parametros. No se han publicado resultados de benchmarks MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. Como referencia, el repositorio pesa 71,9 GB en safetensors (probablemente pesos en precision alta para 35B totales). La model card indica una huella optimizada de 7,58 GiB con LES 2.0 y cuantizacion on-device, pero no detalla el esquema exacto.
- GPU recomendadas: no disponibles de forma explicita para este empaquetado. Se mencionan adaptaciones de dia 0 a Huawei Ascend, Intel, MetaX y Houmo AI, y soporte multi-chip via FlagOS.
- GPU consumer: la model card cita despliegue local en iPad con chip M4; no se confirma compatibilidad con RTX 4090 ni otras GPU consumer en la informacion disponible.
- Opciones de despliegue: vLLM, vLLM-Omni, SGLang-Omni, llama.cpp, llama.cpp-omni y transformers (este ultimo necesita custom_code).
- Latencia y throughput: P95 de decision por fotograma de 0,88 s con LES 2.0 (frente a 2,28 s sin la optimizacion, segun el autor). Throughput de tokens no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 (35B-A3B) | 35B totales / 3B activos | no disponible | Si, nativo (OmniAgent-Flow, TDM) | Apache 2.0 (segun esta publicacion) | Hugging Face, vLLM, SGLang-Omni, llama.cpp |
| Doubao-Seed-Realtime-1.0 | no disponible | no disponible | Si | no disponible | no disponible |
| GPT-Live-1 | no disponible | no disponible | Si | propietaria | servicio gestionado |
| Gemini 4 Live | no disponible | no disponible | Si | propietaria | servicio gestionado |

Los tres comparables se citan en la model card unicamente por sus resultados en benchmarks full-duplex, sin especificaciones publicas de parametros, contexto o licencia en esta informacion. No se dispone de alternativas open source con datos verificables para comparar en esta ficha.

## Limitaciones y advertencias

- Publicacion de terceros: el repositorio pertenece a LeonidasTGBU, no al equipo OpenBMB. Conviene verificar integridad de pesos, licencia aplicada y correspondencia con el modelo oficial MiniCPM-o 5.5 antes de usarlo en produccion.
- Recuento de parametros sin verificar: la model card y el propio empaquetado no proporcionan un recuento validado; los valores 35B-A3B provienen de la denominacion y deben confirmarse.
- Ceros en descargas y likes y fecha de creacion muy reciente: no hay evidencia comunitaria de calidad ni mantenimiento.
- Requiere codigo personalizado (custom_code) en transformers; la portabilidad a otros stacks depende de vLLM-Omni, SGLang-Omni o llama.cpp-omni.
- Idiomas limitados a ingles y chino; no se reporta soporte de espanol. Para produccion en castellano habria que evaluar el rendimiento real.
- Ventana de contexto no documentada: no es posible planificar cargas con documentos largos sin medirla.
- Riesgo de alucinacion: como todo modelo generativo multimodal, los resultados de percepcion de video/audio pueden contener errores; no se documentan tasas.
- Los datos de benchmarks se refieren al modelo MiniCPM-o 5.5 descrito por OpenBMB, no necesariamente a este empaquetado concreto; las comparativas se presentan como imagenes sin transcripcion.
- Licencia Apache 2.0 declarada: permite uso comercial, pero la responsabilidad de cumplimiento recae en quien despliega; conviene confirmar la procedencia exacta de los pesos.
- Requisitos de hardware y cuantizacion no determinados: el despliegue local en movil o GPU consumer exige validacion propia (la cifra de 7,58 GiB corresponde a las optimizaciones del autor original).
- El modelo esta orientado a interaccion en streaming; las cargas por lotes o de texto puro no son su escenario principal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-MiniCPM-o-5.5-35B-A3B-Complete
- Repositorio oficial MiniCPM-o: https://github.com/OpenBMB/MiniCPM-o
- Modelo oficial (referencia en la model card): https://huggingface.co/openbmb/MiniCPM-o-5_5
- Documentacion DuFlex: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/DuFlex_en.md
- CPM-o Desktop: https://github.com/OpenBMB/CPM-o-Desktop
- Blog oficial: https://openbmb-dev.modelbest.co/en/model/minicpm-o-5-5
- Playground (Global): https://platform.modelbest.ai/playground/duplex
- Playground (CN): https://platform.modelbest.cn/playground/duplex
- Documentacion de API (Global): https://platform.modelbest.ai/console/docs/api/o5_5
- Documentacion de API (CN): https://platform.modelbest.cn/console/docs/api/o5_5
- Referencias arXiv citadas en tags: arxiv:2604.27393, arxiv:2509.18154, arxiv:2408.01800 (no se incluyen titulos en la informacion disponible)
