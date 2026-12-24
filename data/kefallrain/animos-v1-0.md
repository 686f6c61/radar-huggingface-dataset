# kefallrain/AniMos-v1.0

## Resumen

AniMos-v1.0 es un ajuste fino completo en precisión BF16 del modelo de generación de imágenes OpenMOSS-Team/MOSS-Image-Base, un transformer de difusión (DiT) de 5,08 mil millones de parámetros. Lo publica el usuario kefallrain en Hugging Face y está especializado en ilustración anime de estilo dibujado a mano, manteniendo la capacidad de generar escenarios fotográficos realistas. El modelo se entrenó durante 600 pasos sobre un conjunto de ilustraciones anime y fotografías reales.

Su relevancia radica en que ofrece generación nativa a resolución 2K (por ejemplo, 1408x2048 o 1536x2048) sin reescalado ni inpainting, y funciona en tarjetas gráficas de consumo de 16 GB mediante una versión LoRA (rango 128) pensada para el modelo base cuantizado en INT8, o como checkpoint completo independiente para carga directa en ComfyUI.

El repositorio ocupa 10,8 GB e incluye el checkpoint completo en BF16 (10,16 GB), la LoRA SVD de rango 128 (567,1 MiB) y un flujo de trabajo de ComfyUI con nodos nativos para generación 2K en 35 pasos. La licencia Apache-2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), ajuste fino completo de MOSS-Image-Base |
| Parametros totales | 5,08 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image) |
| Tipos de cuantizacion | BF16 (checkpoint completo), INT8 con rotacion de convolucion (modelo base compatible), LoRA en BF16 (rango 128) |
| Idiomas soportados | No disponible (prompts recomendados en inglés) |
| Licencia | Apache-2.0 (heredada de OpenMOSS-Team/MOSS-Image-Base) |
| Formato de pesos | Safetensors (checkpoint completo DiT BF16 y LoRA PEFT) |

## Arquitectura y entrenamiento

Se trata de un ajuste fino completo (full finetune) en BF16 sobre el DiT de 5,08 mil millones de parámetros OpenMOSS-Team/MOSS-Image-Base, entrenado durante 600 pasos. Los datos de entrenamiento combinan ilustraciones anime dibujadas por humanos y fotografías reales; no se detalla el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no disponible en la información proporcionada).

El modelo se distribuye en dos variantes: un checkpoint completo independiente (`animos_v1_s600.safetensors`, 10,16 GB) para cargar directamente en `UNETLoader`, y una LoRA PEFT de rango 128 (`animos_v1_s600_svd_r128.safetensors`, 567,1 MiB) recomendada para aplicar sobre el modelo base INT8 o BF16 con intensidad entre 1,05 y 1,15. El flujo de trabajo de ComfyUI emplea `ModelSamplingAuraFlow(shift=5.5)` y `SkipLayerGuidanceDiTSimple(single_layers="22")`, además de un esquema de muestreo en dos etapas (0-25 pasos con CFG 3.0 y 25-35 pasos con CFG 1.0) que reduce el coste de 100 a 60 NFEs. El codificador de texto es `qwen3.5_9b_w4a8_gptq.safetensors` (tipo `moss_image`) y el VAE es `flux2-vae_small.safetensors`, con decodificación por teselas (`VAEDecodeTiled`, tesela 512 y solapamiento 64).

## Capacidades

- Generación de imágenes text-to-image de temática anime e ilustración.
- Generación nativa a resolución 2K (1408x2048, 1536x2048, 2048x1344) sin reescalado ni inpainting.
- Capacidad de combinar sujetos anime 2D con entornos fotográficos realistas usando lenguaje de cámara y luz.
- Integración con ComfyUI mediante nodos nativos (requiere ComfyUI >= 0.42).
- Compatibilidad con el modelo base cuantizado INT8 (`moss_image_base_int8_convrot.safetensors`) para tarjetas de 16 GB.
- No dispone de soporte de tool calling, agentes, vision, audio ni modo de razonamiento, por ser un modelo exclusivamente de generación de imágenes.
- No requiere palabras de activación (trigger words): se recomiendan prompts en inglés en prosa natural estructurada en tres párrafos.

## Casos de uso

