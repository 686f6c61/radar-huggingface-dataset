# hide1/moss_sft_Luc.safetensors

## Resumen

MOSS-LUC v3/v4 es un checkpoint de generación de imágenes de texto (text-to-image) orientado a estilo anime, publicado por el usuario hide1 en Hugging Face. Se trata de un merge de checkpoints derivados de MOSS-Image SFT, el modelo base desarrollado por OpenMOSS, combinado con ajustes mediante LoRA (Anime LoRA y Uncensored LoRA de axiomofmind). El modelo resuelve la generación de ilustraciones anime con mayor consistencia y contraste ajustado respecto a versiones anteriores, y está pensado para su uso en ComfyUI dentro de flujos de trabajo MOSS-Image.

La relevancia de esta ficha radica en que se distribuye en cuantizaciones FP8 E4M3 (con 160 pesos del transformer en FP8 y el resto en BF16) e INT8 ConvRot, lo que reduce los requisitos de memoria frente al modelo base. El repositorio ocupa 42,8 GB e incluye los archivos `moss_sft_Luc_v3-fp8.safetensors` y `moss_luc_v3-int8_covrot.safetensors`. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para text-to-image (MOSS-Image, familia basada en transformer de difusion); detalles internos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | FP8 E4M3 (mixta: 160 pesos del transformer en FP8, resto en BF16), INT8 ConvRot |
| Idiomas soportados | No disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un checkpoint de difusion para generacion de imagenes a partir de texto, derivado de OpenMOSS-Team/MOSS-Image-SFT mediante merge de checkpoints y ajustes con LoRA. La model card indica que MOSS-LUC v3 ajusta el contraste y busca resultados mas consistentes con schedulers estandar, ademas de dar a los personajes un aspecto ligeramente mas "cute" que la version anterior. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO, ya que no aplica a un modelo de difusion en el sentido habitual.

La innovacion tecnica destacable es la cuantizacion mixta FP8 E4M3: se almacenan 160 pesos del transformer en FP8 y el resto en BF16, lo que reduce el tamano del archivo manteniendo parte de los pesos en precision completa. Tambien se ofrece una variante INT8 ConvRot. El modelo requiere cargar por separado el text encoder Qwen3.5 9B compatible con MOSS y el VAE, y se integra en ComfyUI mediante el nodo Load Diffusion Model dentro de un workflow MOSS-Image. Se recomienda el uso de un LoRA de aceleracion DMD para configuraciones de 8-10 pasos.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con enfasis en estilo anime.
- Ajuste de contraste y consistencia con schedulers estandar (DPM++ SDE, DPM++ 2M SDE, Beta, MOSS Shift Scheduler).
- Generacion acelerada en 8-10 pasos mediante LoRA DMD opcional (fuerza 0.7-0.8).
- Soporte de prompts positivos y negativos con vocabulario tipico de modelos anime (masterpiece, best quality, etc.).
- Integracion con ComfyUI y con Forge Neo mediante schedulers especificos (MOSS Shift Scheduler).
- Variantes cuantizadas FP8 E4M3 e INT8 ConvRot para reducir requisitos de memoria.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio o video.

## Casos de uso

