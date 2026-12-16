# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit

## Resumen

Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit es una version cuantizada a 4 bits en formato MLX del modelo multimodal Nemotron-3-Nano-Omni-30B-A3B-Reasoning de NVIDIA, publicada por el usuario divinetribe. El modelo base es un modelo hibrido de tipo NemotronH (arquitectura que combina capas Mamba y atencion) con mezcla de expertos (MoE), orientado a razonamiento y con capacidad trimodal: texto, vision y audio. Esta variante concreta aplica una tecnica de "abliteration" (ablacion direccional) para eliminar la direccion de rechazo del modelo, de modo que el modelo deja de negarse a responder a peticiones que el modelo original rechazaria.

La relevancia de esta publicacion radica en que es, segun el autor, la primera version abliterada del modelo Omni disponible en MLX para Apple Silicon, lo que permite ejecutar un modelo de 30B parametros (con 3B activos por token, segun la nomenclatura A3B) en equipos Mac con memoria unificada. El repositorio ocupa 19,7 GB y los pesos estan en safetensors de 4 bits. La model card indica que la ablacion se aplico solo a la pila de lenguaje (401 tensores de lenguaje, 390 de vision, 684 de audio y 6 de proyeccion, 1.481 tensores en total), manteniendo intactos los torres de vision y audio.

El modelo esta pensado para inferencia local en Apple Silicon mediante la libreria mlx-vlm, y no dispone de datos publicados sobre benchmarks, idiomas soportados ni detalles completos de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH_Nano_Omni_Reasoning_V3 (hibrida Mamba + atencion, MoE con expertos enrutados y compartidos) |
| Parametros totales | 30B (segun nomenclatura del nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nomenclatura A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX), bf16 en el modelo base |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base; condiciones no detalladas) |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 19,7 GB |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Tensores | 1.481 (401 lenguaje, 390 vision, 684 audio, 6 proyeccion) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia NemotronH de NVIDIA, una arquitectura hibrida que combina capas de espacio de estados (Mamba) con capas de atencion transformer, y que incorpora mezcla de expertos (MoE) con expertos enrutados y expertos compartidos. La nomenclatura "A3B" indica que, de los 30B parametros totales, aproximadamente 3B estan activos por token. El modelo es trimodal: procesa texto, imagenes y audio mediante torres dedicadas de vision y audio que se proyectan al espacio del modelo de lenguaje.

Sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no hay informacion en la documentacion proporcionada. La innovacion tecnica destacable de esta variante es el proceso de abliteration descrito por el autor: mediante ablacion direccional (metodo de Arditi et al.), se identifican las direcciones de rechazo en dos bloques (16 y 31) del modelo de lenguaje, se ortogonalizan mediante Gram-Schmidt y se eliminan de todas las proyecciones que escriben en el flujo residual (mamba `out_proj`, atencion `o_proj`, `fc2` de expertos enrutados del MoE, `down_proj` del experto compartido y los embeddings de tokens). El autor indica que la ablacion de una sola capa no es suficiente y que las torres de vision y audio se copian sin modificar.

## Capacidades

- Generacion de texto y razonamiento conversacional (el modelo base es de la linea Reasoning).
- Comprension de imagenes: descripcion y analisis de imagenes en tareas image-text-to-text.
- Procesamiento de audio: transcripcion de voz segun la model card.
- Capacidades multimodales combinadas de texto, vision y audio en un mismo modelo.
- Modo de razonamiento (el modelo base incluye "Reasoning" en su nombre; no se detallan detalles del modo thinking).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Comportamiento sin rechazo: la ablacion elimina la direccion de rechazo del modelo de lenguaje (el autor reporta 5/6 en un conjunto de prueba de peticiones daninas).

## Casos de uso

