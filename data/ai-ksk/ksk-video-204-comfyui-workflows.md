# AI-KSK/ksk-video-204-comfyui-workflows

## Resumen

AI-KSK/ksk-video-204-comfyui-workflows no es un modelo de IA en sentido estricto, sino un repositorio de flujos de trabajo (workflows) para ComfyUI asociados al episodio 204 del canal de YouTube de AI-KSK, centrado en el modelo de generacion de imagenes Anima Preview 2. El repositorio contiene las notas del tutorial, los grafos en formato JSON y los enlaces a los workflows publicados en plataformas externas (RunningHub, Civitai, ModelScope). El autor es AI-KSK, un creador de contenido divulgativo sobre herramientas de IA generativa.

El pipeline declarado es text-to-image y el stack tecnico se compone de un UNET `anima-preview2.safetensors`, un codificador de texto CLIP `qwen_3_06b_base.safetensors` (de tipo `stable_diffusion`) y un VAE `qwen_image_vae.safetensors`. Los grafos cubren cuatro casos: text-to-image, image-to-image, tiled upscale y una prueba por lotes de estilos de artista. Incluye ademas la configuracion por defecto del nodo comunitario Anima-Enhancer.

La relevancia de este repositorio es practica y documental: sirve como referencia reproducible de parametros de muestreo (pasos, CFG, denoise, sampler) para quien quiera ejecutar Anima Preview 2 en ComfyUI. No aporta pesos de modelo propios, no publica benchmarks y su licencia es "other", por lo que no debe confundirse con un modelo entrenado ni evaluarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de workflows; el UNET subyacente es `anima-preview2.safetensors`, arquitectura no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los workflows usan safetensors sin cuantizar) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors (UNET, CLIP y VAE referenciados); workflows en JSON |

## Arquitectura y entrenamiento

El repositorio no documenta arquitectura ni entrenamiento del modelo subyacente. Lo que si describe es la composicion del stack de inferencia: un UNET `anima-preview2.safetensors`, un text encoder `qwen_3_06b_base.safetensors` configurado con tipo `stable_diffusion` (lo que sugiere un encoder basado en Qwen de aproximadamente 0,6 mil millones de parametros) y un VAE `qwen_image_vae.safetensors`. Esta combinacion es coherente con un modelo de difusion para generacion de imagenes que reutiliza componentes de la familia Qwen Image.

Los parametros de muestreo documentados en los JSON son: text-to-image con 14 nodos y dos configuraciones (20 pasos, CFG 2,5, denoise 0,65; y 30 pasos, CFG 3, denoise 1), sampler `dpmpp_2m_sde_gpu` con scheduler `sgm_uniform` y escala 1,6; image-to-image con 13 nodos, 40 pasos, CFG 3, denoise 0,75 y escala 1,0486; tiled upscale con 25 nodos, 20 pasos, CFG 2, denoise 0,25, upscaler `4x_NMKD-Siax_200k` y 3 MP con lanczos; y prueba por lotes de estilos con 16 nodos y dos pasadas (30 pasos/CFG 3/denoise 1 y 20 pasos/CFG 2,5/denoise 0,65). El nodo Anima-Enhancer se configura con `block_indices` 345, denoise de 0,5 a 1 (o 0,95/0,9), `enable_spectrum` desactivado, spectrum 0,2/0,22, rango 8-12, 0,5 y warm-up 6.

El propio autor advierte de una discrepancia: el video recomienda 30-50 pasos y CFG 4-5, mientras que los JSON entregados usan 20-40 pasos y CFG 2,5-3, e indica que debe reproducirse desde el JSON. No se documentan datos de entrenamiento, tokens, RLHF ni DPO.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante Anima Preview 2 en ComfyUI.
- Transformacion de imagen a imagen (image-to-image) con control de denoise.
- Escalado por mosaicos (tiled upscale) con upscaler `4x_NMKD-Siax_200k` y recomposicion a 3 MP.
- Pruebas por lotes de estilos de artista, con la particularidad de que las etiquetas de artista requieren el prefijo `@`.
- Integracion del nodo comunitario Anima-Enhancer para refinamiento por bloques.
- Reproducibilidad de los grafos mediante JSON exportado, con parametros de sampler y scheduler explicitos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues mas alla del ingles declarado.
- No incluye vision, audio ni modo de razonamiento.

## Casos de uso

