# FrugalSDCPP/Z-Image-Turbo-INT8-INT4

## Resumen

Z-Image-Turbo-INT8-INT4 es una redistribucion cuantizada del modelo de difusion text-to-image Z-Image-Turbo de Tongyi-MAI, publicada por FrugalSDCPP el 26 de diciembre de 2026. El paquete incluye dos pesos en formato safetensors: una version INT8 de 6,18 GB y una INT4 de 3,10 GB, ambas derivadas directamente de los pesos bf16 originales (12,31 GB) y no de copias ya comprimidas en fp8. El objetivo es ejecutar generacion y edicion de imagenes en equipos modestos, incluidos PCs sin GPU dedicada o con tarjetas de 2 a 8 GB de VRAM.

A diferencia de una distribucion oficial, se trata de una conversion orientada al runtime stable-diffusion.cpp mediante la aplicacion FrugalSDCPP (version 0.3.0 o superior, Windows y Linux). Los archivos emplean el layout `comfy_quant` (convrot) de ComfyUI y el autor solo los ha verificado en FrugalSDCPP. Para funcionar requieren ademas un text encoder Qwen3-4B cuantizado (INT8 de 4,42 GB o INT4 de 2,60 GB) y un VAE `ae.safetensors`, distribuidos en repos separados del mismo autor.

La relevancia practica esta en la reduccion de requisitos: con INT4 a 512x512 y 8 pasos, el autor reporta 18 segundos en una GeForce RTX 5060 de 8 GB y 2 minutos y 2 segundos en un equipo sin GPU con 16 GB de RAM. La licencia Apache 2.0 del modelo original se mantiene, lo que facilita su uso comercial, aunque no existe respaldo oficial de los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion text-to-image (arquitectura interna no disponible) |
| Parametros totales | No disponible (tamano del repo completo: 9,3 GB) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (resolucion de salida de 512 a 2048 px) |
| Tipos de cuantizacion | INT8 (6,18 GB) e INT4 (3,10 GB); referencias bf16 (12,31 GB) |
| Idiomas soportados | No disponible (se mencionan carteles legibles en ingles en el ejemplo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout `comfy_quant`, convrot de ComfyUI) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base en la documentacion disponible. Se trata de un modelo de generacion de imagenes a partir de texto (pipeline text-to-image) operado en configuracion "turbo", es decir, con un numero muy bajo de pasos de denoising: la configuracion recomendada es de 8 pasos (minimo 4), CFG 1, sampler euler y scheduler simple, con resoluciones de 512 a 2048 pixeles. El modelo tambien soporta edicion de imagen, repintado parcial (inpainting) y extension (outpainting), segun la descripcion del autor.

Los datos de entrenamiento, el numero de tokens o muestras y el uso de tecnicas como RLHF o DPO no se detallan. La innovacion tecnica relevante de esta distribucion es el proceso de cuantizacion INT8 e INT4 realizado directamente sobre los pesos bf16 oficiales (`z_image_turbo_bf16.safetensors`, 12,31 GB, alojado en Comfy-Org), evitando la perdida acumulada de conversiones previas. El autor indica que las sumas de verificacion estan en `SHA256SUMS` y que la cuantizacion tambien puede reproducirse dentro de FrugalSDCPP.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en resoluciones de 512 a 2048 pixeles.
- Generacion rapida en pocos pasos: 8 pasos recomendados, 4 como minimo, con CFG 1.
- Edicion de imagenes existentes (image-to-image segun la descripcion del autor).
- Repintado parcial de imagenes (inpainting).
- Extension de imagenes (outpainting).
- Renderizado de texto legible en carteles y rotulos: el ejemplo del autor muestra la frase "FRUGAL COFFEE" integrada correctamente en una escena.
- Ejecucion en CPU (sin GPU) y en GPU de baja memoria, mediante los pesos INT8 e INT4.
- Compatibilidad con el runtime stable-diffusion.cpp a traves de la aplicacion FrugalSDCPP.
- Capacidades multilingues, tool calling y razonamiento agentico: no disponibles.

## Casos de uso

- Generacion de prototipos visuales en equipos de desarrollo sin GPU: con el archivo INT4 (3,10 GB) y el text encoder INT4 (2,60 GB) el modelo puede ejecutarse en un PC con 16 GB de RAM sin tarjeta grafica, donde el autor reporta 122 segundos por imagen a 512x512, suficiente para iterar en maquetas y pruebas de concepto.
- Flujos de generacion con texto integrado en la imagen: la capacidad demostrada de escribir rotulos legibles permite crear carteles, banners o portadas con titulos y marcas en una sola pasada, reduciendo la necesidad de edicion posterior.
- Edicion y retoque de imagenes existentes: el soporte de image-to-image, inpainting y outpainting permite sustituir objetos, rellenar zonas o ampliar el encuadre de una imagen sin reentrenar ni desplegar un modelo completo.
- Despliegue en estaciones de trabajo con GPU de gama baja o antigua: el autor reporta 118 segundos con 8 pasos en una GeForce GT 1030 de 2 GB a 512x512, lo que habilita la generacion en entornos donde un modelo bf16 de 12,31 GB no cabria o resultaria inutilizable.
- Generacion interactiva en GPUs de 8 GB actuales: con el archivo INT4 en una RTX 5060 de 8 GB el autor mide 18 segundos la primera imagen (carga incluida) y 3 segundos las siguientes a 512x512, y 9 segundos a 1024x1024, un regimen apto para herramientas interactivas.
- Integracion en aplicaciones locales con ComfyUI o stable-diffusion.cpp: los pesos usan el layout `comfy_quant` (convrot) y el runtime FrugalSDCPP, lo que permite incorporar la generacion a pipelines locales de automatizacion de contenido grafico con licencia Apache 2.0.
- Prototipado de productos derivados (juegos, libros, presentaciones): el bajo requisito de memoria permite generar recursos visuales por lotes en hardware modesto durante fases de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (FID, CLIP score, MMLU u otros) en la informacion disponible. Los unicos datos de rendimiento son las mediciones de velocidad del autor para el archivo INT4 a 512x512, 8 pasos, contando la carga del modelo:

