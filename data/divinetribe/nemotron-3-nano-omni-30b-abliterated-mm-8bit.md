# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit

## Resumen

Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit es una version cuantizada a 8 bits en formato MLX del modelo multimodal Nemotron-3-Nano-Omni-30B-A3B-Reasoning de NVIDIA, publicada por el usuario divinetribe. Se trata de un modelo tri-modal (texto, vision y audio) con arquitectura hibrida NemotronH que combina capas Mamba, atencion y mezcla de expertos (MoE), disenado especificamente para ejecutarse en Apple Silicon mediante la libreria MLX y mlx-vlm.

La particularidad principal de esta variante es que ha sido sometida a un proceso de "abliteracion" (ablacion direccional segun Arditi et al.) para eliminar la direccion de rechazo del modelo, de modo que deja de negarse a responder peticiones que el modelo base rechazaria. Segun la model card, la ablacion se aplico unicamente sobre la pila de lenguaje, manteniendo intactas las torres de vision y audio, y requirio eliminar direcciones de rechazo en dos bloques (16 y 31) en lugar de uno solo.

Es relevante ahora porque representa, segun su autor, la primera variante "abliterated" del modelo Omni en formato MLX, lo que permite ejecutar un modelo multimodal de 30B en Macs con Apple Silicon, algo que las versiones NVFP4 o GGUF existentes no permiten. El repositorio ocupa 35,8 GB y acumula 1589 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH_Nano_Omni_Reasoning_V3 (hibrida: Mamba + atencion + MoE) |
| Parametros totales | 30B (segun denominacion del modelo; recuento no verificado) |
| Parametros activos | 3B (sufijo A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (MLX), 8-bit, ~33 GB |

## Arquitectura y entrenamiento

El modelo base es Nemotron-3-Nano-Omni-30B-A3B-Reasoning de NVIDIA, con arquitectura NemotronH de tipo hibrida que combina capas Mamba (state space models), capas de atencion y capas MoE con 3B de parametros activos sobre 30B totales. Segun la model card de esta variante, el modelo contiene 1481 tensores: 401 de la pila de lenguaje (abliterada), 390 de la torre de vision, 684 de la torre de audio y 6 de proyeccion, con nombres identicos a los del modelo base.

El proceso de modificacion aplicado es una ablacion direccional (Arditi et al.) que elimina las direcciones de rechazo de las proyecciones que escriben en el flujo residual: `out_proj` de Mamba, `o_proj` de atencion, `fc2` de los expertos enrutados del MoE, `down_proj` del experto compartido y los embeddings de tokens. Las dos direcciones de rechazo detectadas (bloques 16 y 31) se ortogonalizaron mediante Gram-Schmidt. No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento (el modelo base incluye "Reasoning" en su denominacion; la model card menciona etiquetas think en el modelo base, aunque no se detalla su funcionamiento en esta variante).
- Comprension de imagenes: la model card indica que "describe imagenes correctamente".
- Procesamiento de audio: transcripcion de voz segun la model card.
- Pipeline image-text-to-text (entrada de imagen y texto, salida de texto).
- Conversacion multi-turno (tag "conversational").
- Capacidad de respuesta sin rechazos: la model card reporta 6/6 en un conjunto de prueba de peticiones daninas ("held-out harmful set").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: el autor lo incluye en su proyecto "Claude Code Local" y en el ranking "Agent-12", pero no se detallan capacidades especificas de agentes.
- Capacidades multilingues: no disponible.

## Casos de uso

- Descripcion y analisis de imagenes en local en Apple Silicon: el modelo acepta imagenes y texto mediante mlx-vlm (`python -m mlx_vlm generate --image ... --prompt ...`), lo que permite construir asistentes de vision que no envian datos a la nube en equipos Mac.
- Transcripcion de audio en dispositivo: la torre de audio permite transcribir voz localmente, util para actas de reunion o notas de voz sin depender de servicios externos.
- Agente local de programacion: el autor lo integra en "Claude Code Local", un servidor compatible con la API de Anthropic que ejecuta Claude Code completamente en local en Apple Silicon; el modelo actua como uno de los "fighters" disponibles.
- Evaluacion de seguridad y red-teaming: al tener la alineacion de seguridad eliminada, es adecuado para investigar comportamientos de modelos sin censura, estudiar direcciones de rechazo o probar defenses en entornos controlados.
- Investigacion sobre ablacion direccional: sirve como caso de estudio reproducible (metodo, bloques afectados, tensores modificados) para quienes investigan tecnicas de interpretabilidad y edicion de pesos.
- Prototipado multimodal sin GPU: al ejecutarse en MLX sobre Apple Silicon con ~33 GB en 8 bits, permite desarrollar prototipos de pipelines imagen+audio+texto en portatiles o Mac Studio sin hardware NVIDIA.
- Asistente conversacional multimodal offline: combinando vision, audio y texto en un unico modelo se pueden construir interfaces conversacionales que procesen capturas de pantalla, fotos o audio del usuario sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: ~33 GB para los pesos en 8 bits (la model card indica "8-bit (~33GB)"); el repositorio ocupa 35,8 GB. Hay que anadir memoria para el contexto KV y las entradas multimodales.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente (Mac Studio o MacBook Pro de gama alta con 48-64 GB o mas); no se especifican modelos concretos en la informacion disponible.
- GPU NVIDIA: no aplica directamente, ya que el formato es MLX (Apple Silicon). Las variantes NVFP4 y GGUF del modelo base existen segun la model card, pero no se detallan.
- Cabe en GPU de consumo: en el ecosistema Apple, si el equipo tiene memoria unificada suficiente; no hay datos para GPUs consumer NVIDIA con este formato.
- Opciones de despliegue: mlx-vlm (version 0.6.12 o superior con soporte Omni), mediante `python -m mlx_vlm generate`; el autor ofrece un servidor compatible con la API de Anthropic en su proyecto Claude Code Local.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit (este) | 30B (3B activos) | no disponible | Texto, vision, audio | MLX 8-bit | other | Abliterado; solo Apple Silicon |
| mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16 (base) | 30B (3B activos) | no disponible | Texto, vision, audio | MLX bf16 | other | Modelo base sin ablacion; mayor precision y tamano |
| Variantes abliterated NVFP4 / GGUF del Omni | 30B (3B activos) | no disponible | Texto, vision, audio | NVFP4 / GGUF | no disponible | Mencionadas en la model card como existentes; no corren en Mac |

## Limitaciones y advertencias

- La alineacion de seguridad ha sido eliminada deliberadamente: el modelo responde a peticiones que el modelo base rechazaria (6/6 en el conjunto de prueba del autor). El usuario es responsable del uso y de los contenidos generados.
- Riesgo elevado de generar contenido danino, sesgado o inapropiado en produccion; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- La ablacion se aplico solo a la pila de lenguaje; no hay datos sobre efectos secundarios en la coherencia o calidad general tras la modificacion.
- Licencia "other": no se detallan los terminos; hay que consultar la licencia del modelo base de NVIDIA antes de cualquier uso comercial.
- Solo funciona en Apple Silicon con MLX y mlx-vlm 0.6.12+; no es portable a CUDA sin reconversion.
- Longitud de contexto e idiomas soportados no disponibles en la informacion proporcionada.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos o VRAM a partir de el.
- Riesgo de alucinacion: no hay datos especificos; al tratarse de un modelo de 30B con 3B activos, cabe esperar el comportamiento tipico de los modelos de su clase, pero no se ha medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit
- Modelo base: https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Repositorio del autor (runtime MLX): https://github.com/nicedreamzapp/nemotron-omni-mlx
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Ranking Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Patrocinio del autor: https://github.com/sponsors/nicedreamzapp
