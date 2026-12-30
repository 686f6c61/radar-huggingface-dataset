# ibyteohdear/MiniMax-H3-Image-Pruned-MYSTIC-FIDELITY-MOSS-fp8

## Resumen

MiniMax-H3-Image-Pruned-MYSTIC-FIDELITY-MOSS-fp8 es un checkpoint derivado de un modelo de difusion para generacion de imagen (familia MiniMax H3 Image), publicado por el usuario de Hugging Face ibyteohdear. Se trata de una variante podada ("Pruned") del modelo base de WaveCut (WaveCut/MiniMax-H3-Image-Pruned), a la que se han aplicado fusiones y ajustes propios del autor bajo las etiquetas "MYSTIC", "FIDELITY" y "MOSS", y cuyos pesos se han cuantizado en FP8 mediante torchao.

El repositorio contiene 20.116.839.896 parametros en pesos completos segun los metadatos del Hub y ocupa 40,4 GB, lo que corresponde a pesos almacenados en precision de 8 bits. La libreria declarada es diffusers y el formato de pesos es safetensors. El checkpoint esta marcado con la etiqueta not-for-all-audiences, lo que indica que el autor considera que el contenido generado puede ser sensible o no apto para todo publico.

Su relevancia practica es limitada y muy especifica: sirve como ejemplo de pipeline de imagen basado en diffusers con un text encoder de tipo Qwen3-VL (en el codigo de ejemplo se enlaza a un Qwen3-VL-32B cuantizado en NF4 para el repositorio del autor), cuantizacion FP8 con torchao y un modulo de proyeccion CLIP opcional. No dispone de model card descriptiva, licencia declarada ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para imagen (clase `MiniMaxH3ImageTransformer2DModel` en diffusers) con autoencoder `AutoencoderKLMiniMaxH3Image` y text encoder basado en Qwen3-VL |
| Parametros totales | 20.116.839.896 (metadatos del Hub, pesos completos) |
| Parametros activos | no disponible (no es un modelo MoE declarado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (Float8WeightOnlyConfig de torchao); el autor referencia tambien NF4/BNB para el text encoder alternativo |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors; libreria diffusers; tamano del repo 40,4 GB |
| Pipeline | no disponible |
| Etiquetas | diffusers, safetensors, not-for-all-audiences, torchao, region:us |
| Descargas / likes | 74 descargas, 0 likes |
| Fechas | creado 2026-12-28, actualizado 2026-12-30 |

## Arquitectura y entrenamiento

El modelo pertenece a la familia de modelos de difusion text-to-image de MiniMax, segun las clases importadas en el codigo de la model card: `MiniMaxH3ImageTransformer2DModel`, `AutoencoderKLMiniMaxH3Image` y `ModularPipeline` de diffusers. La generacion se organiza como un pipeline modular secuencial, con un modulo de proyeccion de embeddings de texto condicional (`ClipProjModelWrapper`) que toma el estado oculto de la capa 24 de un Qwen3-VL, lo normaliza, aplica una proyeccion lineal y un MLP residual con activacion GELU, y reinyecta el resultado como "sink_out" en la secuencia de tokens.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, uso de RLHF o DPO, ni sobre el procedimiento de poda ("Pruned") o de fusion ("MYSTIC-FIDELITY-MOSS") aplicado. El unico detalle tecnico verificable es la cuantizacion en FP8 solo de pesos (weight-only) mediante torchao y la carga en bfloat16 de los tensores de proyeccion. Tampoco se documenta ninguna innovacion como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de imagenes a partir de texto (pipeline text-to-image de diffusers).
- Condicionamiento por embeddings de texto extraidos de un modelo de vision-lenguaje Qwen3-VL (capa 24), con proyeccion dedicada.
- Integracion con `ModularPipeline` de diffusers, lo que permite componer bloques de entrada y salida.
- Compatibilidad con cuantizacion FP8 de torchao para reducir huella de memoria.
- Soporte de ejecucion en Hugging Face Spaces (decorador `spaces.GPU` en el script).
- No se documenta: tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingues, vision como entrada, audio ni modo de pensamiento.

## Casos de uso

- Prototipado de pipelines text-to-image con diffusers: el modelo se carga como `MiniMaxH3ImageTransformer2DModel` y se expone en un `ModularPipeline`, ideal para experimentar con la composicion de bloques de conditioning.
- Pruebas de cuantizacion FP8 en generacion de imagen: permite evaluar el impacto de Float8WeightOnlyConfig de torchao en un transformer de 20.000 millones de parametros frente a bfloat16, midiendo memoria y calidad visual.
- Demos en Hugging Face Spaces: el script incluye deteccion de `SPACES_ZERO_GPU` y decorador `spaces.GPU`, por lo que se puede desplegar una interfaz Gradio publica para generacion de imagen.
- Investigacion sobre proyecciones de embeddings de modelos VLM en modelos de difusion: el `ClipProjModelWrapper` con normalizacion y MLP residual permite estudiar como distintos text encoders (Qwen3-VL de 4B u 8B) afectan al resultado generado.
- Benchmarking interno de variantes cuantizadas: al estar basado en WaveCut/MiniMax-H3-Image-Pruned, sirve para comparar calidad y latencia entre pesos originales y FP8 en un mismo entorno.
- Generacion de material visual de baja latencia en una unica GPU: con cuantizacion FP8, el checkpoint de 40,4 GB puede caber en GPUs de 48-80 GB, usando el text encoder en NF4 aparte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 20.116.839.896 parametros a 8 bits, los pesos ocupan aproximadamente 20 GB, a lo que hay que sumar el text encoder (Qwen3-VL-32B en NF4 o 8B/4B segun configuracion), el autoencoder y los tensores de activacion. El repositorio ocupa 40,4 GB.
- GPU recomendadas: no disponibles oficialmente; por tamanio, GPUs de 48-80 GB (A100 80 GB, H100, A6000) para el pipeline completo.
- Cabe en GPU de consumo: no disponible; con el text encoder separado y cuantizacion adicional podria intentarse en RTX 4090 (24 GB), pero no hay confirmacion del autor.
- Opciones de despliegue: diffusers (`AutoencoderKLMiniMaxH3Image`, `MiniMaxH3ImageTransformer2DModel`, `ModularPipeline`) y torchao para cuantizacion; Gradio para interfaz; Spaces para hosting.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos de la misma categoria. El checkpoint cuantizado en FP8, el modelo base de WaveCut/MiniMax-H3-Image-Pruned y el text encoder Qwen3-VL-32B NF4 son las referencias directas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Image-Pruned-MYSTIC-FIDELITY-MOSS-fp8 | 20.116.839.896 | no disponible | no disponible | no disponible | Hugging Face (ibyteohdear) |
| WaveCut/MiniMax-H3-Image-Pruned | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| ibyteohdear/qwen3_vl_32b_bnb_nf4 | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sin model card: no hay descripcion del metodo de poda, fusion ni cuantizacion, lo que impide auditar como se obtuvieron los pesos.
- Etiqueta not-for-all-audiences: el autor advierte de contenido potencialmente sensible; no se recomienda su uso sin revisar los casos de generacion.
- Licencia no disponible: sin licencia declarada no se puede asumir permiso de uso comercial; en ausencia de terminos, todo uso comercial es incierto.
- Riesgo de alucinacion visual: al ser un derivado podado y cuantizado, no hay evaluacion de calidad ni de fidelidad que garantice resultados frente al modelo base.
- Dependencias fragiles: el script hace referencia a repositorios externos (WaveCut/MiniMax-H3-Image-Pruned, NicoLab28/ClipProj-MiniMax-H3, prithivMLmods, ibyteohdear/qwen3_vl_32b_bnb_nf4) que pueden cambiar o desaparecer.
- Codigo de ejemplo truncado en la model card, lo que dificulta reproducir el pipeline exacto.
- 0 likes y 74 descargas: adopcion minima, sin comunidad que haya validado lo
