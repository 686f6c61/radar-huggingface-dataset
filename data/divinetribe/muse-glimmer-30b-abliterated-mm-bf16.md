# divinetribe/Muse-Glimmer-30B-Abliterated-MM-bf16

## Resumen

Muse-Glimmer-30B-Abliterated-MM-bf16 es una version multimodal (vision + lenguaje) del modelo Muse-Glimmer-30B de Meta, convertido a formato MLX para Apple Silicon y modificado mediante abliteracion direccional para eliminar su comportamiento de rechazo. Lo publica el usuario divinetribe sobre la base `mlx-community/Muse-Glimmer-30B-bf16` y conserva intacta la torre de vision, por lo que mantiene la comprension de imagenes mientras el modelo de lenguaje responde sin las negativas tipicas del modelo original.

El modelo cuenta con 29.776.626.688 parametros en pesos bf16 (unos 59,6 GB en el repositorio) y se distribuye bajo licencia "other" heredada del modelo base. Es relevante porque, segun el autor, seria el primer modelo multimodal abliterado que funciona en Apple MLX, lo que permite ejecutar un asistente de vision sin restricciones de rechazo en hardware local de Apple Silicon.

La abliteracion se aplica exclusivamente a los pesos de lenguaje: se extrae la direccion de rechazo de la capa 26 y se ortogonaliza respecto a `embed_tokens`, cada `self_attn.o_proj` y cada `mlp.down_proj`, dejando la torre de vision sin tocar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: ViT de 50 capas estilo Qwen2.5-VL (2D-RoPE, atencion window/full, merge espacial 2x2) + adaptador GELU + proyeccion al flujo de texto |
| Parametros totales | 29.776.626.688 (~29,8 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (unica variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base) |
| Formato de pesos | safetensors (formato MLX, libreria mlx-vlm) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal compuesto por una torre de vision de 50 capas tipo Qwen2.5-VL con RoPE 2D, atencion por ventanas y completa, y fusion espacial 2x2; la salida pasa por un adaptador GELU y una proyeccion que la inserta en el flujo de tokens de texto en la posicion del token de imagen. El modelo de lenguaje subyacente es Muse-Glimmer-30B de Meta, en su conversion MLX de mlx-community. El repositorio contiene 1.436 tensores, con torre de vision, adaptador y proyeccion intactos.

La modificacion principal es la abliteracion direccional (Arditi et al.): se calcula la direccion de rechazo mediante diferencia de medias sobre prompts daninos e inofensivos en la capa 26 y se ortogonaliza fuera de `embed_tokens`, cada `self_attn.o_proj` y cada `mlp.down_proj`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La plantilla de chat termina el prompt de generacion en `assistant to=user<|message|>` para que el modelo responda directamente en lugar de emitir su canal de razonamiento propio.

## Capacidades

- Generacion de texto y comprension de imagenes (image-text-to-text) en un unico modelo.
- Reconocimiento visual detallado: identificacion fina de objetos (el autor cita identificar un Jaguar F-Type por la forma del aleron con el emblema difuminado), localizacion de monumentos (Taj Mahal en Agra) y lectura de texto en escenas naturales (OCR in-the-wild, p. ej. "1501 BROADWAY" en un escaparate).
- Lectura de graficos: extraccion de valores concretos de graficos de barras (el autor cita leer Q4 = $73M).
- Modo solo texto: funciona con `num_images=0` y sin argumento `image=`.
- Respuestas sin comportamiento de rechazo por defecto (abliterado), orientado a uso sin restricciones en hardware propio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card; el autor lo incluye en su leaderboard de agentes locales, pero sin detalles tecnicos.
- Capacidades multilingues: no disponible.
- Modo thinking: la plantilla de chat suprime el canal de razonamiento del modelo para forzar respuesta directa.

## Casos de uso

- Analisis de imagenes en local para investigacion: el modelo permite describir y analizar imagenes sin salida a la nube en equipos Apple Silicon con memoria suficiente, util en entornos con requisitos de privacidad.
- OCR de escenas naturales: lectura de rotulos, carteles y texto en fotografias (el autor demuestra lectura de direcciones en escaparates), aplicable a digitalizacion de documentacion fotografiada.
- Extraccion de datos de graficos: conversion de graficos de barras o figuras en valores numericos concretos, util para informes y auditorias de datos.
- Identificacion visual fina: reconocimiento de modelos de vehiculos, monumentos o productos a partir de detalles parciales, aplicable a catalogacion y control de inventario.
- Asistente conversacional sin rechazos para investigacion de seguridad: evaluacion de comportamientos de modelos abliterados y estudio de direcciones de rechazo en modelos multimodales.
- Integracion como agente local en Apple Silicon: el autor lo incluye en su proyecto Claude Code Local, un servidor compatible con la API de Anthropic que ejecuta agentes en local; el modelo puede usarse como backend de un agente con vision en ese entorno.
- Prototipado de pipelines multimodal en MLX: gracias a la integracion en mlx-vlm, sirve para probar flujos image-text-to-text en Mac antes de desplegar en otros entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 60 GB en bf16 (el propio autor indica "~60 GB in bf16; needs a large-memory Apple Silicon machine").
- GPU recomendadas: equipos Apple Silicon con memoria unificada de gran capacidad (Mac Studio o MacBook Pro con 64 GB o mas); no se documenta soporte para GPU NVIDIA en esta variante MLX.
- Cabe en GPU consumer: no en GPUs consumer convencionales de 24 GB en bf16; requiere hardware Apple con al menos ~64 GB de memoria unificada.
- Opciones de despliegue: mlx-vlm (libreria indicada, con el modelo `muse_glimmer` anadido en el PR #1838 de mlx-vlm); tambien puede integrarse en el servidor local de Claude Code Local del autor. No se documenta vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Abliterated-MM-bf16 | ~29,8 B | no disponible | Si (vision) | other | Hugging Face (MLX) |
| mlx-community/Muse-Glimmer-30B-bf16 (base) | ~29,8 B | no disponible | Si (vision) | segun modelo base | Hugging Face (MLX) |
| Muse-Glimmer-30B (original de Meta) | ~30 B | no disponible | Si (vision) | segun Meta | no disponible en la informacion proporcionada |

La diferencia clave frente al modelo base de mlx-community es la abliteracion de los pesos de lenguaje, manteniendo la torre de vision. No se dispone de datos de rendimiento comparativo entre variantes.

## Limitaciones y advertencias

- La abliteracion elimina el comportamiento de rechazo, lo que incrementa el riesgo de generar contenido danino o inapropiado; el autor declara que es responsabilidad del usuario cumplir las leyes aplicables y la licencia del modelo base.
- Licencia "other" heredada del modelo base: no se detallan en la informacion disponible las restricciones concretas para uso comercial; hay que consultar la licencia original de Muse-Glimmer-30B.
- Riesgo de alucinacion: no se han publicado evaluaciones; como modelo de ~30 B sin benchmarks publicados en esta ficha, la fiabilidad en tareas de identificacion fina debe validarse.
- La abliteracion solo afecta a los pesos de lenguaje; la torre de vision no se modifica, por lo que las limitaciones visuales del modelo base se mantienen.
- Requiere hardware Apple Silicon de gran memoria (~60 GB en bf16); no hay variantes cuantizadas publicadas en este repositorio.
- La plantilla de chat suprime el canal de razonamiento del modelo, lo que puede afectar a tareas que se beneficien de razonamiento explicito.
- Idiomas soportados y longitud de contexto no documentados; no asumir cobertura multilingue sin validacion.
- El modelo se distribuye en formato MLX; no es directamente utilizable en entornos CUDA sin conversion.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Muse-Glimmer-30B-Abliterated-MM-bf16
- Modelo base MLX: https://huggingface.co/mlx-community/Muse-Glimmer-30B-bf16
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- PR de soporte muse_glimmer en mlx-vlm: https://github.com/Blaizzy/mlx-vlm/pull/1838
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Demo en video (YouTube): https://www.youtube.com/watch?v=5fs_FfkCaDA
- Demo en video (archivo del repo): https://huggingface.co/divinetribe/Muse-Glimmer-30B-Abliterated-MM-bf16/resolve/main/demo.mp4
- Poster de la demo: https://huggingface.co/divinetribe/Muse-Glimmer-30B-Abliterated-MM-bf16/resolve/main/demo-poster.png
- GitHub Sponsors del autor: https://github.com/sponsors/nicedreamzapp
- Web del autor: https://nicedreamzwholesale.com/software/
