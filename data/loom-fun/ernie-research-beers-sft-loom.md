# loom-fun/ernie-research-Beers-SFT-loom

## Resumen

`ernie-research-Beers-SFT-loom` es un paquete de despliegue para Loom del modelo ERNIE Research Beers-SFT, un generador de imagenes en espacio de pixeles basado en Qwen3-VL y publicado por el usuario loom-fun. No es un modelo nuevo: reempaqueta el checkpoint BF16 original de `ernie-research/Beers-SFT` junto con su tokenizador y los programas de inferencia necesarios para ejecutarlo sobre GPUs AMD mediante el runtime Loom (hrx-system, ROCm).

El paquete expone generacion texto-a-imagen a traves de un endpoint compatible con la API de OpenAI (`/v1/images/generations`) servido por `loom-serve`, y anade un conjunto de programas de edicion de imagen con una unica referencia. Su relevancia es de nicho pero concreta: permite ejecutar un generador de imagenes de ~10 GB en disco sobre una AMD Radeon AI PRO R9700 (gfx1201) con resultados deterministas por semilla y verificacion byte a byte, un escenario poco cubierto por los stacks habituales centrados en CUDA.

El modelo se publica bajo licencia Apache 2.0, con fecha de creacion y actualizacion en diciembre de 2026, cero descargas y un like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base se describe como generador de imagenes en espacio de pixeles basado en Qwen3-VL) |
| Parametros totales | No disponible (el checkpoint ocupa aproximadamente 10 GB en disco en BF16) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible; el servicio admite 64 slots de texto, incluido el prefijo de instruccion |
| Tipos de cuantizacion | No disponible; el paquete usa pesos BF16 con solver FP32 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Dos shards de pesos mas tokenizador, gestionados por `loom-fetch`; ficheros `model.json`, `model.json.lock`, `info.json`, `program/`, `weights.loom`, `constants.safetensors` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. La model card lo describe como un generador de imagenes en espacio de pixeles basado en Qwen3-VL, lo que sugiere un backbone multimodal de la familia Qwen3-VL adaptado a difusion o denoising iterativo en pixeles, pero no se proporcionan capas, atencion, numero de parametros ni composicion del dataset de entrenamiento.

El paquete Loom si documenta el proceso de inferencia: denoising de 75 pasos con CFG 4.0, shift 3.0 y kappa 0.35 para 2048x2048, con pesos BF16 y solver FP32. El modo edicion usa CFG dual (texto 6.0, referencia 1.25) sobre 75 pasos con shift 6.0, y recibe como prompt el RGB en hexadecimal de la imagen de referencia seguido de la instruccion. No hay informacion sobre RLHF, DPO ni datos de entrenamiento.

## Capacidades

- Generacion texto-a-imagen a resolucion 2048x2048 con prompt negativo vacio y prefijo de instruccion determinista.
- Salida PNG determinista con semilla: la misma peticion y semilla reproducen la imagen byte a byte.
- Edicion de imagen con una unica referencia (programa `edit`), validada extremo a extremo a 256x256; la paridad a resolucion completa frente al camino de edicion del publicador no esta medida.
- Servicio HTTP compatible con OpenAI en `/v1/images/generations`, con validacion de longitud de prompt (64 slots) y de dimensiones.
- Serializacion de peticiones: una imagen por peticion, sin concurrencia.
- Descubrimiento por Lemonade como `Beers-SFT-Loom` en Radeon AI PRO R9700.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni vision mas alla del uso de Qwen3-VL como backbone.

## Casos de uso

- Generacion de imagenes fotorrealistas en entornos AMD: el paquete permite servir Beers-SFT en una Radeon AI PRO R9700 sin stack CUDA, con tiempos medidos de ~145 s por imagen de 2048x2048 a 75 pasos.
- Prototipado de pipelines texto-a-imagen con API compatible OpenAI: cualquier cliente que hable con `/v1/images/generations` puede apuntar a `loom-serve` en localhost:8080 y obtener PNG en base64.
- Edicion de imagen con una referencia: el programa `edit` acepta una imagen de referencia codificada en RGB hexadecimal y una instruccion, util para tareas de restilizado o modificacion guiada; conviene limitarlo a resoluciones reducidas hasta que se mida la paridad a resolucion completa.
- Validacion reproducible en CI: el repositorio incluye `test/image_check.py` con digests PNG y RGB, apto para comprobar que una actualizacion del runtime no altera la salida.
- Investigacion sobre inferencia determinista en GPUs AMD: el paquete documenta comparaciones con la implementacion BF16 de Transformers en PyTorch CUDA (PSNR 31.09 dB, SSIM 0.9394, LPIPS 0.0731 en el caso del mercado nocturno de Taipei).
- Evaluacion de calidad de generacion en espacio de pixeles: al servir el checkpoint BF16 original sin cuantizar, es adecuado para medir fidelidad frente a la referencia del publicador.