- Generacion de ilustraciones anime en produccion: el modelo puede producir imagenes de personajes con prompts de estilo consistente usando los ajustes recomendados (DPM++ SDE, 8-10 pasos con DMD LoRA, CFG 2-5), adecuado para pipelines de contenido visual.
- Creacion de assets para videojuegos o proyectos indie: la cuantizacion FP8 permite ejecutar el modelo en GPUs con menos VRAM que el modelo base, facilitando su uso en estaciones de trabajo de desarrollo.
- Flujos de trabajo en ComfyUI: al integrarse como nodo Load Diffusion Model, se puede encadenar con el text encoder Qwen3.5 9B y el VAE para construir pipelines reproducibles de generacion por lotes.
- Prototipado rapido de conceptos visuales: los 8-10 pasos con DMD LoRA reducen el tiempo de iteracion, util para explorar variaciones de composicion e iluminacion.
- Generacion de contenido con estilos personalizados: el merge con LoRA de anime y uncensored permite ajustar la estetica de salida sin reentrenar el modelo base.
- Experimentacion en investigacion de difusion: las variantes cuantizadas FP8 e INT8 permiten estudiar el impacto de la cuantizacion en la calidad de generacion dentro de entornos con recursos limitados.
- Catalogos de personajes y estilos: la model card enlaza un catalogo de personajes y estilos de MOSS-Image que puede usarse como referencia para prompts consistentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 42,8 GB en total, pero el archivo FP8 E4M3 y el INT8 ConvRot reducen el peso respecto al modelo base; se requiere cargar ademas el text encoder Qwen3.5 9B y el VAE por separado.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del checkpoint y la necesidad de cargar un text encoder de 9B, se espera que requiera GPUs de gama alta (A100, H100) o GPUs consumer de gran VRAM, aunque no se confirma en la model card.
- Compatibilidad con GPU consumer: no confirmada; la cuantizacion FP8/INT8 sugiere que se busca ampliar la compatibilidad, pero no hay datos concretos.
- Opciones de despliegue: ComfyUI (Load Diffusion Model), Forge Neo con MOSS Scheduler. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un modelo de difusion).
- Latencia y throughput: no disponibles. La model card sugiere 8-10 pasos con DMD LoRA para acelerar la generacion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-LUC v3/v4 (este) | Text-to-image (difusion) | No disponible | No aplica | Apache 2.0 | Hugging Face, Civitai |
| OpenMOSS-Team/MOSS-Image-SFT | Text-to-image (difusion) | No disponible | No aplica | Apache 2.0 | Hugging Face |
| Modelos anime basados en SDXL | Text-to-image (difusion) | No disponible | No aplica | Variable | Hugging Face, Civitai |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a la relacion de derivacion: MOSS-LUC v3/v4 es un merge de MOSS-Image-SFT con LoRA de anime y uncensored, por lo que comparte arquitectura y licencia con el modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo ajustado con LoRA de anime y uncensored, puede producir contenido no apto para todos los publicos.
- Riesgo de alucinacion: no aplica en el sentido de texto; en generacion de imagenes puede producir artefactos anatomicos (manos, pies) que la propia model card incluye en el prompt negativo.
- Limitaciones de contexto o idioma: los prompts de ejemplo estan en ingles; no se documenta soporte multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo incorpora LoRA de terceros (axiomofmind) y se distribuye con contenido uncensored; conviene revisar las condiciones de los LoRA originales antes de uso comercial.
- Caveats para produccion: el modelo requiere cargar por separado el text encoder Qwen3.5 9B y el VAE, lo que anade complejidad al despliegue. La cuantizacion FP8 E4M3 es mixta (solo 160 pesos en FP8), por lo que el ahorro de memoria es parcial. No hay benchmarks publicados que avalen la calidad frente al modelo base. El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hide1/moss_sft_Luc.safetensors
- Modelo base MOSS-Image SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Licencia Apache 2.0 del modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT/blob/main/LICENSE
- Archivo FP8 E4M3: https://huggingface.co/hide1/moss_sft_Luc.safetensors/blob/main/moss_sft_Luc_v3-fp8.safetensors
- Archivo INT8 ConvRot: https://huggingface.co/hide1/moss_sft_Luc.safetensors/blob/main/moss_luc_v3-int8_covrot.safetensors
- Civitai: https://civitai.red/models/3027480/mossluc-moss-image-checkpoint
- Archivos y workflows de ComfyUI: https://huggingface.co/Comfy-Org/MOSS-Image
- MOSS Shift Scheduler para ComfyUI: https://github.com/ukr8b3g-cmyk/ComfyUI-MOSS-Shift-Scheduler
- MOSS Scheduler para Forge Neo: https://github.com/ukr8b3g-cmyk/sd-webui-forge-neo-moss-scheduler
- LoRA DMD de 8 pasos: https://huggingface.co/lodestones/MOSS-Image-SFT-8-steps-dmd/blob/main/lora_latest.safetensors
- Catalogo de personajes y estilos: https://huggingface.co/spaces/hide1/MOSS-Image-Character-Catalog
- Anime LoRA de axiomofmind: https://huggingface.co/axiomofmind/Moss-image-anime-lora
- Uncensored LoRA de axiomofmind: https://huggingface.co/axiomofmind/Moss-image-nsfw-uncensored-lora
