# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit

## Resumen

Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit es una compilación cuantizada a 8 bits en formato MLX del modelo multimodal Nemotron-3-Nano-Omni-30B-A3B-Reasoning de NVIDIA, publicada por el usuario divinetribe. Se trata de una variante "abliterated" en la que se ha eliminado la dirección de rechazo del bloque de lenguaje mediante ablación direccional, manteniendo intactas las torres de visión y audio. El modelo conserva la capacidad tri-modal (texto, imagen y audio) del original y está pensado para ejecutarse en Apple Silicon.

El modelo parte del checkpoint mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16, una arquitectura híbrida NemotronH con mezcla de expertos (MoE) y capas Mamba y de atención. La variante abliterated elimina el sesgo de rechazo en dos bloques (16 y 31) del stack de lenguaje, lo que la hace relevante para investigadores que necesitan evaluar el comportamiento de modelos sin alineación de seguridad o estudiar los efectos de la ablación direccional en modelos multimodales.

El repositorio ocupa 35,8 GB y contiene 1.481 tensores: 401 del lenguaje (abliterados), 390 de visión, 684 de audio y 6 de proyección. La licencia es "other", heredada del modelo base de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH híbrida (Mamba + atención + MoE), tri-modal (texto, visión, audio) |
| Parametros totales | 30B (denominación del modelo; recuento sin verificar) |
| Parametros activos | ~3B (denominación A3B del modelo base; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base de NVIDIA) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Nemotron-3-Nano-Omni-30B-A3B-Reasoning emplea la arquitectura NemotronH de NVIDIA, que combina capas Mamba (state space models) con capas de atención y mezcla de expertos (MoE). El modelo es tri-modal: integra torres de visión y audio junto al stack de lenguaje, con tensores de proyección que conectan las modalidades. La variante aquí descrita conserva esa estructura con 1.481 tensores en total, nombre a nombre idénticos al base.

El proceso de abliteración aplicado por divinetribe sigue el método de ablación direccional de Arditi et al. La dirección de rechazo se identificó repartida en dos bloques (16 y 31), no en uno solo. Ambas direcciones se ortogonalizaron mediante Gram-Schmidt y se eliminaron de todas las proyecciones que escriben en el residual: `out_proj` de Mamba, `o_proj` de atención, `fc2` de expertos enrutados del MoE, `down_proj` del experto compartido y los embeddings de tokens. Las torres de visión y audio no se modificaron. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento (el modelo base incluye "Reasoning" en su denominación).
- Comprensión de imágenes: descripción de imágenes y tareas image-text-to-text.
- Procesamiento de audio: transcripción de voz.
- Capacidad multimodal combinada (texto, visión y audio en el mismo modelo).
- Modo de razonamiento (según la denominación del modelo base; no se detalla si usa etiquetas think).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Sin alineación de seguridad: la dirección de rechazo fue eliminada (verificado 6/6 en un conjunto dañino de retención según el autor).

## Casos de uso

- Investigación sobre ablación direccional: el modelo permite estudiar cómo la eliminación de la dirección de rechazo en dos bloques afecta al comportamiento del modelo en tareas de seguridad, comparándolo con el checkpoint base bf16.
- Descripción de imágenes en local en Apple Silicon: mediante `mlx-vlm` (0.6.12+) se puede pasar una imagen y un prompt para obtener descripciones, sin depender de servicios en la nube.
- Transcripción de audio en dispositivo: la torre de audio intacta permite transcribir voz localmente en un Mac con suficiente memoria unificada.
- Evaluación de modelos sin censura para investigación de alineación: útil para medir la eficacia de técnicas de ablación frente a RLHF en modelos MoE multimodales.
- Integración en agentes locales: el autor lo incluye como uno de los modelos de su proyecto Claude Code Local, un servidor MLX nativo de API Anthropic para ejecutar agentes en dispositivo.
- Comparación de cuantizaciones: al existir variantes NVFP4 y GGUF del mismo modelo abliterated, esta versión 8-bit MLX sirve para comparar calidad y rendimiento entre formatos en hardware Apple.
- Prototipado multimodal en Mac: para desarrolladores que quieran probar pipelines image-text-to-text y audio-text sin GPU NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación mencionado es la verificación de eliminación de rechazo: 6/6 en un conjunto dañino de retención, según el autor.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~33 GB para la cuantización 8-bit (según el autor); el repositorio ocupa 35,8 GB.
- Hardware objetivo: Apple Silicon (formato MLX); no está pensado para GPU NVIDIA.
- Cabe en Mac con memoria unificada de 48 GB o superior; en equipos de 36 GB el margen es muy ajustado.
- Opciones de despliegue: `mlx-vlm` (0.6.12+) con soporte Omni; no compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Formato | Licencia |
|---|---|---|---|---|---|
| divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit | 30B (A3B, sin verificar) | no disponible | texto, visión, audio | MLX 8-bit | other |
| mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16 | 30B (A3B, sin verificar) | no disponible | texto, visión, audio | MLX bf16 | other |
| Variantes abliterated NVFP4 / GGUF del mismo modelo | 30B (sin verificar) | no disponible | texto, visión, audio | NVFP4 / GGUF | other |

El autor indica que esta es la primera versión abliterated del modelo Omni en MLX; las demás variantes sin censura son NVFP4 o GGUF y no se ejecutan en Mac. No se dispone de datos de benchmarks comparativos.

## Limitaciones y advertencias

- La alineación de seguridad ha sido eliminada deliberadamente: el modelo puede generar contenido dañino y el usuario es responsable de lo que produzca.
- La ablación puede degradar capacidades generales del modelo; no se han publicado evaluaciones que cuantifiquen ese impacto.
- Licencia "other" heredada de NVIDIA: es necesario revisar los términos del modelo base antes de cualquier uso comercial.
- Solo funciona en Apple Silicon con MLX; no es portable a ecosistemas CUDA sin reconversión.
- Requiere una versión reciente de `mlx-vlm` (0.6.12+) con soporte Omni.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos o VRAM a partir de él.
- No hay información sobre idiomas soportados, contexto máximo ni benchmarks de rendimiento.
- Riesgo de alucinación: no evaluado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit
- Modelo base: https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Repositorio del autor: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
