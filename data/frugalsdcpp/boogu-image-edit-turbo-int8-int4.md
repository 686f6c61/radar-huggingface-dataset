# FrugalSDCPP/Boogu-Image-Edit-Turbo-INT8-INT4

## Resumen

Boogu Image Edit Turbo INT8 / INT4 es una versión cuantizada a 8 y 4 bits del modelo de edición de imágenes Boogu-Image-0.1-Edit-Turbo (checkpoint `hotfix-1k-20260708`), publicado por FrugalSDCPP como un derivado no oficial del original de Boogu. Su función es la edición de imagen guiada por lenguaje natural: recibe una imagen y una instrucción textual y devuelve la imagen modificada ("haz que sea invierno, mantén el zorro"). El objetivo declarado es comprimir los pesos bf16 originales (20,59 GB en un único archivo) hasta 11,37 GB en int8 y 6,76 GB en int4, de modo que el modelo pueda ejecutarse en ordenadores convencionales con 16-32 GB de RAM o en tarjetas gráficas de gama doméstica.

La cuantización se realizó directamente desde los pesos bf16 originales, no desde una copia fp8 u otra ya comprimida, lo que según el autor conserva mayor fidelidad. Los ficheros usan el formato `comfy_quant` (convrot) de ComfyUI y se han validado únicamente en FrugalSDCPP 0.3.0 o superior. La configuración recomendada por el autor es de 4 pasos, CFG 1 y sampler euler, con resolución nominal de 1024x1024.

Es relevante ahora porque la familia de modelos de edición de imagen está creciendo en tamaño y los pesos bf16 quedan fuera del alcance de hardware de consumo; estos archivos abren la puerta a ejecutar edición de imágenes de forma local en equipos sin GPU dedicada o con GPU de 2-8 GB, a costa de ligera pérdida de detalle en el caso int4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para edicion de imagen (image-to-image). Arquitectura interna no detallada en la informacion disponible |
| Parametros totales | No disponible (derivado de un modelo bf16 de 20,59 GB en pesos; numero exacto de parametros no disponible) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | INT8 (11,37 GB) e INT4 (6,76 GB), generados desde pesos bf16 |
| Idiomas soportados | No disponibles (instrucciones en lenguaje natural; el texto lo procesa el text encoder Qwen3VL-8B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout `comfy_quant` / convrot de ComfyUI) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento de Boogu-Image-0.1-Edit-Turbo, un modelo de difusion para edicion de imagenes que trabaja en modo image-to-image condicionado por texto. No se detallan en la informacion disponible la arquitectura interna (tipo de UNet, DiT o hibrida), el numero exacto de parametros, ni los datos de entrenamiento (tokens, composicion del dataset, uso de RLHF/DPO). El checkpoint base es `hotfix-1k-20260708`, que sugiere un parche de entrenamiento orientado a resolucion 1024x1024.

La innovacion tecnica concreta de esta variante es la cuantizacion: los pesos se generaron directamente desde el archivo bf16 oficial de 20,59 GB usando la herramienta FrugalSDCPP (opcion Quantization), que produce int8, mixto o int4. Los archivos se empaquetan en el formato `comfy_quant` (convrot) de ComfyUI. El autor solo ha verificado la carga en FrugalSDCPP 0.3.0+, no en otros motores.

## Capacidades

- Edicion de imagenes guiada por lenguaje natural: modificacion localizada o global segun una instruccion textual (cambiar estaciones, iluminacion, objetos, texturas, manteniendo elementos indicados).
- Image-to-image a 512x512 y 1024x1024; el tamaño nominal es 1024x1024.
- Negacion y control fino mediante prompt negativo y CFG (la configuracion recomendada es CFG 1).
- Generacion rapida a pocos pasos: 4 pasos con sampler euler, lo que indica destilacion tipo turbo en el modelo base.
- Uso local mediante FrugalSDCPP (Windows y Linux) con soporte de GPU y CPU.
- No es un modelo de texto: no tiene capacidades de razonamiento, codigo, tool calling ni agentes; el texto se procesa mediante el text encoder externo Qwen3VL-8B.
- Capacidades multilingues: no disponibles; la comprension de instrucciones depende del text encoder Qwen3VL-8B, no documentada en esta ficha.

## Casos de uso

- Edicion fotografica local en equipos sin GPU: con la variante int4 y un PC con 16 GB de RAM es posible retocar imagenes mediante prompts ("cambia a invierno, conserva el zorro") sin nodos de nube; el autor reporta 322 s por imagen 512x512 a 4 pasos en una GT 1030 de 2 GB.
- Prototipado de pipelines de retoque con stable-diffusion.cpp: los archivos usan el layout `comfy_quant`, por lo que encajan en cadenas basadas en ComfyUI/FrugalSDCPP para pruebas rapidas de variantes.
- Generacion de variantes de producto para catalogos: sustituir fondos, iluminacion o entorno de una foto de producto manteniendo el objeto, con 4 pasos por imagen y CFG 1.
- Creacion de activos para videojuegos o ilustracion: modificar estaciones, texturas o atmósferas de bocetos y conceptos, aprovechando la operacion img2img y la baja latencia del checkpoint turbo.
- Automatizacion en lotes para previsualizacion de diseños: generar variantes estacionales o de estilo de una imagen base en un batch local con FrugalSDCPP, sin coste por API.
- Investigacion sobre el efecto de la cuantizacion en modelos de difusion: disponer de int8 e int4 generados desde el mismo bf16 permite comparar fidelidad y calidad a distintos niveles de compresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento reportado es de tiempo de ejecucion: en un PC con GeForce GT 1030 (2 GB), Core i3-12100F y 64 GB de RAM, la variante int4 tarda 322 s por imagen de 512x512 a 4 pasos. Con GPU y la variante int8, en una RTX 5060 el autor mide 2 s por paso frente a 59 s por paso con int4 (512x512), porque FrugalSDCPP 0.3.1 y anteriores ejecutan la mayoria de capas int4 en CPU.

