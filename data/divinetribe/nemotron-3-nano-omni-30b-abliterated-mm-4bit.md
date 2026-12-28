# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit

## Resumen

Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit es una compilacion "abliterated" (sin direccion de rechazo) del modelo trimodal Nemotron-3-Nano-Omni-30B-A3B-Reasoning de NVIDIA, portada a MLX y cuantizada a 4 bits para ejecucion en Apple Silicon. La publica divinetribe (Matt Macosko) a partir del checkpoint bf16 de mlx-community, y anade vision y audio intactos (las torres visual y de sonido no se modifican) junto con una pila de lenguaje a la que se le ha eliminado la direccion de rechazo mediante ablacion direccional.

El problema que resuelve es doble: por un lado, ofrecer un modelo multimodal (texto, imagen y audio) que corre en un Mac con aproximadamente 18 GB de pesos cuantizados, algo que las versiones abliterated disponibles en NVFP4 o GGUF no permiten en hardware Apple; por otro, quitar la alineacion de seguridad del modelo base. Es relevante para desarrolladores que montan agentes locales con MLX (por ejemplo, el proyecto Claude Code Local del mismo autor) y necesitan un modelo sin rechazos y con capacidad multimodal.

La arquitectura subyacente corresponde al modelo Nemotron-3-Nano-Omni-30B-A3B-Reasoning, con pila de lenguaje de tipo hibrido mamba/atencion y mezcla de expertos (MoE) segun se deduce de los nombres de tensores descritos en la model card (mamba `out_proj`, atencion `o_proj`, MoE `fc2`, expert compartido `down_proj`). El repo ocupa 19,7 GB y contiene 1.481 tensores: 401 de lenguaje (abliterados), 390 de vision, 684 de audio y 6 de proyeccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida mamba/atencion con mezcla de expertos (MoE) y torres de vision y audio |
| Parametros totales | 30B (segun el nombre del modelo; no verificado en el repo) |
| Parametros activos | 3B (sufijo A3B del modelo base; no verificado en el repo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX), pesos de aproximadamente 18 GB |
| Idiomas soportados | no disponible |
| Licencia | other (hereda la del modelo base; no se detallan condiciones) |
| Formato de pesos | safetensors (biblioteca mlx) |

## Arquitectura y entrenamiento

La pila de lenguaje del modelo base es hibrida: alterna capas mamba con proyeccion de salida (`out_proj`) y capas de atencion con proyeccion de salida (`o_proj`), e incluye mezcla de expertos con expertos enrutados (`fc2`) y un experto compartido (`down_proj`). Las proyecciones que escriben en el flujo residual, incluidas las coincciones de tokens (embeddings), son el punto de intervencion de la ablacion. Como torres adicionales, el modelo incorpora un codificador de vision (390 tensores) y uno de audio (684 tensores) mas 6 tensores de proyeccion, que conectan ambos dominios con la pila de lenguaje. La model card no detalla datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO), asi que esa informacion no esta disponible.

La modificacion principal es la ablacion direccional descrita por Arditi et al.: se identifican dos direcciones de rechazo, distribuidas en dos bloques (16 y 31), se ortogonalizan mediante Gram-Schmidt y se eliminan de todas las proyecciones que escriben en el flujo residual: `out_proj` de mamba, `o_proj` de atencion, `fc2` de los expertos enrutados de MoE, `down_proj` del experto compartido y los embeddings de tokens. El autor senala que una ablacion de una sola capa deja el rechazo activo, por lo que la intervencion se aplica en ambos bloques. Las torres de vision y sonido se copian sin modificar. Segun el autor, la eliminacion del rechazo se verifico en 5 de 6 casos sobre un conjunto danino reservado, y los nombres de los tensores coinciden uno a uno con los del modelo base (1.481 tensores en total).

## Capacidades

- Generacion de texto y razonamiento conversacional (el modelo base lleva el sufijo Reasoning).
- Comprension de imagenes en el Pipeline image-text-to-text: descripcion de imagenes, preguntas visuales y conversacion image-text-to-text.
- Entrada de audio: transcripcion de voz, segun la model card.
- Conciencia multimodal conjunta: las torres de vision y audio se integran en la pila de lenguaje mediante tensores de proyeccion.
- Generacion de codigo y matemematicas: no documentado de forma explicita en la informacion disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en esta model card; el autor lo propone como candidato para su proyecto de agentes locales Claude Code Local.
- Consciencia de modo de razonamiento con etiquetas think: presumible por la naturaleza del modelo base, pero no documentado en esta ficha.
- Capacidades multilingues: no disponible.
- Modelo sin alineacion de seguridad (abliterated).

## Casos de uso

