# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16

## Resumen
Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16 es una version abliterada (alineamiento de seguridad eliminado) del modelo multimodal Nemotron-3-Nano-Omni-30B-A3B-Reasoning de NVIDIA, distribuida en formato MLX por el usuario divinetribe para ejecucion en Apple Silicon. El modelo es tri-modal: procesa texto, imagen y audio, con torres de vision y audio preservadas intactas y unicamente el stack de lenguaje modificado.

La abliteracion se aplico mediante ablacion direccional (Arditi et al.) sobre dos bloques (16 y 31) en lugar de uno, ya que la direccion de rechazo del modelo esta repartida entre ambos. Los pesos suman aproximadamente 33.015 millones de parametros en bf16 (unos 66 GB en el repositorio), con 1.481 tensores: 401 de lenguaje, 390 de vision, 684 de audio y 6 de proyeccion.

Su relevancia reside en ser la primera compilacion abliterada del Omni en MLX, lo que permite ejecutar inferencia local multimodal sin censura en macOS, y en disponer de una conversion comunitaria a GGUF para llama.cpp (Q4_K_M) con capacidades de texto, vision y audio operativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH_Nano_Omni_Reasoning_V3 (transformer hibrido con capas Mamba y atencion, MoE en el stack de lenguaje) |
| Parametros totales | 33.015.598.918 (~33,0 B) |
| Parametros activos | ~3 B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (version principal); community GGUF con Q4_K_M (conversion de wacomctl672) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; el modelo base de NVIDIA soporta principalmente ingles y otros idiomas no detallados) |
| Licencia | other (no especificada en la model card; heredada del modelo base de NVIDIA, requiere consultar los terminos de NVIDIA) |
| Formato de pesos | MLX safetensors (bf16); GGUF disponible como conversion externa |

## Arquitectura y entrenamiento
El modelo base es el Nemotron-3-Nano-Omni-30B-A3B-Reasoning de NVIDIA, un modelo tri-modal con arquitectura NamotronH (hibrida entre capas Mamba y de atencion) y mezcla de expertos (MoE) en el bloque de lenguaje. Incluye torres especializadas de vision (390 tensores) y audio (684 tensores), ademas de 6 tensores de proyeccion multimodal. El stack de lenguaje contiene 401 tensores y fue el unico modificado en esta version.

El proceso de abliteracion aplica ablacion direccional segun Arditi et al. sobre dos bloques (16 y 31). Tras ortogonalizar ambas direcciones mediante Gram-Schmidt, se eliminan de todas las proyecciones que escriben en el residual: `out_proj` de Mamba, `o_proj` de atencion, `fc2` de los expertos enrutados del MoE, `down_proj` del experto compartido y los embeddings de tokens. Los tensores conservan los nombres originales del modelo base. No se aplico ningun reentrenamiento; la intervencion es puramente mecanica sobre pesos existentes. No se dispone de datos sobre el dataset de entrenamiento, numero de tokens, composicion ni uso de RLHF/DPO en el modelo base.

## Capacidades
- Generacion de texto conversacional en pipeline image-text-to-text.
- Razonamiento: el modelo base pertenece a la familia Reasoning, por lo que el modelo incorpora etiquetas think para razonamiento explicito (no verificado en esta version abliterada).
- Vision: descripcion de imagenes y analisis visual, con la torre de vision copiada intacta.
- Audio: transcripcion de voz y comprension de audio, con la torre de sonido copiada intacta.
- Entrada multimodal combinada (imagen + texto, audio + texto).
- No hay informacion disponible sobre tool calling, function calling ni uso como agente multi-paso en la model card.
- Capacidades multilingues: no disponibles (no declaradas).
- Recomendacion implicita de uso como agente local en Apple Silicon, mediante el proyecto Claude Code Local del mismo autor.

