# FlagRelease/MiniCPM-o-5.5-BF16-nvidia-FlagOS

## Resumen

MiniCPM-o 5.5 es un modelo agente omni-modal desarrollado por ModelBest que soporta interaccion audiovisual full-duplex de forma nativa. Esta ficha corresponde a la variante distribuida por la comunidad FlagOS en BF16 para NVIDIA (`FlagRelease/MiniCPM-o-5.5-BF16-nvidia-FlagOS`), una build adaptada del checkpoint original con scripts de despliegue y una imagen Docker preconfigurada.

Tecnicamente es un Mixture-of-Experts con 35.944.829.138 parametros totales (unos 35,9 mil millones) y aproximadamente 3.000 millones activos por inferencia segun la model card. Su rasgo diferencial es la capacidad de recibir audio y video continuos de forma sincronizada, con deteccion de interrupciones del usuario y cambios visuales en tiempo real, aceptando hasta 60 fotogramas de video por cada unidad de audio de un segundo.

Su relevancia actual reside en el mecanismo OmniAgent-Flow, que prioriza la generacion de habla y emplea el tiempo restante para razonamiento y llamada a herramientas, habilitando asistentes visuales en tiempo real e agentes interactivos. La adaptacion de FlagOS reporta una reduccion del 46% en la latencia P95 del procesamiento de unidades de audio frente a la implementacion nativa con cuatro sesiones full-duplex simultaneas en una sola GPU NVIDIA H100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE); codigo personalizado (`custom_code`) con pipeline `minicpmo` |
| Parametros totales | 35.944.829.138 |
| Parametros activos | Aproximadamente 3.000 millones por inferencia (segun model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (variante distribuida); no se documentan otras en la informacion disponible |
| Idiomas soportados | Chino (zh) y ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en shards indexados, plus ONNX como tag; incluye tokenizer, audio de referencia y vocoder causal |
| Tamano del repositorio | 73,2 GB |
| Plataforma de referencia | NVIDIA H100, CUDA 13.0.3, PyTorch 2.14.1+cu130, Linux AMD64 |
| Entorno de ejecucion | Contenedor FlagOS-Nvidia; SGLang 1.0.0 con CUDA Graph |
| Fecha de creacion en Hub | 2026-12-30 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La model card indica una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y unos 3.000 millones activados por inferencia, orientada a interaccion audiovisual full-duplex. El modelo procesa flujos continuos de video y audio simultaneamente, detecta interrupciones del usuario y cambios visuales en tiempo real, y permite revisar instrucciones mientras las herramientas estan en ejecucion. El mecanismo OmniAgent-Flow asigna prioridad a la generacion de habla y utiliza la capacidad restante para razonamiento y llamada a herramientas.

En cuanto a datos de entrenamiento, numero de tokens, composicion del dataset y si hubo RLHF, DPO u otras tecnicas de alineacion, la informacion disponible no lo detalla. La contribucion de esta variante concreta de FlagRelease no es un nuevo entrenamiento, sino la adaptacion de infraestructura: soporte para 11 chips de distintos fabricantes (T-Head, NVIDIA, Moore Threads, Huawei Ascend, MetaX, Kunlunxin, Hygon, Iluvatar CoreX, Apple y AMD), con una imagen de contenedor lista para desplegar y una validacion de consistencia frente al stack nativo.

## Capacidades

- Interaccion audiovisual full-duplex nativa, con entrada continua y sincronizada de video y audio.
- Deteccion en tiempo real de interrupciones del usuario y de cambios visuales en la escena.
- Recepcion de hasta 60 fotogramas de video por cada unidad de audio de un segundo.
- Razonamiento multimodal sobre contexto visual continuo durante la conversacion.
- Generacion de habla con prioridad sobre razonamiento y herramientas (OmniAgent-Flow).
- Llamada a herramientas en tiempo real, con posibilidad de aplicar resultados de herramientas durante el streaming.
- Revision de instrucciones por parte del usuario mientras las herramientas estan en marcha.
- Capacidades multilingues limitadas a chino e ingles segun los metadatos del Hub.
- Servicio expuesto por WebSocket con API compatible con `v1/realtime` y cliente de referencia en Python.
- Operacion con multiples sesiones concurrentes en una misma GPU (configurable, hasta 4 en las pruebas publicadas).

## Casos de uso

- Asistente visual en tiempo real: el modelo acepta hasta 60 fotogramas por unidad de audio de un segundo, lo que permite asistir al usuario mientras enfoca una camara a un objeto o entorno y describir o razonar sobre lo que cambia en la escena.
- Agente de escritorio interactivo: FlagOS ha publicado FlagDive, un agente de escritorio construido sobre MiniCPM-o 5.5; sirve para automatizar tareas de interfaz con voz bidireccional y llamada a herramientas.
- Atencion al cliente por voz con contexto visual: la interaccion full-duplex permite al cliente interrumpir y corregir, mientras el modelo reacciona a cambios en la pantalla compartida o al video de una camara.
- Sesiones simultaneas en un nodo de inferencia: con 4 sesiones full-duplex en una H100 y una latencia P95 de 212,317 ms por unidad de audio, encaja en despliegues de centro de llamadas con varias conversaciones por GPU.
- Automatizacion de soporte tecnico guiado por video: el modelo detecta cambios visuales y puede emitir instrucciones habladas o invocar herramientas de diagnostico mientras el usuario muestra el dispositivo.
- Agente que ejecuta herramientas con correccion en vuelo: si el usuario revisa la instruccion mientras la herramienta esta en marcha, el modelo puede reencaminar la tarea, util en flujos de automatizacion con confirmacion humana.
- Evaluacion de modelos omni-modales en investigacion: el repositorio incluye evaluacion reproducible en Omni-StreamingEval, FDB v1.5, tool calling en tiempo real y OmniLiveAct, lo que permite comparar stacks (nativo frente a FlagOS) sobre el mismo modelo.

## Benchmarks y rendimiento

Resultados publicados en la model card (puntuaciones del modelo segun el autor):

| Metrica | MiniCPM-o-5.5-Nvidia-Origin | MiniCPM-o-5.5-Nvidia-FlagOS |
|---|---:|---:|
| mathvista | 81 | 81 |
| FDB-V3-Full (F1 de seleccion de herramienta) | 84,1 | 83,5 |

Evaluaciones reportadas por ModelBest:

| Metrica | Resultado |
|---|---:|
| Omni-StreamingEval | 76,6 |
| FDB v1.5 (media de cuatro tareas de habla) | 86,4 |
| Tool calling en tiempo real (Pass@1) | 60,0% |
| OmniLiveAct | 35,0 |

Rendimiento del stack FlagOS en una sola NVIDIA H100, BF16, SGLang 1.0.0, CUDA Graph activado:

| Sesiones de audio concurrentes | Latencia P95 por unidad de audio | Goodput (sesiones equivalentes por tarjeta) |
|---:|---:|---:|
| 1 | 208,489 ms | 0,9516 |
| 2 | 211,501 ms | 1,9032 |
| 4 | 212,317 ms | 3,8065 |

Cada nivel se ejecuto durante 310 segundos sin unidades de audio perdidas ni tardias. Se trata de mediciones de audio 5.5 anteriores a la extension multi-frame; el runtime actualizado se probo en H100 con 1, 5 y 60 imagenes distintas por unidad de audio de un segundo, con streaming de audio y aplicacion de resultados de herramientas. El paquete de imagenes supero las comprobaciones de CPU y de protocolo. La model card indica una reduccion del 46% en la latencia P95 de procesamiento de unidades de audio con cuatro sesiones full-duplex frente a la implementacion nativa.

## Requisitos de hardware

- Memoria: el repositorio pesa 73,2 GB en BF16, por lo que la inferencia completa requiere del orden de 72 GB o mas de VRAM mas margen para el runtime. El ejemplo de contenedor reserva 160 GB de memoria de sistema y 24 CPUs.
- GPU recomendadas: NVIDIA H100 es la plataforma de referencia validada (prefijo de imagen `gpu_nvidia004`, driver 580.126.20, CUDA 13.0.3). No se documentan otras GPU NVIDIA validadas en esta variante.
- GPU de consumo: no cabe en tarjetas de consumo con 24 GB en BF16. No hay cuantizaciones documentadas en esta ficha (no hay GGUF ni INT8 descritos en la informacion disponible).
- Modelos y arquitectura de ejecucion: SGLang 1.0.0 con CUDA Graph, dentro del contenedor FlagOS-Nvidia. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Despliegue: imagen Docker en `harbor.baai.ac.cn/flagrelease-public/flagrelease-nvidia-release-model_minicpm-o5.5-...`; pesos descargables con `modelscope download FlagRelease/MiniCPM-o-5.5-BF16-nvidia-FlagOS`; servicio en `ws://127.0.0.1:8145/v1/realtime?model=MiniCPM-o5-1222`; configurable con `FL_DUPLEX_SESSIONS` (1 para una sola sesion, 4 en las pruebas publicadas).
- Latencia y throughput: latencia P95 por unidad de audio entre 208,489 ms (1 sesion) y 212,317 ms (4 sesiones); goodput de hasta 3,8065 sesiones equivalentes por tarjeta.
- Requisitos de software del cliente: `openai>=2.8,<3`, `websockets>=15,<18`, numpy, scipy y soundfile.
- Adaptacion multi-chip: la model card declara adaptacion a 11 chips, incluidos T-Head, NVIDIA, Moore Threads, Huawei Ascend, MetaX, Kunlunxin, Hygon, Iluvatar CoreX, Apple y AMD; los requisitos concretos de cada uno no estan detallados en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 (esta variante FlagOS) | 35,9 mil millones (MoE) | Aproximadamente 3 mil millones | No disponible | Apache 2.0 | Audio-video full-duplex, OmniAgent-Flow, adaptado a 11 chips |
| MiniCPM-o 5.5 Nvidia-Origin | 35,9 mil millones (MoE) | Aproximadamente 3 mil millones | No disponible | Apache 2.0 | Stack nativo; mathvista 81 y FDB-V3 84,1 |
| Otros modelos omni-modales de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se incluyen datos comparables en la informacion proporcionada |

La unica comparacion directa documentada es la del propio checkpoint frente a su implementacion nativa, reflejada en la tabla de benchmarks: paridad en mathvista (81 frente a 81) y una diferencia de 0,6 puntos en FDB-V3-Full (83,5 frente a 84,1). No se aportan datos de alternativas de la competencia.

## Limitaciones y advertencias

- Idiomas: solo chino e ingles segun los metadatos; no hay soporte declarado de castellano ni de otras lenguas.
- Longitud de contexto: no disponible en la informacion proporcionada; conviene verificar `config.json` antes de planificar flujos con historial largo.
- Modelo recien publicado en el Hub bajo el espacio de FlagRelease, con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de uso en produccion por terceros.
- Licencia Apache 2.0: permite uso comercial, pero el estado de los asset especificos (vocoder causal, audio de referencia) conviene revisarlo en el repositorio antes de distribuirlos.
- Requiere codigo personalizado (`custom_code`) y pipeline `minicpmo`: la carga con librerias estandar puede requerir la version exacta de `transformers` y dependencias, no documentada en la informacion disponible.
- Riesgo de alucinacion: como todo modelo generativo multimodal, puede describir elementos no presentes en el video; se recomienda validacion humana en flujos de atencion al cliente y agentes.
- Rendimiento limitado en tool calling en tiempo real: 60,0% de Pass@1 segun el autor, lo que deja una tasa de fallo del 40% en escenarios de llamada a herramientas sin supervision.
- OmniLiveAct con 35,0 puntos indica margen amplio de mejora en tareas de actuacion en directo.
- Despliegue atado a Linux AMD64, Docker 20.10.5 o compatible y sobre todo a la imagen FlagOS-Nvidia validada en H100; en otras GPU la latencia publicada no es directamente extrapolable.
- Requiere montaje de librerias del driver NVIDIA por bind mount y permisos `seccomp=unconfined`, lo que implica revisar el modelo de seguridad del entorno.
- El benchmark de latencia corresponde a audio 5.5 previo a la extension multi-frame; los resultados con 60 imagenes por unidad de audio no incluyen cifras de latencia en la informacion disponible.
- Benchmark `mathvista` reportado sin version ni protocolo de evaluación; conviene contrastar con el evaluador oficial.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/MiniCPM-o-5.5-BF16-nvidia-FlagOS
- Imagen Docker FlagOS-Nvidia: `harbor.baai.ac.cn/flagrelease-public/flagrelease-nvidia-release-model_minicpm-o5.5-tree_none-gems_5.3.6.dev0.g8ea5925-cx_none-python_3.12.16-torch_cu130-2.14.1-pcp_13.0.3-gpu_nvidia004-arc_amd64-driver_580.126.20:202612292131`
- Descarga de pesos via ModelScope: `FlagRelease/MiniCPM-o-5.5-BF16-nvidia-FlagOS`
- Repositorio del proyecto FlagDive (agente de escritorio sobre MiniCPM-o 5.5): mencionado en la model card, sin URL disponible
- Paper, blog y demo del modelo: no disponibles en la informacion proporcionada
