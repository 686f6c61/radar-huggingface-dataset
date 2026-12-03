# chrishabh2002/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen

Qwen-Image-2.1-Uncensored-Omni-Quantized es una familia de pesos cuantizados del modelo de difusion Qwen-Image-2.1 de Alibaba Qwen, publicada por el usuario chrishabh2002 (ChatR Labs). Sobre el modelo base se ha fusionado un adaptador LoRA de rango 128 ("Omni") a fuerza 1.0, lo que da lugar a una variante sin filtros de contenido orientada tanto a generacion texto-a-imagen como a edicion de imagenes. El repositorio distribuye exclusivamente los pesos del transformer en multiples formatos cuantizados (GGUF, FP8, INT8, NVFP4, NF4 y BF16), no el pipeline completo.

El modelo resuelve el problema de ejecutar un generador de imagenes de gran tamano en hardware con VRAM limitada: el transformer en BF16 ocupa 14,23 GB, pero las variantes GGUF Q4_0 y NVFP4 lo reducen a unos 4,2 GB, y la variante NF4 para Diffusers a 3,67 GB. Con 7.115 millones de parametros en el transformer, el modelo se posiciona en la gama alta de los modelos de difusion abiertos para generacion y edicion de imagenes.

La relevancia actual radica en la combinacion de tres factores: la eliminacion de la censura del modelo base, la disponibilidad de pesos en formatos nativos para ComfyUI y Diffusers, y la publicacion de LoRAs Turbo que reducen la inferencia de 35 pasos con CFG 5.0 a 8 pasos o incluso 4 pasos con CFG 1.0, acelerando la generacion entre 6 y 7 veces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (modelo base Qwen-Image-2.1) con adaptador LoRA rango 128 fusionado |
| Parametros totales | 7.115.124.736 (transformer) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, GGUF (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0), FP8 E4M3, FP8 torchao, INT8 ConvRot, INT8 bitsandbytes, NVFP4, NF4 |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (license: other) |
| Formato de pesos | safetensors y GGUF |
| Tamano del repositorio | 93,2 GB |
| Pipeline | text-to-image (con capacidad de image-editing) |
| Libreria | diffusers |
| Descargas | 290 |
| Fecha de creacion | 2026-12-02 |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen-Image-2.1, un modelo de difusion de tipo transformer para generacion y edicion de imagenes. Sobre el modelo base se entrena un adaptador LoRA de rango 128 denominado "Omni", que se fusiona a fuerza 1.0 y posteriormente se cuantiza. Esta tecnica permite modificar el comportamiento del modelo base (eliminacion de la censura y capacidad de edicion) sin reentrenar el transformer completo, manteniendo la estructura original y reduciendo el coste de adaptacion.

El repositorio no incluye el text encoder, el procesador ni el VAE; estos deben tomarse del repositorio base Qwen/Qwen-Image-2.1. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Como innovacion destacable, se publican LoRAs Turbo de 8 y 4 pasos (CFG 1.0) que permiten reducir drasticamente el numero de pasos de inferencia frente a los 35 pasos con CFG 5.0 del flujo estandar.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con el transformer cuantizado.
- Edicion de imagenes (image-editing), segun los tags y las notas de calidad del repositorio.
- Generacion acelerada mediante LoRAs Turbo: 8 pasos o 4 pasos con CFG 1.0, frente a 35 pasos con CFG 5.0.
- Variante "uncensored": el adaptador Omni elimina los filtros de contenido del modelo base.
- Compatibilidad con ComfyUI (workflows incluidos para 8 pasos Turbo y 35 pasos) y con Diffusers.
- Carga en Diffusers mediante `from_single_file` para los GGUF, o `from_pretrained` para la carpeta BF16.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo thinking; se trata de un modelo generativo de imagenes.

## Casos de uso

- Generacion de imagenes en hardware de consumo: usar la variante GGUF Q4_0 (4,20 GB) o NF4 (3,67 GB) permite ejecutar el transformer en GPUs con 8-12 GB de VRAM, manteniendo el text encoder y el VAE del modelo base.
- Edicion de imagenes por lotes: la capacidad de image-editing junto con los workflows de ComfyUI permite automatizar retoques y transformaciones sobre conjuntos de imagenes en pipelines por lotes.
- Prototipado rapido de conceptos visuales: con la LoRA Turbo de 4 pasos y CFG 1.0 se obtienen borradores en una fraccion del tiempo del flujo de 35 pasos, adecuado para iteracion creativa.
- Produccion artistica sin restricciones de contenido: la variante uncensored es adecuada para proyectos creativos que requieran tematicas que el modelo base filtra, asumiendo la responsabilidad legal del uso.
- Integracion en ComfyUI para estudios de diseno: los archivos FP8 e INT8 ConvRot (unos 7,1-7,3 GB) aprovechan las operaciones de cuantizacion nativas de ComfyUI con buena fidelidad.
- Despliegue en Diffusers para investigacion: la variante FP8 torchao (7,12 GB) ofrece la mejor fidelidad dentro de Diffusers, util para experimentos que requieran integracion con codigo Python.
- Generacion de imagenes de alta fidelidad en servidores: BF16 GGUF o BF16 safetensors (14,23 GB) para entornos con VRAM suficiente (A100, H100) donde la calidad es prioritaria.