- Reproduccion de tutoriales de ComfyUI: un usuario que siga el episodio 204 puede importar los JSON y obtener exactamente los mismos parametros de muestreo que el autor, evitando la ambiguedad entre lo dicho en el video y lo configurado en los grafos.
- Generacion de ilustracion estilo anime en produccion pequena: el grafo text-to-image con 20 pasos y CFG 2,5 permite iterar rapidamente en una GPU de consumo, ajustando denoise para variaciones controladas.
- Refinado de bocetos: el grafo image-to-image con denoise 0,75 y 40 pasos sirve para convertir un sketch o una imagen base en una version acabada manteniendo la composicion original.
- Ampliacion de imagenes para impresion o fondos: el grafo de tiled upscale con denoise bajo (0,25) y upscaler 4x permite escalar a 3 MP sin introducir costuras visibles si se respeta ese denoise.
- Exploracion de estilos de artista: el grafo de prueba por lotes ejecuta dos pasadas con parametros distintos sobre un conjunto de prompts con prefijo `@`, util para comparar estilos antes de fijar uno en un pipeline.
- Reutilizacion en plataformas sin instalacion local: los enlaces a RunningHub permiten ejecutar los mismos grafos en la nube, util para usuarios sin GPU compatible o para compartir resultados con terceros.
- Base para integraciones propias: al estar los grafos en JSON, un desarrollador puede extraer los parametros y trasladarlos a scripts de automatizacion de ComfyUI o a otros entornos compatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no publica requisitos; al trabajar con un modelo de clase 1024 y un text encoder de aproximadamente 0,6 mil millones de parametros, el consumo dependera del UNET de Anima Preview 2, cuyas dimensiones no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada.
- Opciones de despliegue: ComfyUI (entorno nativo de los workflows), con ejecucion alternativa en RunningHub mediante los enlaces publicados. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de pipeline.
- Latencia y throughput: no disponible. Los parametros de pasos (20-40) y sampler `dpmpp_2m_sde_gpu` permiten estimar el coste relativo, pero no se aportan tiempos medidos.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no se han proporcionado datos de modelos comparables de la misma categoria (workflows de ComfyUI para Anima Preview 2) ni metricas para contrastar.

## Limitaciones y advertencias

- No es un modelo entrenado: no contiene pesos propios, solo notas y grafos que referencian pesos externos (`anima-preview2.safetensors`, `qwen_3_06b_base.safetensors`, `qwen_image_vae.safetensors`) que el usuario debe obtener por su cuenta.
- Licencia "other": no se especifican los terminos exactos, por lo que el uso comercial queda sin garantia hasta consultar la licencia original del modelo Anima Preview 2 y de los componentes Qwen.
- Modelo de clase 1024: el autor advierte que la calidad se degrada por encima de aproximadamente 1 megapixel.
- Las etiquetas de artista requieren el prefijo `@`; sin el, el prompt no las interpretara correctamente.
- Un denoise alto en el tiled upscale provoca costuras visibles; el autor recomienda mantenerlo bajo (0,25 en el JSON).
- Discrepancia documentada entre el video (30-50 pasos, CFG 4-5) y los JSON (20-40 pasos, CFG 2,5-3): debe priorizarse el JSON para reproducir resultados.
- El README incluye enlaces de afiliado y codigos de invitacion (RunningHub, 88API); su uso puede beneficiar economicamente al autor y no constituye una recomendacion tecnica.
- Idioma declarado: solo ingles. Los prompts y etiquetas de estilo estan pensados para ese idioma.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Riesgo de alucinacion y sesgos: no evaluables, al no tratarse de un modelo de lenguaje ni publicarse analisis al respecto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-204-comfyui-workflows
- Tutorial en YouTube: https://www.youtube.com/watch?v=lt9sOQ5uD1Y
- Video en Bilibili: https://www.bilibili.com/video/BV1Q1w1zKEwk
- Workflow text-to-image en RunningHub: https://www.runninghub.ai/post/2072999195856117760?inviteCode=rh-v1111
- Workflow en RunningHub: https://www.runninghub.ai/post/2072999195411521536?inviteCode=rh-v1111
- Workflow en RunningHub: https://www.runninghub.ai/post/2072999194937565184?inviteCode=rh-v1111
- Workflow en RunningHub: https://www.runninghub.ai/post/2072999194497163264?inviteCode=rh-v1111
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-204-comfyui-workflows
- Civitai, prueba por lotes de estilos: https://civitai.com/models/3066050
- Civitai, text-to-image: https://civitai.com/models/3066052
- Civitai, tiled upscale: https://civitai.com/models/3066053
- Civitai, image-to-image: https://civitai.com/models/3066054
- Modelos relacionados (Quark): https://pan.quark.cn/s/f2b25509534c