| Equipo | Pasos | Tiempo |
|---|---|---|
| GeForce RTX 5060 8 GB, Core i3-12100F, 64 GB RAM | 8 | 18 s la primera imagen; 3 s las siguientes; 9 s a 1024x1024 |
| GeForce GT 1030 2 GB, Core i3-12100F | 8 | 118 s |
| Sin GPU, Core i3-12100, 16 GB RAM | 8 | 122 s |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el autor indica que INT8 es la opcion para CPU y que INT4 es la adecuada para GPUs de 2 a 6 GB de memoria.
- Almacenamiento: 6,18 GB (INT8) o 3,10 GB (INT4) para el modelo de difusion, mas 4,42 GB (text encoder INT8) o 2,60 GB (INT4) y el VAE `ae.safetensors` (tamano no disponible).
- RAM: el autor recomienda el text encoder INT4 para equipos con 16 GB de RAM o menos; el equipo de pruebas sin GPU dispone de 16 GB.
- GPU probadas por el autor: GeForce RTX 5060 de 8 GB y GeForce GT 1030 de 2 GB.
- Cabe en GPUs de consumo: si, en tarjetas de 2 a 8 GB con el archivo INT4; las cifras proceden de equipos concretos, no de una tabla general de compatibilidad.
- Opciones de despliegue: la unica verificada es FrugalSDCPP 0.3.0 o superior sobre stable-diffusion.cpp (Windows y Linux). Los archivos usan el layout `comfy_quant` (convrot) de ComfyUI, si bien el autor senala que solo los ha comprobado en FrugalSDCPP. Soporte en vLLM, llama.cpp u otros runtimes: no disponible.
- Latencia y throughput del autor (INT4, 512x512, 8 pasos): 3 segundos por imagen en RTX 5060 tras la carga inicial; 9 segundos por imagen a 1024x1024; alrededor de 2 minutos por imagen en GT 1030 de 2 GB y en CPU con 16 GB de RAM. No se han publicado datos del archivo INT8.

## Comparativa con modelos similares

| Modelo | Formato | Tamano de pesos | Licencia | Notas |
|---|---|---|---|---|
| FrugalSDCPP/Z-Image-Turbo-INT8-INT4 (este) | safetensors, layout `comfy_quant` | 6,18 GB (INT8) / 3,10 GB (INT4) | Apache 2.0 | Cuantizacion directa desde bf16; solo verificado en FrugalSDCPP |
| Tongyi-MAI/Z-Image-Turbo (original) | No disponible | No disponible | Apache 2.0 | Modelo base del que deriva este paquete; requiere mas memoria |
| Comfy-Org/Z-Image-Turbo bf16 | safetensors | 12,31 GB | Apache 2.0 | Pesos oficiales sin cuantizar en un solo archivo; el autor de este repo los usa como origen |
| FrugalSDCPP/Boogu-Image-Turbo-INT8-INT4 | No disponible | No disponible | No disponible | Otro modelo del mismo autor; sin datos comparables en la informacion |

No hay datos publicados de parametros, longitud de contexto ni rendimiento comparado entre estas variantes en la informacion disponible; la comparativa se limita a formato, tamano de archivo y licencia.

## Limitaciones y advertencias

- No es una publicacion oficial de los autores de Z-Image-Turbo y no cuenta con su respaldo; cualquier incidencia debe atribuirse a la cuantizacion del tercero.
- La cuantizacion INT4 puede alterar detalles finos respecto al modelo original: el propio autor senala que la escena se conserva pero los detalles pequenos pueden diferir.
- Los pesos se han verificado unicamente en FrugalSDCPP 0.3.0 o superior; el uso en otros runtimes (ComfyUI nativo, stable-diffusion.cpp sin la aplicacion, etc.) no esta comprobado y puede fallar por el layout `comfy_quant` (convrot).
- La generacion de texto en imagenes se demuestra con un ejemplo en ingles; no hay informacion sobre el comportamiento con rotulos en castellano u otros idiomas.
- No se han publicado evaluaciones objetivas (benchmarks, sesgos, tasas de alucinacion visual) para esta cuantizacion ni se detallan sesgos conocidos del modelo base en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero los archivos se distribuyen "tal cual", sin garantia, y se aplican integramente las limitaciones de responsabilidad de la licencia, tambien en favor de los autores originales.
- No se proporcionan sumas de verificacion en esta ficha; el autor indica que estan en `SHA256SUMS` dentro del repositorio, por lo que conviene comprobarlas antes de su uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FrugalSDCPP/Z-Image-Turbo-INT8-INT4
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Pesos bf16 oficiales en Comfy-Org: https://huggingface.co/Comfy-Org/Z-Image-Turbo/blob/main/split_files/diffusion_models/z_image_turbo_bf16.safetensors
- Text encoders cuantizados del autor: https://huggingface.co/FrugalSDCPP/Text-Encoders-INT8-INT4
- VAE del autor: https://huggingface.co/FrugalSDCPP/VAE
- Aplicacion FrugalSDCPP: https://github.com/Rogala/FrugalSDCPP
- Listado de modelos del autor: https://huggingface.co/FrugalSDCPP/models
