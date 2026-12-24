# kefallrain/AniMos-v2

## Resumen

AniMos v2 es un modelo de difusion de imagenes (text-to-image) especializado en ilustracion anime 2D, desarrollado por el usuario kefallrain sobre MOSS-Image. Se trata de un fine-tuning de parametros completos de dos checkpoints base distintos: MOSS-Image-Base (variante v2a) y MOSS-Image-heal (variante v2b), ambos construidos sobre un backbone DiT (Diffusion Transformer) de 5,08B parametros. El modelo mantiene las capacidades nativas de MOSS-Image, en particular la renderizacion de texto en chino e ingles dentro de la imagen y la composicion espacial de multiples personajes.

El lanzamiento es relevante porque ofrece una alternativa abierta (licencia Apache 2.0) a modelos anime cerrados como Illustrious o Pony, con un motivo de uso claro: checkpoints listos para ComfyUI sin nodos personalizados, en versiones BF16 (10,16 GB) e INT8 ConvRot (5,41 GB) que caben en tarjetas de 16 GB. El pipeline recomendado es `UNETLoader` seguido de `ModelSamplingAuraFlow`, `SkipLayerGuidanceDiTSimple` y `KSampler`, sin dependencias externas.

La diferencia entre v2a y v2b es de comportamiento: v2a responde bien a prompts cortos con negativo vacio y produce lineas nitidas; v2b requiere prompts descriptivos y se comporta mejor con fondos y composiciones mas variadas cuando se anade un negativo conciso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT), backbone MOSS-Image |
| Parametros totales | 5,08B (segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | BF16 completo (10,16 GB), INT8 ConvRot con atencion BF16 (5,41 GB) |
| Idiomas soportados | Chino e ingles para renderizado de texto en imagen (no se especifica lista de idiomas de prompts) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Variantes | v2a (MOSS-Image-Base) y v2b (MOSS-Image-heal), ambas con EMA en v2b |
| Pipeline | text-to-image |
| Tamano del repositorio | 31,2 GB |

## Arquitectura y entrenamiento

El modelo emplea un backbone de difusion tipo DiT con 5,08B parametros, el mismo de MOSS-Image. El fine-tuning es de parametros completos (full-parameter) sobre los checkpoints preentrenados, no un LoRA ni un adaptador. La model card indica que la variante v2a parte de `OpenMOSS-Team/MOSS-Image-Base` y la v2b de `KBlueLeaf/MOSS-Image-heal`, lo que explica su distinta respuesta a prompts y negativos.

No se detallan en la informacion disponible el numero de pasos de entrenamiento, la composicion del dataset ni la existencia de etapas de RLHF o DPO (no aplicables en un modelo de difusion, pero no confirmados). La pipeline de inferencia documentada por el autor es `UNETLoader` con `ModelSamplingAuraFlow (shift=5.0)`, `SkipLayerGuidanceDiTSimple (single_layers=22, end=1.0)`, `KSampler (euler / simple, 50 steps, CFG 3.0)` y `VAEDecodeTiled`. La cuantizacion INT8 ConvRot se describe como cercana al BF16 en calidad, lo cual es una innovacion practica relevante para desplegar en GPUs de 16 GB.

## Capacidades

- Generacion de ilustracion anime 2D en formato text-to-image.
- Renderizado de texto en chino e ingles dentro de la imagen (heredado de MOSS-Image).
- Composicion espacial de multiples personajes.
- Prompt corto funcional en v2a con negativo vacio; prompt descriptivo con negativo recomendado en v2b.
- Integracion directa en ComfyUI >= 0.42 sin nodos personalizados.
- Compatibilidad con entrenamiento LoRA y merging a partir de los pesos BF16.
- No contempla control por imagen (img2img, ControlNet) de forma nativa en la informacion disponible.
- No dispone de modo thinking, vision de entrada ni audio.

## Casos de uso

- Creacion de ilustraciones editoriales anime para portadas de libros o revistas: la composicion multi-personaje y la nitidez de lineas de v2a encajan con encargos que requieren un aspecto 2D limpio y consistente.
- Generacion de carteles y senalizacion con texto legible: la capacidad nativa de renderizar chino e ingles permite producir posters con titulos integrados sin postprocesado tipografico.
- Assets para juegos indie o visual novels: banners, retratos y fondos en estilo anime a partir de prompts cortos en v2a, con salida en safetensors lista para importar en pipelines de arte.
- Prototipado rapido de concept art para animacion: la variante v2b, con prompts descriptivos, ofrece fondos y composiciones mas variadas utiles para iterar ideas de escenas.
- Flujos de trabajo en ComfyUI para estudios pequenos: la instalacion sin nodos personalizados reduce la friccion de despliegue, y el checkpoint INT8 cabe en GPUs de 16 GB.
- Entrenamiento de LoRA de estilo o personaje: los pesos BF16 completos (10,16 GB) permiten fine-tuning adicional y merging con otros checkpoints sin perdida por cuantizacion.
- Retoque y generacion de escenas con texto en mercados chinos o angloparlantes: carteles, webs de producto o ilustraciones con rotulos integrados que aprovechan la herencia de MOSS-Image.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de FID, CLIP score, evaluaciones de adherencia al prompt ni comparativas numericas sobre AnimeBench u otros conjuntos en la model card. Los tiempos de muestreo se describen cualitativamente (50 pasos, CFG 3.0, sampler euler) pero sin mediciones de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,4 GB para el checkpoint INT8 ConvRot y 10,2 GB para el BF16, segun el tamano de pesos declarado. El autor indica que la variante INT8 cabe en GPUs de 16 GB, y la BF16 esta orientada a 24 GB o mas.
- GPU recomendadas: RTX 4090 (24 GB) o superior para BF16; RTX 4080, RTX 4060 Ti 16 GB o A4000 para INT8. Profesionales como A100 o H100 son sobredimensionadas para este tamano, aunque tambien validas.
- Caba en GPU de consumo: si, en tarjetas de 16 GB con el checkpoint INT8 y el text encoder cuantizado `qwen3.5_9b_w4a8_gptq.safetensors`.
- Opciones de despliegue: ComfyUI >= 0.42 (ruta recomendada, con nodos nativos), y cualquier runtime compatible con safetensors DiT (por ejemplo, pipelines Python propios basados en diffusers). No se documenta soporte para llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput estimados: no disponibles. La configuracion recomendada usa 50 pasos con sampler euler y CFG 3.0, lo que suele implicar tiempos mas altos que samplers acelerados como DPM++ o schedulers con menos pasos, pero no hay mediciones.
- Otros requisitos: el text encoder `qwen3.5_9b_bf16.safetensors` (o `qwen3.5_9b_w4a8_gptq.safetensors` para 16 GB) y el VAE `flux2-vae_small.safetensors` deben cargarse por separado desde `Comfy-Org/MOSS-Image`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/pipeline | Licencia | Notas |
|---|---|---|---|---|
| AniMos v2 (este) | 5,08B DiT | text-to-image, ComfyUI nativo | Apache 2.0 | Especializado anime, texto chino/ingles, INT8 para 16 GB |
| MOSS-Image-Base | 5,08B DiT | text-to-image | no disponible | Base del que deriva v2a; sin especializacion anime |
| MOSS-Image-heal | no disponible | text-to-image | no disponible | Base de v2b; orientado a prompts descriptivos |
| Alternativas anime como Illustrious/Pony | no disponible | SDXL-based, ComfyUI | no disponible | No hay datos comparativos en la informacion proporcionada |

No hay datos de benchmarks que permitan una comparativa cuantitativa. A nivel funcional, la principal ventaja declarada frente a modelos anime de la familia SDXL es el soporte nativo de texto en chino e ingles y la composicion espacial multi-personaje; las debilidades frente a ellos no estan documentadas.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo de difusion, puede generar artefactos, manos deformes y texto ilegible, especialmente con prompts ambiguos o en v2b sin negativo.
- Sesgos conocidos: el estilo entrenado prioriza ilustracion anime 2D; personas realistas, estilos fotograficos y otros generos no estan cubiertos y el modelo puede producirlos con calidad degradada. No se documentan mitigaciones de sesgo.
- Limitaciones de idioma: solo se confirma renderizado de texto en chino e ingles; otros idiomas pueden salir con errores tipograficos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, redistribucion y modificacion, siempre que se incluya el aviso de licencia y cambios. No obstante, el autor no documenta explicitamente la compatibilidad con las licencias de los modelos base MOSS-Image y MOSS-Image-heal, lo cual conviene verificar antes de un uso comercial intensivo.
- Caveat de prompts: v2a funciona con prompts cortos, pero v2b exige descripciones detalladas y un negativo explicito en prompts de 1-2 palabras; no hacerlo empeora el fondo y el acabado.
- Checkpoint con muy pocas descargas (0) y creado hace pocos dias; el ecosistema alrededor (workflows de terceros, LoRAs, herramientas) es todavia minimo.
- El repositorio pesa 31,2 GB porque incluye varias variantes y samples; la descarga selectiva es necesaria en discos pequenos.
- Requiere tres componentes externos (text encoder, VAE y archivo de workflow) que deben coincidir en version; un desajuste en el `CLIPLoader` con `type: moss_image` puede provocar errores de carga.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/kefallrain/AniMos-v2
- Version anterior: https://huggingface.co/kefallrain/AniMos-v1.0
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo base (variante heal): https://huggingface.co/KBlueLeaf/MOSS-Image-heal
- Repositorio de componentes ComfyUI (text encoder y VAE): https://huggingface.co/Comfy-Org/MOSS-Image
- Pagina en Civitai: https://civitai.com/models/3072903
