# FrugalSDCPP/Qwen-Image-Edit-2511-INT8-INT4

## Resumen

Qwen-Image-Edit-2511-INT8-INT4 es una cuantización no oficial del modelo de edición de imágenes Qwen-Image-Edit-2511 de Qwen, publicada por FrugalSDCPP para su uso con stable-diffusion.cpp y la aplicación FrugalSDCPP. El objetivo es permitir la edición de imágenes por instrucciones de texto en equipos de consumo con GPUs modestas, reduciendo el peso del modelo original de 40,86 GB (bf16) a 10,31 GB en int4.

El modelo parte directamente de los pesos originales en bf16 repackaged por Comfy-Org, sin pasar por copias intermedias ya comprimidas, y emplea el formato de cuantización `comfy_quant` (convrot) de ComfyUI. La versión publicada actualmente es unicamente int4, si bien el autor anuncia la subida progresiva de variantes int8.

Su relevancia radica en que un modelo de edición de imágenes de última generación, que originalmente requiere una GPU de gama alta, puede ejecutarse en tarjetas como una RTX 5060 de 8 GB con tiempos de inferencia de 46 a 54 segundos por edición a 1024x1024 en 4 pasos. No obstante, presenta una limitación conocida de calidad: artefacto de mosaico fino en zonas lisas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para edicion de imagenes (arquitectura base no especificada en la informacion disponible) |
| Parametros totales | No disponible (peso int4 de 10,31 GB; original bf16 de 40,86 GB) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (archivo publicado); el autor indica que el programa puede generar INT8 y mixtas desde el bf16 original |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout `comfy_quant` de ComfyUI, convrot) |

## Arquitectura y entrenamiento

La ficha describe una cuantizacion del modelo base Qwen/Qwen-Image-Edit-2511 a precision INT4, generada directamente a partir de los pesos originales en bf16 repackaged por Comfy-Org (`qwen_image_edit_2511_bf16.safetensors`, 40,86 GB). El archivo resultante es `qwen_image_edit_2511_fsdcpp_int4.safetensors` de 10,31 GB y emplea el esquema `comfy_quant` (convrot) de ComfyUI.

El pipeline de edicion de imagen requiere tres componentes adicionales: un text encoder `qwen_2.5_vl_7b_fp8_scaled.safetensors` (9,38 GB), el VAE `qwen_image_vae.safetensors` y, opcionalmente, el LoRA Lightning de lightx2v para reducir de 20-40 pasos a 4 pasos con CFG 1. El autor indica que los archivos se han verificado unicamente en FrugalSDCPP. No se dispone de detalles sobre el dataset de entrenamiento original, numero de tokens, ni sobre si hubo RLHF o DPO.

## Capacidades

- Edicion de imagenes guiada por texto: modifica una imagen existente segun una instruccion en lenguaje natural.
- Composicion multi-imagen: permite combinar hasta tres imagenes en una sola (por ejemplo, aplicar la ropa o accesorios de una imagen a un personaje de otra).
- Image-to-image con control de instrucciones complejas, como la descripcion de ejemplo del autor con dos imagenes fuente.
- Inferencia rapida con el LoRA Lightning: 4 pasos y CFG 1.
- Ejecucion en GPUs de consumo de 8 GB mediante FrugalSDCPP.
- Capacidades de texto y vision heredadas del text encoder Qwen 2.5 VL 7B, no detalladas en la informacion disponible.
- Soporte de tool calling, agentes y razonamiento multi-paso: no aplica o no disponible (es un modelo de difusion para imagenes).
- Capacidad multilingue: no disponible.

## Casos de uso

- Retoque fotografico por texto en equipos de sobremesa: con 10,31 GB en int4 y una RTX 5060 de 8 GB, un usuario doméstico puede editar fotos de 1024x1024 en menos de un minuto con 4 pasos y el LoRA Lightning, sin necesidad de una GPU de datacenter.
- Composicion de productos para e-commerce: el modelo permite fusionar hasta tres imagenes (por ejemplo, colocar un producto en un escenario, cambiar el fondo o aplicar un color de prenda), util para generar variantes de catalogo sin sesiones fotograficas.
- Edicion conversacional de imagenes: la instruccion en lenguaje natural ("el pescador lleva el impermeable amarillo de la segunda imagen") permite flujos iterativos de edicion sin herramientas tipo pincel o mascara.
- Generacion de prototipos visuales en diseno: reduciendo el coste computacional a un solo escritorio con grafica de gama media, un disenador puede iterar sobre mockups y variantes en minutos.
- Educacion y demostraciones sobre difusion cuantizada: el modelo sirve como caso practico para estudiar el impacto de la cuantizacion INT4 en modelos de difusion, pues el autor documenta el artefacto de mosaico en zonas lisas y ofrece una alternativa con FLUX.2 Klein 9B.
- Automatizacion local en pipelines de imagen: mediante FrugalSDCPP (Windows o Linux, con CUDA), se puede integrar la edicion por lotes en scripts locales para tareas como normalizar fondos o aplicar estilos consistentes en conjuntos de imagenes.
- Evaluacion comparativa de cuantizaciones: el autor permite generar INT8, mixtas e INT4 desde el bf16 original, lo que habilita experimentos de compromiso calidad/tamano en entornos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento proporcionado es de velocidad en un equipo concreto:

