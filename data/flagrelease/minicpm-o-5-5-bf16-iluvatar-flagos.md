# FlagRelease/MiniCPM-o-5.5-BF16-iluvatar-FlagOS

## Resumen

MiniCPM-o 5.5 es un modelo oministorial (omni-modal) desarrollado por ModelBest que soporta interaccion audiovisual full-duplex nativa: recibe audio y video de forma continua y responde en tiempo real. Este repositorio concreto, `FlagRelease/MiniCPM-o-5.5-BF16-iluvatar-FlagOS`, contiene los pesos en BF16 adaptados por la comunidad FlagOS para ejecutarse sobre aceleradores Iluvatar CoreX (BI-V150 de 32 GB) mediante el stack SGLang + FlagGems + FlagTree.

El modelo emplea una arquitectura Mixture-of-Experts (MoE) con 35.944.829.138 parametros totales y aproximadamente 3.000 millones activados por inferencia, lo que permite un despliegue eficiente en hardware modesto pese al tamano total. Incluye un mecanismo propietario llamado OmniAgent-Flow que prioriza la generacion de voz y aprovecha el tiempo restante para razonamiento y llamadas a herramientas.

Es relevante porque representa una adaptacion multi-chip (11 fabricantes en el dia de lanzamiento, incluyendo Iluvatar CoreX) de un modelo full-duplex con capacidad de tool calling en tiempo real, lo que habilita asistentes visuales y agentes interactivos que realmente compiten con implementaciones nativas en NVIDIA. La cuantizacion disponible es BF16 y no se documentan formatos GGUF en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), multimodal oministorial con soporte full-duplex |
| Parametros totales | 35.944.829.138 (~35,9 B) |
| Parametros activos | ~3 B por inferencia |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos en 16 shards safetensors, ~69 GB) |
| Idiomas soportados | zh (chino), en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (16 shards) y ONNX |

## Arquitectura y entrenamiento

MiniCPM-o 5.5 se basa en una arquitectura MoE con ~35,9 B parametros totales y ~3 B activos por token, lo que reduce drasticamente el coste computacional por inferencia frente a un denso de ese tamano. El modelo es oministorial: integra percepcion visual (hasta 60 fotogramas de video por cada unidad de audio de un segundo) y audio full-duplex de forma nativa, detectando interrupciones del usuario y cambios visuales en tiempo real.

Un componente diferencial es OmniAgent-Flow, que prioriza la generacion de voz y utiliza el tiempo restante del turno para razonamiento y tool calling, permitiendo revisar instrucciones mientras las herramientas estan en ejecucion. No se dispone de detalles sobre numero de tokens de entrenamiento, composicion del dataset ni metodos de RLHF/DPO en la informacion proporcionada. El repositorio recoge unicamente la adaptacion de infraestructura realizada por FlagOS (sglang-plugin-FL, FlagGems 5.3.5, FlagTree 0.7.1a2) sobre Iluvatar BI-V150.

## Capacidades

- Generacion de texto y razonamiento en chino e ingles.
- Interaccion audiovisual full-duplex: video y audio sincronizados de entrada y voz bidireccional de salida.
- Deteccion en tiempo real de interrupciones del usuario y de cambios visuales.
- Llamadas a herramientas en tiempo real (real-time tool calling), con resultado de 60,0% Pass@1.
- Soporte de agentes y razonamiento multi-paso mediante OmniAgent-Flow.
- Capacidad de revision de instrucciones mientras se ejecutan herramientas.
- Procesamiento de hasta 60 fotogramas de video por unidad de audio de un segundo.
- No se documenta capacidad de vision estatica en este repositorio mas alla del flujo audiovisual descrito.

## Casos de uso

- Asistente visual en tiempo real: el modelo recibe video continuo y audio del usuario, permitiendole describir escenas, detectar cambios y guiar tareas mientras conversa, gracias a sus 60 fotogramas por unidad de audio.
- Atencion al cliente por voz: gestiona conversaciones bidireccionales full-duplex detectando interrupciones del cliente y respondiendo por voz sin esperar a que termine el turno.
- Agente de escritorio (FlagDive): el propio ecosistema FlagOS open-sourcea FlagDive, un agente de escritorio construido sobre MiniCPM-o 5.5, lo que demuestra su uso como controlador de aplicaciones con tool calling en tiempo real.
- Automatizacion de CI/CD con agentes: permite encadenar llamadas a herramientas (real-time tool calling) durante pipelines para consultar estado, lanzar builds o revisar logs mientras se conversa con el agente.
- Supervision de procesos industriales por video: el flujo continuo de fotogramas permite monitorizar alimentaciones de camara y alertar de cambios visuales en tiempo real.
- Tutoria interactiva por voz y pantalla: combina explicaciones habladas con analisis de lo que el estudiante comparte en pantalla, revisando instrucciones a mitad de una herramienta activa.
- Evaluacion y benchmarking de hardware alternativo: como repositorio adaptado a Iluvatar CoreX, sirve para validar stacks SGLang no-NVIDIA en aplicaciones full-duplex.

