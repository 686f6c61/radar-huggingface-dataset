# FrugalSDCPP/Boogu-Image-Edit-Turbo-INT8-INT4

## Resumen

Boogu Image Edit Turbo INT8/INT4 es una cuantizacion no oficial del modelo de edicion de imagen Boogu/Boogu-Image-0.1-Edit-Turbo (version hotfix-1k-20260708), publicada por FrugalSDCPP. El modelo permite modificar una imagen existente mediante instrucciones en lenguaje natural —por ejemplo, cambiar la estacion del ano manteniendo los sujetos— y esta pensado para ejecutarse en ordenadores de consumo con los pesos reducidos a 8 o 4 bits.

La ficha corresponde a dos ficheros safetensors en formato `comfy_quant` (convrot) de ComfyUI: una variante INT8 de 11,37 GB y otra INT4 de 6,76 GB, derivadas de los pesos bf16 originales de 20,59 GB. La inferencia se realiza con FrugalSDCPP (stable-diffusion.cpp), una herramienta de ejecucion local orientada a hardware modesto. La relevancia radica en que reduce a un tercio aproximadamente el peso del modelo bf16 y permite editar imagenes en tarjetas graficas de 2 a 6 GB de VRAM.

La cuantizacion fue generada por terceros y no cuenta con el respaldo de los autores del modelo original. La licencia Apache 2.0 se mantiene igual que en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusion para image-to-image; se ejecuta como UNet/diffusion model en stable-diffusion.cpp) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | INT8 y INT4 (discreta, planificada como cuantizacion de pesos; layout `comfy_quant` convrot) |
| Idiomas soportados | No disponible (las instrucciones se escriben en texto libre; la model card solo muestra ejemplos en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos ficheros: int8 11,37 GB e int4 6,76 GB) |

## Arquitectura y entrenamiento

El modelo base Boogu-Image-0.1-Edit-Turbo es un modelo de difusion de edicion de imagen condicionada por texto, de tipo image-to-image. La model card del repositorio cuantizado no proporciona detalles sobre la arquitectura interna (UNet, transformer, DiT), el numero de parametros, el dataset de entrenamiento o si se empleo RLHF/DPO. Se conoce que la inferencia se ejecuta con 4 pasos, CFG 1 y sampler euler, lo que indica un modelo destilado para pocos pasos, y que la resolucion nominal es 1024x1024.

La aportacion principal del repositorio es la cuantizacion: `FrugalSDCPP` toma el fichero bf16 oficial de Comfy-Org (20,59 GB) y genera variantes INT8 e INT4 en el layout `comfy_quant` (convrot) de ComfyUI. Se incluyen sumas SHA256 para verificar la integridad de los ficheros. No se detalla la tecnica exacta de cuantizacion (por ejemplo, per-channel o per-tensor) ni su impacto cuantitativo en calidad.

## Capacidades

- Edicion de imagen guiada por texto mediante image-to-image: aplicar cambios descritos en lenguaje natural manteniendo elementos concretos de la imagen original.
- Condicionamiento textual mediante el codificador Qwen3-VL 8B (requiere el fichero cuantizado `qwen3vl_8b_fsdcpp_int4.safetensors`).
- Inferencia en 4 pasos con CFG 1 y sampler euler, lo que reduce el tiempo de generacion.
- Resolucion nominal de 1024x1024; se han publicado ejemplos a 512x512 con seed 0.
- Ejecucion local en Windows y Linux mediante FrugalSDCPP 0.3.0 o superior.
- No se mencionan capacidades de tool calling, agentes, vision de salida ni modos de razonamiento.

## Casos de uso

- Edicion fotografica asistida en tarjetas de gama baja: con el fichero INT4 (6,76 GB), el modelo cabe en GPUs de 2 a 6 GB de VRAM y permite aplicar cambios esteticos (nieve, iluminacion, estaciones) en 322 s a 512x512 en una GeForce GT 1030 de 2 GB.
- Prototipado rapido de variantes de una imagen: con 4 pasos y CFG 1 es viable generar varias propuestas de edicion (mismo encuadre, distintos cambios) en un flujo local sin depender de servicios en la nube.
- Retoque de producto en catalogos: sustituir el fondo o la iluminacion manteniendo el objeto —el ejemplo de la model card conserva el zorro— para generar variantes de una misma ficha de producto.
- Automatizacion creativa con stable-diffusion.cpp: integrar la edicion en scripts de FrugalSDCPP o pipelines propios en Linux para procesar lotes de imagenes con una instruccion fija.
- Reduccion de huella en equipos con RAM limitada: el INT4 permite ejecutar la edicion en un PC con 64 GB de RAM y una GPU integrada o de gama baja, sin necesidad de aceleradores de datacenter.
- Evaluacion de cuantizaciones en laboratorio: comparar INT8 frente a INT4 para medir perdida de fidelidad en detalles finos frente a los pesos bf16 de 20,59 GB de Comfy-Org.
- Uso en entornos de escritorio sin conectividad: la ejecucion local con Apache 2.0 permite procesar imagenes privadas sin enviar datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medida objetiva publicada es el tiempo de generacion del fichero INT4 a 512x512 y 4 pasos:

| Hardware | Tiempo INT4 (512x512, 4 pasos) |
|---|---|
| GeForce GT 1030 (2 GB), Core i3-12100F, 64 GB RAM | 322 s |

No se han medido tiempos sin GPU ni resultados de la variante INT8.

## Requisitos de hardware

- VRAM estimada: con el fichero INT4 (6,76 GB) cabe en GPUs de 2 a 6 GB de VRAM segun la model card; el INT8 (11,37 GB) esta orientado a PCs con 32 GB de RAM o GPU con mayor memoria. La model card no indica VRAM por paso ni el impacto del codificador Qwen3-VL 8B cuantizado a INT4.
- GPU recomendadas: la model card solo menciona una GeForce GT 1030 de 2 GB como caso de referencia y no recomienda modelos superiores; no se proporcionan datos para A100, H100, RTX 4090 ni similares.
- Compatibilidad con GPU de consumo: si, el INT4 esta disenado para 2-6 GB de VRAM.
- Opciones de despliegue: FrugalSDCPP 0.3.0 o superior (Windows y Linux); los pesos usan el layout `comfy_quant` (convrot) de ComfyUI y se han verificado unicamente en FrugalSDCPP. No se indica soporte de vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 322 s por imagen a 512x512 con 4 pasos en GT 1030 2 GB (INT4). No hay datos para INT8 ni para GPUs superiores.
- Dependencias adicionales obligatorias: codificador de texto `qwen3vl_8b_fsdcpp_int4.safetensors` (repositorio Text-Encoders-INT8-INT4 de FrugalSDCPP) y VAE `ae.safetensors` (repositorio VAE de FrugalSDCPP).

## Comparativa con modelos similares

| Modelo / fichero | Tipo | Tamano | Pasos / ajuste | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Boogu Image Edit Turbo INT8 (esta ficha) | Cuantizacion no oficial bf16 -> INT8 | 11,37 GB | 4 pasos, CFG 1, euler | Apache 2.0 | FrugalSDCPP (verificado solo ahi) | No publicado |
| Boogu Image Edit Turbo INT4 (esta ficha) | Cuantizacion no oficial bf16 -> INT4 | 6,76 GB | 4 pasos, CFG 1, euler | Apache 2.0 | FrugalSDCPP (verificado solo ahi) | 322 s a 512x512 en GT 1030 |
| Boogu Image Edit Turbo bf16 (Comfy-Org) | Pesos oficiales | 20,59 GB | No disponible | Apache 2.0 | Comfy-Org, fichero unico | No publicado |
| Otros modelos de edicion de imagen | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa solo puede establecerse frente a las tres variantes del mismo modelo base, ya que la informacion disponible no incluye datos de alternativas de edicion de imagen (por ejemplo, instructores de edicion o modelos tipo diffusion-image-to-image) con parametros, contexto o licencia comparables.

## Limitaciones y advertencias

- La cuantizacion no ha sido publicada por los autores originales de Boogu y no cuenta con su respaldo. Cualquier diferencia de calidad frente a los pesos bf16 debe atribuirse a la cuantizacion, no al modelo.
- La model card advierte que con INT4 los detalles pequenos pueden diferir respecto del original; INT8 es la variante indicada cuando se prima la fidelidad.
- Los ficheros se han verificado unicamente en FrugalSDCPP; hay riesgo de incompatibilidad con ComfyUI u otros runners, pese a usar el layout `comfy_quant` (convrot).
- Los pesos se ofrecen "tal cual", sin garantia de ningun tipo; las exclusiones de garantia y limitaciones de responsabilidad de Apache 2.0 se aplican en su totalidad, tambien en favor de los autores originales.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni rendimiento en instrucciones en castellano: la unica instruccion de ejemplo esta en ingles.
- Riesgo de alucinacion visual: no se documenta el comportamiento del modelo ante instrucciones ambiguas o cambios incompatibles con la imagen de entrada.
- El tiempo de generacion de referencia es muy alto (322 s a 512x512 en una GPU de 2 GB); no hay datos que permitan estimar latencia en produccion con hardware superior.
- Depende de dos ficheros adicionales (codificador Qwen3-VL 8B cuantizado y VAE) que deben obtenerse de repositorios separados de FrugalSDCPP.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FrugalSDCPP/Boogu-Image-Edit-Turbo-INT8-INT4
- Modelo base: https://huggingface.co/Boogu/Boogu-Image-0.1-Edit-Turbo
- Pesos bf16 oficiales (Comfy-Org): https://huggingface.co/Comfy-Org/Boogu-Image/blob/main/diffusion_models/boogu_image_edit_turbo_hotfix_1k_20260708_bf16.safetensors
- Codificadores de texto cuantizados: https://huggingface.co/FrugalSDCPP/Text-Encoders-INT8-INT4
- VAE: https://huggingface.co/FrugalSDCPP/VAE
- Herramienta FrugalSDCPP: https://github.com/Rogala/FrugalSDCPP