- Ilustración editorial y de portadas: el modelo genera composiciones anime verticales a resolución nativa 2K, adecuadas para portadas de libros, revistas o revistas digitales sin post-procesado de reescalado.
- Creación de arte conceptual para videojuegos: permite explorar personajes anime en entornos fotográficos realistas mediante prompts con lenguaje de cámara (35mm, 50mm, 85mm) y luz direccional.
- Generación de arte para fans y cómics independientes: con ajustes LoRA de 1,05 a 1,15 sobre el modelo base INT8, cualquier creador con una GPU de 16 GB puede producir ilustraciones de alta resolución localmente.
- Prototipado rápido en ComfyUI: el flujo de trabajo incluido de 35 pasos en dos etapas reduce el tiempo de generación a unos 108 s en una RTX 4060 Ti 16 GB, lo que permite iterar sobre composiciones de forma ágil en un entorno de diseño.
- Fondos de pantalla y arte decorativo: la generación nativa 2048x1344 facilita la producción directa de fondos panorámicos sin perder detalle en las zonas periféricas.
- Exploración estilística para estudios de ilustración: la ausencia de trigger words permite describir estilo de línea, color y sombras en el prompt y comparar variantes de un mismo personaje con semillas controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento documentados son los tiempos de inferencia en una RTX 4060 Ti de 16 GB: 179,5 s con muestreo estándar de 50 pasos a 1408x2048 (CFG 3.0, SLG bloque 22) y 108,1 s con el esquema de dos etapas (60 NFEs en total) usando la LoRA r128.

## Requisitos de hardware

- Checkpoint completo BF16 (10,16 GB): requiere aproximadamente 20 GB de VRAM si se carga junto con el codificador de texto y el VAE; en tarjetas de 16 GB se recomienda la variante LoRA sobre el modelo base INT8.
- Variante INT8 + LoRA r128: cabe en tarjetas de 16 GB, como la RTX 4060 Ti (configuración recomendada por el autor).
- GPU recomendadas: RTX 4060 Ti 16 GB (verificado por el autor), tarjetas de 24 GB (RTX 4090, RTX 3090) para amortiguar el checkpoint completo BF16; no se documentan requisitos para A100 o H100.
- Despliegue: ComfyUI con nodos nativos (versión >= 0.42), usando `UNETLoader` para el checkpoint completo y `LoraLoaderModelOnly` para la LoRA; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son motores orientados a LLM).
- Latencia verificada: 108,1 s a 1408x2048 en RTX 4060 Ti 16 GB con el muestreo en dos etapas y decodificación teselada; no se disponen datos de throughput en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion nativa | Licencia | Disponibilidad |
|---|---|---|---|---|
| AniMos-v1.0 | 5,08 mil millones (DiT BF16) | 2K (hasta 2048x1344) | Apache-2.0 | Hugging Face y Civitai |
| OpenMOSS-Team/MOSS-Image-Base | 5,08 mil millones (DiT) | No especificado en la información | Apache-2.0 (según el autor) | Hugging Face |
| FLUX.1-dev | No disponible en la información | No disponible | No disponible | No disponible |

No se dispone de comparativas cuantitativas con otros modelos de generación de imágenes anime en la información proporcionada.

## Limitaciones y advertencias

- El modelo base deriva hacia la fotografía si no se especifica un estilo de ilustración anime en el prompt; se recomienda describir explícitamente el estilo de línea y color.
- Los prompts recomendados están en inglés; el rendimiento en otros idiomas no está documentado.
- No se detalla la composición del dataset de entrenamiento, por lo que no pueden evaluarse sesgos de los datos de origen.
- Riesgo de alucinación de geometría en manos y rostros similar al de modelos de difusión: el autor recomienda especificar la posición de ambas manos en el prompt.
- El modelo requiere ajustes específicos de muestreo (ModelSamplingAuraFlow shift 5.5, SLG bloque 22, decodificación teselada) para obtener resultados correctos; sin ellos el rendimiento puede degradarse.
- Se recomienda escribir `No visible text.` al final del prompt para evitar artefactos de texto.
- La licencia Apache-2.0 es permisiva, pero se hereda del modelo base y debe verificarse en el repositorio original.
- El autor indica que existe una versión v2 más reciente, por lo que v1.0 puede considerarse una versión anterior en mantenimiento.
- El repositorio registra 0 descargas en el momento de la redacción, por lo que la validación comunitaria es todavía muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/kefallrain/AniMos-v1.0
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Civitai (checkpoint completo BF16): https://civitai.com/models/3072903
- Civitai (LoRA SVD r128 y galería): https://civitai.com/models/3072242
- Versión v2: https://huggingface.co/kefallrain/AniMos-v2
