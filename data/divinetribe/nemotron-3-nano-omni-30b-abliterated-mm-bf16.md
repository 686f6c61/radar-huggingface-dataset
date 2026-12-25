# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16

## Resumen

Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16 es una version "abliterada" (sin alineacion de rechazo) del modelo multimodal Nemotron-3-Nano-Omni-30B-A3B-Reasoning de NVIDIA, convertida al formato MLX para ejecutarse en Apple Silicon. El modelo original es un transformer hibrido con arquitectura NemotronH, disenado para razonamiento multimodal de texto, imagen y audio. La version publicada por el usuario divinetribe elimina la direccion de rechazo de la pila de lenguaje y conserva intactas las torres de vision y sonido.

El modelo tiene 33.015.598.918 parametros totales segun los metadatos del Hub, con un diseno MoE (Mixture of Experts) que activa un subconjunto de parametros por token (A3B en el nombre sugiere aproximadamente 3.000 millones de parametros activos, aunque este dato no esta confirmado en la informacion disponible). El repositorio ocupa 66,0 GB en bf16 y contiene 1.481 tensores: 401 de lenguaje, 390 de vision, 684 de sonido y 6 de proyeccion.

Es relevante porque, segun el autor, es la primera build abliterada de un modelo Omni en MLX, lo que permite ejecutar inferencia multimodal completa (texto, vision y audio) en Macs con Apple Silicon. Ademas, existe una conversion a GGUF para llama.cpp en Q4_K_M con soporte de texto, vision y audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido NemotronH con MoE (Mixture of Experts), multimodal (texto, vision, audio) |
| Parametros totales | 33.015.598.918 |
| Parametros activos | no disponible (el nombre "A3B" sugiere ~3B activos, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos publicados); existe conversion comunitaria a GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | other (hereda la licencia del modelo base de NVIDIA; condiciones no detalladas en la informacion disponible) |
| Formato de pesos | safetensors (formato MLX); conversion comunitaria a GGUF |

## Arquitectura y entrenamiento

El modelo base es Nemotron-3-Nano-Omni-30B-A3B-Reasoning, de NVIDIA, con arquitectura NemotronH: un transformer hibrido que combina capas Mamba y capas de atencion, con capas MoE de expertos enrutados y un experto compartido. La variante Omni anade torres de vision y audio, con tensores de proyeccion que conectan las modalidades con la pila de lenguaje. El modelo publicado tiene 1.481 tensores: 401 de lenguaje, 390 de vision, 684 de sonido y 6 de proyeccion, con nombres identicos a los del modelo base.

El proceso de abliteracion (directional ablation, segun Arditi et al.) elimina la direccion de rechazo de las proyecciones que escriben en el residual: `out_proj` de Mamba, `o_proj` de atencion, `fc2` de expertos enrutados del MoE, `down_proj` del experto compartido y los embeddings de tokens. Segun el autor, la direccion de rechazo esta repartida en dos bloques (16 y 31); ambos se ortogonalizan mediante Gram-Schmidt. El autor reporta una tasa de exito de 6/6 en un conjunto de prueba malicioso reservado. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento (el modelo base lleva "Reasoning" en el nombre).
- Comprension de imagenes: descripcion de imagenes, segun el autor.
- Comprension de audio: transcripcion de voz, segun el autor.
- Procesamiento multimodal conjunto (image-text-to-text segun el pipeline del Hub).
- Conversacion multi-turno (tag conversational).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el autor lo incluye en el leaderboard "Agent-12" de agentes locales, pero sin detalles tecnicos en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento (thinking): el modelo base se llama "Reasoning"; no hay detalles sobre etiquetas think en la informacion disponible.
- Sin alineacion de seguridad: la direccion de rechazo ha sido eliminada.

## Casos de uso

