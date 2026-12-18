# Dr8g0nZ/Qwen-Image-2.1-viggle-turbo

## Resumen

Qwen-Image-2.1-viggle-turbo es un conjunto de adaptadores LoRA destilados (few-step) y variantes del transformer fusionadas/cuantizadas derivadas del modelo base Qwen/Qwen-Image-2.1, orientadas a generacion y edicion de imagenes con pocos pasos de inferencia. El repositorio aqui descrito es un espejo (mirror) creado por el usuario Dr8g0nZ, no una creacion original: el proyecto upstream es Viggle/Qwen-Image-2.1-viggle-turbo.

El paquete incluye LoRA de destilacion turbo, adaptadores PEFT, variantes del transformer en safetensors y GGUF, y flujos de trabajo para ComfyUI. El procesador, el text encoder y el VAE se cargan en tiempo de ejecucion desde el modelo base Qwen-Image-2.1, por lo que este repositorio no es autonomo: requiere el modelo base para funcionar.

Su relevancia es practica: permite reducir el numero de pasos de muestreo (distilacion turbo) manteniendo el pipeline de Qwen-Image-2.1, lo que abarata la inferencia en GPUs de consumo y facilita su integracion en ComfyUI. El repositorio es grande (104,88 GB) porque agrupa muchas variantes; el autor advierte explicitamente de que hay que elegir una sola variante y no descargar el repo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada del transformer de Qwen-Image-2.1; el repo contiene LoRA, adaptadores PEFT y variantes del transformer) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se debe inferir el tamano de pesos a partir de el) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (variantes cuantizadas incluidas en el repo); no se detallan los niveles concretos |
| Idiomas soportados | No disponible |
| Licencia | qwen-research (licencia de investigacion de Qwen; uso no comercial salvo licencia separada) |
| Formato de pesos | safetensors, GGUF y adaptadores PEFT/LoRA |
| Pipeline | text-to-image |
| Libreria | diffusers |
| Modelo base | Qwen/Qwen-Image-2.1 |
| Relacion con el base | adapter (LoRA/PEFT) |
| Tamano del repo | 104,88 GB (104.875.454.260 bytes; Hugging Face puede deduplicar almacenamiento) |
| Numero de archivos | 48 (en la auditoria del 2026-12-14) |
| Revision auditada | d0752a970393b8de246715f841cec6d173eaf654 |
| Descargas | 1007 |
| Likes | 0 |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo desde cero: contiene LoRA de destilacion few-step ("turbo") y adaptadores PEFT derivados de Qwen-Image-2.1, junto con variantes del transformer fusionadas y cuantizadas a GGUF. Los componentes de procesamiento (processor, text encoder, VAE) no se incluyen y se cargan en tiempo de ejecucion desde el modelo base segun el NOTICE incluido.

La destilacion turbo tiene como objetivo reducir el numero de pasos de muestreo necesarios para generar una imagen, lo que disminuye el coste computacional por inferencia. No se proporcionan en la informacion disponible datos sobre el numero de tokens, la composicion del dataset de entrenamiento, ni si se emplearon tecnicas como RLHF o DPO. El autor indica que el repositorio fue duplicado para referencia personal y no fue entrenado ni publicado originalmente por Dr8g0nZ; la documentacion autoritativa esta en el proyecto upstream de Viggle.

## Capacidades

- Generacion de imagenes a partir de texto (pipeline text-to-image).
- Edicion de imagenes (tag image-editing).
- Inferencia few-step mediante LoRA de destilacion turbo (menos pasos de muestreo que el modelo base).
- Carga de adaptadores PEFT/LoRA sobre Qwen-Image-2.1.
- Variantes GGUF para despliegue con herramientas compatibles.
- Integracion con flujos de trabajo de ComfyUI (se incluye codigo Python de ComfyUI en el repo).
- No se documentan capacidades de tool calling, agentes, vision multimodal adicional ni modo de razonamiento.

## Casos de uso

