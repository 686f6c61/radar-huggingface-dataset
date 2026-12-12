# leisurelarry00/Chroma

## Resumen

Chroma es un modelo de generacion de imagenes texto-a-imagen de 8.9B parametros desarrollado por leisurelarry00 (lodestone-rock) a partir de FLUX.1-schnell. Se distribuye bajo licencia Apache 2.0, lo que permite uso, modificacion y redistribucion sin las restricciones de las licencias de FLUX original. El modelo se presenta como una alternativa de codigo abierto y sin censura, orientada a la comunidad, que reintroduce conceptos anatomicos eliminados en el modelo base.

La arquitectura deriva de FLUX.1-schnell (MMDiT) pero fue podada de 12B a 8.9B parametros mediante la eliminacion de la capa de modulacion AdaLN, que en FLUX ocupaba 3.3B parametros para codificar basicamente un unico valor de timestep y los vectores pooled de CLIP. Esa capa se sustituyo por una FFN de 250M parametros. El entrenamiento se realiza sobre un dataset de 5M muestras curado a partir de 20M, con contenido de anime, furry, arte y fotografia.

En el momento de publicacion de esta ficha, el repositorio esta marcado como obsoleto por el propio autor, que recomienda usar Chroma1-HD, Chroma1-Base o Chroma1-Flash. El modelo se encontraba en entrenamiento activo y el repo ocupa 1291.7 GB, lo que refleja la acumulacion de checkpoints intermedios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MMDiT (derivada de FLUX.1-schnell), con poda de AdaLN |
| Parametros totales | 8.9B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; usa T5-XXL como encoder de texto) |
| Tipos de cuantizacion | FP8 scaled (Clybius/Chroma-fp8-scaled), GGUF (silveroxides/Chroma-GGUF) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pytorch/diffusers) |

## Arquitectura y entrenamiento

Chroma parte de FLUX.1-schnell y aplica una poda arquitectonica significativa: elimina la capa de modulacion AdaLN, que en FLUX consume 3.3B parametros para codificar el timestep de denoising y los vectores pooled de CLIP. El autor comprobo que al poner a cero esos vectores pooled la salida apenas cambiaba, por lo que sustituyo la capa por una FFN de 250M parametros, reduciendo el total a 8.9B. Ademas introduce MMDiT masking sobre los tokens de padding del encoder T5, lo que segun el autor mejora la fidelidad y la estabilidad del entrenamiento. La model card menciona tambien modificaciones en distribuciones de timesteps y minibatch optimal transport, marcadas como trabajo en curso.

El entrenamiento usa un dataset de 5M muestras curado a partir de 20M, con mezcla de anime, furry, arte y fotografia. El autor declara mas de 6000 horas de H100 consumidas en el preentrenamiento y que el modelo seguia entrenandose en el momento de la publicacion. Se mencionan tecnicas como T5 QAT training, prior preserving distribution training y scramming, todas marcadas como WIP en la model card. No se detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de imagenes texto-a-imagen en ingles, con pipeline `text-to-image` en diffusers.
- Modelo sin censura: reintroduce conceptos anatomicos eliminados en FLUX.1-schnell.
- Estilos variados: anime, furry, arte y fotografia, segun la composicion del dataset.
- Compatible con ComfyUI mediante el nodo personalizado ComfyUI_FluxMod (o el flujo actualizado con checkpoint Chroma1-HD).
- Soporta cuantizacion FP8 y GGUF para reducir requisitos de VRAM.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo de difusion, no un LLM).
- Capacidad multilingue limitada al ingles (encoder T5-XXL).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Generacion de arte conceptual sin restricciones de contenido: el modelo permite explorar estilos y tematicas que FLUX.1-schnell filtra, util para estudios creativos que necesitan libertad expresiva dentro de un marco legal.
- Produccion de ilustracion anime y furry: el dataset de entrenamiento incluye explicitamente estos dominios, por lo que el modelo rinde mejor que FLUX base en esos estilos.
- Prototipado rapido en ComfyUI: al existir workflow y nodo personalizado, se puede integrar en pipelines de generacion por lotes para previsualizacion de assets.
- Investigacion sobre poda de modelos de difusion: el proceso 12B a 8.9B documentado en la model card sirve como caso de estudio reproducible para tecnicas de pruning en MMDiT.
- Fine-tuning comunitario: la licencia Apache 2.0 permite entrenar variantes (LoRA, DreamBooth) y redistribuirlas sin las restricciones de FLUX.
- Despliegue en hardware consumer: con cuantizacion GGUF o FP8 se puede ejecutar en GPUs de gama alta consumer, util para creadores individuales sin acceso a cluster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, HumanEval, MMLU ni equivalentes para generacion de imagen).

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por tamano (8.9B parametros) se estima en torno a 18-20 GB en FP16/BF16, aproximadamente 9-10 GB en FP8 y menos en cuantizaciones GGUF de 4-8 bits (estimacion, no dato oficial).
- GPU recomendadas: H100 o A100 para entrenamiento e inferencia sin cuantizar; RTX 4090 (24 GB) para FP16; RTX 3090 (24 GB) segun el autor, que entreno la poda en una sola 3090.
- Cabe en GPU consumer de gama alta (3090, 4090) con cuantizacion FP8 o GGUF.
- Opciones de despliegue: ComfyUI (flujo principal documentado), diffusers (marcado WIP en la model card), nodo ComfyUI_FluxMod, ComfyUI-GGUF para pesos cuantizados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / encoder | Licencia | Disponibilidad |
|---|---|---|---|---|
| Chroma (este) | 8.9B | T5-XXL, en | Apache 2.0 | HF (repo obsoleto) |
| FLUX.1-schnell | 12B | T5-XXL, en | Apache 2.0 | HF (BFL) |
| FLUX.1-dev | 12B | T5-XXL, en | no comercial | HF (BFL) |
| Chroma1-HD / Base / Flash | no disponible en la informacion | no disponible | no disponible | HF (repos sucesores) |

