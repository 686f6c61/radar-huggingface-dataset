# loom-fun/ernie-research-Beers-SFT-loom

## Resumen

Beers-SFT es un generador de imagenes texto-a-imagen basado en Qwen3-VL que opera en espacio de pixeles, desarrollado por ERNIE Research. Este repositorio concreto, `loom-fun/ernie-research-Beers-SFT-loom`, no es el modelo original sino un paquete de despliegue para Loom, el runtime de ROCm/AMD que permite ejecutar el checkpoint sobre GPUs Radeon. El paquete incluye el checkpoint BF16 original, el tokenizer y los programas compilados necesarios para servir el modelo a traves de un endpoint compatible con la API de imagenes de OpenAI (`/v1/images/generations`).

El modelo subyacente es un transformador multimodal de la familia Qwen3-VL adaptado a la generacion de imagenes en espacio de pixeles, una aproximacion distinta a los modelos de difusion latente convencionales. El paquete esta validado sobre la AMD Radeon AI PRO R9700 (gfx1201) y expone una resolucion de salida de 2048x2048 con 75 pasos de denoising por defecto, con pesos BF16 y solver en FP32. El checkpoint ocupa aproximadamente 10 GB en disco.

La relevancia de este repositorio es fundamentalmente de infraestructura: demuestra la viabilidad de ejecutar un generador de imagenes de gran formato sobre hardware AMD consumer/prosumer mediante el stack Loom, con verificacion byte a byte de reproducibilidad y paridad medible frente a la implementacion de referencia en PyTorch CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen3-VL, generacion texto-a-imagen en espacio de pixeles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 64 slots de texto (incluye prefijo de instruccion fijo) |
| Tipos de cuantizacion | BF16 (pesos), FP32 (solver); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos shards BF16) + tokenizer.json; empaquetado en `weights.loom` y `constants.safetensors` |
| Resolucion de salida | 2048x2048 |
| Pasos de denoising | 75 (preset por defecto) |
| CFG / shift / kappa | 4.0 / 3.0 / 0.35 |
| Tamano en disco | ~10 GB |
| Runtime | Loom (hrx-loom 0.3.0), ROCm, gfx1201 |
| Hardware validado | AMD Radeon AI PRO R9700 |

## Arquitectura y entrenamiento

El modelo subyacente, Beers-SFT de ERNIE Research, se construye sobre Qwen3-VL y genera imagenes directamente en espacio de pixeles en lugar de emplear un autoencoder latente como en los modelos de difusion clasicos. El paquete Loom utiliza el checkpoint BF16 original y el tokenizer del publicador, junto con programas de sampler y constantes posicionales generados especificamente para el runtime. La generacion emplea un solver en FP32 sobre pesos BF16, con un prefijo de instruccion de generacion determinista y un prompt negativo vacio por defecto.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El paper asociado (arXiv:2612.03216) es la referencia para esos detalles. La innovacion tecnica destacable del empaquetado es la integracion de un sampler y constantes posicionales pregenerados dentro del programa Loom, lo que permite ejecucion determinista y reproducible (misma semilla produce el mismo PNG byte a byte).

## Capacidades

- Generacion de imagenes texto-a-imagen a resolucion 2048x2048.
- Generacion determinista con semilla: misma peticion y semilla producen PNG identico byte a byte.
- Salida en base64 (`b64_json`) mediante endpoint compatible con OpenAI (`/v1/images/generations`).
- Validacion de longitud de prompt (64 slots de texto) y de dimensiones de imagen.
- Serializacion de generacion: una imagen por peticion, peticiones concurrentes gestionadas por el servicio.
- Limite de workspace de etapa de 4 GiB.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Generacion de imagenes fotorrealistas de alta resolucion: el preset de 2048x2048 con 75 pasos permite producir imagenes cuadradas de gran formato, adecuadas para ilustracion editorial o material de marketing, con control de semilla para reproducibilidad.
- Pipelines de generacion reproducible en investigacion: la garantia de salida identica byte a byte con la misma semilla facilita la comparacion de experimentos y la auditoria de resultados en entornos cientificos.
- Despliegue sobre hardware AMD: el paquete Loom permite servir el modelo en GPUs Radeon (R9700, gfx1201) sin depender de CUDA, util para equipos con infraestructura AMD.
- Integracion en servicios con API compatible OpenAI: el endpoint `/v1/images/generations` permite sustituir proveedores de generacion de imagenes en aplicaciones existentes sin reescribir el cliente.
- Prototipado de productos de imagen generativa: el arranque con `pipx install` y `loom-fetch` simplifica la puesta en marcha de un servidor local de generacion para demos y pruebas de concepto.
- Evaluacion comparativa de runtimes: la paridad medida (PSNR 31.09 dB, SSIM 0.9394, LPIPS 0.0731 frente a la referencia PyTorch CUDA) sirve para validar portabilidad de modelos entre stacks.

