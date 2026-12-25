# Hearmeman/minimax-h3-loras

## Resumen

`Hearmeman/minimax-h3-loras` es un repositorio de adaptadores LoRA para el modelo de generación de vídeo MiniMax-H3 (MiniMaxAI/MiniMax-H3), publicado por el usuario Hearmeman (HearmemanAI). No es un modelo base, sino una colección de LoRA de un solo concepto y contenido para adultos (etiquetado `not-for-all-audiences` y `nsfw`) que se apilan sobre el modelo H3 en flujos de trabajo de ComfyUI, tanto para text-to-video como para image-to-video. El autor lo describe como un espejo de los LoRA publicados en CivitAI, con checksums SHA-256 coincidentes, pensado para descargar los pesos con una URL `resolve` sin necesidad de cuenta.

La colección se organiza en dos familias: adaptadores de "acción" (entrenados con vídeo, que enseñan al modelo movimientos y acciones concretas, con disparadores como `hmmotion`, `cumshot` o `hmsquirt` y fuerzas recomendadas de 0,5 a 1,0) y adaptadores de "anatomía" (entrenados con imágenes fijas, que enseñan al modelo la apariencia de partes del cuerpo). El repositorio ocupa 6,8 GB y cada fichero LoRA pesa entre 78 MB y 626 MB en formato safetensors.

Su relevancia es de nicho: demuestra la extensibilidad de MiniMax-H3 mediante LoRA apilables de concepto único, integrables bajo personajes o escenas existentes, y acumula 131.620 descargas en Hugging Face. La licencia es la MiniMax-H3 Community License, heredada del modelo base, con las restricciones de contenido adulto que el propio autor marca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (adaptadores LoRA sobre MiniMax-H3; arquitectura del base no documentada en la informacion) |
| Parametros totales | No disponible (los LoRA individuales pesan entre 78 MB y 626 MB en safetensors) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | minimax-h3-community-license (licencia comunitaria de MiniMax-H3) |
| Formato de pesos | safetensors (adaptadores LoRA) |
| Tamano del repositorio | 6,8 GB |
| Pipeline | text-to-video (tambien image-to-video segun tags) |
| Modelo base | MiniMaxAI/MiniMax-H3 |
| Libreria | minimax-h3 |
| Descargas / likes | 131.620 / 204 |

Inventario de adaptadores principales:

| LoRA | Tipo | Disparador | Fuerza recomendada | Tamano |
|---|---|---|---|---|
| HMNSFW V4 | Accion | Prosa sin disparador | No indicada | 596 MB |
| HMCumshot V4 / V3 | Accion | `cumshot` | No indicada | 596 MB |
| HMCumshot v1.0 | Accion | `cumshot` | No indicada | 310 MB |
| HMMasturbation v2.0 | Accion | No indicado | No indicada | 310 MB |
| HMNSFW V3 (Extreme Realism) | Accion (video) | Prosa sin disparador | 0,6 - 1,0 | 621 MB |
| HMNSFW V2.5 (AIO Sex) | Accion (video) | `hmmotion` | 0,5 - 0,9 | 86 MB |
| HMNSFW V2 (AIO Sex) | Accion (video) | `hmmotion` | <= 0,5 | 310 MB |
| HMCumshot V0.5 | Accion (video) | `cumshot` | 0,9 | 626 MB |
| HMSquirt v0.1 | Accion (video) | `hmsquirt` | Segun ajustes del autor | 86 MB |
| HMPussy V2 | Anatomia (stills) | `Pussy` / `vagina` / `anus` | No indicada | 78 MB |
| HMPussy V1 | Anatomia (stills) | `pussy` | 1,0 | 78 MB |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base MiniMax-H3 en la model card disponible. Lo que se describe es la metodologia de los adaptadores: cada LoRA es de concepto unico y las dos familias se distinguen por su fuente de entrenamiento. Los adaptadores de accion se entrenaron con video para que el modelo aprenda movimientos, mientras que los de anatomia se entrenaron con imagenes fijas para que aprenda la apariencia de una parte del cuerpo. Al ser conceptos unicos, estan disenados para apilarse entre si y colocarse por debajo de un LoRA de personaje o de escena ya activo.

El autor no publica datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas del base. La integracion verifica checksum SHA-256 contra las versiones publicadas en CivitAI, lo que permite comprobar que los pesos del espejo de Hugging Face son identicos a los originales. El despliegue se plantea en ComfyUI sobre entornos como Runpod, con plantilla "All-in-One".

## Capacidades

