# FANSHISDADA/Z-Image-Turbo

## Resumen

Z-Image-Turbo es un modelo de difusion para generacion de imagenes a partir de texto (text-to-image) desarrollado originalmente por el equipo Tongyi-MAI de Alibaba. Esta ficha concreta, publicada por el usuario FANSHISDADA, no es un entrenamiento nuevo sino un reempaquetado de los pesos originales en formato de archivo unico (single-file) listo para cargar en ComfyUI, con variantes de cuantizacion bf16, int8 y nvfp4, ademas del text encoder Qwen 3 4B y el VAE separados.

El modelo sigue la estirpe de los modelos de difusion "turbo" o destilados, disenados para generar imagenes en muy pocos pasos de muestreo, lo que reduce drasticamente el coste computacional frente a los modelos de difusion clasicos que requieren decenas de pasos. El repo incluye tambien una LoRA de destilacion (`z_image_turbo_distill_patch_lora_bf16.safetensors`) que presumiblemente aplica el comportamiento turbo sobre una base no destilada.

La relevancia de este repositorio es practica: facilita el despliegue inmediato en ComfyUI sin necesidad de convertir formatos ni gestionar multiples subcarpetas manualmente, y ofrece variantes cuantizadas pensadas para GPUs con VRAM limitada. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (text-to-image); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a difusion; el text encoder Qwen 3 4B tiene su propio contexto) |
| Tipos de cuantizacion | bf16, int8 (convrot), nvfp4; text encoder en bf16, fp4_mixed y fp8_mixed |
| Idiomas soportados | no disponible (prompts probablemente en ingles y chino; no confirmado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusion-single-file) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Tongyi-MAI/Z-Image-Turbo en la informacion proporcionada. Por el nombre y el ecosistema (ComfyUI, text encoder Qwen 3 4B, VAE separado), se trata de un modelo de difusion latent text-to-image con un encoder de texto basado en un LLM (Qwen 3 de 4B parametros) y un VAE dedicado (`ae.safetensors`). El sufijo "Turbo" y la presencia de una LoRA de destilacion indican que el modelo ha sido destilado para funcionar con muy pocos pasos de inferencia.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF/DPO (poco habituales en difusion). Tampoco se detalla si la arquitectura usa atencion lineal, transformers de difusion (DiT) u otra variante. Todo ello queda como "no disponible".

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image).
- Generacion en pocos pasos de muestreo (comportamiento turbo/destilado).
- Upscaling de imagenes hasta 2K mediante workflow dedicado (utility_z_image_turbo_2k_upscaler).
- Control de la generacion mediante ControlNet (workflow Fun Union ControlNet incluido).
- Integracion con LoRAs adicionales (el repo ya incluye una LoRA de destilacion).
- Compatibilidad nativa con ComfyUI mediante archivos single-file.
- Soporte de cuantizaciones para GPUs con VRAM reducida (int8, nvfp4).
- No se documentan capacidades de edicion de imagen, inpainting, video ni audio.

## Casos de uso

- Generacion rapida de ilustraciones para prototipado de producto: gracias a su naturaleza turbo, permite iterar sobre conceptos visuales en segundos dentro de ComfyUI, reduciendo el tiempo entre idea y maqueta.
- Creacion de assets para videojuegos indie: el modelo puede generar sprites, fondos y concept art en lotes mediante los workflows de ComfyUI, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Marketing y redes sociales: generacion automatizada de imagenes para campanas a partir de prompts, con la variante int8 para desplegar en GPUs de consumo.
- Upscaling de imagenes existentes a 2K: el workflow `utility_z_image_turbo_2k_upscaler` permite reescalar material grafico para impresion o web de alta resolucion.
- Control estructural mediante ControlNet: uso del workflow Fun Union ControlNet para generar variaciones de una imagen manteniendo la composicion (poses, siluetas, depth), util en diseno grafico.
- Pipelines de generacion por lotes en servidores modestos: las variantes nvfp4 e int8 permiten ejecutar el modelo en GPUs consumer (RTX 30/40) o en instancias cloud economicas, integrandose en scripts de automatizacion.
- Experimentacion con LoRAs personalizadas: al estar empaquetado para ComfyUI, sirve como base para fine-tuning ligero o para aplicar LoRAs de estilo sobre la destilacion incluida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo de difusion con text encoder de 4B y VAE separado suele requerir entre 8 y 24 GB de VRAM segun cuantizacion; las variantes int8 y nvfp4 estan pensadas para reducir este requisito, pero no se confirman cifras exactas.
- GPU recomendadas: no disponible. La presencia de variantes nvfp4 sugiere soporte para GPUs Blackwell (RTX 50xx) y arquitecturas compatibles con FP4; las variantes bf16 e int8 son mas universales (A100, H100, RTX 4090, RTX 3090, etc.).
- Cabe en GPU consumer: probablemente si en GPUs con 12-16 GB o mas usando las variantes cuantizadas, pero no confirmado en la informacion.
- Opciones de despliegue: ComfyUI (soporte nativo y workflows oficiales); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion).
- Latencia y throughput: no disponibles. El caracter turbo implica pocos pasos de muestreo, lo que reduce el tiempo por imagen frente a modelos no destilados, pero sin cifras publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables (por ejemplo, otros modelos turbo de difusion), por lo que no es posible establecer una comparativa rigurosa sin inventar datos.

## Limitaciones y advertencias

- Este repositorio es un reempaquetado, no un modelo original: la calidad y el comportamiento dependen integramente del modelo base Tongyi-MAI/Z-Image-Turbo.
- No se documentan sesgos conocidos, pero al ser un modelo de difusion entrenado con datos web, es probable que reproduzca sesgos de representacion; no confirmado.
- Riesgo de alucinacion visual: como todo modelo generativo de imagenes, puede producir detalles incoherentes, texto ilegible en la imagen o anatomias incorrectas.
- Idiomas soportados no confirmados: los prompts podrian funcionar mejor en ingles o chino; el soporte de castellano no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original y de los componentes (text encoder Qwen 3 4B, VAE) por si tuvieran terminos adicionales.
- El repo pesa 40.7 GB, lo que exige espacio en disco considerable y buen ancho de banda para su descarga.
- No hay informacion sobre el proceso de cuantizacion (int8 convrot, nvfp4): la fidelidad respecto al bf16 original no esta verificada.
- Sin likes ni pipeline declarado: repositorio de terceros con poca validacion comunitaria; usar con cautela en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FANSHISDADA/Z-Image-Turbo
- Modelo base original: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Workflows de ComfyUI para Z-Image: https://comfyanonymous.github.io/ComfyUI_examples/z_image/
- Workflow text-to-image: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_z_image_turbo.json
- Workflow int8 text-to-image: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_z_image_turbo_int8.json
- Workflow upscaler 2K: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/utility_z_image_turbo_2k_upscaler.app.json
- Workflow Fun Union ControlNet: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_z_image_turbo_fun_union_controlnet.json
