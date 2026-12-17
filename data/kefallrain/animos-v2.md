# kefallrain/AniMos-v2

## Resumen

AniMos v2 es un modelo de generacion de imagenes texto-a-imagen especializado en ilustracion anime 2D, desarrollado por el usuario kefallrain como un ajuste fino (finetune) de parametros completos sobre MOSS-Image, un modelo de difusion basado en arquitectura DiT (Diffusion Transformer) de 5.080 millones de parametros. El modelo se distribuye en dos hitos denominados v2a y v2b, cada uno en dos precisiones (BF16 completo e INT8 ConvRot), y esta disenado para su uso directo en ComfyUI mediante nodos nativos sin necesidad de nodos personalizados.

El modelo parte de los checkpoints base OpenMOSS-Team/MOSS-Image-Base y KBlueLeaf/MOSS-Image-heal, y conserva las capacidades nativas de MOSS-Image para renderizado de texto en chino e ingles y composicion espacial multi-personaje, adaptandolas al estilo de ilustracion anime moderna. La relevancia actual del modelo radica en que ofrece una alternativa abierta (licencia Apache 2.0) y ligera (los archivos INT8 ocupan 5,41 GB y caben en GPUs de 16 GB) para generacion de anime de calidad con soporte de texto bilingue, algo poco comun en modelos de difusion orientados a anime.

