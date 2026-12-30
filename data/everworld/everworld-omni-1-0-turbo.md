# EverWorld/EverWorld-Omni-1.0-Turbo

## Resumen
EverWorld-Omni-1.0-Turbo es un modelo de generacion conjunta de video y audio desarrollado por EverWorld, derivado mediante fine-tuning del modelo base EverWorld-Omni-1.0 (a su vez basado en MiniMax-H3). Su proposito es resolver la generacion sincronizada de video a 24 fps y audio estereo a 32 kHz en una sola pasada, cubriendo modalidades como text-to-video, image-to-video, text-audio-video, image-audio-video y reference-to-audio-video (Compose2VA).

La version Turbo aplica destilacion para reducir el numero de pasos de muestreo a 6, frente a los 50 pasos del modelo base, sin requerir pesos adicionales ni LoRA. El modelo tiene 33.122.992.896 parametros y el repositorio ocupa 132,6 GB. Una version podada mediante AdaLN reduce los pesos a aproximadamente 19,68 GiB para uso en ComfyUI.

Su relevancia actual radica en ser un modelo abierto de generacion audio-video bajo la licencia comunitaria MiniMax-H3, con soporte en diffusers y ComfyUI, y una restriccion territorial importante que excluye su uso en la UE, Reino Unido, Republica de Corea y Estados Unidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (backbone de difusion con pipeline MiniMaxH3ModularPipeline; derivado de MiniMax-H3) |
| Parametros totales | 33.122.992.896 (66.280.504.248 bytes, 61,73 GiB en 15 shards de Diffusers) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; variante podada AdaLN de ~19,68 GiB |
| Idiomas soportados | no disponibles |
| Licencia | minimax-h3-community-license-agreement (Model Derivative de MiniMax-H3) |
| Formato de pesos | safetensors (diffusers); pesos single-file para ComfyUI |

## Arquitectura y entrenamiento
El modelo es un derivative de MiniMax-H3 mediante fine-tuning y destilacion de pasos. El pipeline se integra en diffusers como `MiniMaxH3ModularPipeline` y genera video y audio de forma conjunta y sincronizada. La version Turbo destaca por ejecutarse en 6 pasos de muestreo ("few-step, distillation") sin necesitar los pesos del modelo base ni LoRA adicionales. Existe una poda de capas AdaLN sin perdida que reduce el tamano a aproximadamente 19,68 GiB (-12,02 GiB respecto a los pesos sin podar).

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como RLHF o DPO. El modelo base EverWorld-Omni-1.0 opera con 50 pasos; cuando se requiere una pareja de keyframes con varias referencias se recomienda el modelo base en lugar de Turbo.

## Capacidades
- Generacion de video a 24 fps con audio estereo sincronizado a 32 kHz.
- text-to-video, image-to-video e image-text-to-video.
- text-to-audio-video, image-to-audio-video y reference-to-audio-video (Compose2VA).
- Acondicionamiento compuesto (composed-conditioning): combinar un primer fotograma o una pareja de keyframes con referencias de imagen, video o audio.
- Control de fotograma inicial (`--first-frame`) y final (`--last-frame`) para definir inicio y cierre de la escena.
- Referencias multi-actor mediante marcadores como `<Picture 1>`, `<Picture 2>`, `<Picture 3>` en el prompt.
- Generacion few-step de 6 pasos (Turbo) y de 50 pasos (Base).
- Integracion con ComfyUI mediante workflow JSON y con diffusers.
- Soporte de audio de referencia para voz (`--ref audio:...`).

