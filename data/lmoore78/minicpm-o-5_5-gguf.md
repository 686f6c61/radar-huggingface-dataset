# Lmoore78/MiniCPM-o-5_5-gguf

## Resumen

MiniCPM-o 5.5 es un modelo omni-modal de tipo any-to-any desarrollado por OpenBMB (grupo vinculado a ModelBest y la Universidad de Tsinghua) que se presenta como el primer agente omni-modal nativo de duplex completo (full-duplex). Construido sobre una arquitectura MoE de 35B parametros totales con 3B activos (35B-A3B), procesa de forma continua flujos de video y audio en directo mientras habla, razona y ejecuta acciones de forma concurrente en una unica linea temporal.

El modelo extiende la interaccion full-duplex desde la conversacion hasta el uso autonomo de herramientas mediante OmniAgent-Flow, una combinacion de multiplexacion por division temporal (TDM) y razonamiento de longitud variable. Su relevancia actual radica en que logra estado del arte entre modelos omni-modales de menos de 100B parametros en benchmarks de interaccion en streaming (76,6 en Omni-StreamingEval, 86,4 en FDB v1.5 y 60,0 en FDB v3), manteniendo ademas capacidades solidas de vision-lenguaje y razonamiento general.

La ficha que sigue corresponde a la version cuantizada en GGUF publicada por el usuario Lmoore78 para su uso con llama.cpp, derivada de los pesos BF16 originales de `openbmb/MiniCPM-o-5_5`. El repositorio ocupa 220,0 GB y los metadatos del Hub registran 16.288.936.576 parametros de pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (any-to-any, duplex completo) |
| Parametros totales | 35B (arquitectura 35B-A3B segun model card); 16.288.936.576 en metadatos del Hub para los pesos del repo |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (no se detallan los niveles concretos en la informacion disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

MiniCPM-o 5.5 emplea una arquitectura Mixture of Experts (MoE) de 35B parametros totales con 3B activos, disenada para inferencia de baja latencia en dispositivo. La innovacion principal es el paradigma full-duplex omni-modal: mediante multiplexacion por division temporal (TDM) el modelo intercala percepcion continua de video y audio, generacion de voz, razonamiento de longitud variable y ejecucion de herramientas en una unica linea temporal, de modo que sigue percibiendo la escena y conversando mientras las herramientas se ejecutan. Sobre esta base se construye OmniAgent-Flow, que amplia el flujo Omni-Flow hacia el uso autonomo de herramientas y la adaptacion dinamica a interrupciones del usuario (barge-in) y cambios de intencion.

En el apartado de eficiencia, el model card menciona Lookahead Expert Scheduling 2.0 (LES 2.0), que extiende la planificacion anticipada de expertos entre capas desde la decodificacion hasta la fase de prefill. Combinado con optimizaciones de memoria y cuantizacion en dispositivo, reduce la huella de memoria un 82 % (de 42,4 a 7,58 GiB) y la latencia P95 de decision a nivel de fotograma de 2,28 s a 0,88 s, permitiendo interaccion full-duplex local en tiempo real en un iPad M4. No se dispone en la informacion proporcionada de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Procesamiento y generacion any-to-any: entrada y salida de texto, vision (imagen y video en streaming) y audio (voz).
- Interaccion full-duplex nativa: percepcion continua de video y audio mientras genera voz y acciones de forma simultanea.
- Razonamiento de longitud variable (variable-length reasoning) intercalado con percepcion y accion.
- Uso autonomo de herramientas (tool calling / function calling) en el flujo OmniAgent-Flow.
- Comportamiento de agente multi-paso con capacidad de adaptarse a interrupciones del usuario (barge-in) y cambios de intencion.
- Paradigma DuFlex para personalizar politicas de percepcion en tiempo real, turnos de palabra y acciones mediante prompts de comportamiento, esquemas de herramientas y flujos de contexto multimodal, sin necesidad de maquinas de estado externas.
- Ejecucion paralela de agente en primer plano y en segundo plano mediante CPM-o Desktop, con integracion de agentes externos como Codex y Claude Code a traves de AgentBus y memoria compartida.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de voz en tiempo real para atencion al cliente: el modelo mantiene conversaciones full-duplex, escucha y responde de forma concurrente y tolera interrupciones del usuario (barge-in), lo que permite un servicio telefonico o de chat de voz con latencia baja.
- Agente visual para videollamadas y asistencia remota: al procesar video en streaming mientras habla, puede describir la escena, guiar al usuario paso a paso y responder preguntas sobre lo que ve sin cortar la conversacion.
- Automatizacion de tareas con herramientas durante la conversacion: OmniAgent-Flow permite lanzar y actualizar llamadas a herramientas mientras el modelo sigue percibiendo y conversando, adecuado para asistentes que consultan sistemas externos sin bloquear la interaccion.
- Ejecucion en segundo plano de tareas de codigo: con CPM-o Desktop y AgentBus puede delegar tareas largas a agentes como Codex o Claude Code, despachar, actualizar o cancelar trabajos sin interrumpir la conversacion en primer plano.
- Interaccion en dispositivo de baja latencia: gracias a LES 2.0 y a la cuantizacion, el modelo puede ejecutarse localmente en hardware como un iPad M4, util para aplicaciones de asistente personal o industrial sin conexion a la nube.
- Interfaces de usuario adaptativas: con DuFlex se pueden configurar politicas para decidir cuando el modelo habla de forma proactiva, cuando actua en silencio y si la salida se renderiza como voz o como interfaz estructurada, util en quioscos y asistentes embebidos.
- Analisis de video en directo para supervision: el modelo puede monitorizar un flujo continuo y emitir avisos o acciones estructuradas cuando detecta condiciones definidas en el prompt de comportamiento.

## Benchmarks y rendimiento

| Benchmark | MiniCPM-o 5.5 | Doubao-Seed-Realtime-1.0 | GPT-Live-1 | Gemini 4 Live |
|---|---|---|---|---|
| Omni-StreamingEval | 76,6 | no disponible | no disponible | no disponible |
| FDB v1.5 | 86,4 | 61,5 | 80,1 | no disponible |
| FDB v3 | 60,0 | no disponible | no disponible | 59,0 |

La model card indica que el modelo alcanza estado del arte entre modelos omni-modales de menos de 100B parametros. Los resultados de las tablas de evaluacion de vision-lenguaje y de capacidades fundamentales por modalidad se presentan como imagenes en el repositorio original y no se han podido transcribir en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita para los distintos niveles de cuantizacion GGUF; el repositorio GGUF ocupa 220,0 GB en total, lo que incluye varios ficheros de cuantizacion. La model card cita una huella de memoria en dispositivo de 7,58 GiB con LES 2.0 y optimizaciones de cuantizacion, frente a 42,4 GiB sin ellas.
- GPU recomendadas: no disponible en la informacion proporcionada. El model card menciona adaptaciones de hardware para Huawei Ascend, Intel, MetaX y Houmo AI, ademas de soporte multi-chip via FlagOS (FlagRelease).
- Ejecucion en GPU de consumo: el model card menciona ejecucion local en tiempo real en un iPad M4 con las optimizaciones de memoria y cuantizacion; no se detallan modelos de GPU de consumo concretos.
- Opciones de despliegue: vLLM, vLLM-Omni, SGLang-Omni, llama.cpp y llama.cpp-omni; esta ficha corresponde a la version GGUF para llama.cpp.
- Latencia y throughput: la model card reporta una latencia P95 de decision a nivel de fotograma de 0,88 s (frente a 2,28 s antes de LES 2.0) en el escenario de ejecucion local mencionado; no se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FDB v1.5 | FDB v3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MiniCPM-o 5.5 | 35B totales / 3B activos (MoE) | no disponible | 86,4 | 60,0 | Apache 2.0 | Pesos BF16 y GGUF en Hugging Face |
| Doubao-Seed-Realtime-1.0 | no disponible | no disponible | 61,5 | no disponible | no disponible | no disponible |
| GPT-Live-1 | no disponible | no disponible | 80,1 | no disponible | no disponible | no disponible |
| Gemini 4 Live | no disponible | no disponible | no disponible | 59,0 | no disponible | no disponible |

Los datos de los modelos comparables provienen unicamente de la model card de MiniCPM-o 5.5 y no se dispone de informacion adicional sobre sus parametros, contexto, licencia o disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta de forma especifica; como modelo generativo multimodal, es susceptible de producir contenido incorrecto en tareas de percepcion y razonamiento, por lo que conviene validar sus salidas en produccion.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Licencia: Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion y aviso; debe verificarse el cumplimiento en productos derivados.
- Esta ficha describe una cuantizacion GGUF de terceros (Lmoore78), no los pesos oficiales de OpenBMB; la precision y el comportamiento pueden diferir respecto al modelo BF16 original, y se recomienda consultar la model card del modelo base.
- El repositorio GGUF ocupa 220,0 GB, por lo que es necesario seleccionar el fichero de cuantizacion adecuado segun la memoria disponible.
- La model card original esta parcialmente truncada en la informacion disponible, por lo que faltan detalles sobre evaluacion de lenguaje y otras secciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lmoore78/MiniCPM-o-5_5-gguf
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM-o
- Blog: https://openbmb.cn/en/model/minicpm-o-5-5
- Documentacion DuFlex: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/DuFlex_en.md
- CPM-o Desktop: https://github.com/OpenBMB/CPM-o-Desktop
- Playground global: https://platform.modelbest.ai/playground/duplex
- Playground CN: https://platform.modelbest.cn/playground/duplex
- Guia de API global: https://platform.modelbest.ai/console/docs/api/o5_5
- Guia de API CN: https://platform.modelbest.cn/console/docs/api/o5_5
- Papers referenciados en tags: arxiv:2604.27393, arxiv:2509.18154, arxiv:2408.01800