La version INT8 ConvRot con atencion en BF16 esta pensada para tarjetas de 16 GB, mientras que la version BF16 completa (10,16 GB) esta orientada a GPUs de 24 GB o superiores, entrenamiento de LoRA y fusion de modelos. El repositorio completo ocupa 31,2 GB e incluye checkpoints, flujos de trabajo JSON de ComfyUI y muestras de ejemplo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), MOSS-Image |
| Parametros totales | 5,08 mil millones (5.08B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion texto-a-imagen) |
| Tipos de cuantizacion | BF16 completo; INT8 ConvRot con atencion en BF16 |
| Idiomas soportados | no disponibles (soporte nativo de renderizado de texto en chino e ingles segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

AniMos v2 es un ajuste fino de parametros completos sobre MOSS-Image, un modelo de difusion basado en Diffusion Transformer (DiT) de 5.080 millones de parametros. El pipeline de inferencia utiliza un codificador de texto (Qwen3.5 9B en BF16), un VAE (flux2-vae_small) y el UNET DiT, con un esquema de muestreo que emplea ModelSamplingAuraFlow con factor de desplazamiento (shift) de 5,0, SkipLayerGuidanceDiTSimple con 22 capas simples y finalizacion en 1,0, y un KSampler con muestreador euler, programador simple, 50 pasos y CFG de 3,0.

El entrenamiento se realizo en dos variantes con estrategias distintas. La variante v2a parte de MOSS-Image-Base y utiliza un entrenamiento progresivo en tres etapas de resolucion (512, 768 y 1024 pixeles) durante 2.200 pasos, produciendo lineart nitido, contraste de superficies brillantes y rotulacion bilingue solida en chino e ingles. La variante v2b parte de MOSS-Image-heal y emplea un entrenamiento en dos etapas con EMA (512 y 1024 pixeles) durante 3.800 pasos, ofreciendo mayor variedad compositiva e iluminacion atmosferica mas suave. No se dispone de datos sobre el numero total de tokens o imagenes de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO, que no aplican directamente a un modelo de difusion.

## Capacidades

- Generacion de imagenes texto-a-imagen especializada en ilustracion anime 2D.
- Renderizado nativo de texto en chino e ingles dentro de la imagen (rotulacion, carteles, senaletica).
- Composicion espacial multi-personaje.
- Estilos diferenciados segun la variante: v2a con lineart nitido y superficies brillantes; v2b con mayor variedad compositiva e iluminacion atmosferica suave.
- Funcionamiento directo con prompts cortos o vacios en v2a (negativo vacio o "nsfw").
- En v2b, mejora notable con prompts descriptivos y negativos breves para escenas completas.
- Compatibilidad con ComfyUI v0.42 o superior mediante nodos nativos (UNETLoader, ModelSamplingAuraFlow, SkipLayerGuidanceDiTSimple, KSampler, VAEDecodeTiled).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni modalidades de audio o vision, al ser un modelo de difusion para generacion de imagenes.

## Casos de uso

- Generacion de ilustraciones anime para proyectos personales o comerciales: el modelo produce imagenes de estilo anime 2D con lineart nitido (v2a) o iluminacion atmosferica (v2b), adecuado para portadas, fondos y arte conceptual.
- Creacion de escenas con texto integrado bilingue: gracias al renderizado nativo de chino e ingles, puede generar carteles, rotulacion o senaletica dentro de la ilustracion, util para material grafico con texto en ambos idiomas.
- Composicion de escenas multi-personaje: el modelo conserva la capacidad de MOSS-Image para organizar varios personajes en el espacio, util en ilustraciones de grupo o narrativa visual.
- Integracion en flujos de trabajo de ComfyUI: los archivos INT8 ConvRot (5,41 GB) se cargan en GPUs de 16 GB con el UNETLoader nativo, lo que permite desplegar el modelo en estaciones de trabajo consumer sin nodos de cuantizacion personalizados.
- Entrenamiento de LoRA y fusion de modelos: la version BF16 completa (10,16 GB) esta pensada para GPUs de 24 GB o superiores y sirve como base para ajustes finos adicionales o merging de checkpoints.
- Prototipado rapido de conceptos visuales: con prompts cortos y negativo vacio en v2a, se pueden generar bocetos y variaciones de forma agil para exploracion de ideas.
- Produccion de fondos y escenarios: las muestras publicadas (callejones lluviosos de Kioto, invernaderos victorianos, escaleras de santuario en otono, puestas de sol costeras) indican su idoneidad para escenarios atmosfericos detallados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los archivos INT8 ConvRot (5,41 GB) caben en GPUs de 16 GB; los archivos BF16 completos (10,16 GB) requieren GPUs de 24 GB o superiores.
- GPU recomendadas: tarjetas consumer de 16 GB (por ejemplo, RTX 4060 Ti 16 GB, RTX 4080, RTX 5070 Ti) para los checkpoints INT8; tarjetas de 24 GB o mas (RTX 3090, RTX 4090, A100, H100) para los checkpoints BF16 y para entrenamiento de LoRA o fusion.
- Cabe en GPU consumer: si, en tarjetas de 16 GB con los archivos INT8 ConvRot.
- Opciones de despliegue: ComfyUI v0.42 o superior con nodos nativos (UNETLoader, ModelSamplingAuraFlow, SkipLayerGuidanceDiTSimple, KSampler, VAEDecodeTiled); requiere el codificador de texto qwen3.5_9b_bf16.safetensors (CLIPLoader con type moss_image) y el VAE flux2-vae_small.safetensors (VAELoader).
- Latencia y throughput estimados: no disponibles. La configuracion recomendada es KSampler con muestreador euler, programador simple, 50 pasos y CFG 3,0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AniMos v2 | 5,08B (DiT) | no disponible | Anime 2D, texto CN/EN | Apache 2.0 | Hugging Face, Civitai |
| MOSS-Image-Base | 5,08B (DiT) | no disponible | Texto-a-imagen general | no disponible en la informacion | Hugging Face |
| MOSS-Image-heal | no disponible | no disponible | Texto-a-imagen general | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento de benchmarks ni de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a los modelos base declarados por el autor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo de difusion entrenado para anime, puede heredar sesgos estilisticos y de representacion del dataset de entrenamiento, no detallado.
- Riesgo de alucinacion: como modelo generativo de imagenes, puede producir artefactos visuales, anatomia incorrecta o texto ilegible, especialmente con prompts ambiguos o sin negativo adecuado.
- Limitaciones de contexto o idioma: el soporte de texto en imagen se limita a chino e ingles segun la model card; no se documenta soporte de otros idiomas. En v2b, los prompts muy cortos (una o dos palabras) requieren un negativo explicito para obtener fondos y acabado completos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar las condiciones de los modelos base (MOSS-Image-Base y MOSS-Image-heal) cuya licencia no se detalla en la informacion disponible.
- Caveats para produccion: el modelo requiere archivos complementarios (codificador de texto Qwen3.5 9B y VAE flux2-vae_small) que anaden requisitos de VRAM; el repositorio completo ocupa 31,2 GB; la configuracion de muestreo (50 pasos, CFG 3,0, shift 5,0) es sensible y debe respetarse para reproducir los resultados de las muestras; el modelo tiene 0 descargas y 3 likes en el momento de la consulta, por lo que su validacion comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/kefallrain/AniMos-v2
- Civitai: https://civitai.com/models/3072903
- Hito anterior (AniMos v1.0): https://huggingface.co/kefallrain/AniMos-v1.0
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo base: https://huggingface.co/KBlueLeaf/MOSS-Image-heal