## Benchmarks y rendimiento

| Metrica | MiniCPM-o-5.5-Nvidia-Origin | MiniCPM-o-5.5-Iluvatar-FlagOS |
|---|---|---|
| mathvista | 81,0 | 78,5 |
| FDB-V3-Full (tool selection F1) | 84,1 | 82,0 |

Datos adicionales reportados por ModelBest para el modelo base: 76,6 en Omni-StreamingEval, 86,4 de media en las cuatro tareas de habla de FDB v1.5, 60,0% Pass@1 en real-time tool calling y 35,0 en OmniLiveAct. Ademas, ejecutando cuatro sesiones de voz full-duplex simultaneas en una NVIDIA H100, la implementacion FlagOS redujo la latencia P95 de procesamiento de audio un 46% frente a la implementacion nativa.

## Requisitos de hardware

- VRAM: ~69 GB en BF16 (16 shards safetensors). Con 4x Iluvatar BI-V150 de 32 GB (TP4) se despliega por servicio, segun la documentacion del repositorio.
- GPU de referencia del repositorio: Iluvatar BI-V150 32 GB (4 tarjetas por contendor, tensor parallel 4).
- No cabe en una GPU consumer de 24 GB sin cuantizacion adicional; el repositorio solo documenta BF16.
- Opciones de despliegue: SGLang 1.0.0 con sglang-plugin-FL PR #271 y `tp4-only.patch`, FlagGems 5.3.5, FlagTree 0.7.1a2 + Triton 3.6.0, Python 3.12.11, torch 2.10.0+corex.4.5.0, Transformers 5.19.0. Imagen Docker: `harbor.baai.ac.cn/flagrelease-public/sglang-plugin-fl:minicpm-o-5.5-iluvatar-20261230`.
- Latencia: arranque del servicio full-duplex ~40 s con cache caliente; la telemetria exige `checkpoint_version="5.5"`, `tp_size=4`, `protocol="fl-duplex/1"` y `native_full_duplex=true`.
- Throughput: no disponible mas alla del dato de reduccion del 46% en latencia P95 de audio frente al stack nativo en H100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 (Iluvatar-FlagOS) | ~35,9 B (MoE, ~3 B activos) | no disponible | Apache-2.0 | Hugging Face + ModelScope | Adaptado a Iluvatar CoreX; full-duplex |
| MiniCPM-o 5.5 (Nvidia Origin) | ~35,9 B (MoE, ~3 B activos) | no disponible | Apache-2.0 | Hugging Face | Referencia con mathvista 81 y FDB-V3 84,1 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se proporcionan modelos comparables de otros fabricantes |

## Limitaciones y advertencias

- Contexto maximo no documentado en el repositorio; no asumir ventanas largas sin verificar.
- Idiomas soportados limitados a chino e ingles; no se declara cobertura de castellano.
- Solo se distribuye en BF16: no hay cuantizaciones GGUF ni de baja precision en este repositorio, lo que restringe el despliegue en GPU consumer.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar los terminos de los componentes del stack FlagOS (sglang-plugin-FL, FlagGems, FlagTree) por si tienen condiciones propias.
- Riesgo de alucinacion estandar en modelos generativos; no se documentan tasas de error en la informacion disponible.
- La telemetria del servicio requiere parametros especificos de tensor parallel (`FL_DUPLEX_TP_SIZE=4`, `SGLANG_FL_EXPLICIT_DUPLEX=1`) que tambien deben configurarse en el cliente; mal configurados, el servicio falla el chequeo de `ready.json`.
- Se advierte de `thinker.prefill_exclusion="iluvatar_hybrid_extend_replay_unsafe"` en la configuracion, lo que indica una ruta de ejecucion marcada como no segura para ciertos casos; revisar antes de uso en produccion.
- Sin descargas ni likes en el momento de la ficha, por lo que la madurez de la comunidad y el soporte son reducidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FlagRelease/MiniCPM-o-5.5-BF16-iluvatar-FlagOS
- ModelScope (mencionado en la model card): FlagRelease/MiniCPM-o-5.5-iluvatar-FlagOS
- Imagen Docker: harbor.baai.ac.cn/flagrelease-public/sglang-plugin-fl:minicpm-o-5.5-iluvatar-20261230
- SGLang (framework de inferencia): https://github.com/sgl-project/sglang
- FlagOS / FlagGems / FlagTree: repositorios del proyecto FlagOS (no se proporcionan URLs concretas en la informacion disponible)
- FlagDive (agente de escritorio open source basado en MiniCPM-o 5.5): mencionado en la model card, sin URL directa disponible