## Requisitos de hardware

- VRAM/RAM para inferencia: int8 requiere un PC con 32 GB de RAM o una tarjeta grafica potente (11,37 GB de pesos + text encoder + VAE); int4 esta pensado para PCs sin GPU y con 16 GB de RAM o menos (6,76 GB de pesos, mas text encoder int4 de 6,88 GB).
- Componentes obligatorios adicionales: text encoder `qwen3vl_8b_fsdcpp_int8.safetensors` (10,43 GB) o `qwen3vl_8b_fsdcpp_int4.safetensors` (6,88 GB), y VAE `ae.safetensors`.
- GPU recomendadas: no especificadas por el autor; el ejemplo medido usa una GeForce GT 1030 de 2 GB (ejecutando mayoritariamente en CPU) y una RTX 5060 (int8 recomendado).
- Cabe en GPU de consumo: la variante int8 funciona en una RTX 5060; la variante int4 aun no se acelera por GPU en FrugalSDCPP <= 0.3.1.
- Opciones de despliegue: FrugalSDCPP 0.3.0+ (Windows/Linux), proyecto basado en stable-diffusion.cpp. Compatibilidad con ComfyUI, vLLM, TGI u Ollama no documentada (solo se ha verificado FrugalSDCPP).
- Latencia/throughput: 322 s por imagen 512x512 (int4 en GT 1030), 2 s/paso con int8 frente a 59 s/paso con int4 en RTX 5060 (512x512, 4 pasos).

## Comparativa con modelos similares

| Modelo | Parametros/peso | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Boogu Image Edit Turbo INT8 (esta ficha) | 11,37 GB en pesos int8 (base bf16 20,59 GB) | N/A (modelo imagen) | 2 s/paso en RTX 5060 (512x512) segun autor | Apache 2.0 | Hugging Face: FrugalSDCPP/Boogu-Image-Edit-Turbo-INT8-INT4 |
| Boogu Image Edit Turbo INT4 (esta ficha) | 6,76 GB en pesos int4 | N/A (modelo imagen) | 322 s/imagen 512x512 en GT 1030; 59 s/paso en RTX 5060 | Apache 2.0 | Mismo repositorio |
| Boogu-Image-0.1-Edit-Turbo bf16 (original) | 20,59 GB (un unico safetensors) | N/A (modelo imagen) | No disponible | Apache 2.0 | Comfy-Org/Boogu-Image |
| Modelos de edicion de imagen alternativos (p. ej. instruct-pix2pix, SDXL Edit) | No disponibles en esta busqueda | N/A | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Distribucion no oficial: los ficheros no son una publicacion de los autores de Boogu-Image ni estan avalados por ellos; el autor lo declara explicitamente.
- Solo verificados en FrugalSDCPP 0.3.0+; la compatibilidad con ComfyUI pese al layout `comfy_quant` no esta comprobada.
- La variante int4 puede alterar detalles finos respecto al original bf16, segun el propio autor.
- Con GPU, el motor FrugalSDCPP 0.3.1 y anteriores ejecuta la mayoria de capas int4 en CPU, lo que degrada drasticamente el rendimiento (59 s/paso frente a 2 s/paso con int8 en RTX 5060).
- Riesgo de alucinacion visual y de deriva semantica al editar imagenes; no hay benchmarks publicados que cuantifiquen fidelidad frente al bf16.
- No hay informacion sobre sesgos del modelo base, idiomas soportados por el text encoder ni evaluaciones de seguridad.
- Licencia Apache 2.0, con renuncia de garantias y limitacion de responsabilidad; se aplica en beneficio tambien de los autores originales.
- El repositorio tiene 18,1 GB, por lo que descargar ambos ficheros exige espacio significativo en disco.
- Sin datos de contexto, ya que no es un modelo de lenguaje; no debe usarse para tareas linguisticas.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/FrugalSDCPP/Boogu-Image-Edit-Turbo-INT8-INT4
- Modelo base en Hugging Face: https://huggingface.co/Boogu/Boogu-Image-0.1-Edit-Turbo
- Pesos bf16 oficiales (Comfy-Org): https://huggingface.co/Comfy-Org/Boogu-Image/blob/main/diffusion_models/boogu_image_edit_turbo_hotfix_1k_20260708_bf16.safetensors
- Text encoders INT8/INT4: https://huggingface.co/FrugalSDCPP/Text-Encoders-INT8-INT4
- VAE: https://huggingface.co/FrugalSDCPP/VAE
- Repositorio FrugalSDCPP: https://github.com/Rogala/FrugalSDCPP