- Generacion de imagenes en ComfyUI: usar los LoRA turbo con los flujos incluidos para reducir pasos de muestreo y acelerar la generacion en una GPU de consumo.
- Edicion de imagenes en produccion creativa: el tag image-editing y los adaptadores permiten modificar imagenes existentes con pocos pasos, util para iteracion rapida de diseno.
- Prototipado de pipelines de difusion en investigacion: los adaptadores PEFT permiten experimentar con destilacion few-step sobre Qwen-Image-2.1 sin reentrenar el modelo base.
- Despliegue con cuantizacion GGUF: usar las variantes GGUF en entornos con VRAM limitada o con herramientas que consumen GGUF.
- Evaluacion comparativa de LoRA turbo: comparar variantes del repo (fusionadas, PEFT, GGUF) para medir calidad frente a coste de inferencia antes de adoptar una.
- Referencia personal y auditoria: el espejo incluye NOTICE y LICENSE y una revision auditada, util para revisar el contenido antes de usar el upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas comparativas de FID, CLIP score, tiempo por paso ni calidad frente al modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano del repo (104,88 GB) agrupa muchas variantes y no representa el requisito de una sola; el autor indica que hay que elegir una variante y no descargar el repo completo.
- GPU recomendadas: el autor indica GPU de nube o de escritorio ("cloud/desktop GPU"); no especifica modelos concretos.
- GPU de consumo: no se confirma compatibilidad con telefonos ("not phone-proved"); no hay datos sobre que RTX concretas lo soportan.
- Despliegue: diffusers, ComfyUI (se incluye codigo Python), y variantes GGUF para herramientas compatibles con GGUF; no se documentan vLLM, llama.cpp ni TGI.
- Latencia y throughput: no disponibles. La destilacion turbo reduce pasos de muestreo, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones numericas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el proyecto es un adaptador sobre Qwen/Qwen-Image-2.1 (modelo base) y el upstream Viggle/Qwen-Image-2.1-viggle-turbo es la fuente autoritativa; este repositorio es un espejo sin derechos adicionales.

| Aspecto | Qwen-Image-2.1-viggle-turbo (este mirror) | Qwen/Qwen-Image-2.1 (base) | Viggle/Qwen-Image-2.1-viggle-turbo (upstream) |
|---|---|---|---|
| Tipo | LoRA/PEFT + variantes cuantizadas | Modelo base | LoRA/PEFT + variantes cuantizadas |
| Licencia | qwen-research | qwen-research | qwen-research |
| Parametros | No disponible | No disponible | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Rendimiento | No disponible | No disponible | No disponible |
| Disponibilidad | Mirror de Dr8g0nZ | Hugging Face | Hugging Face |

## Limitaciones y advertencias

- Licencia qwen-research: uso no comercial de investigacion y evaluacion salvo licencia separada. Revisar LICENSE y NOTICE incluidos antes de cualquier uso en produccion.
- Es un espejo no oficial: no fue entrenado ni publicado por Dr8g0nZ y no anade derechos; la documentacion, ejemplos y limitaciones autoritativos estan en el upstream de Viggle.
- Dependencia del modelo base: el processor, el text encoder y el VAE se cargan desde Qwen-Image-2.1 en tiempo de ejecucion; el repo no es autonomo.
- Tamano del repo: 104,88 GB y 48 archivos; descargar el repo completo es innecesario y costoso, hay que seleccionar una variante.
- Codigo de ComfyUI incluido: el autor recomienda revisar el codigo Python antes de ejecutarlo.
- Sesgos y alucinacion: no se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- Idiomas: no disponibles.
- Rendimiento y calidad: sin benchmarks publicados; no hay garantia de que la destilacion turbo mantenga la calidad del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dr8g0nZ/Qwen-Image-2.1-viggle-turbo
- Proyecto upstream: https://huggingface.co/Viggle/Qwen-Image-2.1-viggle-turbo
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Licencia (referenciada en la model card): LICENSE incluido en el repositorio