## Casos de uso
- Produccion de cortometrajes y piezas promocionales sincronizadas: generar clips de 5 segundos con audio estereo a 32 kHz y distintos fotogramas clave, reduciendo el montaje de voz y video en un unico paso.
- Creacion de escenas con actores definidos por referencia: usar el primer fotograma como imagen de apertura y referencias adicionales para "castear" personajes que entran en plano, manteniendo consistencia visual entre tomas.
- Generacion de storyboards animados: convertir guiones con bocetos o keyframes en secuencias de video con sonido para presentaciones de proyectos audiovisuales.
- Prototipado rapido en creacion de videojuegos: elaborar cinemáticas o intros con audio integrado sin salir del flujo de ComfyUI, gracias al modo few-step de 6 pasos.
- Doblaje y escenas con voz sincronizada: extender un retrato con referencia de audio (`--first-frame portrait.png --ref audio:voice.wav`) para generar planos con voz en off sincronizada.
- Generacion de anuncios para redes sociales: crear clips verticales u horizontales con audio a partir de texto e imagen de producto, ajustando dimensiones (por ejemplo 1344x768) y duracion.
- Investigacion en modelos generativos multimodales: disponer de un baseline abierto (bajo licencia comunitaria) para experimentar con acondicionamiento compuesto y destilacion few-step.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el repo completo ocupa 132,6 GB en 15 shards (66,28 GB solo de parametros); no se han publicado cifras de pico en inferencia.
- La variante podada AdaLN de 6 pasos ocupa ~19,68 GiB y cabe completa en una GPU de 32 GB como la RTX 5090.
- El ejemplo oficial emplea `--cpu-offload`, indicando que se puede ejecutar con descarga a CPU para reducir requisitos de VRAM.
- GPU recomendadas: RTX 5090 (32 GB) para la variante podada; para la variante completa serian necesarias GPUs profesionales como A100/H100 (no confirmado en la documentacion).
- Opciones de despliegue: diffusers (`MiniMaxH3ModularPipeline`) y ComfyUI mediante workflow JSON; tambien SDK `everworld-omni` por linea de comandos.
- Latencia y throughput estimados: no disponibles; se indica el coste de 6 pasos de muestreo en Turbo frente a 50 pasos en el Base, pero sin tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EverWorld-Omni-1.0-Turbo | 33,12B | no disponible | no disponible | MiniMax H3 Community License | Hugging Face (excluye UE, UK, Republica de Corea y USA) |
| EverWorld-Omni-1.0 (Base) | no disponible (misma familia) | no disponible | no disponible | MiniMax H3 Community License | Hugging Face |
| MiniMax-H3 | no disponible | no disponible | no disponible | MiniMax H3 Community License | Hugging Face |
| no disponible | — | — | — | — | — |

No se dispone en la informacion proporcionada de otros modelos comparables.

## Limitaciones y advertencias
- Restriccion territorial de la licencia: el territorio aplicable excluye la UE, Reino Unido, Republica de Corea y Estados Unidos. Descargar los pesos implica declarar que el usuario esta en el territorio permitido.
- Es un Model Derivative de MiniMax-H3, por lo que hereda las obligaciones de la licencia comunitaria y de la Acceptable Use Policy.
- Riesgo de alucinacion visual y audio desincronizado no cuantificado; resultados pueden variar segun runtime y semilla aunque los inputs sean identicos.
- Limitaciones de idioma: no se ha publicado la lista de idiomas soportados.
- Para escenas con pareja de keyframes y varias referencias se recomienda emplear el modelo Base de 50 pasos; Turbo esta optimizado para 6 pasos y puede perder detalle.
- No se han publicado benchmarks, por lo que no es posible validar numéricamente la calidad frente a alternativas.
- Al usar referencias de audio (por ejemplo, voces) es responsabilidad del usuario disponer de permisos adecuados sobre tales materiales.
- Repo muy pesado (132,6 GB) que requiere almacenamiento y ancho de banda considerables; se recomienda la variante podada para entornos con VRAM limitada.

## Enlaces
- Hugging Face: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-Turbo
- Modelo base EverWorld-Omni-1.0: https://huggingface.co/EverWorld/EverWorld-Omni-1.0
- Version ComfyUI: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI
- Workflow Compose2VA JSON: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI/resolve/main/workflows/everworld_omni_compose2va.json
- Demo Space: https://huggingface.co/spaces/hugging-apps/everworld-omni-1-0
- GitHub: https://github.com/everworld-games/EverWorld-Omni
- GitHub release v1.0.1: https://github.com/everworld-games/EverWorld-Omni/releases/tag/v1.0.1
- Pelicula introductoria (EN): https://huggingface.co/EverWorld/EverWorld-Omni-1.0/resolve/main/assets/film-v3/omni.en.mp4
- Pelicula introductoria (ZH): https://huggingface.co/EverWorld/EverWorld-Omni-1.0/resolve/main/assets/film-v3/omni.zh.mp4
- Sitio del proyecto: https://everworld.games/en/omni/#film
- Licencia: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-Turbo/blob/main/LICENSE
- Notice: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-Turbo/blob/main/NOTICE
- MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Ejemplo Compose2VA (prompt): https://huggingface.co/EverWorld/EverWorld-Omni-1.0/resolve/main/assets/compose2va/portraits.txt
- Dataset MultiRef-Compass: https://huggingface.co/datasets/zxhhhhhh/MultiRef-Compass