## Casos de uso
- Descripcion de imagenes local en macOS: mediante `mlx-vlm generate --image` se puede generar una descripcion textual de una imagen sin enviarla a servicios en la nube, aprovechando la torre de vision intacta.
- Transcripcion de audio local: la torre de sonido permite transcribir grabaciones en inferencia local, util para notas de voz o reuniones en equipos que no pueden subir datos a la nube.
- Asistente multimodal sin restricciones de alineamiento: en investigacion de seguridad y evaluacion de modelos, permite estudiar el comportamiento del modelo antes y despues de la abliteracion con vision y audio activos.
- Prototipado de agentes locales: el proyecto Claude Code Local del autor sugiere ejecutar el modelo detras de una API compatible con Anthropic en Apple Silicon para tareas de agente en escritorio.
- Inferencia hibrida Apple Silicon + llama.cpp: la conversion GGUF Q4_K_M permite ejecutar el modelo en portatiles con menos memoria que la version bf16 (~62 GB), usando texto, vision y audio.
- Evaluacion comparativa de modelos abliterados: sirve como referencia para comparar calidad multimodal de versiones alineadas frente a abliteradas en la misma familia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta una verificacion de eliminacion de rechazo: "6/6 en un conjunto held-out de peticiones daninas".

## Requisitos de hardware
- VRAM/RAM para inferencia en bf16: aproximadamente 62 GB de pesos, mas el sobreajuste de activaciones; en Apple Silicon se requiere un Mac con memoria unificada de 64 GB o superior (tipicamente Mac Studio o MacBook Pro con M3/M4 Ultra).
- Version cuantizada: la conversion GGUF Q4_K_M de wacomctl672 puede reducir el peso notablemente, aunque no se reporta el tamano exacto en la model card.
- GPU CUDA: esta compilacion es MLX-only; para NVIDIA se debe usar la conversion GGUF con llama.cpp o la version NVFP4 del modelo base.
- Consumer GPU: no cabe en GPUs consumer de 16-24 GB en bf16; la version Q4_K_M podria acercarse pero no hay medicion publicada.
- Despliegue: `mlx-vlm` (0.6.12+ con soporte Omni) en macOS; llama.cpp con `mmproj` combinado de audio y vision del repositorio ggml-org para la conversion GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16 (este) | 33,0 B (~3 B activos) | no disponible | texto + imagen + audio | other | Hugging Face (MLX, bf16) |
| mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16 (base alineado) | 33,0 B (~3 B activos) | no disponible | texto + imagen + audio | other | Hugging Face (MLX) |
| wacomctl672/Nemotron-3-Nano-Omni-30B-Abliterated-MM-GGUF | ~33,0 B | no disponible | texto + imagen + audio | other | Hugging Face (GGUF, Q4_K_M) |
| Versiones NVFP4 abliteradas de la familia Omni | no disponible | no disponible | texto + imagen + audio | other | disponibles segun la model card, sin detalle |

La principal diferencia entre las tres primeras es el formato y el ecosistema de ejecucion: la version de divinetribe es MLX bf16, la de mlx-community es la base alineada sin abliterar y la de wacomctl672 es GGUF cuantizada. Las versiones NVFP4 mencionadas por el autor no tienen datos publicos en la informacion proporcionada.

## Limitaciones y advertencias
- Eliminacion de alineamiento de seguridad: el modelo responde a peticiones que el original rechazaria; el autor verifica 6/6 en un conjunto held-out. El uso indebido es responsabilidad del operador.
- Licencia "other": no se especifica en la model card; hereda los terminos del modelo base de NVIDIA, que deben revisarse antes de uso comercial.
- La abliteracion puede degradar la calidad en tareas sensibles y en dominios alineados; no hay evaluacion comparativa publicada frente a la version base.
- Las torres de vision y audio no fueron modificadas, por lo que el comportamiento multimodal conserva la alineacion original; no hay verificacion de posibles efectos cruzados.
- Inferencia unicamente en macOS con MLX en la version principal; fuera de Apple Silicon hay que recurrir a la conversion GGUF de terceros.
- Amenaza de conversion GGUF propia: requiere un parche a `llama.cpp/conversion/nemotron.py` documentado en la model card (manejo de `switch_mlp.fc1.weight` y `switch_mlp.fc2.weight`).
- no disponible: contexto maximo, idiomas declarados, resultados de benchmarks, latencia y consumo de memoria medido en Q4_K_M.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; cabe esperar el comportamiento tipico del modelo base de 30 B en tareas abiertas.

## Enlaces
- Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16
- Modelo base (MLX): https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Conversion GGUF comunitaria: https://huggingface.co/wacomctl672/Nemotron-3-Nano-Omni-30B-Abliterated-MM-GGUF
- Discusion con detalles de la conversion: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16/discussions/1
- Repositorio de runtime MLX: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard de agentes locales: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Patrocinio del autor: https://github.com/sponsors/nicedreamzapp
