# Muoniolalusta/DeepSeek-V4.1-Flash-1017-UNCENSORED-affinity-2.875bpw

## Resumen

DeepSeek-V4.1-Flash-1017-UNCENSORED-affinity-2.875bpw es un contenedor cuantizado en formato `affinity` del checkpoint comunitario DeepSeek-V4.1-Flash-1017-UNCENSORED, derivado a su vez del modelo base DeepSeek-V4.1-Flash de DeepSeek y de la variante FP8 sin censura de dealignai. El autor de la cuantizacion es Muoniolalusta y el paquete esta pensado para ejecutarse en dos GPU AMD Radeon AI PRO R9700 (`gfx1201`), con un motor de inferencia especifico escrito en Rust sobre ROCm/HIP.

El modelo conserva la arquitectura MoE del checkpoint original y la revision oficial del 17 de octubre, que incorpora tokens numericos de esfuerzo de razonamiento y una correccion del tool calling DSML. La cuantizacion se realiza a 2.875 bits por peso (esquema `q2p875q4`), lo que reduce el peso del repositorio a 211,0 GB repartidos en cinco partes para respetar el limite de subida del Hub.

Su relevancia es acotada pero tecnica: no es una release oficial de DeepSeek ni de affinity, sino una cuantizacion personal de un checkpoint abliterado orientada a hardware RDNA4 de consumo profesional. Solo carga en el motor affinity con el port para R9700 del autor, y no es compatible con llama.cpp, vLLM ni SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer, segun tags del repositorio |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2.875 bpw (`q2p875q4`), formato propietario `.aff` |
| Idiomas soportados | no disponible |
| Licencia | `deepseek-license` (etiquetada como `other` en el Hub) |
| Formato de pesos | `.aff` (contenedor affinity), con ficheros auxiliares `.dspark.aff`, `.engram` y shards ViT |
| Tamano del repositorio | 211,0 GB (5 partes) |
| Modelo base | `deepseek-ai/DeepSeek-V4.1-Flash`, `dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8` |
| Libreria | `affinity` |
| Pipeline | `text-generation` |

## Arquitectura y entrenamiento