| Tarea | Tiempo (RTX 5060 8 GB, Core i3-12100F, 64 GB RAM, CUDA) |
|---|---|
| Edicion 1024x1024 de una imagen, 4 pasos con LoRA | 46-54 s |
| Composicion de dos imagenes en 1024x1024, 4 pasos con LoRA | 68-70 s |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el archivo int4 ocupa 10,31 GB en disco, pero el autor demuestra ejecucion en una GPU de 8 GB (RTX 5060), lo que sugiere descarga parcial de pesos o uso de memoria compartida del sistema.
- GPU recomendadas: el autor solo aporta el ejemplo de la GeForce RTX 5060 8 GB. No hay recomendaciones para A100, H100 u otras tarjetas.
- Cabe en GPU de consumo: si, segun el ejemplo del autor, en RTX 5060 de 8 GB.
- Opciones de despliegue: FrugalSDCPP (Windows o Linux, version 0.3.0 o superior) con CUDA. Tambien se indica compatibilidad con stable-diffusion.cpp por tags, y el layout `comfy_quant` apunta a ComfyUI, aunque el autor solo ha verificado FrugalSDCPP.
- Latencia y throughput: 46-54 s por edicion de 1024x1024 en 4 pasos; 68-70 s para composicion de dos imagenes (RTX 5060 8 GB con CUDA).
- Componentes adicionales necesarios: text encoder `qwen_2.5_vl_7b_fp8_scaled.safetensors` (9,38 GB), VAE `qwen_image_vae.safetensors` y LoRA Lightning de lightx2v (4 pasos).
- Ajustes recomendados: con LoRA, 4 pasos y CFG 1; sin LoRA, 20-40 pasos y CFG 4; sampler euler.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-Edit-2511-INT8-INT4 (este) | INT4, 10,31 GB en disco | No disponible | 46-54 s por edicion 1024x1024 en RTX 5060 8 GB | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen-Image-Edit-2511 (bf16 original) | bf16, 40,86 GB | No disponible | No disponible | Apache 2.0 | Hugging Face |
| FLUX.2 Klein 9B INT8-INT4 (FrugalSDCPP) | 9B, INT8/INT4 | No disponible | No disponible | No disponible en la informacion | Recomendado por el autor para edicion mas limpia en tarjetas pequenas |
| Qwen-Image-Edit-2511 con LoRA Lightning (lightx2v) | Base original | No disponible | Inferencia en 4 pasos | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Artefacto de calidad conocido: el archivo int4 puede dejar un mosaico fino en zonas lisas (cielo, tela uniforme), visible en el ejemplo publicado. El autor recomienda FLUX.2 Klein 9B para ediciones mas limpias en tarjetas pequenas.
- Perdida de detalle: el autor indica que "la escena se mantiene, los detalles pequenos pueden diferir respecto al original".
- Cuantizacion no oficial: no cuenta con el respaldo de Qwen; el autor declara que no es una publicacion oficial y que no esta avalada por los autores del modelo.
- Verificacion limitada: los archivos solo se han comprobado en FrugalSDCPP; el autor no garantiza compatibilidad con otros runners aunque usen layout ComfyUI.
- Text encoder no publicado: el autor no publica su version cuantizada del text encoder porque proviene de una copia fp8 y no de los pesos completos; el usuario debe usar el archivo oficial de Comfy-Org.
- Licencia: Apache 2.0 sin garantia de ningun tipo; las limitaciones de responsabilidad aplican tambien a los autores originales. No constan restricciones adicionales de uso comercial en la informacion disponible.
- Sesgos y alucinaciones: no disponibles en la informacion proporcionada. Como modelo de imagenes, la salida es visual y depende de las instrucciones de texto.
- Idioma: los idiomas soportados por el text encoder no estan documentados en esta ficha.
- Nota de repositorio: el tamano del repo figura como 0,0 GB y la model card indica que los archivos estaban siendo subidos en el momento de la creacion de la ficha; 0 descargas y 0 likes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FrugalSDCPP/Qwen-Image-Edit-2511-INT8-INT4
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Pesos bf16 repackaged por Comfy-Org: https://huggingface.co/Comfy-Org/Qwen-Image-Edit_ComfyUI/tree/main/split_files/diffusion_models
- Text encoder Qwen 2.5 VL 7B fp8: https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI/tree/main/split_files/text_encoders
- VAE de FrugalSDCPP: https://huggingface.co/FrugalSDCPP/VAE
- LoRA Lightning 4 pasos (lightx2v): https://huggingface.co/lightx2v/Qwen-Image-Edit-2511-Lightning
- Aplicacion FrugalSDCPP (GitHub): https://github.com/Rogala/FrugalSDCPP
- Alternativa recomendada por el autor (FLUX.2 Klein 9B INT8-INT4): https://huggingface.co/FrugalSDCPP/FLUX.2-Klein-9B-INT8-INT4
