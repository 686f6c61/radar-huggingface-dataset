# BennyDaBall/PiD-1.5-flux2-nvfp4-comfy

## Resumen

PiD 1.5 FLUX.2 NVFP4 es una cuantizacion en NVFP4 del decodificador PiD v1.5 de NVIDIA, adaptada especificamente a la familia de latentes FLUX.2 (128 canales: FLUX.2 dev y Klein 4B/9B). PiD (PixelDiffusion) sustituye la decodificacion VAE tradicional por un decodificador de difusion en espacio de pixeles de 4 pasos que devuelve imagenes a 4x la resolucion del latente de entrada. Este build concreto lo publica BennyDaBall y convierte el repackage bf16 de Comfy-Org en un unico fichero de difusion listo para cargarse con el nodo estandar `UNETLoader` de ComfyUI.

La relevancia practica esta en el tamano: pasa de 2,61 GB en bf16 a 1,09 GB (42% del original) manteniendo las capas criticas para la calidad en bf16 y cuantizando el resto a NVFP4 con grupos de 16. No requiere GPU Blackwell ni parches del nucleo de ComfyUI; funciona en cualquier GPU donde corra el fichero bf16. Combinado con un modelo de primera etapa como FLUX.2 Klein, permite pasar de aproximadamente 1 MP a 5376x3072 en un solo paso, o hasta 7680x4352 con el flujo por teselas.

El modelo es exclusivamente de imagen a imagen (pipeline `image-to-image`) y actua como decodificador/upscaler, no como generador de texto a imagen autonomo: necesita un latente FLUX.2 de entrada y un text encoder Gemma 2 2B IT para las condiciones. La licencia NSCLv1 restringe el uso a investigacion y evaluacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de difusion en espacio de pixeles (PixelDiT) sobre latentes FLUX.2 de 128 canales, destilado a 4 pasos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre latentes de imagen) |
| Tipos de cuantizacion | NVFP4 con tamano de grupo 16; capas criticas para la calidad conservadas en bf16 |
| Idiomas soportados | no disponible (modelo de imagen; el texto lo procesa el encoder Gemma 2 2B IT) |
| Licencia | NSCLv1 (NVIDIA Source Code License v1), solo investigacion y evaluacion no comercial, derivados incluidos |
| Formato de pesos | Fichero unico de difusion (`diffusion-single-file`) para ComfyUI; repo de 1,1 GB |

## Arquitectura y entrenamiento

PiD es un decodificador de difusion que opera directamente en espacio de pixeles en lugar del decodificador VAE convencional: toma el latente de 128 canales producido por un modelo FLUX.2 y lo transforma en imagen a resolucion 4x mediante un sampler de 4 pasos. El modelo base `nvidia/PiD` v1.5 es una version destilada (4-step distill) distribuida por NVIDIA y reempaquetada en bf16 por Comfy-Org bajo el nombre PixelDiT; esta ficha es la conversion de ese repackage a NVFP4.

El proceso de cuantizacion de BennyDaBall aplica NVFP4 (formato de punto flotante de 4 bits con escala por grupo de 16 elementos) a la mayor parte de la red, dejando en bf16 las capas identificadas como criticas para la calidad de reconstruccion. El resultado es un fichero de 1,09 GB frente a los 2,61 GB del bf16, con una decodificacion descrita como mas rapida que el original. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Decodificacion de latentes FLUX.2 (128 canales) a imagen en espacio de pixeles con 4 pasos de difusion.
- Superresolucion 4x en un solo paso: de aproximadamente 1 MP de entrada a 5376x3072 de salida.
- Upscaling por teselas sin costuras hasta 7680x4352 mediante la extension ComfyUI-Latent-Tiled-PiD, con posibilidad de escalar hasta aproximadamente 59 MP segun la model card.
- Sustitucion directa del decodificador VAE en pipelines FLUX.2 dev y Klein 4B/9B.
- Deteccion automatica de latentes de la familia FLUX.2 bajo las etiquetas `flux`/`flux2` en los nodos de ComfyUI.
- Integracion con nodos estandar: `UNETLoader`, `CLIPLoader` (tipo `pixeldit`) y `PiDConditioning` + KSampler de 4 pasos.
- No soporta generacion texto a imagen por si solo, ni tool calling, ni razonamiento multi-paso, ni capacidades de audio o video.

## Casos de uso

