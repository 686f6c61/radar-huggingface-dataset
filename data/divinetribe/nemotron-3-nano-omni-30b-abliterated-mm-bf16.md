# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16

## Resumen

Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16 es una variante "abliterated" (sin alineamiento de rechazo) del modelo multimodal tri-modal Nemotron-3-Nano-Omni-30B-A3B-Reasoning de NVIDIA, publicada por el usuario divinetribe en formato MLX y bf16 para Apple Silicon. El modelo procesa texto, imagen y audio de forma conjunta (pipeline image-text-to-text) y mantiene intactas las torres de visión y audio del modelo base. La modificacion se limita al stack de lenguaje, donde se elimina la direccion de rechazo mediante ablacion direccional.

La relevancia actual radica en que es, segun el autor, la primera build abliterated del modelo Omni en MLX, lo que permite ejecutar un modelo multimodal de 33.015.598.918 parametros en Macs con Apple Silicon, algo que las builds NVFP4 o GGUF no permiten. El repositorio ocupa 66,0 GB y contiene 1.481 tensores: 401 de lenguaje (abliterated), 390 de vision, 684 de audio y 6 de proyeccion, con nombres identicos a los del modelo base.

La arquitectura del modelo base es NemotronH (hibrida, con capas Mamba y atencion), y el modelo se distribuye bajo licencia "other" con la advertencia explicita de que el alineamiento de seguridad ha sido eliminado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH (hibrida Mamba + atencion, con MoE en el stack de lenguaje) |
| Parametros totales | 33.015.598.918 (segun metadatos del Hub) |
| Parametros activos | No disponible (el nombre del modelo base indica "A3B", pero no se confirma el numero exacto en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (pesos completos); existe conversion GGUF Q4_K_M por terceros |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (MLX); GGUF disponible en repositorio de terceros |
| Tamano del repositorio | 66,0 GB |
| Tensores | 1.481 (401 lenguaje + 390 vision + 684 audio + 6 proyeccion) |

## Arquitectura y entrenamiento

El modelo se basa en NemotronH_Nano_Omni_Reasoning_V3, una arquitectura hibrida que combina capas Mamba con capas de atencion y un bloque MoE (mixture of experts) en el stack de lenguaje. La variante Omni incorpora ademas torres de vision y audio para procesamiento multimodal conjunto. El modelo base fue entrenado por NVIDIA; no se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La modificacion realizada por divinetribe es una ablacion direccional (Arditi et al.) aplicada sobre el stack de lenguaje. El autor indica que la direccion de rechazo de este modelo esta distribuida en dos bloques (16 y 31), no en uno solo, por lo que una ablacion de una sola capa deja el modelo rechazando. Ambas direcciones se ortogonalizan mediante Gram-Schmidt y se eliminan de todas las proyecciones que escriben en el residual: `out_proj` de Mamba, `o_proj` de atencion, `fc2` de expertos enrutados del MoE, `down_proj` del experto compartido y los embeddings de tokens. Las torres de vision y audio se copian sin modificar. El autor afirma haber verificado 6/6 respuestas sin rechazo en un conjunto harmful de held-out.

## Capacidades

- Generacion de texto y razonamiento (el modelo base incluye "Reasoning" en su nombre).
- Procesamiento de imagen: descripcion de imagenes y tareas image-text-to-text.
- Procesamiento de audio: transcripcion de voz.
- Modo multimodal conjunto (texto + vision + audio).
- Conversacion multi-turno (tag "conversational").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo aparece listado en el leaderboard "Agent-12 local agent" del autor, pero no se detallan capacidades especificas de agentes.
- Capacidades multilingues: no disponible.
- Modo thinking: el nombre del modelo base indica "Reasoning", pero no se especifica el mecanismo en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en local para Apple Silicon: el modelo puede describir imagenes y transcribir audio directamente en un Mac, sin depender de APIs externas, gracias a su formato MLX y a las torres de vision y audio intactas.
- Transcripcion y analisis de audio: la torre de audio permite transcribir voz, util para actas de reunion o notas de voz procesadas localmente con modelos de 33.000 millones de parametros.
- Descripcion automatica de imagenes en flujos de accesibilidad: el modelo genera descripciones de imagenes que pueden integrarse en pipelines de alt-text para contenidos web.
- Agente local en Apple Silicon: segun el autor, el modelo forma parte de "Claude Code Local", un servidor MLX nativo de API Anthropic para ejecutar agentes en dispositivo; es adecuado para tareas de agente que requieran privacidad y no dependan de la nube.
- Investigacion sobre alineamiento y seguridad: al ser una build abliterated verificada 6/6, sirve como objeto de estudio para analizar como se distribuye la direccion de rechazo en arquitecturas hibridas Mamba+MoE con dos bloques afectados.
- Evaluacion comparativa de cuantizaciones: al existir version bf16 en MLX y Q4_K_M en GGUF (con mmproj combinado audio+vision), permite comparar calidad y rendimiento entre precisiones en tareas multimodales.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer informacion de capturas o documentos escaneados junto con texto de contexto, en entornos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el repositorio pesa 66,0 GB en bf16; el autor indica "full (~62GB)" de precision. Se necesita un Mac con al menos 64 GB de memoria unificada para cargar los pesos completos, con margen adicional para el contexto y las activaciones.
- GPU recomendadas: hardware Apple Silicon (serie M) con memoria unificada suficiente; no se especifican modelos concretos de GPU NVIDIA en la informacion proporcionada.
- Cabe en consumer GPU: si, en Macs con Apple Silicon de 64 GB o mas; en GPUs NVIDIA consumer no se indica compatibilidad con esta build MLX (existe una conversion GGUF Q4_K_M para llama.cpp que reduce el requisito, pero no se detalla el tamano resultante).
- Opciones de despliegue: `mlx-vlm` (version 0.6.12 o superior con soporte Omni) para MLX; `llama.cpp` con la build GGUF de terceros (requiere un parche en `llama.cpp/conversion/nemotron.py` si se convierte manualmente).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16 (este) | 33.015.598.918 | No disponible | Texto, vision, audio | other | MLX bf16; GGUF por terceros |
| mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16 (base) | No disponible en la informacion | No disponible | Texto, vision, audio | No disponible | MLX bf16 |
| Builds abliterated NVFP4 / GGUF de Nemotron Omni | No disponible | No disponible | Texto, vision, audio | No disponible | No ejecutan en Mac segun el autor |

La comparativa se limita a las variantes del mismo modelo base mencionadas en la model card; no se dispone de datos de benchmarks ni de especificaciones de contexto para comparar con modelos de otras familias.

## Limitaciones y advertencias

- El alineamiento de seguridad ha sido eliminado deliberadamente; el autor advierte que el usuario es responsable de lo que genere. No es apto para despliegues en produccion orientados al publico sin controles adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponible.
- Longitud de contexto e idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia "other": las condiciones exactas no se detallan; es imprescindible revisar los terminos antes de cualquier uso comercial.
- La build esta orientada a Apple Silicon via MLX; el despliegue en otros entornos requiere la conversion GGUF de terceros y un parche manual en llama.cpp.
- La ablacion se aplico solo al stack de lenguaje; las torres de vision y audio conservan el comportamiento original del modelo base, por lo que pueden existir diferencias de comportamiento entre modalidades.
- El modelo base indica "Reasoning" en su nombre, pero no se documenta si el modo de razonamiento esta activo por defecto ni como se controla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16
- Modelo base: https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Conversion GGUF de terceros: https://huggingface.co/wacomctl672/Nemotron-3-Nano-Omni-30B-Abliterated-MM-GGUF
- Discusion con creditos y detalles: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16/discussions/1
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