## Benchmarks y rendimiento

El repositorio menciona la publicacion de resultados de benchmark para los pasos de entrenamiento 32.000 y 90.000 (actualizacion del 2026-11-13), pero los valores numericos no estan incluidos en la informacion proporcionada. Tampoco se detallan metricas como FID, CLIP score o comparaciones cuantitativas entre variantes mas alla de la nota cualitativa de que NVFP4 tiene "claramente menor calidad" que el resto.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el transformer segun cuantizacion: BF16 14,23 GB; Q8_0 7,69 GB; Q6_K 6,00 GB; Q5_K_M 5,21 GB; Q4_K_M 4,47 GB; Q4_0 4,20 GB; FP8 E4M3 7,12 GB; INT8 ConvRot 7,26 GB; NVFP4 4,20 GB; NF4 3,67 GB; INT8 bitsandbytes 7,12 GB.
- A la VRAM del transformer hay que sumar la del text encoder, el VAE y el procesador, que se toman del modelo base y no se incluyen en este repositorio.
- GPU recomendadas: A100 o H100 para BF16 y maxima fidelidad; RTX 4090 (24 GB) para cualquier variante con holgura; GPUs de 8-12 GB para las variantes Q4_0, Q4_K_M o NF4.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando las cuantizaciones de 4 bits, siempre que se anada la memoria del text encoder y el VAE.
- Opciones de despliegue: ComfyUI (GGUF, FP8, INT8 ConvRot, NVFP4), Diffusers con `gguf`, `torchao` o `bitsandbytes` segun la variante, y carga directa de BF16 con `from_pretrained`.
- Latencia y throughput: no se proporcionan cifras absolutas; la LoRA Turbo de 8 pasos es aproximadamente 6-7 veces mas rapida que el flujo de 35 pasos con CFG 5.0, y la de 4 pasos reduce aun mas el coste.

## Comparativa con modelos similares

No se dispone de datos de rendimiento cuantitativos de este modelo ni de alternativas en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros (transformer) | Formatos | Licencia | Notas |
|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Omni-Quantized | 7.115 M | GGUF, FP8, INT8, NVFP4, NF4, BF16 | qwen-research | Variante uncensored con LoRA Omni y Turbo LoRAs |
| Qwen-Image-2.1 (base) | no disponible | safetensors | qwen-research | Modelo original con filtros de contenido |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- La licencia es qwen-research (license: other), lo que impone restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de cualquier despliegue en produccion.
- La variante uncensored elimina los filtros de contenido del modelo base, lo que traslada al usuario la responsabilidad legal y etica sobre las imagenes generadas.
- NVFP4 presenta una calidad claramente inferior al resto de variantes, segun las propias notas del autor.
- La variante INT8 bitsandbytes solo admite edicion de imagenes, no generacion texto-a-imagen.
- Los archivos FP8 E4M3, INT8 ConvRot y NVFP4 son exclusivos de ComfyUI; los FP8 torchao, NF4 e INT8 bitsandbytes son exclusivos de Diffusers.
- El repositorio no incluye text encoder, procesador ni VAE; una instalacion incompleta del modelo base impide la inferencia.
- No se documentan sesgos especificos, pero al tratarse de un modelo sin censura es previsible que reproduzca sesgos y estereotipos del dataset de entrenamiento original.
- Riesgo de alucinacion visual y de artefactos en las imagenes generadas, especialmente con cuantizaciones agresivas de 4 bits.
- No se dispone de informacion sobre idiomas soportados ni sobre el comportamiento del modelo con prompts en castellano.
- El modelo esta fechado en diciembre de 2026 y cuenta con solo 290 descargas, por lo que la validacion comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chrishabh2002/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- LoRA Turbo 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
- Playground: https://thechatr.ai/playground
- Chatr AI: https://thechatr.ai
- Workflows de ComfyUI: carpeta ComfyUI_workflows del repositorio
- Checksums de integridad: archivo SHA256SUMS del repositorio
