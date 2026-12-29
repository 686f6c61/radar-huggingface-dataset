# FrugalSDCPP/Boogu-Image-Turbo-INT8-INT4

## Resumen

Boogu-Image-Turbo-INT8-INT4 es una cuantizacion no oficial del modelo de generacion de imagenes Boogu/Boogu-Image-0.1-Turbo (version hotfix-20260625), publicada por FrugalSDCPP para reducir el peso del modelo original en bf16 (20,59 GB) a ficheros de 11,37 GB (int8) y 6,76 GB (int4). El objetivo es ejecutar un pipeline text-to-image completo en equipos de consumo, incluidas tarjetas graficas con 2-6 GB de VRAM o PCs con 32 GB de RAM.

La cuantizacion emplea el layout `comfy_quant` (convrot) de ComfyUI y se ha disenado para FrugalSDCPP, una aplicacion gratuita para Windows y Linux (version 0.3.0 o superior) que funciona como alternativa a ComfyUI. El modelo base se ejecuta con 4 pasos de inferencia, CFG 1 y sampler euler a una resolucion nominal de 1024x1024.

Es relevante porque permite probar un modelo de difusion transformer en hardware muy limitado: el autor reporta 151 segundos por imagen 512x512 en 4 pasos con una GeForce GT 1030 de 2 GB. La licencia Apache 2.0 se mantiene respecto al original, aunque el repositorio no cuenta con respaldo oficial de los autores del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (text-to-image), formato safetensors con layout `comfy_quant` (convrot) |
| Parametros totales | No disponible |
| Parametros activos | No aplicable |
| Longitud de contexto | No aplicable (text-to-image) |
| Tipos de cuantizacion | int8, int4, bf16 (original) |
| Idiomas soportados | No disponible (prompts en ingles en los ejemplos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`boogu_image_turbo_hotfix_fsdcpp_int8.safetensors`, `boogu_image_turbo_hotfix_fsdcpp_int4.safetensors`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Boogu-Image-0.1-Turbo original; el repositorio de cuantizacion no proporciona detalles sobre la arquitectura interna, el dataset de entrenamiento, el numero de tokens ni si se aplico RLHF o DPO. La innovacion de esta version es exclusivamente la cuantizacion a int8 e int4 mediante el layout `comfy_quant` de ComfyUI, generado con FrugalSDCPP a partir del fichero bf16 oficial (20,59 GB) alojado en Comfy-Org/Boogu-Image.

El segmentacion en dos ficheros responde al compromiso precision/memoria: el int8 (11,37 GB) se recomienda para PCs con 32 GB de RAM o GPU potente, mientras que el int4 (6,76 GB) se orienta a GPUs con 2-6 GB de VRAM o sistemas con poca RAM. Los ficheros incluyen checksums en `SHA256SUMS`.

## Capacidades

- Generacion de imagenes foto-realistas a partir de prompts de texto (ejemplo: "a red fox standing on a mossy stone in a forest, morning light, photo").
- Inferencia rapida con 4 pasos, CFG 1 y sampler euler.
- Ejecucion en hardware de consumo (GPU con 2-6 GB VRAM o inferior con int4).
- Resoluciones de 512x512 y nominal de 1024x1024.
- Requiere text encoder externo Qwen3-VL 8B en int4 (`qwen3vl_8b_fsdcpp_int4.safetensors`) y VAE (`ae.safetensors`).
- No soporta tool calling ni agentes (es un modelo de difusion puro).

## Casos de uso

- **Generacion de imagenes en PC con GPU integrada o de gama baja**: usando el fichero int4 (6,76 GB), el modelo cabe en una GeForce GT 1030 de 2 GB con 151 s por imagen 512x512 en 4 pasos, lo que permite prototipar sin servidores dedicados.
- **Prototipado local de pipelines text-to-image para desarrolladores**: la integracion con FrugalSDCPP (Windows/Linux, version 0.3.0+) evita la instalacion de ComfyUI y permite poner los ficheros en las carpetas `models/diffusion_models`, `models/text_encoders` y `models/vae` y pulsar Start.
- **Evaluacion de producto en equipos con 32 GB de RAM**: el fichero int8 (11,37 GB) conserva mayor fidelidad al original y permite comparar resultados con el bf16 en maquinas sin GPU dedicada.
- **Creacion de recursos graficos de baja resolucion (512x512)**: imagenes para prototipos de UI, avatares o pruebas de concepto generadas en 4 pasos con CFG 1.
- **Investigacion sobre cuantizacion de modelos de difusion**: los ficheros int8/int4 permiten medir el impacto de la cuantizacion (ver ejemplo int4 en `example.png`) frente al bf16 original de Comfy-Org.
- **Generacion offline en entornos sin acceso a APIs externas**: al ser un ejecutable local sobre pesos safetensors, no requiere enviar prompts a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unicos datos medidos por el autor:

| Prueba | Hardware | Tiempo |
|---|---|---|
| int4, 512x512, 4 pasos | GeForce GT 1030 2 GB, Core i3-12100F, 64 GB RAM | 151 s |
| int4 sin GPU | no medido | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: con el fichero int4 (6,76 GB) cabe en GPUs de 2-6 GB; con int8 (11,37 GB) se recomienda 32 GB de RAM o GPU potente.
- GPU recomendadas: GeForce GT 1030 2 GB (verificado por el autor con int4); no se aportan datos para A100, H100 o RTX 4090.
- Cabe en consumer GPU: si, confirmado en GT 1030 2 GB con int4.
- Opciones de despliegue: FrugalSDCPP 0.3.0+ (Windows/Linux); formato compatible con ComfyUI (`comfy_quant` / convrot). Otros runtimes como llama.cpp o vLLM no aplican a modelos de difusion y no se mencionan.
- Latencia y throughput estimados: 151 s/imagen 512x512 en 4 pasos con int4 en GT 1030; sin mediciones en otros equipos.
- Text encoder y VAE adicionales requeridos: `qwen3vl_8b_fsdcpp_int4.safetensors` (de FrugalSDCPP/Text-Encoders-INT8-INT4) y `ae.safetensors` (de FrugalSDCPP/VAE); el peso de estos componentes debe contabilizarse ademas de los 6,76 GB / 11,37 GB del modelo principal.

## Comparativa con modelos similares

| Modelo | Peso | Precision | Licencia | Respaldo oficial |
|---|---|---|---|---|
| Boogu-Image-Turbo-INT8-INT4 (este repo) | 11,37 GB (int8) / 6,76 GB (int4) | int8 / int4 | apache-2.0 | No oficial (no endorsado por Boogu) |
| Boogu-Image-0.1-Turbo bf16 (Comfy-Org) | 20,59 GB | bf16 | apache-2.0 | Oficial de los autores via Comfy-Org |
| Otros modelos text-to-image de similares caracteristicas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es una release oficial de los autores de Boogu-Image-0.1-Turbo y no cuenta con su respaldo; problemas derivados de la cuantizacion corren a cargo de FrugalSDCPP.
- Los ficheros solo se han verificado en FrugalSDCPP; compatibilidad con ComfyUI u otros runtimes no confirmada pese a usar el layout `comfy_quant`.
- El int4 puede alterar detalles finos respecto al original bf16 (segun la propia model card).
- Requiere descargar dos componentes adicionales (text encoder Qwen3-VL 8B int4 y VAE `ae.safetensors`) ademas del fichero principal.
- Licencia Apache 2.0 heredada del original, sin garantia de ningun tipo; las exclusiones de responsabilidad se aplican tambien a los autores originales.
- Sin datos sobre sesgos, idiomas soportados ni rendimiento fuera de la GT 1030; uso en produccion a considerar solo tras evaluar la perdida de calidad en el dominio concreto.
- Repositorio recien creado (26-12-2026) con 0 descargas y 0 likes; comunidad sin validar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FrugalSDCPP/Boogu-Image-Turbo-INT8-INT4
- Modelo base: https://huggingface.co/Boogu/Boogu-Image-0.1-Turbo
- Pesos bf16 oficiales (Comfy-Org): https://huggingface.co/Comfy-Org/Boogu-Image/blob/main/diffusion_models/boogu_image_turbo_hotfix_bf16.safetensors
- Text encoders INT8/INT4: https://huggingface.co/FrugalSDCPP/Text-Encoders-INT8-INT4
- VAE: https://huggingface.co/FrugalSDCPP/VAE
- Aplicacion FrugalSDCPP: https://github.com/Rogala/FrugalSDCPP