- Asistentes locales multimodales en Apple Silicon: el modelo puede procesar texto, imagenes y audio en un Mac mediante MLX, lo que permite construir asistentes privados sin conexion a la nube que describan imagenes y transcriban voz.
- Transcripcion y analisis de audio en local: la torre de sonido (684 tensores) permite transcribir discursos o reuniones y combinarlo con el razonamiento de texto para resumir el contenido.
- Descripcion y analisis de imagenes para accesibilidad: el modelo puede generar descripciones de imagenes en un pipeline local, util para prototipos de herramientas de accesibilidad sin enviar datos a terceros.
- Investigacion sobre alineacion y seguridad: al estar abliterado, sirve como objeto de estudio para medir el efecto de la ablacion direccional en modelos multimodales y comparar comportamientos frente al modelo base alineado.
- Evaluacion de agents locales: el autor lo integra en el leaderboard Agent-12 y en el proyecto Claude Code Local, por lo que puede probarse como agente de codigo en local con un servidor compatible con la API de Anthropic sobre MLX.
- Prototipado de pipelines de vision-lenguaje en Mac: con mlx-vlm 0.6.12+ se puede iterar rapidamente en tareas de image-text-to-text sin GPU dedicada.
- Conversiones y experimentos con llama.cpp: la version GGUF Q4_K_M permite desplegar el modelo multimodal en entornos con llama.cpp, incluidos equipos con menos memoria que el bf16 completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio en bf16 ocupa 66,0 GB; se necesita memoria unificada o VRAM suficiente para cargar los pesos completos mas el overhead de inferencia (por encima de 66 GB en la practica).
- GPU recomendadas: Apple Silicon con memoria unificada amplia (el modelo esta en formato MLX, disenado para Macs); no hay datos de rendimiento en GPU NVIDIA en la informacion disponible.
- Cabe en consumer GPU: el bf16 completo no cabe en GPUs de consumo tipicas; la conversion comunitaria a GGUF Q4_K_M reduce el peso y puede ejecutarse en llama.cpp, aunque no se indica el requisito exacto de memoria.
- Opciones de despliegue: mlx-vlm (0.6.12 o superior, con soporte Omni) para MLX; llama.cpp con la conversion GGUF de wacomctl672 y el mmproj combinado audio+vision del repositorio de ggml-org. La conversion propia a GGUF requiere un parche en `llama.cpp/conversion/nemotron.py` (funcion `modify_tensors`, alrededor de la linea 431) para mapear `switch_mlp.fc1.weight` a `ffn_up_exps.weight` y `switch_mlp.fc2.weight` a `ffn_down_exps.weight`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16 | 33.015.598.918 | no disponible | texto, vision, audio | other | MLX (safetensors) y GGUF comunitario |
| mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16 (base) | no disponible | no disponible | texto, vision, audio | other | MLX |
| wacomctl672/Nemotron-3-Nano-Omni-30B-Abliterated-MM-GGUF | no disponible | no disponible | texto, vision, audio | no disponible | GGUF Q4_K_M |

Nota: las otras builds abliteradas de Omni mencionadas por el autor son NVFP4 y GGUF; no se dispone de sus identificadores ni especificaciones en la informacion proporcionada.

## Limitaciones y advertencias

- La alineacion de seguridad ha sido eliminada deliberadamente; el autor advierte explicitamente de que el usuario es responsable de lo que genere. No es apto para despliegues en produccion orientados al publico sin filtros adicionales.
- La abliteracion puede degradar ligeramente la calidad general y aumentar la probabilidad de respuestas daninas o inapropiadas; no hay benchmarks que cuantifiquen el impacto en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el modelo base es de razonamiento y las tareas multimodales suelen ser propensas a errores de descripcion.
- La licencia es "other" y hereda las condiciones del modelo base de NVIDIA; no se detallan en la informacion disponible las restricciones para uso comercial, por lo que debe consultarse la licencia del modelo original antes de usarlo en produccion.
- Idiomas soportados no disponibles; no se puede garantizar el rendimiento en castellano ni en otros idiomas.
- Longitud de contexto no disponible.
- El modelo esta en formato MLX y requiere mlx-vlm 0.6.12 o superior con soporte Omni; la conversion a GGUF necesita un parche manual en llama.cpp.
- El repositorio ocupa 66,0 GB en bf16, lo que limita su ejecucion a equipos con memoria unificada amplia o a versiones cuantizadas.
- La verificacion de la eliminacion del rechazo es de 6/6 en un conjunto reservado segun el autor; no es una evaluacion independiente.
- No se dispone de datos sobre sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16
- Repositorio GitHub del runtime MLX: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Conversion GGUF: https://huggingface.co/wacomctl672/Nemotron-3-Nano-Omni-30B-Abliterated-MM-GGUF
- Discusion sobre la conversion GGUF: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16/discussions/1
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub Sponsors: https://github.com/sponsors/nicedreamzapp