- Asistentes locales multimodales en un Mac: el modelo acepta texto, imagen y audio con aproximadamente 18 GB en 4 bits y MLX, lo que permite desplegar un asistente conversacional con entrada visual y de voz en equipos con memoria unificada suficiente.
- Transcripcion de audio y analisis de contenido audiovisual: la torre de audio transcribe voz y la torre de vision describe imagenes, por lo que se puede usar una sola pila para procesar grabaciones, capturas y videos anotados.
- Agentes locales con Claude Code Local: el proyecto del autor sirve inferencia MLX bajo una API compatible con Anthropic; el modelo actua como "fighter" en su leaderboard Agent-12, por lo que encaja como motor de un agente en dispositivo.
- Investigacion sobre ablacion direccional y seguridad en modelos multimodales: el repo documenta el numero de tensores intervenidos, los bloques (16 y 31) afectados y un procedimiento de Gram-Schmidt reutilizable, lo que lo convierte en objeto de estudio para investigacion academica sobre desalineacion.
- Corpus con contenido sensible en investigacion academica (red teaming, analisis de sesgos, evaluacion de filtros): al carecer de rechazo, permite explorar respuestas a peticiones que otros modelos declinan, con las advertencias legales pertinentes.
- Pruebas de robustez de aplicaciones propias: fuzzing de prompts, evaluacion de la direccion de rechazo aprendida en modelos base y generacion decontraste contra el checkpoint original sin abliterar.
- Demo de inferencia multimodal en portatiles Apple Silicon: el autor recomienda `mlx-vlm` 0.6.12 o posterior, lo que facilita crear una aplicacion de demonstracion local de generacion image-text-to-text sin servidores remotos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una prueba interna de eliminacion de rechazo (5 de 6 casos en un conjunto danino reservado) que no constituye un benchmark de capacidades.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 18 GB de pesos en 4 bits; hay que anadir el coste de la cache KV y de las torres de vision y audio, cuyo tamano en memoria activa no esta documentado.
- GPU o chip recomendados: Apple Silicon (M-series); el modelo base esta publicado como MLX para Apple. En maquinas con GPU NVIDIA no se puede ejecutar con esta libreria (los formatos NVFP4 y GGUF de otros autores son los que corresponden a esas plataformas).
- Cabe en GPU de consumo: si en Mac con memoria unificada de al menos 24 a 32 GB; no se ha documentado el comportamiento en GPUs de consumo NVIDIA con este formato.
- Opciones de despliegue: `mlx-vlm` 0.6.12 o posterior (el modelo se ejecuta con `python -m mlx_vlm generate`). vLLM, llama.cpp, Ollama y TGI no estan indicados en la informacion disponible para este checkpoint MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Plataforma |
|---|---|---|---|---|---|
| Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit (divinetribe) | 30B (3B activos, no verificado) | no disponible | Texto, imagen, audio | other | Apple Silicon (MLX) |
| mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16 | 30B (3B activos, no verificado) | no disponible | Texto, imagen, audio | no disponible (base_model) | Apple Silicon (MLX) |
| Versiones abliterated del mismo base en NVFP4 o GGUF (otros autores) | 30B (3B activos) | no disponible | Texto, imagen, audio | no disponible | NVIDIA / CUDA u otras |
| Modelo base NVIDIA Nemotron-3-Nano-Omni-30B | 30B (3B activos, no verificado) | no disponible | Texto, imagen, audio | other | no disponible |

## Limitaciones y advertencias

- La alineacion de seguridad ha sido eliminada deliberadamente: el modelo responde a peticiones daninas con mas frecuencia que el checkpoint original. El propio autor asume que el usuario es responsable de lo que genere.
- La licencia `other` del repo delega en las condiciones del modelo base; no se detallan en la informacion disponible, por lo que antes de uso comercial hay que revisar la licencia del checkpoint de NVIDIA y la de mlx-community.
- La ablacion se aplica solo a la pila de lenguaje: las torres de vision y audio no se modifican, por lo que cualquier comportamiento de rechazo en esos componentes (si existe) se mantiene.
- El recuento de parametros del alcance no se ha verificado; el dato de 30B/3B procede del nombre del modelo y no de un recuento independiente.
- No hay informacion sobre idiomas soportados, longitud de contexto, sesgos conocidos ni tasas de alucinacion; en un modelo MoE de este tipo (3B activos) conviene validar estos aspectos en casos de uso concretos.
- La cuantizacion a 4 bits puede degradar tareas sensibles a precision (matematicas, codigo) respecto al checkpoint bf16; no hay evaluaciones publicadas que lo cuantifiquen.
- Dependencia de `mlx-vlm` 0.6.12 o posterior con soporte Omni; versiones anteriores pueden no cargar o no manejar bien el audio.
- Riesgo de alucinacion en generacion de texto y descripcion de imagenes: no cuantificado en la informacion disponible.
- Su uso en produccion abre una responsabilidad añadida sobre cumplimiento normativo y politicas de contenido, dado que los filtros de rechazo han sido eliminados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit
- Modelo base: https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Repo de runtime MLX: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Web del autor: https://nicedreamzwholesale.com/software/
- Paper de referencia de la ablacion direccional (Arditi et al.): no disponible como enlace en la informacion proporcionada.