## Benchmarks y rendimiento

Tiempos medidos en AMD Radeon AI PRO R9700 (gfx1201), 2048x2048, 75 pasos, CFG 4.0, shift 3.0, kappa 0.35, desde la peticion HTTP hasta la recepcion de la imagen:

| Build de Loom | Primera peticion | Peticion en caliente |
|---|---:|---:|
| Programa ajustado anterior | 151.616 s | 150.952 s |
| Programa publicado | 145.375 s | 144.899 s |

Prueba separada de cuatro pasos con alternancia de bloques: medianas en caliente de 8.187 s y 7.961 s, con los ocho PNG identicos byte a byte.

Comparacion con la misma semilla frente a la implementacion BF16 de Transformers en PyTorch CUDA sobre RTX 5060 Ti (un par de imagenes):

| Prompt | PSNR | SSIM | LPIPS |
|---|---:|---:|---:|
| Taipei night market after rain | 31.09 dB | 0.9394 | 0.0731 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint ocupa aproximadamente 10 GB en disco en BF16 y el programa de imagen impone un limite de workspace de etapa de 4 GiB.
- GPU validada: AMD Radeon AI PRO R9700 (gfx1201), con presets `image-r9700`, `image-2mp-gfx1201-32gb` y `edit-2mp-gfx1201-32gb`.
- No hay datos de ejecucion en GPUs NVIDIA ni en GPUs de consumo; el paquete esta orientado a AMD via Loom.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` para materializar el paquete y `loom-serve --device=amdgpu --pool_backing=fixed --listen=127.0.0.1:8080 --model=beers-sft/model.json --preset=image-r9700`.
- Latencia: ~145 s por imagen de 2048x2048 a 75 pasos en R9700; ~8 s en la prueba de cuatro pasos.
- Throughput: generacion serializada, una imagen por peticion.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos de parametros, contexto o rendimiento. Como referencia interna, el propio paquete se compara contra la implementacion BF16 de Transformers del publicador ejecutada en PyTorch CUDA sobre RTX 5060 Ti, con los valores de PSNR, SSIM y LPIPS indicados arriba.

## Limitaciones y advertencias

- El paquete solo esta validado en AMD Radeon AI PRO R9700 (gfx1201); no hay evidencia de funcionamiento en otras GPUs.
- Generacion serializada y una sola imagen por peticion: no apto para cargas concurrentes sin escalado horizontal.
- El modo edicion solo se ha probado extremo a extremo a 256x256; la paridad a resolucion completa frente al camino del publicador no esta medida.
- Prompt negativo vacio y prefijo de instruccion fijo: no hay control fino mediante prompt negativo.
- Limite de 64 slots de texto, incluido el prefijo, lo que restringe prompts largos.
- Salida determinista por semilla, pero dependiente del build de Loom y del preset; cambios de runtime pueden alterar los digests.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion del modelo base.
- Licencia Apache 2.0, sin restricciones comerciales documentadas en la informacion disponible, pero el modelo base es de terceros (`ernie-research/Beers-SFT`) y conviene verificar su licencia original.
- Repositorio con cero descargas y un like: ecosistema muy reducido, sin garantia de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/loom-fun/ernie-research-Beers-SFT-loom
- Modelo base: https://huggingface.co/ernie-research/Beers-SFT
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Paper referenciado en tags: arxiv:2612.03216 (no verificado en la busqueda web)
- Informe de benchmark del paquete: `REPORT.md` en el repositorio del paquete
- Los resultados de busqueda web devueltos corresponden a Loom (loom.com, grabador de pantalla) y Loom (loom.fr, marca de ropa), sin relacion con este paquete.
