# Bedovyy/Krea-2-Turbo-INT8

## Resumen

Krea-2-Turbo-INT8 es un checkpoint cuantizado en formato single-file para ComfyUI derivado de Krea-2-Turbo, un modelo de difusion texto-a-imagen desarrollado por Krea. El paquete, publicado por el usuario Bedovyy, ofrece dos variantes cuantizadas mediante el pipeline comfy-dit-quantizer: una en INT8 con calibracion LDLQ de Hessian global y otra mixta INT8+NVFP4 orientada a GPUs con soporte NVFP4 (por ejemplo, Blackwell).

El problema que resuelve es el coste de memoria e inferencia del modelo original: Krea-2-Turbo en BF16 ocupa 24,76 GiB, mientras que las versiones cuantizadas reducen el peso a 13,45 GiB (INT8) y 9,28 GiB (mixta, 38 % del tamano BF16), permitiendo ejecutar generacion de imagenes de hasta 1536 px en GPUs de 12 GB de VRAM con una aceleracion aproximada de 1,9x a 2,4x frente a BF16. Es relevante para desarrolladores que despliegan modelos de difusion de alta calidad en entornos ComfyUI con recursos limitados.

La cuantizacion no es RTN (round-to-nearest) simple: emplea una calibracion sobre 64 prompts multiaspecto a 1024/1536 px, con proteccion de capas sensibles mediante Fisher de Hessian (bloques tempranos y `txtfusion.*`) y descarte de pesos no usados (`last.down`/`last.up`). La ficha tecnica queda limitada por la informacion disponible, ya que la model card no publica arquitectura, parametros totales ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | difusion texto-a-imagen (single-file para ComfyUI); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen, no conversacional) |
| Tipos de cuantizacion | INT8 (LDLQ + MSE) y mixta INT8 + NVFP4 (LDLQ + AWQ) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | krea-2-community-license |
| Formato de pesos | safetensors (single-file, ComfyUI) |
| Tamano del checkpoint | 13,45 GiB (INT8) / 9,28 GiB (mixta NVFP4) |
| Tamano del repo | 24,5 GB |
| Modelo base | Comfy-Org/Krea-2 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo de difusion (tipo de red, capas, dimensionalidad de latentes ni numero de parametros). Lo que se describe es el proceso de cuantizacion posterior al entrenamiento (PTQ) aplicado sobre Krea-2-Turbo en BF16:

- Calibracion con el pipeline `comfy-dit-quantizer`, que construye un Hessian global K×K a partir de 64 prompts multiaspecto generados a 1024 y 1536 px.
- Proteccion de capas sensibles mediante Fisher de Hessian, salvaguardando `txtfusion.*` y los bloques iniciales mas sensibles a la cuantizacion.
- Descarte de pesos no utilizados (`last.down` y `last.up`) para reducir el tamano final.
- Dos variantes de precision: INT8 con ajuste MSE y una mixta INT8+NVFP4 con AWQ para GPUs con soporte NVFP4.

Se reportan mejoras frente a cuantizacion RTN en las mismas precisiones: en INT8, LPIPS -11 %, PSNR +0,74 dB y Latent SNR +0,72 dB con practicamente la misma velocidad; en NVFP4 mixto, LPIPS -13 %, DISTS -10 %, PSNR +1,19 dB y Latent SNR +1,27 dB. No hay informacion sobre datos de entrenamiento del modelo original ni sobre RLHF, DPO o decodificacion especulativa.

## Capacidades

- Generacion de imagenes a partir de prompt de texto (text-to-image) en dominios como foto documental, retrato editorial, ilustracion digital y estilo anime (las muestras de la model card cubren `anime-danbooru`, `anime-natural`, `photo`, `illustration` y `default`).
- Resoluciones de trabajo de 1024 px con relaciones 1:1, 2:3 y 3:2, y calibracion realizada tambien a 1536 px.
- Inferencia en 8 pasos con cfg 1.0 (valores de referencia del benchmark de la card), coherente con un modelo destilado tipo Turbo.
- Capacidad de renderizado tipografico y de texto incrustado en escena (ejemplos con "AUTUMN QUARTET · LIVE IN ZURICH" y "BISTRO DU MARCHE · OUVERT").
- Soporte de estilos fotograficos especificos (film monocromo medio formato, retrato high-key, fotografia de calle 35 mm).
- Compatibilidad con ComfyUI en formato single-file (`diffusion-single-file`).
- Recomendacion de GPU con soporte NVFP4 (Blackwell) para la variante mixta.
- Capacidades de tool calling, agentes, vision o audio: no disponibles (es un modelo de generacion de imagenes).

