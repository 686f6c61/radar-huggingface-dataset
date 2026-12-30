# beycanai/qwen-image-2512-realism

## Resumen

Qwen-Image-2512 Realism es un checkpoint fusionado de un solo archivo del modelo de difusion DiT Qwen-Image-2512 (desarrollado originalmente por Alibaba Qwen), publicado por el usuario beycanai. Se trata de la version base con dos LoRA de fotorrealismo (SamsungCam UltraReal al 0.75 y NiceGirls UltraReal al 0.50) ya integradas en los pesos, de modo que no hace falta cargar LoRA por separado en la inferencia. El checkpoint contiene 20.430 millones de parametros y se distribuye en dos variantes: BF16 (~38 GiB) e INT8 ConvRot (~19,1 GiB), ambas orientadas a ComfyUI.

El modelo resuelve el problema operativo de despliegue: en lugar de arrastrar tres archivos (base, LoRA A, LoRA B) y recordar los pesos de mezcla, basta con descargar un unico safetensors. Es relevante para pipelines de generacion de imagen en produccion que necesitan replicar un aspecto fotografico concreto de forma determinista, ya que la receta de mezcla queda embebida en los metadatos del archivo y es auditable. El modelo trabaja con prompts en ingles y su uso principal es text-to-image.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de Qwen-Image-2512, 60 bloques transformer |
| Parametros totales | 20,43 B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y INT8 ConvRot (group size 256, int8 tensorwise con weight_scale F32 por fila) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusion-single-file, compatible con ComfyUI UNETLoader) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen-Image-2512, un modelo de difusion de tipo DiT con 60 bloques (`transformer_blocks.0` a `59`) y 20,43 B de parametros. Esta variante no ha sido reentrenada desde cero: es el resultado de una fusion (merge) de LoRA en ComfyUI mediante el grafo `UNETLoader → LoraLoaderModelOnly → LoraLoaderModelOnly → ModelSave`. Sobre el checkpoint base `qwen_image_2512_bf16.safetensors` se aplican SamsungCam UltraReal con fuerza 0.75 y NiceGirls UltraReal con fuerza 0.50. El grafo completo de mezcla esta embebido en la cabecera del safetensors (`__metadata__.prompt` y `__metadata__.workflow`), por lo que la receta se puede verificar directamente desde el archivo.