## Benchmarks y rendimiento

Rendimiento medido en AMD Radeon AI PRO R9700 (gfx1201), 2048x2048, 75 pasos, CFG 4.0, shift 3.0, kappa 0.35, desde la peticion HTTP hasta la recepcion de la imagen:

| Build de Loom | Primera peticion | Peticion en caliente |
|---|---:|---:|
| Programa ajustado anterior | 151.616 s | 150.952 s |
| Programa publicado | 145.375 s | 144.899 s |

Prueba separada de cuatro pasos con alternancia de bloques (medianas en caliente): 8.187 s y 7.961 s; las ocho imagenes PNG coincidieron byte a byte.

Comparacion con la misma semilla (seed 2026, mismo muestreo Philox, mismas opciones de sampler) frente a la implementacion de referencia BF16 en Transformers con PyTorch CUDA sobre RTX 5060 Ti:

| Prompt | PSNR ↑ | SSIM ↑ | LPIPS ↓ |
|---|---:|---:|---:|
| Taipei night market after rain | 31.09 dB | 0.9394 | 0.0731 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint ocupa ~10 GB en disco y el programa impone un limite de workspace de etapa de 4 GiB, lo que sugiere un requisito de VRAM en el entorno de 16-24 GB para BF16 a 2048x2048.
- GPU validada: AMD Radeon AI PRO R9700 (gfx1201).
- Referencia de paridad ejecutada en NVIDIA RTX 5060 Ti con PyTorch CUDA (implementacion del publicador, no el paquete Loom).
- No se documenta compatibilidad con otras GPU AMD ni con GPU NVIDIA en el runtime Loom.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` para materializar el paquete, `loom-serve --device=amdgpu --pool_backing=fixed` para servir.
- Latencia: ~145 s por imagen en caliente a 2048x2048 y 75 pasos en R9700; ~8 s en la prueba de cuatro pasos.
- Throughput: generacion serializada, una imagen por peticion; no se documenta procesamiento por lotes.

## Comparativa con modelos similares

| Modelo | Base | Resolucion | Contexto texto | Licencia | Hardware |
|---|---|---|---|---|---|
| Beers-SFT (paquete Loom) | Qwen3-VL, pixel-space | 2048x2048 | 64 slots | Apache 2.0 | AMD R9700 (gfx1201) |
| Modelos de difusion latente convencionales (SDXL, Flux) | UNet / DiT + VAE | hasta 1024-2048 | ~77-512 tokens | variable | NVIDIA/AMD |
| Implementacion de referencia Beers-SFT (Transformers + CUDA) | Qwen3-VL, pixel-space | 2048x2048 | 64 slots | Apache 2.0 | NVIDIA RTX 5060 Ti |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales y de despliegue.

## Limitaciones y advertencias

- El repositorio es un paquete de despliegue, no el modelo original; para detalles de entrenamiento y sesgos debe consultarse el repositorio `ernie-research/Beers-SFT` y el paper.
- No se documentan sesgos conocidos ni evaluaciones de sesgo en la informacion disponible.
- Riesgo de alucinacion visual (artefactos, incoherencias en la imagen generada) no cuantificado; la paridad medida (PSNR 31.09 dB) indica divergencia no trivial frente a la referencia en el caso del zorro a resolucion completa.
- Limitacion de prompt: 64 slots de texto incluyendo prefijo fijo, lo que restringe prompts largos.
- Generacion serializada y una imagen por peticion; no apto para alto throughput sin escalado horizontal.
- Compatibilidad de hardware restringida al stack Loom sobre gfx1201; no se garantiza funcionamiento en otras GPU.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y de los programas Loom empaquetados.
- El limite de workspace de 4 GiB puede restringir configuraciones de resolucion o pasos superiores al preset.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-fun/ernie-research-Beers-SFT-loom
- Modelo base: https://huggingface.co/ernie-research/Beers-SFT
- Revision de los ficheros fuente: https://huggingface.co/ernie-research/Beers-SFT/tree/1bf1e1415693f4143c0353bd76747f48361cbdd5
- Paper de Beers: https://arxiv.org/abs/2612.03216
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