## Casos de uso

- Generacion de imagenes de producto y maquetas de packshot: el modelo permite crear escenas fotorrealistas de producto (por ejemplo, portada de vinilo sobre ladrillo) a 1024 px en menos de 3 segundos en una RTX 5090, adecuado para pipelines iterativos de diseno.
- Diseno editorial y conceptual: la variante INT8 cabe en 12 GB de VRAM y produce ilustraciones digitales y concept art con estilos painterly, util en flujos de previsualizacion de portadas y articulos.
- Creacion de contenido anime e ilustracion por lotes: las muestras de la card cubren estilos `anime-danbooru`, `anime-natural` y `illustration`, lo que permite generar conjuntos de imagenes con consistencia de estilo mediante prompts y seeds.
- Renderizado de tipografia en escena: los ejemplos con letreros y rotulos ("BISTRO DU MARCHE · OUVERT") sugieren utilidad para mockups de marcas, senalizacion y carteleria, aunque la calidad tipografica debe validarse en produccion.
- Prototipado rapido en ComfyUI para estudios de direccion de arte: la aceleracion de 1,94x a 2,4x frente a BF16 permite reducir el ciclo de iteracion de prompts y parametros de muestreo.
- Integracion en entornos de investigacion con VRAM limitada: el checkpoint mixto (9,28 GiB) permite ejecutar generacion a 1024 px en GPUs de 12 GB (por ejemplo, RTX 4070/4080 en Blackwell o superiores con soporte NVFP4), y la variante INT8 (13,45 GiB) en GPUs de 16 GB.
- Comparativa de metodos de cuantizacion: los checkpoints y las metricas LPIPS/DISTS/PSNR sirven como referencia reproducible para evaluar LDLQ frente a RTN en modelos de difusion.

## Benchmarks y rendimiento

Los datos provienen del benchmark de la model card: 100 muestras (5 dominios × 20, a 1024 px, relaciones 1:1, 2:3 y 3:2, 8 pasos, cfg 1.0), medido en una RTX 5090 el 2027-01-01, con referencia BF16 de 24,76 GiB y 5,73 s por imagen.

| Modelo | PSNR ↑ | MS-SSIM ↑ | LPIPS ↓ | DISTS ↓ | Patch LP ↓ | LPIPS max ↓ | Velocidad | Tamano |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `krea2-turbo-int8-rtn` (ref) | 23,55 | 0,8701 | 0,1144 | 0,0435 | 0,2971 | 0,5550 | 2,88 s (1,99x) | 13,16 GiB (53 %) |
| `krea2-turbo-int8-ldlq-64p-mse` | 24,29 | 0,8857 | 0,1014 | 0,0386 | 0,2771 | 0,3183 | 2,96 s (1,94x) | 13,45 GiB (54 %) |
| `krea2-turbo-nvfp4-rtn` (ref) | 17,31 | 0,6703 | 0,2825 | 0,0882 | 0,5156 | 0,6073 | 2,30 s (2,5x aproximado) | no disponible |
| `krea2-turbo-nvfp4mixed-ldlq-64p` | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | 2,37 s (2,42x) | 9,28 GiB (38 %) |

La tabla original queda truncada en la fila de `krea2-turbo-nvfp4mixed-ldlq-64p`; los valores exactos de PSNR, MS-SSIM, LPIPS, DISTS, Patch LP y LPIPS max para esa variante no aparecen en la informacion proporcionada. Las mejoras resumidas en la model card para la variante NVFP4 mixta son LPIPS -13 %, DISTS -10 %, PSNR +1,19 dB y Latent SNR +1,27 dB frente a NVFP4 RTN.

## Requisitos de hardware

