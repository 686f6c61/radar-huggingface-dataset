# AtomGradient/Qwen3.5-Chronos-2B-VLM-OpenVINO-INT4

## Resumen

Qwen3.5-Chronos-2B-VLM-OpenVINO-INT4 es un paquete de inferencia para CPU x86_64 publicado por AtomGradient que adapta el modelo base Qwen/Qwen3.5-2B (un vision-language model de 2B parametros) a grafos intermedios de OpenVINO en cuantizacion INT4, acompanados de dos puentes de manifold firmados (`chronos_coupling.v9rk` y `chronos_coupling_vision.v9rk`) para el runtime nativo en C++ de Chronos v0.6.17.

El objetivo del paquete es habilitar preguntas y respuestas visuales (visual Q&A) y memoria espacial persistente ("zero-token Z_256 spatial memory") directamente sobre CPU Intel/AMD x86_64, sin requerir GPU ni acceso a la nube. Se distribuye con licencia Apache-2.0 y un tamano de repositorio de 2,4 GB, coherente con un modelo de 2B parametros cuantizado a INT4 junto con los artefactos de vision y los puentes Chronos.

Su relevancia radica en el enfoque on-device y continual-learning: en lugar de un simple checkpoint de pesos, el repositorio empaqueta subgrafos OpenVINO (`openvino_vision_embeddings_*`, `openvino_text_embeddings_model`, `openvino_language_model`) y una capa de memoria espacial gestionada por el runtime Chronos, pensada para escenarios de robotica, vision industrial o agentes locales con presupuesto de computo limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en Qwen3.5-2B, exportado a subgrafos OpenVINO IR (vision embeddings, text embeddings, language model) |
| Parametros totales | 2B (segun el nombre del modelo y el modelo base Qwen/Qwen3.5-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (unica cuantizacion publicada en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (subgrafos `openvino_vision_embeddings_*`, `openvino_text_embeddings_model`, `openvino_language_model`) + puentes Chronos `.v9rk` |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: adapta Qwen/Qwen3.5-2B a grafos intermedios de OpenVINO en precision INT4 para ejecucion en CPU x86_64. La arquitectura subyacente es la de un vision-language model de tipo transformer con un codificador de vision que produce embeddings visuales y un modelo de lenguaje que consume texto y embeddings de imagen. El repositorio descompone el modelo en tres subgrafos OpenVINO (`openvino_vision_embeddings_*`, `openvino_text_embeddings_model` y `openvino_language_model`) para permitir su carga modular por parte del runtime.

Sobre esa base se anaden dos puentes de manifold firmados, `chronos_coupling.v9rk` (identificador `0x1c9 VSP1`) y `chronos_coupling_vision.v9rk` (`0x59`), que conectan el modelo con el runtime Chronos v0.6.17. Segun la model card, estos puentes habilitan "zero-token Z_256 spatial memory", es decir, una memoria espacial indexada por loci que el runtime puede consultar sin consumir tokens de contexto del modelo. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas visuales (visual Q&A) mediante la API `vlm.describe(prompt, image_path)`.
- Descripcion de imagenes y escenas a partir de una ruta de fichero local.
- Memoria espacial persistente por loci (`brain.vlm_observe_and_remember(image_path, spatial_locus)` y `brain.ask(pregunta)`), gestionada por el runtime Chronos.
- Ejecucion on-device en CPU x86_64 Intel/AMD mediante OpenVINO, sin GPU.
- Flujo "lockless" segun la model card, orientado a entornos de baja latencia y sin bloqueos.
- Capacidad de continual-learning implicita en el diseno Chronos (etiqueta `continual-learning`), aunque no se detalla el mecanismo en la informacion disponible.
- Soporte de tool calling, function calling, agentes multi-paso, modo thinking, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Inspeccion visual en linea de produccion: el modelo puede describir una imagen capturada por una camara industrial (`vlm.describe`) en CPU x86_64, lo que permite desplegarlo en un PC industrial o un mini-PC sin GPU junto a la linea de montaje.
- Robotica movil con memoria espacial: usando `brain.vlm_observe_and_remember` con un `spatial_locus` (por ejemplo, `bay_north`), el sistema registra que objeto se observo en cada zona y responde despues con `brain.ask`, lo que resulta adecuado para robots de almacen o AMR que necesitan recordar el estado de su entorno sin consumir contexto del LLM.
- Asistencia a operarios en mantenimiento: un tecnico fotografia un componente y el modelo responde preguntas sobre la escena en local, evitando enviar imagenes a servicios en la nube por requisitos de confidencialidad.
- Vigilancia y monitorizacion de recintos: el modelo procesa fotogramas periodicos (`frame_north.png` en el ejemplo de la model card) y alimenta una memoria espacial consultable, util para sistemas de seguridad on-premise.
- Prototipado de agentes multimodales en entornos sin GPU: al ejecutarse en OpenVINO CPU con INT4, permite desarrollar y validar flujos de VLM en portatiles o servidores sin acelerador dedicado.
- Documentacion visual automatizada: generacion de descripciones concisas de imagenes para catalogos, inventarios o archivos, ejecutada localmente sobre CPU.
- Integracion en pipelines C++ nativos: el runtime `v9_openvino_vlm` de Chronos v0.6.17 permite incrustar el modelo en aplicaciones C++ existentes sin depender de Python en produccion (Python se usa solo para la descarga y las pruebas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo principal, ya que el paquete esta disenado para CPU x86_64 con OpenVINO. El repositorio ocupa 2,4 GB, lo que da una cota superior del espacio en disco necesario; el consumo en RAM durante la inferencia no se detalla.
- GPU recomendadas: no disponible; el paquete se presenta explicitamente como ejecucion en CPU Intel/AMD x86_64.
- Compatibilidad con GPU de consumo: no disponible para este paquete concreto (INT4 OpenVINO CPU). El modelo base Qwen3.5-2B podria ejecutarse en GPU de consumo en otras distribuciones, pero no se documenta en este repositorio.
- Opciones de despliegue: runtime Chronos v0.6.17 (`v9_openvino_vlm`) en C++ nativo; paquetes Python `chronos-learn` y `chronos-infer` (`ChronosBrain`, `VLMSession`); descarga via `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-Chronos-2B-VLM-OpenVINO-INT4 | 2B | no disponible | OpenVINO INT4 + Chronos `.v9rk`, CPU x86_64 | Apache-2.0 | Memoria espacial Chronos, on-device |
| Qwen/Qwen3.5-2B | 2B | no disponible | Pesos originales (no especificado) | no disponible en la informacion | Modelo base del que deriva el paquete |
| Otros VLM de ~2B (p. ej. familia Qwen2-VL 2B) | ~2B | no disponible | safetensors / GGUF / etc. | no disponible | Alternativas de la misma categoria; datos no verificados en la informacion proporcionada |

La comparativa se limita al modelo base citado en la model card (Qwen/Qwen3.5-2B) y a la categoria generica de VLM de ~2B; no se dispone de datos verificados de benchmarks ni de especificaciones de contexto para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-17: es un paquete muy reciente y sin validacion comunitaria visible.
- Depende de un runtime propietario o especifico (Chronos v0.6.17, `chronos-learn`, `chronos-infer`) y de puentes `.v9rk` firmados; no es un checkpoint estandar cargable con transformers, vLLM o llama.cpp.
- La cuantizacion INT4 puede degradar la precision del modelo respecto al Qwen3.5-2B original; no se publican evaluaciones que cuantifiquen esa perdida.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que impide garantizar un comportamiento multilingue o conversaciones largas.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base adaptado.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las atribuciones indicadas en `NOTICE.md` y `LICENSE-weights.txt`.
- La memoria espacial "zero-token Z_256" es una funcionalidad del runtime Chronos, no del modelo en si; su comportamiento y persistencia dependen de la version del runtime y de los puentes firmados.
- No se documenta el soporte de tool calling, agentes ni modo thinking; no debe asumirse su disponibilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-2B-VLM-OpenVINO-INT4
- Modelo base citado: https://huggingface.co/Qwen/Qwen3.5-2B