- Restauracion y ampliacion de material grafico existente: dado un latente FLUX.2 de baja resolucion, el decodificador devuelve una imagen a 4x con detalle en caras, rotulacion y bokeh, adecuado para recuperar assets antiguos o de baja calidad.
- Postproduccion de renders FLUX.2 en estudio: sustituir el VAE por PiD en el grafo de ComfyUI para obtener entregables a 5376x3072 sin cambiar el modelo generador, manteniendo la coherencia con el latente original.
- Generacion de material para impresion o carteleria: el flujo por teselas alcanza 7680x4352, resolucion suficiente para formatos de gran tamano a densidad moderada.
- Prototipado rapido en investigacion de superresolucion: el fichero de 1,09 GB cabe en GPUs de consumo y permite iterar sobre pipelines de difusion en pixeles sin infraestructura dedicada.
- Evaluacion comparativa de decodificadores: al mantener la semilla y el latente, permite A/B tests controlados entre PiD bf16 y NVFP4 para medir la perdida de calidad de la cuantizacion.
- Ampliacion por regiones de imagenes grandes: con el flujo teselado se puede procesar por bloques una imagen de decenas de megapixeles manteniendo continuidad en los bordes.
- Integracion en herramientas de diseno con ComfyUI como backend: al usar nodos core y no requerir parches, se puede desplegar en instalaciones estandar de ComfyUI 0.32 o superior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta comparaciones cualitativas mediante recortes al 100% (caras, rotulacion y bokeh) entre el build bf16 y el NVFP4 con la misma semilla y el mismo latente, ademas de la reduccion de tamano (2,61 GB a 1,09 GB) y la afirmacion de que decodifica mas rapido que el original bf16, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero de pesos ocupa 1,09 GB, por lo que el consumo adicional depende de la resolucion de salida y del modo (una pasada o teselado).
- GPU recomendadas: cualquier GPU que ejecute el fichero bf16 de PiD; no se exige arquitectura Blackwell pese al uso de NVFP4.
- Cabe en GPU de consumo: si, segun la model card, al no requerir hardware especifico; el limite practico lo marca la resolucion de salida (el modo de una sola pasada colapsa por encima de aproximadamente 4K).
- Opciones de despliegue: ComfyUI 0.32 o superior (probado en 0.33.0) con `UNETLoader`; flujos teselados mediante ComfyUI-Latent-Tiled-PiD, instalable desde ComfyUI Manager o el Comfy Registry.
- Dependencias adicionales: text encoder `gemma_2_2b_it_elm_bf16.safetensors` de Comfy-Org/PixelDiT cargado con `CLIPLoader` tipo `pixeldit`, y `pixel_space_vae.safetensors` en `ComfyUI/models/vae/` para el paso final de decodificacion.
- Latencia y throughput: no disponibles con cifras; la model card solo indica que es mas rapido que el bf16 original.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Resolucion de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PiD 1.5 FLUX.2 NVFP4 (esta ficha) | Decodificador de difusion en pixeles, 4 pasos | 1,09 GB | Hasta 5376x3072 en una pasada; 7680x4352 teselado | NSCLv1, no comercial | Hugging Face, ComfyUI |
| PiD 1.5 FLUX.2 bf16 (Comfy-Org/PixelDiT) | Mismo decodificador sin cuantizar | 2,61 GB | Igual | NSCLv1, no comercial | Hugging Face, ComfyUI |
| PiD 1.5 qwenimage NVFP4 (BennyDaBall) | Mismo decodificador para latentes Qwen-Image | 1,09 GB (equivalente) | No disponible | NSCLv1, no comercial | Hugging Face, ComfyUI |
| VAE estandar de FLUX.2 | Decodificador convolucional de un paso | no disponible | 1x respecto al latente | Segun el modelo base | ComfyUI |

No se dispone de datos de rendimiento cuantitativos para establecer una comparacion numerica con alternativas como SUPIR, Real-ESRGAN o los VAE nativos de FLUX.2.

## Limitaciones y advertencias

- Licencia NSCLv1: uso exclusivamente no comercial, de investigacion y evaluacion; los derivados heredan la restriccion. Revisar la tarjeta de `nvidia/PiD` antes de construir productos sobre el modelo.
- El modo de una sola pasada pierde coherencia por encima de aproximadamente 4K de salida; para resoluciones mayores es obligatorio el flujo teselado.
- Solo procesa latentes de la familia FLUX.2 con 128 canales; no es compatible con latentes de otras familias (para Qwen-Image existe un build separado).
- No es un modelo texto a imagen: requiere un modelo de primera etapa (Klein 4B/9B u otro FLUX.2) y el text encoder Gemma 2 2B IT.
- La cuantizacion NVFP4 puede introducir degradacion sutil en texturas finas o texto pequeno pese a mantener capas criticas en bf16; la model card solo aporta evidencia cualitativa.
- En el flujo teselado, la coherencia a resoluciones muy altas (rango de 59 MP) se atribuye a Klein 9B; con Klein 4B el autor recomienda limitar el uso a los niveles mas exigentes.
- No se han publicado metricas objetivas (PSNR, LPIPS, SSIM) ni evaluaciones de sesgo; al ser un decodificador, los sesgos heredados provienen del modelo generador de primera etapa.
- Proyecto de terceros no afiliado a NVIDIA ni a Comfy-Org; el soporte y las actualizaciones dependen del autor individual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BennyDaBall/PiD-1.5-flux2-nvfp4-comfy
- Modelo base NVIDIA PiD: https://huggingface.co/nvidia/PiD
- Build para Qwen-Image: https://huggingface.co/BennyDaBall/PiD-1.5-qwenimage-nvfp4-comfy
- Paper de PiD: https://arxiv.org/abs/2605.23902
- Repositorio de teselado: https://github.com/BennyDaBall930/ComfyUI-Latent-Tiled-PiD
- Comfy Registry del autor: https://registry.comfy.org/publishers/bennydaball
- Perfil del autor en X: https://x.com/BennyDaBall_OG
- Apoyo al autor: https://ko-fi.com/bennydaball