- Asistente local en Apple Silicon para Mac: el modelo se ejecuta con mlx-vlm en equipos Mac con memoria unificada suficiente (el repo ocupa 19,7 GB en 4 bits), lo que permite tener un asistente multimodal sin conexion a la nube.
- Descripcion y analisis de imagenes en local: mediante el pipeline image-text-to-text, se pueden pasar imagenes y obtener descripciones o respuestas sobre su contenido, util para catalogacion de fotos o accesibilidad.
- Transcripcion de audio en local: la torre de audio permite transcribir voz sin enviar datos a servicios externos, adecuado para entornos con requisitos de privacidad.
- Agente de codigo en local con Claude Code Local: el autor incluye el modelo como uno de los "fighters" de su proyecto Claude Code Local, un servidor local compatible con la API de Anthropic para ejecutar Claude Code en Apple Silicon.
- Investigacion sobre alineacion y seguridad: al ser una version abliterada, es util para estudiar el efecto de la ablacion direccional en el comportamiento de rechazo de modelos MoE multimodales.
- Evaluacion de modelos en el leaderboard Agent-12: el autor lo incluye en un ranking de agentes locales evaluados con tareas reales sobre el sistema de archivos, lo que permite comparar su rendimiento como agente en hardware Apple.
- Prototipado de aplicaciones multimodales sin GPU NVIDIA: para desarrolladores en macOS que necesitan un modelo de vision y audio sin depender de CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion mencionado en la model card es que la eliminacion del rechazo se verifico en 5 de 6 casos sobre un conjunto de peticiones daninas de prueba, sin detallar el conjunto ni la metodologia.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 19,7 GB en cuantizacion 4-bit; el autor indica aproximadamente 18 GB de precision 4-bit. Se necesita memoria unificada de Apple Silicon por encima de esa cifra para cargar los pesos, mas el espacio para el contexto y las torres multimodales.
- GPU recomendadas: exclusivamente Apple Silicon (MLX). No es compatible con GPUs NVIDIA o AMD mediante MLX.
- Cabe en consumer GPU: no en GPUs de consumo NVIDIA (el formato es MLX); en Mac con memoria unificada de 24 GB o superior es el escenario objetivo (no confirmado explicitamente en la model card).
- Opciones de despliegue: mlx-vlm (version 0.6.12 o superior con soporte Omni), mediante el comando `python -m mlx_vlm generate`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit | 30B (3B activos, no verificado) | no disponible | MLX safetensors 4-bit | other | Apple Silicon |
| mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16 (modelo base) | 30B (3B activos, no verificado) | no disponible | MLX safetensors bf16 | other | Apple Silicon |
| Otras builds abliteradas del Omni (NVFP4 / GGUF, segun el autor) | 30B (3B activos, no verificado) | no disponible | NVFP4 / GGUF | no disponible | GPU NVIDIA / CPU |

La comparativa se limita a lo que menciona la model card: el modelo base en bf16 (mayor precision y mayor tamano) y otras builds abliteradas en NVFP4 y GGUF que, segun el autor, no se ejecutan en Mac. No hay datos de benchmarks que permitan comparar rendimiento entre ellas.

## Limitaciones y advertencias

- La alineacion de seguridad ha sido eliminada deliberadamente: el modelo no rechazara peticiones que el modelo original rechazaria. El autor advierte que el usuario es responsable de lo que genere.
- La ablacion se aplico solo a la pila de lenguaje; las torres de vision y audio son las originales, por lo que el comportamiento de seguridad multimodal puede ser inconsistente.
- La licencia es "other" y no se detallan las condiciones; antes de un uso comercial es necesario consultar los terminos del modelo base de NVIDIA y de esta derivacion.
- No hay informacion sobre idiomas soportados, por lo que el rendimiento en castellano no esta verificado.
- No hay datos de benchmarks ni de latencia, lo que impide estimar su calidad frente a alternativas.
- El recuento de parametros (30B totales, 3B activos) proviene de la nomenclatura del nombre del modelo y no esta verificado.
- El modelo requiere mlx-vlm 0.6.12 o superior con soporte Omni; versiones anteriores no funcionaran.
- Riesgo de alucinacion: no hay datos especificos; al ser un modelo de razonamiento multimodal, aplican los riesgos habituales de generacion libre.
- El modelo esta restringido a Apple Silicon (MLX); no es portable a ecosistemas CUDA sin conversion.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit
- Modelo base: https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Repositorio del autor: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Patrocinio: https://github.com/sponsors/nicedreamzapp