La variante INT8 ConvRot aplica cuantizacion int8 tensorwise con rotacion ConvRot (Hadamard por bloques, grupo de 256) a 840 tensores, que cubren todas las lineas de `transformer_blocks.0-59`: `attn.to_q/k/v`, `attn.add_q/k/v_proj`, `attn.to_out.0`, `attn.to_add_out`, `img_mod.1`, `txt_mod.1` y los MLP `img_mlp`/`txt_mlp`. Los 1093 tensores restantes (`img_in`, `txt_in`, `proj_out`, `norm_out.linear`, embeddings temporales, sesgos y normas) permanecen en BF16 sin cambios. La regla de escalas se recupero del checkpoint de referencia de supermind y reproduce su archivo con 1.185 de 20.384.317.440 valores int8 diferentes (5,8 × 10⁻⁸), todos ±1. No se informa del numero de tokens ni de la composicion del dataset de entrenamiento de la base.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con enfasis en fotorrealismo.
- Aspecto fotografico de camara de movil (SamsungCam UltraReal) y retrato/rostro naturalista (NiceGirls UltraReal) ya integrados en los pesos.
- Carga directa como modelo de difusion estandar en ComfyUI sin nodos LoRA.
- Verificacion de la receta de mezcla leyendo la cabecera del safetensors.
- Compatibilidad con trainers que esperan claves sin prefijo (`img_in.weight`, `transformer_blocks.0.…`), como ostris/ai-toolkit.
- No dispone de capacidades de texto generativo, vision, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Generacion de retratos fotorrealistas en produccion: el checkpoint aplica directamente los dos LoRA de realismo, de modo que un pipeline que necesite un estilo fotografico concreto solo carga un archivo y obtiene resultados reproducibles sin gestionar pesos de LoRA.
- Banco de pruebas de entrenamiento (fine-tuning): al ser un unico archivo con claves sin prefijo y metadatos de receta, simplifica la preparacion de entornos de entrenamiento frente a la combinacion base mas dos LoRA.
- Prototipado rapido en ComfyUI: el nodo UNETLoader carga tanto la variante BF16 como la INT8 ConvRot, permitiendo alternar calidad y consume de memoria sin cambiar el grafo.
- Despliegue en maquinas con VRAM limitada: la variante INT8 ConvRot (~19,1 GiB) reduce a la mitad el peso en disco y memoria respecto a BF16 (~38 GiB), adecuada para estaciones con 24 GB de VRAM.
- Auditoria de modelos: la cabecera del safetensors permite comprobar exactamente que LoRA, con que fuerza y desde que fuentes se construyo el checkpoint, util en revisiones de cumplimiento.
- Generacion de material visual para aplicaciones en ingles: al usar prompts en ingles y soportar solo en, encaja en flujos con prompts preexistentes en ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~38 GiB en BF16; ~19,1 GiB en INT8 ConvRot (requiere ComfyUI con soporte de comfy-kitchen INT8 ConvRot).
- GPU recomendadas: A100 80 GB o H100 para la variante BF16; A6000/L40S de 48 GB o A100 40 GB en el limite para BF16; GPU de 24 GB (RTX 4090) solo para la variante INT8 ConvRot.
- Cabe en GPU de consumo: la variante INT8 ConvRot es apta para RTX 4090 de 24 GB; la BF16 no cabe en una consumer GPU de 24 GB.
- Opciones de despliegue: ComfyUI (nodo Load Diffusion Model / UNETLoader), con `weight_dtype` por defecto; la variante INT8 necesita comfy-kitchen 0.2.35 o superior.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| beycanai/qwen-image-2512-realism (este) | 20,43 B | BF16 / INT8 ConvRot | Apache 2.0 | Base + 2 LoRA de realismo integrados |
| Qwen/Qwen-Image-2512 | 20,43 B | BF16 | Apache 2.0 | Base sin LoRA de realismo |
| supermind/int8_convrot_models (qwen_image_2512_int8_convrot) | 20,43 B | INT8 ConvRot | no disponible | Conversion INT8 de la base, sin LoRA |
| Comfy-Org/Qwen-Image_ComfyUI (qwen_image_2512_bf16) | 20,43 B | BF16 | Apache 2.0 | Build de la base para ComfyUI |

## Limitaciones y advertencias

- Solo entiende prompts en ingles; no hay soporte declarado de otros idiomas.
- Los LoRA integrados estan orientados a retrato y estetica fotografica concreta (SamsungCam UltraReal, NiceGirls UltraReal), lo que puede sesgar los resultados hacia esos dominios y reducir la diversidad de estilos.
- Al ser un merge de LoRA sobre la base, no se documenta ninguna evaluacion cuantitativa de la calidad resultante ni de posibles degradaciones.
- La variante INT8 ConvRot depende de una version concreta de comfy-kitchen (0.2.35); versiones anteriores de ComfyUI no la cargaran correctamente.
- Licencia Apache 2.0 permite uso comercial, pero las fuentes de los LoRA originales (Civitai) pueden tener condiciones propias que conviene revisar antes de produccion.
- Riesgo de alucinacion visual (artefactos, anatomia incorrecta): propio de los modelos de difusion y no cuantificado en la informacion disponible.
- El repositorio ocupa 61,4 GB, lo que exige espacio en disco y ancho de banda considerables para la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beycanai/qwen-image-2512-realism
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2512
- LoRA SamsungCam UltraReal: https://civitai.com/models/1551668/samsungcam-ultrareal?modelVersionId=2792925
- LoRA NiceGirls UltraReal: https://civitai.com/models/1862761/nicegirls-ultrareal?modelVersionId=2792919
- Referencia de cuantizacion INT8 ConvRot: https://huggingface.co/supermind/int8_convrot_models
- Builds de Comfy-Org para Qwen-Image: https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI
- Builds de Comfy-Org para Qwen-Image-Edit: https://huggingface.co/Comfy-Org/Qwen-Image-Edit_ComfyUI
