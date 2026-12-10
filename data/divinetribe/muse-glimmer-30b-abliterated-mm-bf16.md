# divinetribe/Muse-Glimmer-30B-Abliterated-MM-bf16

## Resumen

Muse-Glimmer-30B-Abliterated-MM-bf16 es una variante "abliterated" (sin direcciones de rechazo) del modelo multimodal Muse-Glimmer-30B de Meta, publicada por el usuario divinetribe en formato MLX bf16 para Apple Silicon. El modelo conserva intacta la torre de vision, el adaptador y la proyeccion, de modo que mantiene la capacidad de comprension de imagenes, pero se han eliminado las direcciones de rechazo de los pesos de lenguaje mediante ablacion direccional segun el metodo de Arditi et al.

El modelo base es la conversion MLX de Muse-Glimmer-30B, un transformer multimodal con aproximadamente 29.780 millones de parametros (29.776.626.688 exactos segun los safetensors) y 1.436 tensores. La torre de vision sigue el diseno de Qwen2.5-VL: un ViT de 50 capas con 2D-RoPE, atencion de ventana y completa, y fusion espacial 2x2, conectado al flujo de texto mediante un adaptador GELU y una proyeccion.

Su relevancia radica en ser, segun el autor, el primer modelo multimodal abliterated que funciona en Apple MLX: los mismos pesos describen imagenes y responden sin el comportamiento de rechazo estandar. Esta pensado para investigacion y para usuarios que necesitan un asistente sin restricciones en hardware propio. El repositorio ocupa 59,6 GB y acumula 2.177 descargas y 4 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (ViT + LLM); vision tipo Qwen2.5-VL |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (unica publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (MLX, bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal que combina una torre de vision con un modelo de lenguaje. La torre de vision es un ViT de 50 capas al estilo Qwen2.5-VL, con 2D-RoPE, atencion de ventana y completa alternadas, y fusion espacial 2x2; su salida pasa por un adaptador GELU y una proyeccion que la inserta en el flujo de texto en la posicion del token de imagen. El modelo base es la conversion MLX de Muse-Glimmer-30B de Meta, por lo que los detalles de preentrenamiento y ajuste (numero de tokens, composicion del dataset, RLHF/DPO) no se documentan en la informacion disponible.

La innovacion principal de esta variante es la ablacion direccional aplicada solo a los pesos de lenguaje: se calcula una direccion de rechazo en la capa 26 mediante diferencia de medias sobre prompts daninos e inofensivos, y se ortogonaliza fuera de `embed_tokens`, de cada `self_attn.o_proj` y de cada `mlp.down_proj`. La torre de vision queda sin tocar. El chat template termina el prompt de generacion en `assistant to=user<|message|>`, de forma que el modelo responde directamente en lugar de emitir su propio canal de razonamiento.

## Capacidades

- Generacion de texto y comprension de imagenes (image-text-to-text) en el mismo modelo.
- Reconocimiento visual detallado: identificacion de objetos concretos (por ejemplo, el modelo exacto de un coche por la forma del aleron con la insignia difuminada) y de lugares (ubicacion del Taj Mahal en Agra).
- OCR en escenas reales: lectura de rotulos y letreros (por ejemplo, "1501 BROADWAY" en un escaparate).
- Lectura de graficos: extraccion de valores de un grafico de barras (por ejemplo, Q4 = 73 millones).
- Conversacion multi-turno con plantilla de chat integrada.
- Modo texto puro: funciona con `num_images=0` y sin argumento `image`.
- Sin comportamiento de rechazo (abliterated): responde a peticiones que el modelo base rechazaria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el autor lo incluye como "fighter" en su proyecto Claude Code Local, pero no se detallan capacidades de agente en la model card.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la ablacion direccional sobre el comportamiento de rechazo en un modelo multimodal, comparando respuestas con el base sin ablacionar en las mismas entradas.
- Asistente local en Apple Silicon: ejecucion 100% en dispositivo mediante mlx-vlm, adecuado para usuarios que quieren un asistente multimodal sin enviar imagenes ni texto a servicios en la nube.
- Analisis de imagenes en entornos con requisitos de privacidad: lectura de documentos, rotulos y graficos en local, sin salida de datos, apropiado para flujos donde la informacion no puede salir del equipo.
- Integracion como agente en Claude Code Local: el autor lo incluye como uno de los modelos del proyecto que ejecuta Claude Code en local a traves de un servidor compatible con la API de Anthropic sobre MLX; encaja por su soporte multimodal y su naturaleza on-device.
- Extraccion de datos de graficos e infografias: conversion de graficos de barras o capturas de paneles en valores numericos, util para automatizar la digitalizacion de informes.
- OCR de escenas y carteleria: lectura de texto en fotografias de calle, escaparates o senalizacion donde un OCR clasico fallaria por perspectiva o ruido.
- Prototipado de aplicaciones multimodales en MLX: servir como banco de pruebas para pipelines de vision-lenguaje en Mac antes de migrar a produccion en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: aproximadamente 60 GB en bf16 (tamano del repo 59,6 GB), segun indica el autor.
- Hardware recomendado: Mac con Apple Silicon de gran memoria (el autor senala que necesita una maquina Apple Silicon de gran memoria); no se especifican modelos concretos.
- GPU NVIDIA: no aplicable directamente, ya que los pesos estan en formato MLX; no se documenta conversion a otros formatos.
- Cabe en GPU de consumo: no en bf16 con 60 GB; no se han publicado versiones cuantizadas (GGUF, 4-bit) en este repositorio.
- Opciones de despliegue: mlx-vlm (libreria principal, con el modelo `muse_glimmer` anadido en el PR #1838); el autor lo integra en Claude Code Local mediante un servidor MLX nativo compatible con la API de Anthropic. vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Abliterated | Formato | Licencia |
|---|---|---|---|---|---|---|
| Muse-Glimmer-30B-Abliterated-MM-bf16 | ~29,8B | no disponible | Si | Si | MLX bf16 | other |
| mlx-community/Muse-Glimmer-30B-bf16 (base) | ~29,8B | no disponible | Si | No | MLX bf16 | segun modelo base |
| Qwen2.5-VL (referencia de la torre de vision) | no disponible | no disponible | Si | No | safetensors/GGUF | no disponible |

La comparacion con alternativas de la misma categoria (modelos multimodales abliterated en MLX) no esta disponible en la informacion proporcionada; el autor afirma que este es el primer modelo de ese tipo en Apple MLX.

## Limitaciones y advertencias

- La ablacion elimina el comportamiento de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o ilegal; el autor declara que el usuario es responsable del uso y del cumplimiento legal.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; las capacidades de identificacion visual fina (por ejemplo, modelos exactos de coches) pueden producir respuestas erroneas con alta confianza.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de un modelo base de Meta, hereda los sesgos de sus datos de entrenamiento.
- Limitaciones de idioma y contexto: no disponibles; no se especifica la ventana de contexto ni los idiomas soportados.
- Licencia "other": las condiciones exactas no se detallan en la model card; es necesario consultar la licencia del modelo base antes de cualquier uso comercial.
- Solo se distribuye en bf16 para MLX: no hay cuantizaciones ligeras, lo que limita su uso a maquinas con ~60 GB de memoria unificada.
- La torre de vision no fue ablacionada, por lo que podria conservar comportamientos de rechazo o filtros en la interpretacion de imagenes.
- El chat template esta modificado para responder directamente sin canal de razonamiento; esto puede afectar a tareas que se beneficien de razonamiento explicito.
- El modelo se publica bajo un perfil personal (divinetribe), no por el laboratorio original; no hay garantias de mantenimiento ni de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Muse-Glimmer-30B-Abliterated-MM-bf16
- Modelo base: https://huggingface.co/mlx-community/Muse-Glimmer-30B-bf16
- Demo en video: https://huggingface.co/divinetribe/Muse-Glimmer-30B-Abliterated-MM-bf16/resolve/main/demo.mp4
- Demo en YouTube: https://www.youtube.com/watch?v=5fs_FfkCaDA
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- PR de mlx-vlm que anade muse_glimmer: https://github.com/Blaizzy/mlx-vlm/pull/1838
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil de GitHub del autor: https://github.com/nicedreamzapp
- Perfil de Hugging Face del autor: https://huggingface.co/divinetribe
- Patrocinio: https://github.com/sponsors/nicedreamzapp
