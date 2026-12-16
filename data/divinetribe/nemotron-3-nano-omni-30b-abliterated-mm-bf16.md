# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16

## Resumen

Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16 es una variante "abliterated" (sin direccion de rechazo) del modelo multimodal tri-modal Nemotron-3-Nano-Omni-30B de NVIDIA, convertida a MLX para su ejecucion en Apple Silicon. El modelo procesa texto, imagen y audio, y ha sido publicado por el usuario divinetribe bajo una licencia "other" derivada de la del modelo base. El checkpoint tiene 33.015.598.918 parametros segun los metadatos del Hub y ocupa 66,0 GB en el repositorio.

La relevancia de esta ficha radica en que combina tres modalidades en un unico modelo de aproximadamente 30B (con arquitectura MoE, segun la nomenclatura A3B del modelo base) y elimina la alineacion de seguridad mediante ablacion direccional en dos bloques (16 y 31). El autor afirma que la direccion de rechazo se ha retirado unicamente del stack de lenguaje, manteniendo intactas las torres de vision y audio. El modelo se distribuye en formato MLX safetensors y existe una conversion comunitaria a GGUF para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH_Nano_Omni_Reasoning_V3 (transformer hibrido con MoE, segun nomenclatura del modelo base) |
| Parametros totales | 33.015.598.918 (metadatos del Hub) |
| Parametros activos | no disponible (la nomenclatura A3B del modelo base sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (completa); existe conversion comunitaria a GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (MLX); GGUF disponible en repositorio comunitario |

## Arquitectura y entrenamiento

El modelo base es Nemotron-3-Nano-Omni-30B-A3B-Reasoning, un modelo multimodal tri-modal de NVIDIA con arquitectura NemotronH (hibrida, con componentes mamba y atencion, y capas MoE con expertos enrutados y expertos compartidos, segun se deduce de la descripcion del metodo de ablacion). El checkpoint contiene 1.481 tensores: 401 del stack de lenguaje, 390 de vision, 684 de audio y 6 de proyeccion, con nombres identicos a los del modelo base.

Sobre el modelo base se aplico una ablacion direccional (metodo de Arditi et al.) para eliminar la direccion de rechazo. Segun el autor, dicha direccion esta repartida en dos bloques (16 y 31), de modo que una ablacion de una sola capa deja el modelo rechazando. Ambas direcciones se ortogonalizaron mediante Gram-Schmidt y se proyectaron fuera de todas las proyecciones que escriben en el residual: `out_proj` de mamba, `o_proj` de atencion, `fc2` de expertos enrutados del MoE, `down_proj` del experto compartido y los embeddings de tokens. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento (el modelo base incluye "Reasoning" en su nombre).
- Procesamiento de imagen: descripcion de imagenes y tareas image-text-to-text.
- Procesamiento de audio: transcripcion de voz.
- Multimodalidad combinada texto + vision + audio en un mismo modelo.
- Conversacion multi-turno (tag conversational).
- Modo de razonamiento (etiquetas think, segun la nomenclatura del modelo base).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente; el modelo aparece listado en el leaderboard "Agent-12" del autor, lo que sugiere uso como agente local.
- Capacidades multilingues: no disponible.

## Casos de uso

- Descripcion y analisis de imagenes en local: el modelo puede recibir una imagen y un prompt de texto para generar descripciones, gracias a su torre de vision intacta y a la ejecucion en MLX sobre Apple Silicon sin conexion a la nube.
- Transcripcion de audio en dispositivo: la torre de audio permite transcribir voz directamente en un Mac, util para notas de reunion o dictado sin enviar datos a servicios externos.
- Asistente multimodal de escritorio: combinando texto, imagen y audio en un unico modelo de ~30B, se puede construir un asistente local que procese capturas de pantalla, documentos escaneados y grabaciones de voz.
- Agente local para desarrollo: el modelo aparece en el leaderboard "Agent-12" del autor y en el proyecto Claude Code Local, por lo que es adecuado para tareas de agente sobre el sistema de archivos ejecutadas integramente en Apple Silicon mediante un servidor compatible con la API de Anthropic.
- Investigacion sobre alineacion y seguridad: al ser una version abliterated verificada (6/6 en un conjunto de pruebas danino segun el autor), sirve como objeto de estudio para analizar como se distribuye la direccion de rechazo en arquitecturas hibridas mamba+MoE.
- Evaluacion de inferencia multimodal en llama.cpp: la conversion comunitaria a GGUF Q4_K_M con `mmproj` combinado de audio y vision permite desplegar el modelo en entornos con llama.cpp fuera de Apple Silicon.
- Prototipado de pipelines image-text-to-text: al declarar el pipeline `image-text-to-text`, encaja en flujos de generacion de texto condicionada por imagen, como etiquetado automatico o generacion de descripciones para catalogos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo en bf16 ocupa 66,0 GB en disco; en memoria unificada de Apple Silicon se necesita aproximadamente esa cifra mas overhead. La conversion comunitaria a GGUF Q4_K_M reduce el requisito a una fraccion (no se especifica el tamano exacto en la informacion).
- GPU recomendadas: Apple Silicon con memoria unificada suficiente para ~62-66 GB (Mac Studio con M2/M3 Ultra de 64 GB o superior, o configuraciones de 96/128/192 GB). No se mencionan GPU NVIDIA en la informacion.
- Cabe en consumer GPU: no en GPUs de consumo con 24 GB en bf16; la version GGUF Q4_K_M podria caber en GPUs de 24 GB o superiores, aunque no se confirma en la informacion.
- Opciones de despliegue: `mlx-vlm` 0.6.12 o superior con soporte Omni (comando `python -m mlx_vlm generate`); llama.cpp con la conversion GGUF comunitaria y un parche a `llama.cpp/conversion/nemotron.py`; servidor local compatible con la API de Anthropic del proyecto Claude Code Local.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16 | 33,0B (metadatos) | no disponible | texto, vision, audio | other | MLX safetensors; GGUF comunitario |
| mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16 (modelo base) | ~30B (A3B) | no disponible | texto, vision, audio | no disponible | MLX safetensors |
| wacomctl672/Nemotron-3-Nano-Omni-30B-Abliterated-MM-GGUF | ~30B (A3B) | no disponible | texto, vision, audio | no disponible | GGUF Q4_K_M |

El modelo base conserva la alineacion de seguridad original; esta variante la elimina y anade soporte MLX nativo. La version GGUF comunitaria ofrece el mismo modelo abliterated en un formato distinto para llama.cpp. No se dispone de datos de benchmarks que permitan comparar rendimiento entre ellas.

## Limitaciones y advertencias

- La alineacion de seguridad ha sido eliminada deliberadamente; el autor advierte que el usuario es responsable de lo que genere. No es apto para despliegues en produccion orientados al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasas de alucinacion en la informacion disponible.
- Idiomas soportados: no disponible; no se puede garantizar calidad multilingue.
- Restricciones de licencia: la licencia es "other" y hereda las condiciones del modelo base de NVIDIA; deben revisarse los terminos originales antes de cualquier uso comercial.
- La ablacion se aplico solo al stack de lenguaje; las torres de vision y audio son copias sin modificar del modelo base, por lo que su comportamiento de seguridad es el original.
- La verificacion de eliminacion del rechazo (6/6) procede del propio autor y no de una evaluacion independiente.
- El requisito de memoria (~62-66 GB en bf16) limita su ejecucion a equipos Apple Silicon de gama alta o GPUs con memoria suficiente en cuantizacion.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar cargas de contexto largo.
- El modelo esta orientado a MLX; el uso en llama.cpp requiere un parche manual en el script de conversion y un `mmproj` combinado de audio y vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16
- Modelo base: https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Conversion GGUF comunitaria: https://huggingface.co/wacomctl672/Nemotron-3-Nano-Omni-30B-Abliterated-MM-GGUF
- Discusion con detalles de la conversion: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16/discussions/1
- Repositorio de runtime MLX: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
