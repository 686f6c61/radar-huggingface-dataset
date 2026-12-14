# bassatbassat/siglip2-b16-person-text-retrieval

## Resumen

Se trata de un ajuste fino mediante LoRA (rango 16, fusionado en los pesos) del modelo de vision-lenguaje `timm/ViT-B-16-SigLIP2`, especializado en recuperacion texto-a-persona y texto-a-video. Lo publica el usuario `bassatbassat` bajo el identificador `siglip2-b16-person-text-retrieval` y esta orientado a tareas de person retrieval, es decir, localizar a una persona concreta en video o imagenes a partir de una descripcion textual.

El modelo parte de la arquitectura ViT-B/16 de SigLIP2 (Vision Transformer con parche de 16x16) y ha sido entrenado con una funcion de perdida de identidad InfoNCE combinada con SDM, siguiendo un protocolo propio denominado `shawaf-protocol-1.0` en la ejecucion `siglip2_b16_20261214`. El mejor checkpoint se obtuvo en la epoca 10 de validacion con un Rank-1 de 56,55.

Su relevancia es acotada: no es un modelo generalista sino un encoder bimodal de recuperacion con licencia exclusivamente de investigacion, sin descargas ni validacion externa registrada en el Hub, y pensado para integrarse en un pipeline propietario (claves de registro `siglip2_b16_ft` y variables de entorno `SHAWAF_SIGLIP2_B16_FT`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-B/16 (SigLIP2) con ajuste LoRA r16 fusionado |
| Parametros totales | no disponible (el repo pesa 1,5 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | research-only (licencia `other`) |
| Formato de pesos | no disponible (checkpoint `best.pt` citado en la model card) |

## Arquitectura y entrenamiento

El modelo base es `timm/ViT-B-16-SigLIP2`, un encoder de vision-lenguaje de la familia SigLIP2 con backbone ViT-B/16. Sobre ese backbone se ha aplicado un ajuste LoRA de rango 16 que posteriormente se ha fusionado en los pesos, de modo que en inferencia no se requiere el adaptador separado. La funcion de perdida combina una perdida de identidad InfoNCE (contrastiva sobre identidades de persona) con SDM, siguiendo el protocolo interno `shawaf-protocol-1.0`.

Los datos de entrenamiento provienen exclusivamente de splits de entrenamiento de conjuntos publicos en Hugging Face Hub: `ava_actions`, `cuhk_pedes`, `hico_det`, `icfg_pedes`, `rstpreid`, `synth_pedes` y `tvpreid`. No se detalla el numero de tokens, imagenes o muestras, ni si hubo fases adicionales de RLHF o DPO, algo poco habitual en un encoder contrastivo. La model card indica que el mejor resultado de validacion se alcanzo en la epoca 10 con Rank-1 de 56,55, y que la carga debe hacerse con la variable de entorno `SHAWAF_SIGLIP2_B16_FT=best.pt` y la clave de registro `siglip2_b16_ft`, con el parametro `SHAWAF_FT_ALPHA` para el alpha de WiSE.

## Capacidades

- Recuperacion texto-a-persona: dada una descripcion textual, devuelve o puntua imagenes o videos que contienen a la persona descrita.
- Recuperacion texto-a-video: etiquetado explicitamente como `text-to-video-retrieval`.
- Person retrieval dentro de un pipeline de busqueda visual.
- Encoder bimodal texto-imagen heredado de SigLIP2 (no se documentan capacidades adicionales).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision generativa, audio ni otras modalidades.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Busqueda de personas en archivos de video: indexar los embeddings de video con el encoder y consultar con descripciones textuales para localizar apariciones de una persona concreta en material de vigilancia o retransmisiones.
- Analisis de retransmisiones deportivas: en conjuntos como `ava_actions` o `tvpreid`, localizar a un jugador o comentarista descrito textualmente en fragmentos de video.
- Etiquetado y curacion de datasets de peatones: usar el modelo para recuperar muestras de `cuhk_pedes` o `icfg_pedes` que coincidan con una descripcion, acelerando la revision manual.
- Verificacion de identidad en investigacion academica: experimentos de re-identificacion textual sobre benchmarks de pedestrian retrieval, aprovechando el protocolo `shawaf-protocol-1.0` y el Rank-1 reportado.
- Filtrado de contenido en plataformas: recuperar clips que describan a una persona concreta para revisiones de moderacion o cumplimiento, siempre dentro de un uso de investigacion.
- Generacion de datos sinteticos: combinado con `synth_pedes`, recuperar imagenes sinteticas que correspondan a descripciones textuales para aumentar datasets de entrenamiento.
- Prototipado de sistemas de busqueda multimodal: integrar el encoder en un motor vectorial para consultas en lenguaje natural sobre catalogos de video.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Rank-1 (validacion) | 56,55 | Mejor epoca (10), protocolo `shawaf-protocol-1.0` |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 1,5 GB, lo que sugiere que el checkpoint en precision completa o mixta cabe en GPUs de consumo con 8-12 GB de VRAM, aunque no se confirma el formato.
- GPU recomendadas: no disponibles; por tamano del backbone ViT-B/16 es viable en RTX 3090, RTX 4090, A100 o H100, pero no hay datos oficiales.
- Cabe en GPU de consumo: probablemente si (ViT-B/16), sin confirmacion del autor.
- Opciones de despliegue: no se documentan; la carga se realiza mediante el mecanismo propio `SHAWAF_SIGLIP2_B16_FT` y la clave `siglip2_b16_ft`, no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bassatbassat/siglip2-b16-person-text-retrieval` | no disponible (repo 1,5 GB) | no disponible | Rank-1 56,55 en validacion | research-only | Hugging Face, 0 descargas |
| `timm/ViT-B-16-SigLIP2` (base) | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face / timm |
| Otros modelos de person retrieval textual | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia `research-only`: no esta permitido el uso comercial sin autorizacion explicita del autor.
- Modelo muy especializado: no es un LLM ni un asistente conversacional, solo un encoder de recuperacion.
- Sin descargas ni likes registrados en el Hub en el momento de la consulta: no hay evidencia externa de uso ni validacion por terceros.
- El resultado Rank-1 de 56,55 procede de la validacion interna del autor bajo su propio protocolo (`shawaf-protocol-1.0`), no de un benchmark estandar reproducible.
- Depende de un pipeline propietario (variables de entorno `SHAWAF_SIGLIP2_B16_FT`, `SHAWAF_FT_ALPHA` y clave de registro `siglip2_b16_ft`), lo que limita la portabilidad.
- No se documentan sesgos conocidos, pero al entrenarse sobre datasets de peatones y video puede heredar sesgos de genero, etnia y contextos urbanos de esos conjuntos.
- Riesgo de falsos positivos en recuperacion de identidad: cualquier uso en vigilancia o biometria requiere evaluacion legal y etica adicional.
- Idiomas soportados no disponibles: no se garantiza el comportamiento en castellano ni en otros idiomas distintos del ingles de los datasets.
- Formatos de cuantizacion no disponibles: no se documenta compatibilidad con GGUF, ONNX u otros formatos de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/bassatbassat/siglip2-b16-person-text-retrieval
- Backbone base: https://huggingface.co/timm/ViT-B-16-SigLIP2
- Repositorio `timm`: https://github.com/huggingface/pytorch-image-models
- Datasets citados (referencia): `ava_actions`, `cuhk_pedes`, `hico_det`, `icfg_pedes`, `rstpreid`, `synth_pedes`, `tvpreid` en Hugging Face Hub.
