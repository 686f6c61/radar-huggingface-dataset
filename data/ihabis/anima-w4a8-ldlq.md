# IHaBiS/Anima-W4A8-LDLQ

## Resumen

Anima-W4A8-LDLQ es un conjunto de checkpoints cuantizados en formato nativo de ComfyUI (`asym_w4a8_int8`) del modelo de difusion Anima Aesthetic v1.1, desarrollado por circlestone-labs y publicado por IHaBiS. La cuantizacion combina pesos agrupados de 4 bits con activaciones dinamicas en INT8, una base ConvRot con transformada de Hadamard regular, y aplica tecnicas de cuantizacion post-entrenamiento LDLQ y GPTAQ mediante la herramienta ComfyUI-FITQ.

El objetivo es reducir el peso del modelo de difusion para poder ejecutarlo en GPUs de gama baja: el checkpoint de referencia BF16 ocupa 3,90 GiB, mientras que las variantes cuantizadas bajan a 1,54 GiB (All280) o 1,84 GiB (Edges 254L). En una RTX 3050 de 4 GB, la variante All280 ejecuta a 33,5 s (1,58 s/it) con 2.740 MiB de VRAM pico, frente a 50,3 s y 3.046 MiB del modelo BF16.

Su relevancia radica en que no requiere nodos personalizados: las variantes se cargan directamente con el nodo estandar `Load Diffusion Model` en ComfyUI. El autor publica una evaluacion comparativa con un prompt de anime OOD (fuera de distribucion) sobre la misma RTX 3060 de 12 GB, lo que permite medir el coste real de la cuantizacion en PSNR, WinSSIM y MAE frente a BF16 e INT8-ConvRot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (base: Anima Aesthetic v1.1 de circlestone-labs); detalles arquitectonicos del modelo base no disponibles |
| Parametros totales | No disponibles (se reportan 280 capas de difusion cuantificables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion) |
| Tipos de cuantizacion | W4A8 (`asym_w4a8_int8`: pesos 4 bits agrupados + activaciones INT8 dinamicas); variantes LDLQ y GPTAQ; base ConvRot con Hadamard regular; comparativa con INT8 ConvRot |
| Idiomas soportados | No disponibles (modelo de generacion de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (nativo ComfyUI, layout `AsymW4A8Int8Layout` de comfy-kitchen) |

## Arquitectura y entrenamiento

El modelo base es Anima Aesthetic v1.1, un modelo de difusion de circlestone-labs; la informacion disponible no detalla su arquitectura interna (número de bloques, tipo de atencion ni dimensiones). Lo que si se especifica es que cuenta con 280 capas cuantificables en el bloque de difusion. Este repositorio no reaprovecha el modelo con un reentrenamiento nuevo, sino con una cuantizacion post-entrenamiento (PTQ) de forma que el modelo consume menos memoria y tiempo de inferencia.

El proceso de cuantizacion usa el esquema `asym_w4a8_int8`: cuantizacion asimetrica de pesos a 4 bits por grupos, activaciones dinamicas en INT8 y una base ConvRot basada en transformadas de Hadamard, que rota los canales para distribuir valores atipicos antes de cuantificar. Sobre este esquema se aplican dos metodos de optimizacion: LDLQ (cuantizacion con retroalimentacion de error y descomposicion LDL) y GPTAQ (aproximacion de segundo orden del error de cuantizacion). Las variantes se diferencian por las capas cuantificadas: "All280" cuantifica las 280 capas y "Edges 254L" deja sin cuantificar 26 capas (las del borde de la red, presumiblemente capas de entrada y salida sensibles).

La evaluacion se realizo con un prompt OOD de anime no visto en la calibracion (girl with auburn hair in a yellow raincoat on a rain-slicked Kyoto lantern alley at dusk), a 896x1152, con sampler er_sde/simple, 20 pasos, CFG 4.0 y semilla 20261228, todos los modelos en la misma RTX 3060 de 12 GB. No se detalla cuantos prompts de calibracion se emplearon ni la composicion del dataset de calibracion.

## Capacidades

- Generacion de imagenes (texto a imagen) dentro de ComfyUI.
- Inferencia nativa sin nodos personalizados: carga con `Load Diffusion Model` en `ComfyUI/models/diffusion_models/`.
- Compatibilidad con el pipeline de Anima: requiere text encoder `qwen_3_06b_base.safetensors` y VAE `qwen_image_vae.safetensors` del repo circlestone-labs/Anima.
- Ejecucion en GPUs de gama baja: variantes de 1,54 GiB y 1,84 GiB.
- Cuatro variantes para elegir entre memoria, tiempo y fidelidad (W4A8 LDLQ Edges/All280 y W4A8 GPTAQ All280/Edges).
- Soporte experimental de cuantizacion por capas (excluir 26 capas de borde en "Edges 254L").

## Casos de uso

- Generacion de anime en equipos de 4 GB de VRAM: la variante All280 (1,54 GiB) permite ejecutar el flujo completo en una RTX 3050 de 4 GB a 33,5 s por imagen con 2.740 MiB de VRAM pico, frente a los 50,3 s y 3.046 MiB del BF16, lo que la hace viable en portatiles con GPUs entry-level.
- Despliegue en ComfyUI de produccion sin codigo custom: al estar almacenado en el layout nativo `AsymW4A8Int8Layout`, no requiere instalar nodos externos ni convertidores, lo que simplifica entornos gestionados, contenedores y entornos compartidos con multiples usuarios.
- Iteracion rapida en pipelines de generacion de imagen: el ahorro de ~17 s por imagen respecto al BF16 y el multiseed/batch suponen reducciones de tiempo significativas cuando se exploran decenas de semillas o embeddings estilisticos.
- Comparacion de tecnicas de cuantizacion en investigacion: el repositorio publica metricas PSNR, WinSSIM y MAE de LDLQ frente a GPTAQ, con y sin 26 capas de borde cuantificadas, sobre un prompt OOD, lo que sirve como caso de estudio reproducible.
- Flujos de imagen estatica de baja latencia en hardware compartido (RTX 3060 12 GB o similar): las variantes All280 (1,54 GiB) liberan VRAM para cargar en paralelo el text encoder Qwen 3 0,6B y el VAE sin agotar memoria.
- Previsualizacion en demo o servicios internos de baja carga: para servicios con poca concurrencia, W4A8 LDLQ Edges (1,84 GiB) ofrece mejor PSNR vs BF16 (11,95 dB) con un coste de 1,84 GiB, un punto intermedio entre All280 y el BF16.
- Fine-tuning o entrenamiento de LoRA sobre una base cuantizada para investigacion: al ser un checkpoint en safetensors y licencia Apache 2.0, es una base util para estudiar adaptacion sobre modelos cuantizados. Los datos disponibles no indican soporte oficial de entrenamiento con W4A8.

## Benchmarks y rendimiento

El autor publica evaluacion OOD sobre un prompt de anime retenido, con la misma RTX 3060 de 12 GB, 896x1152, er_sde/simple, 20 pasos, CFG 4,0.

| Variante | Metodo | Capas cuantificadas | Tamaño | PSNR vs BF16 | WinSSIM vs BF16 | MAE vs BF16 |
|---|---|---:|---:|---:|---:|---:|
| BF16 referencia | — | 0/280 | 3,90 GiB | — | 1,0000 | 0,00 |
| INT8 ConvRot (LDLQ) | INT8 LDLQ | 280/280 | 2,26 GiB | 17,79 dB | 0,7417 | 15,31 |
| INT8 ConvRot (GPTAQ) | INT8 GPTAQ | 280/280 | 2,26 GiB | 19,31 dB | 0,7677 | 13,08 |
| W4A8 LDLQ Edges 254L | W4A8 LDLQ | 254/280 | 1,84 GiB | 11,95 dB | 0,3903 | 37,78 |
| W4A8 LDLQ All280 | W4A8 LDLQ | 280/280 | 1,54 GiB | 11,96 dB | 0,3844 | 37,89 |
| W4A8 GPTAQ All280 | W4A8 GPTAQ | 280/280 | 1,54 GiB | 11,55 dB | 0,3913 | 40,64 |
| W4A8 GPTAQ Edges 254L | W4A8 GPTAQ | 254/280 | 1,84 GiB | 10,05 dB | 0,3339 | 52,86 |

Referencia de velocidad local en RTX 3050 de 4 GB (941x? no especificado; reportado por el autor): All280 a 33,5 s y 1,58 s/it con 2.740 MiB de VRAM pico; BF16 a 50,3 s y 3.046 MiB pico; INT8 ConvRot LDLQ a 34,9 s y 2.950 MiB pico.

No hay disponibles resultados de benchmarks estandar (MMLU, HumanEval, etc.), al tratarse de un modelo de difusion.

## Requisitos de hardware

- VRAM estimada: 2.740 MiB pico para All280 en RTX 3050 de 4 GB; 3.046 MiB para BF16; 2.950 MiB para INT8 ConvRot LDLQ, segun el autor en RTX 3050.
- GPU recomendadas: cualquier GPU con 4 GB o mas; el autor valido en RTX 3050 4 GB y RTX 3060 12 GB. En una RTX 4090 o A100/H100 tambien funciona, aunque el ahorro de VRAM deja de ser critico.
- Cabe en GPUs consumer: si, en RTX 3050 4 GB, RTX 3060 12 GB y superiores, al cuantizar los pesos a 1,54 GiB o 1,84 GiB.
- Opciones de despliegue: unicamente ComfyUI, con carga nativa (`Load Diffusion Model`), sin necesidad de nodos custom. No hay datos publicados sobre vLLM, llama.cpp, TGI u otros motores.
- Latencia y throughput aproximados: 33,5 s por imagen (1,58 s/it) en RTX 3050 4 GB con 20 pasos y All280; 50,3 s para BF16 en la misma GPU.
- Requisitos adicionales: text encoder `qwen_3_06b_base.safetensors` y VAE `qwen_image_vae.safetensors`, ambos de circlestone-labs/Anima.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Metodo | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Anima-W4A8-LDLQ All280 | No disponible (280 capas) | No disponible | W4A8 LDLQ, 280 capas | 1,54 GiB | Apache 2.0 | Hugging Face, ComfyUI nativo |
| Anima-W4A8-LDLQ Edges 254L | No disponible (254/280 capas) | No disponible | W4A8 LDLQ, 254 capas | 1,84 GiB | Apache 2.0 | Hugging Face, ComfyUI nativo |
| Anima INT8 ConvRot GPTAQ | No disponible (280 capas) | No disponible | INT8 GPTAQ | 2,26 GiB | Apache 2.0 (según base) | Referencia del mismo repo |
| Anima BF16 (circlestone-labs/Anima) | No disponible | No disponible | Sin cuantizar | 3,90 GiB | Apache 2.0 | Hugging Face |

No se han incluido comparaciones con modelos de difusion de terceros de la misma categoria (por ejemplo, SDXL, FLUX o similares) porque la informacion disponible no proporciona datos de comparacion con ellos.

## Limitaciones y advertencias

- El modelo es una cuantizacion de una red de difusion: degradacion visible frente a BF16 (PSNR 11,55-11,96 dB; MAE 37,78-40,64 con W4A8, frente a los 13-15 de MAE de INT8). Si se busca maxima fidelidad, el BF16 o el INT8 ConvRot son preferibles.
- Los valores de PSNR, WinSSIM y MAE corresponden a un unico prompt OOD de anime; no hay mediciones sobre otros dominios (fotografia, ilustracion realista, texto en imagen).
- La cuantizacion es sensible al prompt: el autor no reporta calibracion para otros estilos ni para resoluciones distintas de 896x1152, por lo que el comportamiento fuera de ese dominio no esta verificado.
- Las variantes GPTAQ no superan a LDLQ en All280 (PSNR 11,55 frente a 11,96), lo que sugiere que el tope de calidad esta marcado por la precision de 4 bits.
- La ficha no recoge sesgos del modelo base (anima): no hay datos sobre distribucion de estilos, sesgos de genero o raciales en el dataset de entrenamiento de circlestone-labs/Anima.
- Licencia Apache 2.0 heredada y declarada en la ficha del repo; no se incluye informacion sobre restricciones adicionales del modelo base.
- No hay datos de soporte para otros frames de inferencia (vLLM, etc.) ni de cuantizacion GGUF.
- El repo tiene 0 descargas y 0 likes: no hay evidencia de comunidad ni de validacion independiente hasta la fecha de la fecha de actualizacion.

## Enlaces

- Hugging Face: https://huggingface.co/IHaBiS/Anima-W4A8-LDLQ
- Modelo base: https://huggingface.co/circlestone-labs/Anima
- Herramienta de cuantizacion (ComfyUI-FITQ): https://github.com/IHaBiS02/ComfyUI-FITQ