- Generacion de video a partir de texto (text-to-video) sobre MiniMax-H3, con especializacion en contenido para adultos.
- Generacion de video a partir de imagen (image-to-video) segun los tags del repositorio.
- Adaptadores apilables de concepto unico: combinanse anatomias y acciones junto a LoRA de personaje o escena.
- Control fino por fuerza de los adaptadores (valores recomendados como 0,5, 0,6-1,0 o 0,9) para dosificar el efecto.
- Edicion y refinamiento de animacion existente mediante ajuste de triggers y fuerza del LoRA.
- No disponible: soporte de tool calling, agentes, capacidades multilingues, audio o modo de razonamiento; no aplica al tipo de modelo.

## Casos de uso

- Animacion de personajes ficticios: combinar un LoRA de personaje con un adaptador de anatomia para mantener consistencia visual en image-to-video.
- Flujos de texto a video con escenas complejas: usar HMNSFW V3 en fuerza 0,6-1,0 sin disparador, describiendo la accion en prosa.
- Composicion por capas en ComfyUI: apilar un LoRA de anatomia (HMPussy V2) bajo un LoRA de accion para controlar ambos aspectos por separado.
- Ajuste fino de animacion: aplicar HMSquirt v0.1 o HMCumshot con disparadores concretos y fuerza 0,9 para acciones especificas.
- Reproducibilidad y auditoria de pesos: descargar los safetensors por URL `resolve` y verificar el SHA-256 contra CivitAI antes de desplegar.
- Despliegue en la nube: usar la plantilla de Runpod del autor con ComfyUI e insertar la URL del LoRA en la pestana LoRAs.
- Prototipado rapido para investigadores de video generativo: comparar versiones (V2, V2.5, V3, V4) sobre el mismo base para estudiar efectos de fuerza y disparadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FVD, CLIP, MMLU, HumanEval ni similares).

## Requisitos de hardware

- VRAM: no disponible en la informacion; depende integramente del modelo base MiniMax-H3 sobre el que se cargan los LoRA.
- Los adaptadores individuales ocupan entre 78 MB y 626 MB en disco, por lo que su coste adicional de memoria es bajo frente al base.
- GPU recomendadas: no disponible (el autor menciona Runpod con plantilla ComfyUI All-in-One, pero sin requisitos de GPU explicitos).
- Cabe en consumer GPU: no disponible, condicionado por los requisitos del base MiniMax-H3.
- Despliegue: ComfyUI como entorno principal; plantilla Runpod All-in-One del autor; carga de LoRAs desde la pestana LoRAs mediante URL de descarga.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La model card no menciona modelos alternativos ni datos de rendimiento que permitan comparar frente a otros adaptadores LoRA de video o frente a otros modelos text-to-video.

## Limitaciones y advertencias

- Contenido para adultos: los adaptadores estan etiquetados `not-for-all-audiences` y `nsfw`, y no son aptos para cualquier publico ni para entornos sin moderacion.
- Riesgo de alucinacion: los modelos de video generativo pueden producir artefactos anatomicos o incoherencias temporales, mitigables con fuerza y disparadores adecuados.
- Licencia comunitaria MiniMax-H3: las restricciones del modelo base se aplican a los adaptadores; revisar la licencia comunitaria antes de cualquier uso comercial.
- Los LoRA no se pueden usar sin el modelo base MiniMax-H3; no son autonomos.
- Algunos adaptadores requieren disparadores especificos (`hmmotion`, `cumshot`, `hmssquirt`, `pussy`, `vagina`, `anus`) y fuerzas concretas para funcionar correctamente.
- La version HMMisDog v1.0 no esta espejada en el repositorio.
- Faltan datos tecnicos publicados: arquitectura del base, contexto, idiomas, cuantizaciones y requisitos de hardware no estan documentados.
- Alto riesgo de uso indebido: contenido sexual explicito sintetico, con las implicaciones legales y eticas del caso (consentimiento, menores, personas reales).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hearmeman/minimax-h3-loras
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Web del autor: https://hearmemanai.com/
- Kit InfluencerMaxxing: https://hearmemanai.com/influencer-maxxing/
- Plantilla Runpod ComfyUI All-in-One: https://get.runpod.io/comfyui-all-in-one
- Guia en video (5 minutos): https://www.youtube.com/watch?v=IFBi1PAi0tk
- Guia escrita en CivitAI: https://civitai.com/articles/42096
- Discord del autor: https://discord.gg/ZVWVhT43GW
- Otro repositorio de LoRA del autor: https://huggingface.co/Hearmeman/krea2-loras
- Perfil CivitAI: https://civitai.com/user/HearmemanAI
- Paginas CivitAI de los adaptadores: https://civitai.com/models/2834417 (HMNSFW), https://civitai.com/models/2857340 (HMCumshot), https://civitai.com/models/2893742 (HMSquirt/HMMasturbation), https://civitai.com/models/2846342 (HMPussy), https://civitai.com/models/2924146 (HMMisDog)