Chroma se diferencia de FLUX.1-schnell por su menor tamano (8.9B frente a 12B) y por el entrenamiento sin censura. Frente a FLUX.1-dev, la ventaja es la licencia Apache 2.0 que permite uso comercial. No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Repositorio marcado como obsoleto por el propio autor: recomienda migrar a Chroma1-HD, Chroma1-Base o Chroma1-Flash.
- Modelo en entrenamiento activo en el momento de la publicacion: los checkpoints pueden ser inestables o incompletos.
- Contenido sin censura: puede generar material explicito o no apto para todos los publicos (tag `not-for-all-audiences`); requiere moderacion en produccion.
- Solo soporta ingles como idioma de prompt.
- Riesgo de sesgos derivados del dataset de 5M muestras (anime, furry, arte, fotografia); no se documenta la composicion demografica.
- Riesgo de alucinacion visual y artefactos propios de modelos de difusion, especialmente en anatomia y texto en imagen.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir derechos de terceros si reproduce estilos o personajes protegidos.
- El repo ocupa 1291.7 GB por acumulacion de checkpoints; la descarga completa no es practica para la mayoria de usuarios.
- Las tecnicas T5 QAT, prior preserving distribution y scramming estan marcadas como WIP y sin documentacion completa.

## Enlaces

- Hugging Face (repo obsoleto): https://huggingface.co/leisurelarry00/Chroma
- Repo de desarrollo/debug: https://huggingface.co/lodestones/chroma-debug-development-only
- Logs de entrenamiento en vivo: https://training.lodestone-rock.com
- Codigo de entrenamiento: https://github.com/lodestone-rock/flow
- Galeria CivitAI: https://civitai.com/posts/13766416
- Modelo en CivitAI: https://civitai.com/models/1330309/chroma
- Cuantizacion FP8: https://huggingface.co/Clybius/Chroma-fp8-scaled
- Cuantizacion GGUF: https://huggingface.co/silveroxides/Chroma-GGUF
- Encoder T5-XXL fp16: https://huggingface.co/comfyanonymous/flux_text_encoders/resolve/main/t5xxl_fp16.safetensors
- Encoder T5-XXL fp8: https://huggingface.co/comfyanonymous/flux_text_encoders/resolve/main/t5xxl_fp8_e4m3fn.safetensors
- VAE FLUX: https://huggingface.co/lodestones/Chroma/resolve/main/ae.safetensors
- Workflow ComfyUI: https://huggingface.co/lodestones/Chroma/resolve/main/ComfyUI_Chroma1-HD_T2I-workflow.json
- Nodo ComfyUI_FluxMod: https://github.com/lodestone-rock/ComfyUI_FluxMod
- Discord del autor: https://discord.gg/SQVcWVbqKx