El checkpoint original es un modelo MoE de DeepSeek, segun las etiquetas del repositorio (`moe`, `deepseek-v4.1`). La revision 1017 corresponde a la version oficial del 17 de octubre del checkpoint sin censura, calibrada y cuantizada a partir de `dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion tecnica destacable de esta revision es la correccion del tool calling DSML, que ahora soporta espacios de nombres con doble dos puntos (`namespace::name`) sin corromper los sobres XML de herramientas, y la incorporacion de tokens numericos de esfuerzo de razonamiento (`low: 50`, `medium: 75`, `high: 75`, `max: 100`). La cuantizacion a 2.875 bpw emplea el esquema `q2p875q4` del motor affinity, con soporte opcional de `mxfp4mix` selectivo en variantes hermanas. El motor asociado es un host en Rust de 19 crates con ABI C sobre HIP para RDNA4, con optimizaciones como decodificacion fused GU+SwiGLU, `AFF_DSPARK_HIP_GRAPH_V2` y `AFF_SMALL_M_DOT2`.

## Capacidades

- Generacion de texto en ingles y otros idiomas no especificados en la model card.
- Razonamiento con control de esfuerzo mediante tokens numericos (`low`, `medium`, `high`, `max`).
- Tool calling / function calling con soporte de espacios de nombres DSML de doble dos puntos.
- Capacidades de vision: el contenedor referencia ficheros ViT (`vision.safetensors` o shards `00001`/`00002`) y el motor soporta prefijo de cache de vision tras imagenes.
- Razonamiento multi-paso y uso en agentes, segun las capacidades heredadas del modelo base.
- Modo sin censura (abliterated) heredado del checkpoint `UNCENSORED`.

## Casos de uso

- Inferencia local en estaciones de trabajo con dos AMD Radeon AI PRO R9700: el contenedor esta calibrado y optimizado especificamente para `gfx1201`, por lo que es el escenario natural de despliegue.
- Automatizacion de agentes con tool calling: la correccion de DSML permite integrar el modelo en pipelines que invocan herramientas con espacios de nombres dobles sin romper los sobres XML.
- Razonamiento con presupuesto controlado: los tokens numericos de esfuerzo permiten ajustar el coste computacional por consulta entre `low: 50` y `max: 100` segun la tarea.
- Analisis de imagenes en flujos multi-turno: el soporte ViT con cache de prefijo tras imagenes facilita conversaciones que alternan texto e imagenes sin recalcular el prefijo visual.
- Investigacion sobre cuantizacion extrema: el esquema `q2p875q4` a 2.875 bpw sirve como caso de estudio de degradacion de perplejidad (la variante 1214 reporta 1,9636 PPL) frente a FP8.
- Entornos de investigacion sin restricciones de contenido: al tratarse de un checkpoint abliterado, se usa en estudios de alineacion y comportamiento de modelos sin censura.
- Despliegue en contenedor Docker: el motor se distribuye como imagen `ghcr.io/drwolfen/deepseek-v4.1-flash-r9700-affinity:v6.12.0`, lo que permite reproducir el entorno en clusters con ROCm 10.1.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica numerica citada es la perplejidad de la variante hermana 1214 (`1,9636` PPL), no aplicable directamente a este contenedor 1017.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 211,0 GB en disco y el autor indica que el contenedor esta hecho para ejecutarse en dos AMD Radeon AI PRO R9700.
- GPU recomendadas: dos AMD Radeon AI PRO R9700 (`gfx1201`), con ROCm 10.1.0-full.
- Compatibilidad con GPU de consumo: no consta soporte para RTX 4090 ni otras GPU NVIDIA; el motor es exclusivo para RDNA4 via HIP.
- Opciones de despliegue: unicamente el motor affinity con el port para R9700 del autor (imagen Docker `ghcr.io/drwolfen/deepseek-v4.1-flash-r9700-affinity:v6.12.0`). No es compatible con llama.cpp, vLLM ni SGLang.
- Ficheros auxiliares requeridos: `tokenizer.json`, `model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors` del checkpoint correspondiente, mas los shards ViT (`00001` y `00002` para la revision 1017).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-UNCENSORED-affinity-2.875bpw | no disponible (MoE) | no disponible | `.aff` (affinity) | `deepseek-license` | Hub, solo motor affinity en RDNA4 |
| DeepSeek-V4.1-Flash-1214-UNCENSORED-aff | no disponible (MoE) | no disponible | `.aff` (`q2p875q4` + `vision.safetensors`) | `deepseek-license` | Variante mas reciente del mismo autor, recomendada en v6.12.0 |
| DeepSeek-V4.1-Flash-1017-MoonMath-aff | no disponible (MoE) | no disponible | `.aff` (`q2p875q4` + `mxfp4mix`) | `deepseek-license` | Variante hermana con mezcla mxfp4 selectiva |
| DeepSeek-V4.1-Flash-UNCENSORED-affinity-2.875bpw (0925) | no disponible (MoE) | no disponible | `.aff` (`q2p875q4`) | `deepseek-license` | Revision anterior del mismo autor |

## Limitaciones y advertencias

- No es una release oficial de DeepSeek ni de affinity: es una cuantizacion personal de un checkpoint abliterado de la comunidad, sin garantias de soporte.
- Solo carga en el motor affinity con el port R9700 del autor; no funciona en llama.cpp, vLLM ni SGLang.
- Requiere hardware AMD RDNA4 (`gfx1201`); no hay soporte documentado para NVIDIA.
- La cuantizacion a 2.875 bpw implica perdida de calidad frente al checkpoint FP8 original; no se han publicado benchmarks que cuantifiquen esa degradacion en esta revision.
- Riesgo de alucinacion y sesgos: al ser un checkpoint abliterado, se eliminan mecanismos de rechazo, lo que incrementa el riesgo de generar contenido inapropiado o factualmente incorrecto sin aviso.
- Restricciones de licencia: `deepseek-license` (etiquetada como `other`); es necesario revisar los terminos de DeepSeek antes de cualquier uso comercial.
- Regla de emparejamiento estricta: no mezclar ficheros `.aff`, `.dspark.aff`, `.engram` ni shards ViT entre revisiones (1214, 1017-MoonMath, 1017-UNCENSORED, 0925); mantener directorios de cache de prefijo y rutas de `--placement-save` separados por perfil.
- Compatibilidad de versiones del motor: las versiones v5.0.0 a v6.5.0 solo cargan `q2p875q4` y no soportan `mxfp4mix` ni el ViT de la revision 1214; las versiones v1.0.0 a v4.5.0 son legacy.
- Idiomas soportados no documentados en la model card.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Muoniolalusta/DeepSeek-V4.1-Flash-1017-UNCENSORED-affinity-2.875bpw
- Repositorio companion en GitHub: https://github.com/drwolfen/deepseek-v4.1-flash-r9700-affinity
- Release v6.12.0: https://github.com/drwolfen/deepseek-v4.1-flash-r9700-affinity/releases/tag/v6.12.0
- Motor affinity: https://codeberg.org/StillDeadcode/affinity
- Variante 1214-UNCENSORED: https://huggingface.co/Muoniolalusta/DeepSeek-V4.1-Flash-1214-UNCENSORED-aff
- Variante 1017-MoonMath: https://huggingface.co/Muoniolalusta/DeepSeek-V4.1-Flash-1017-MoonMath-aff
- Variante 0925: https://huggingface.co/Muoniolalusta/DeepSeek-V4.1-Flash-UNCENSORED-affinity-2.875bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Checkpoint FP8 sin censura: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8
