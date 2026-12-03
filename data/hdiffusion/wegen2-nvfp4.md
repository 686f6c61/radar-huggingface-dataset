# HDiffusion/WeGen2-NVFP4

## Resumen

WeGen2-NVFP4 es una conversion cuantizada del modelo WeGen2 de GrayShine, un modelo de generacion y edicion de imagenes en espacio de pixeles con arquitectura de mezcla de expertos (MoE). La conversion, realizada por HDiffusion, reduce los 49 shards BF16 originales (123 GB) a un unico archivo safetensors de 39,6 GB, cuantizando unicamente los expertos enrutados a NVFP4 mientras mantiene el resto de componentes en BF16.

El modelo original esta desarrollado por WeChat Vision (Tencent) en colaboracion con SJTU y MMLab @ SIAT, segun el paper arXiv:2612.01618. Se trata de un modelo text-to-image e image-editing que opera directamente en espacio de pixeles, sin VAE intermedio, lo que lo diferencia de los modelos latentes convencionales.

La relevancia de esta conversion es practica: facilita el despliegue del modelo en hardware mas modesto al reducir el peso a menos de un tercio del original. No obstante, el propio autor advierte que la conversion es considerablemente lossy y que solo es compatible con un backend especifico (comfyui-backend-but-rust), lo que limita seriamente su uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) en espacio de pixeles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados); BF16 (resto de componentes) |
| Idiomas soportados | no disponible |
| Licencia | other (unspecified-upstream; el repositorio original no declara licencia) |
| Formato de pesos | safetensors (un unico archivo) |

## Arquitectura y entrenamiento

WeGen2 emplea una arquitectura de mezcla de expertos (MoE) operando en espacio de pixeles, con modulos de patchify y unpatchify basados en convoluciones para convertir entre imagenes y tokens de pixel. El modelo incluye un language model con capas que contienen expertos enrutados (`mlp_und` y `mlp_gen`), expertos compartidos, routers, proyecciones de atencion (AttnRes), embeddings, `lm_head` y un embedder temporal. La generacion y edicion de imagen se realiza sin VAE, directamente sobre pixeles.

En esta conversion NVFP4, unicamente los tensores de expertos enrutados (`language_model.model.layers.N.mlp_{und,gen}.experts.{gate_up_proj,down_proj}`) se cuantizan a NVFP4: cada experto tiene su propia escala, con valores E2M1 empaquetados en U8, escala F8_E4M3 por bloque de 16 columnas y una escala F32 por experto. El resto de componentes permanece en BF16 con los nombres originales. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en espacio de pixeles.
- Edicion de imagenes (image-editing), segun los tags del modelo.
- Arquitectura MoE con expertos especializados para generacion y comprension (`mlp_gen` y `mlp_und`).
- Procesamiento de imagen mediante patchify/unpatchify convolucional integrado en el mismo archivo de pesos.
- Tokenizer de texto incluido en el archivo safetensors.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de imagenes en pipelines creativos: el modelo puede producir imagenes directamente desde prompts de texto, sin necesidad de VAE, lo que simplifica el pipeline de inferencia al eliminar un componente intermedio.
- Edicion de imagenes asistida: gracias a su capacidad de image-editing, puede emplearse para modificar imagenes existentes mediante instrucciones, util en flujos de retoque o variaciones de diseno.
- Prototipado en entornos con VRAM limitada: la reduccion de 123 GB a 39,6 GB permite probar el modelo en hardware que no soportaria los pesos BF16 originales, aunque con perdida de calidad.
- Investigacion sobre cuantizacion NVFP4: sirve como caso de estudio de cuantizacion de expertos MoE a 4 bits en modelos de difusion/generacion de imagen en espacio de pixeles.
- Experimentacion con backends alternativos: integrable en comfyui-backend-but-rust para flujos de ComfyUI basados en Rust.
- Evaluacion comparativa de calidad NVFP4 frente a BF16: permite medir el impacto de la cuantizacion de expertos en la fidelidad de generacion de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo pesa 39,6 GB, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos en GPU (mas overhead de activaciones).
- GPU recomendadas: no disponible; por tamano, previsiblemente GPUs de 48 GB o mas (A100 80 GB, H100) para carga completa en BF16/NVFP4 sin offloading.
- Cabe en consumer GPU: improbable en GPUs de 24 GB o menos sin offloading o fragmentacion; no confirmado en la informacion.
- Opciones de despliegue: exclusivamente `comfyui-backend-but-rust` segun el autor; otros backends (vLLM, llama.cpp, Ollama, TGI) no estan soportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeGen2-NVFP4 | no disponible | no disponible | safetensors NVFP4/BF16 (39,6 GB) | other (unspecified-upstream) | Hugging Face |
| WeGen2 (original) | no disponible | no disponible | 49 shards BF16 (123 GB) | sin licencia declarada | Hugging Face (GrayShine/WeGen2) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La conversion es "bastante lossy" segun el propio autor; una cuantizacion FP8 probablemente daria mejor calidad.
- Solo es compatible con `comfyui-backend-but-rust`; es poco probable que otros backends la soporten.
- El repositorio original no declara licencia para los pesos de WeGen2; debe consultarse con los autores antes de cualquier uso que requiera licencia. Uso comercial no garantizado.
- El modelo base tiene un tamano muy elevado (123 GB en BF16), lo que limita su despliegue en hardware convencional.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma.
- No se han publicado benchmarks que permitan evaluar la perdida de calidad respecto al modelo original.
- Idiomas soportados no especificados.

## Enlaces

- Hugging Face (conversion NVFP4): https://huggingface.co/HDiffusion/WeGen2-NVFP4
- Modelo base: https://huggingface.co/GrayShine/WeGen2
- Paper: https://arxiv.org/abs/2612.01618
- Backend compatible: https://github.com/BetaDoggo/comfyui-backend-but-rust