- VRAM estimada: 13,45 GiB para la variante INT8 y 9,28 GiB para la variante mixta NVFP4; el modelo BF16 de referencia ocupa 24,76 GiB.
- GPU recomendadas: la variante mixta requiere GPU con soporte NVFP4 (por ejemplo, NVIDIA Blackwell); el benchmark se realizo en RTX 5090.
- GPU de consumo: la variante mixta puede ejecutarse en GPUs de 12 GB con soporte NVFP4; la variante INT8 requiere al menos 16 GB de VRAM.
- Opciones de despliegue: ComfyUI en formato single-file (`diffusion-single-file`) con el pipeline `comfy-dit-quantizer`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de difusion de imagenes).
- Latencia: 2,96 s por imagen en INT8 y 2,37 s por imagen en NVFP4 mixto a 1024 px, 8 pasos y cfg 1.0, medidos en RTX 5090 con 100 muestras.
- Aceleracion frente a BF16: 1,94x (INT8) y 2,42x (mixta).

## Comparativa con modelos similares

| Modelo | Precision | Tamano | Velocidad por imagen | LPIPS ↓ | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Krea-2-Turbo BF16 (referencia) | BF16 | 24,76 GiB | 5,73 s | no disponible | krea-2-community-license | Hugging Face (krea/Krea-2-Turbo) |
| `krea2-turbo-int8-rtn` | INT8 RTN | 13,16 GiB | 2,88 s | 0,1144 | krea-2-community-license | incluido en el repo |
| `krea2-turbo-int8-ldlq-64p-mse` | INT8 LDLQ | 13,45 GiB | 2,96 s | 0,1014 | krea-2-community-license | incluido en el repo |
| `krea2-turbo-nvfp4-rtn` | NVFP4 RTN | no disponible | 2,30 s | 0,2825 | krea-2-community-license | incluido en el repo |
| `krea2-turbo-nvfp4mixed-ldlq-64p` | INT8 + NVFP4 | 9,28 GiB | 2,37 s | no disponible | krea-2-community-license | incluido en el repo |

La comparacion se limita a variantes del mismo modelo base; no se dispone de informacion sobre modelos de difusion alternativos de otros desarrolladores en los datos proporcionados.

## Limitaciones y advertencias

- Licencia `krea-2-community-license`: no es una licencia permisiva generica; antes de uso comercial hay que revisar el PDF enlazado en la model card, cuya contenido no se detalla aqui.
- La variante NVFP4 mixta depende de soporte NVFP4 en GPU (Blackwell); en hardware anterior no sera utilizable, por lo que la variante INT8 es la opcion generalista.
- La cuantizacion introduce perdida de calidad perceptible: el propio autor reporta diferencias LPIPS de 0,1014 frente a BF16 (valor BF16 no disponible), por lo que en produccion conviene validar visualmente las salidas.
- Riesgo de mala generacion de texto y tipografia: aunque los ejemplos muestran rotulos legibles, la correccion ortografica en texto incrustado en imagenes generadas no esta garantizada.
- No hay informacion sobre sesgos del modelo base, filtros de seguridad, idiomas soportados ni limites de contexto, al no estar documentados en la model card.
- El rendimiento reportado se midio en una RTX 5090 a 1024 px con 8 pasos y cfg 1.0; otros valores de cfg, resoluciones a 1536 px o GPUs inferiores pueden cambiar latencia y calidad.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- La model card esta truncada en la tabla de benchmarks, por lo que las metricas de la variante NVFP4 mixta no se pueden verificar numericamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bedovyy/Krea-2-Turbo-INT8
- Modelo base: https://huggingface.co/Comfy-Org/Krea-2
- Krea-2-Turbo original: https://huggingface.co/krea/Krea-2-Turbo
- Repositorio comfy-dit-quantizer: https://github.com/bedovyy/comfy-dit-quantizer
- Licencia krea-2-community-license (PDF): https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf
- Archivo INT8: krea2-turbo-int8-ldlq-64p-mse.safetensors (dentro del repo)
- Archivo NVFP4 mixto: krea2-turbo-nvfp4mixed-ldlq-64p.safetensors (dentro del repo)
