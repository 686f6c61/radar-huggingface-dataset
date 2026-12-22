# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit

## Resumen
Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit es una version "abliterated" (sin direccion de rechazo) del modelo multimodal Nemotron-3-Nano-Omni-30B-A3B-Reasoning de NVIDIA, adaptada y cuantizada a 4 bits en formato MLX para Apple Silicon por el usuario divinetribe. El modelo procesa de forma conjunta texto, imagen y audio (pipeline image-text-to-text), y esta pensado para ejecutarse en local en Macs con memoria unificada, no en GPUs dedicadas. La arquitectura declarada en los tags es NemotronH (hibrida, con capas Mamba, atencion y MoE) y el sufijo A3B indica un modelo Mixture-of-Experts con aproximadamente 3.000 millones de parametros activos sobre un total nominal de 30.000 millones.

La relevancia de esta ficha radica en que es, segun el autor, la primera variante "abliterated" de un modelo Omni en MLX, con las torres de vision y audio copiadas sin modificar y la ablacion aplicada solo al stack de lenguaje. El repo ocupa 19,7 GB y contiene 1.481 tensores (401 de lenguaje abliterado, 390 de vision, 684 de audio y 6 de proyeccion). La licencia es "other" y no se declaran idiomas soportados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH (hibrida: Mamba + atencion + MoE, segun tags y metodo de ablacion) |
| Parametros totales | 30B (nominal, segun nombre del modelo; recuento sin verificar) |
| Parametros activos | ~3B (sufijo A3B, no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX), ~18 GB |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | MLX safetensors (repo de 19,7 GB) |

## Arquitectura y entrenamiento
El modelo base es mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16, una conversion a MLX en bf16 del Nemotron-3-Nano-Omni-30B de NVIDIA. La arquitectura es hibrida tipo NemotronH: combina capas Mamba (state-space) con atencion y capas Mixture-of-Experts, lo que explica la presencia de proyecciones `out_proj` (Mamba), `o_proj` (atencion), `fc2` de expertos enrutados y `down_proj` de expertos compartidos en el metodo de ablacion descrito. El modelo es tri-modal: texto, vision y audio, con torres separadas para imagen y sonido.

El proceso de "abliteration" aplicado por divinetribe sigue el metodo de ablacion direccional de Arditi et al. La direccion de rechazo se identifico repartida en dos bloques (16 y 31), no en uno solo; ambas direcciones se ortonormalizaron mediante Gram-Schmidt y se proyectaron fuera de todas las proyecciones que escriben en el residual: `out_proj` de Mamba, `o_proj` de atencion, `fc2` de expertos enrutados, `down_proj` de expertos compartidos y los embeddings de tokens. Las torres de vision y audio se copiaron sin cambios. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto conversacional y razonamiento (el modelo base lleva "Reasoning" en el nombre).
- Procesamiento de imagen: descripcion de imagenes y tareas image-text-to-text.
- Procesamiento de audio: transcripcion de voz, segun el autor.
- Razonamiento multimodal conjunto (texto + imagen + audio en la misma conversacion).
- Capacidad de agente en local: el autor lo integra en su proyecto Claude Code Local como "fighter" para tareas de agente en Apple Silicon.
- Modo de razonamiento (reasoning) heredado del modelo base; no se detalla si usa etiquetas think.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Multilingue: no disponible.

## Casos de uso
- Asistente multimodal en local en Mac: el modelo permite describir imagenes y transcribir audio sin salir del dispositivo, aprovechando MLX y la memoria unificada de Apple Silicon.
- Agente de codigo on-device: integrado en Claude Code Local a traves de un servidor MLX compatible con la API de Anthropic, se usaria como modelo de agente para tareas sobre el sistema de archivos en Mac.
- Transcripcion y analisis de reuniones: combinando la torre de audio con el stack de lenguaje se pueden transcribir grabaciones y resumirlas en una sola pasada.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, diagramas o PDFs renderizados como imagen mediante el pipeline image-text-to-text.
- Prototipado de investigacion sobre seguridad y alineacion: al tener la direccion de rechazo eliminada, sirve para estudiar comportamiento sin alineacion, sesgos y mecanismos de refusal en modelos MoE hibridos.
- Evaluacion de cuantizacion 4-bit en MLX: util para medir la perdida de calidad de una cuantizacion 4-bit sobre un modelo MoE multimodal de 30B en hardware Apple.
- Generacion de contenido sin filtros de rechazo en entornos controlados: casos de red teaming o pruebas de robustez donde se necesita que el modelo no rechace peticiones.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una verificacion cualitativa: 5/6 en un conjunto held-out de peticiones daninas para confirmar la eliminacion del rechazo, descripcion correcta de imagenes y transcripcion de voz.

## Requisitos de hardware
- VRAM / memoria unificada estimada: ~18 GB para los pesos en 4-bit, mas overhead de contexto y de las torres de vision y audio; en la practica se recomienda al menos 24-32 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (MLX). No esta pensado para GPUs NVIDIA; el autor indica que las otras builds no censuradas son NVFP4/GGUF y no corren en Mac.
- Cabe en consumer: si, en Macs con 32 GB o mas de memoria unificada (M1/M2/M3/M4 Pro/Max/Ultra). En 16 GB es muy ajustado.
- Despliegue: `mlx-vlm` 0.6.12 o superior (`python -m mlx_vlm generate ...`). No aplica vLLM, llama.cpp, Ollama ni TGI, al ser formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit (este) | 30B totales / ~3B activos | no disponible | Texto, vision, audio | other | MLX (Apple Silicon) |
| mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16 | 30B totales / ~3B activos | no disponible | Texto, vision, audio | other | MLX bf16, con alineacion de seguridad |
| Otras builds abliterated de Nemotron-3-Nano-Omni (NVFP4 / GGUF, segun el autor) | 30B totales / ~3B activos | no disponible | Texto, vision, audio | no disponible | NVFP4 / GGUF, no ejecutables en Mac |

## Limitaciones y advertencias
- La alineacion de seguridad ha sido eliminada deliberadamente: el modelo no rechaza peticiones daninas, y el usuario es responsable del uso.
- Riesgo de alucinacion no evaluado; no hay benchmarks publicados.
- La cuantizacion 4-bit introduce perdida de precision adicional sobre el modelo bf16 de referencia.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA sin reconversion.
- La licencia es "other": hay que revisar los terminos del modelo base de NVIDIA antes de cualquier uso comercial.
- El recuento de parametros y la longitud de contexto no estan verificados ni documentados en la ficha.
- La ablacion se aplico solo al stack de lenguaje; el comportamiento de vision y audio es el del modelo base.
- El autor no proporciona evaluaciones cuantitativas de calidad tras la ablacion.

## Enlaces
- Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit
- Modelo base: https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Repositorio del runtime: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
