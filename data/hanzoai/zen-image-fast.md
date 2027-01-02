# hanzoai/zen-image-fast

## Resumen

`hanzoai/zen-image-fast` es un repositorio de generacion texto-a-imagen distribuido por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation bajo el paraguas del proyecto Zen LM. No es un modelo entrenado desde cero: es un reempaquetado del modelo difusion `black-forest-labs/FLUX.1-schnell` (Apache 2.0), con relacion de fine-tune respecto a `zenlm/zen-image-fast`, la variante "canonica" del catalogo Zen. La model card declara explicitamente que no se entrenaron pesos nuevos y que la atribucion y los derechos subyacentes pertenecen a Black Forest Labs.

El interes practico del repositorio es la distribucion: se publica con pipeline `FluxPipeline` de la libreria `diffusers`, pesos en safetensors, licencia Apache 2.0 y tags de compatibilidad con endpoints (`endpoints_compatible`), pensado para desplegarse en Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`. La generacion es de pocos pasos: el ejemplo oficial usa `num_inference_steps=4` con `guidance_scale=0.0`, lo que lo hace adecuado para cargas de trabajo interactivas y para agentes que necesitan imagenes rapidas dentro de un bucle.

El repo ocupa 34,1 GB y los metadatos del Hub reportan 11.891.178.560 parametros de pesos completos. El unico idioma declarado para prompts es ingles. En el momento de redactar esta ficha el repositorio tiene 0 descargas y 0 likes, y la model card no aporta datos de contexto textil, cuantizacion, benchmarks ni requisitos de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion, pipeline `FluxPipeline` con doble codificador de texto CLIP + T5 |
| Parametros totales | 11.891.178.560 (metadatos de pesos completos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de generacion de imagen; la model card no declara longitud de secuencia de texto) |
| Tipos de cuantizacion | No disponible (solo se documenta carga en `torch.bfloat16`) |
| Idiomas soportados | Ingles (unico idioma declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `diffusers`, 34,1 GB de tamano de repositorio) |

## Arquitectura y entrenamiento

La model card identifica el pipeline como `FluxPipeline`, que combina dos codificadores de texto (CLIP y T5) con el backbone de difusion de FLUX.1-schnell. El modelo base declarado es `black-forest-labs/FLUX.1-schnell`, y la relacion indicada en los metadatos es `finetune` respecto a `zenlm/zen-image-fast`. No se proporciona informacion sobre numero de tokens de entrenamiento, composicion del dataset, ni uso de RLHF o DPO.

La model card es explicita sobre la ausencia de entrenamiento propio: "No weights were trained from scratch by Zen". Por tanto, las innovaciones tecnicas efectivas son las heredadas del modelo de Black Forest Labs (generacion en pocos pasos, con el ejemplo oficial a 4 pasos y `guidance_scale=0.0`), no aportaciones verificables del reempaquetado. El valor anadido de este repositorio es la integracion con la infraestructura de Hanzo (endpoints compatibles con Hanzo Cloud y `hanzo-engine`) y la inclusion en la coleccion Zen Image junto a `zenlm/zen-image` y `zenlm/zen-image-ssd`.

## Capacidades

- Generacion texto-a-imagen a partir de prompts en ingles.
- Sintesis en pocos pasos: el ejemplo de la model card invoca `num_inference_steps=4` y `guidance_scale=0.0`, lo que reduce el coste por imagen frente a pipelines de 20-50 pasos.
- Integracion nativa con la libreria `diffusers` mediante `FluxPipeline.from_pretrained`.
- Carga en precision `bfloat16` para GPU con soporte de esa precision.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub), orientada a despliegue como servicio en Hanzo Cloud y `api.hanzo.ai`.
- Distribucion empresarial con el sello "Hanzo AI Edition" sobre el modelo maestro `zenlm/zen-image-fast`.
- No se documentan capacidades de edicion de imagen, inpainting, control por otra modalidad (imagen de referencia, mascara, depth) ni tool calling. No disponible.

## Casos de uso

- Prototipado rapido de conceptos visuales: con 4 pasos de inferencia y `guidance_scale=0.0` el coste por imagen es bajo, lo que permite iterar sobre prompts en segundos en un flujo de diseno de producto o landing pages.
- Generacion de ilustraciones dentro de agentes: al ser compatible con endpoints y con `FluxPipeline`, puede llamarse como herramienta desde un agente que necesite devolver una imagen junto a texto, sin salir del ecosistema Hanzo (`hanzo-engine`, `api.hanzo.ai`).
- Contenido para marketing y redes: generacion masiva de variaciones visuales a partir de prompts estandarizados en ingles, con la ventaja de una licencia Apache 2.0 que no impone restricciones de uso comercial derivadas de la licencia base.
- Relleno de assets en aplicaciones con fallback visual: cuando un servicio necesita una imagen de recurso (placeholder, fondo, avatar generico) y no hay asset preexistente, el modelo puede generarla bajo demanda en pocos pasos.
- Despliegue como endpoint gestionado: el tag `endpoints_compatible` y la orientacion explicita a Hanzo Cloud permiten servir el modelo detras de una API HTTP sin construir un backend de inferencia propio; implicaria `diffusers` mas GPU con suficiente VRAM (ver seccion de hardware).
- Integracion en pipelines de difusion de contenido previsual: empresas que ya usan FLUX.1-schnell pueden sustituir el checkpoint por `hanzoai/zen-image-fast` sin cambiar el codigo (`FluxPipeline`), aprovechando el reempaquetado con soporte de la organizacion Hanzo.
- Documentacion tecnica ilustrada: generacion de diagramas conceptuales o portadas a partir de descripciones en ingles para guias y articulos, con la salvedad de que el texto renderizado dentro de la imagen no esta garantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como FID, CLIP score, ni comparativas cuantitativas frente a FLUX.1-schnell u otros modelos de difusion. Tampoco se documentan tiempos de inferencia ni throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Los 11,89 mil millones de parametros declarados implican que la carga en `bfloat16` necesita aproximadamente 23,8 GB solo para pesos, mas la memoria de los codificadores CLIP y T5 y los temporales de difusion; no se ha verificado este calculo contra documentacion del autor.
- GPU recomendadas: no indicadas por el autor. Por el volumen de pesos, el ejemplo de la model card asume GPU CUDA (`pipe.to("cuda")`); encajes tipicos para este orden de parametros serian GPUs de datacenter (A100 40/80 GB, H100) y, con cuantizacion o descarga de componentes, GPUs de gama alta de consumo con 24 GB (RTX 4090).
- Cabe en GPU de consumo: no confirmado por el autor; no disponible.
- Opciones de despliegue: `diffusers` con `FluxPipeline` (documentado); el tag `endpoints_compatible` sugiere despliegue gestionado en Hanzo Cloud y `api.hanzo.ai`. No se documentan recetas para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles. El ejemplo oficial emplea 4 pasos de inferencia, pero no se publican tiempos por imagen ni batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modalidad | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hanzoai/zen-image-fast | 11.891.178.560 | Texto-a-imagen, ingles, pocos pasos (4 en el ejemplo) | No disponible | Apache 2.0 | Hugging Face (este repo), 0 descargas y 0 likes en el momento de la ficha |
| black-forest-labs/FLUX.1-schnell | No disponible en esta busqueda | Texto-a-imagen, pocos pasos | No disponible en esta busqueda | Apache 2.0 (segun la model card) | Modelo base original de Black Forest Labs |
| zenlm/zen-image-fast | No disponible en esta busqueda | Texto-a-imagen | No disponible | No disponible en esta busqueda | Modelo maestro del que deriva este repositorio |
| zenlm/zen-image | No disponible en esta busqueda | Texto-a-imagen | No disponible | No disponible en esta busqueda | Mencionado en la model card como hermano en la coleccion Zen Image |
| zenlm/zen-image-ssd | No disponible en esta busqueda | Texto-a-imagen | No disponible | No disponible en esta busqueda | Mencionado en la model card como hermano en la coleccion Zen Image |

Nota: los tres modelos de la coleccion Zen y el modelo base comparten origen, por lo que la comparativa relevante es con FLUX.1-schnell; no se dispone de datos verificables de rendimiento ni de parametros de los demas repositorios en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo de difusion texto-a-imagen, el modelo no "alucina" en sentido textual pero puede producir contenido visual incoherente con el prompt, texto renderizado corrupto o anatomia incorrecta. La model card no documenta evaluaciones al respecto.
- Prompts en ingles unicamente: el unico idioma declarado es `en`; rendimiento con prompts en castellano no esta garantizado ni documentado.
- Licencia: Apache 2.0 permite uso comercial con atribucion. La model card incluye una seccion NOTICE que exige reconocer que el producto "includes the FLUX.1-schnell model developed by Black Forest Labs"; conviene conservar esa atribucion en despliegues derivados.
- Trazabilidad: el modelo es un reempaquetado sin entrenamiento propio, con relacion `finetune` frente a `zenlm/zen-image-fast` pero sin documentacion de en que consistio ese ajuste. La diferencia real respecto a FLUX.1-schnell no es verificable a partir de la model card.
- Adopcion nula: 0 descargas y 0 likes en el Hub en el momento de la ficha; no hay evidencia comunitaria de uso ni de problemas conocidos.
- Sesgos conocidos: no disponibles en la model card. Los sesgos del modelo base FLUX.1-schnell no se documentan aqui.
- Restricciones de contexto: la model card no declara longitud de contexto de los codificadores de texto; prompts muy largos pueden truncarse sin aviso documentado.
- Despliegue: el ejemplo solo documenta `diffusers` con `torch.bfloat16` en CUDA; no hay instrucciones para CPU, cuantizacion ni plataformas alternativas.
- Datos incompletos: la ficha se basa en la model card y los metadatos del Hub, que omiten cuantizaciones, benchmarks y requisitos de hardware.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hanzoai/zen-image-fast
- Modelo base declarado (FLUX.1-schnell): https://huggingface.co/black-forest-labs/FLUX.1-schnell
- Modelo maestro Zen: https://huggingface.co/zenlm/zen-image-fast
- Zen Image: https://huggingface.co/zenlm/zen-image
- Zen Image SSD: https://huggingface.co/zenlm/zen-image-ssd
- Coleccion Zen Image text-to-image: https://huggingface.co/collections/zenlm/zen-3-image-text-to-image
- Zen LM: https://zenlm.io
- Documentacion de Zen LM: https://docs.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
