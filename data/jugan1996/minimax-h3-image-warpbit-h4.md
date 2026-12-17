# Jugan1996/MiniMax-H3-Image-WarpBit-H4

## Resumen

MiniMax-H3-Image-WarpBit-H4 es una version cuantizada a 4 bits del modelo de generacion de imagen MiniMax-H3-Image (33,13 mil millones de parametros) desarrollado por MiniMax, publicada por el usuario Jugan1996 mediante la herramienta de cuantizacion WarpBit v0.6 de Lishu Technologies. El modelo base es un Diffusion Transformer (DiT) de 33,1B orientado a text-to-image, y esta variante lo comprime de 61,74 GiB en BF16 a 16,020 GiB, una reduccion de 3,85x, con una cobertura del 99,75% de los parametros.

La relevancia de esta ficha radica en que permite ejecutar un modelo de generacion de imagen de escala flagship en una unica GPU consumer de 24 GB (RTX 4090, RTX 3090 o L4) sin offload a CPU ni a disco, con una latencia medida de 0,787 s por paso a 1024x1024 y aproximadamente 4,7 s para una generacion de 6 pasos. La cuantizacion se realiza sin datos de calibracion ni destilacion (zero-calibration, zero-distillation), lo que simplifica enormemente el despliegue en entornos con recursos limitados.

El modelo mantiene los idiomas del modelo base (ingles y chino) y se distribuye bajo licencia Apache 2.0 para los pesos, aunque el runtime y los kernels CUDA de WarpBit tienen una licencia dual AGPL-3.0 / comercial que conviene revisar antes de un uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT), modelo base MiniMax-H3-Image |
| Parametros totales | 33,13B (33.130 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits, modo H4-Chirp (4,125 bits por peso nominal, 4,154 b/w efectivo) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 (pesos); runtime WarpBit AGPL-3.0 / comercial |
| Formato de pesos | Safetensors (4 shards, 16,020 GiB) |
| Libreria | diffusers (MiniMaxH3ImagePipeline) |
| Pipeline | text-to-image |
| Tamano del repositorio | 17,2 GB |
| Cobertura cuantizada | 362 capas lineales, 99,75% de parametros |
| Error de cuantizacion | RMSE ponderado 10,188% (~20 dB SQNR) |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3-Image es un Diffusion Transformer (DiT) de 33,13B parametros entrenado por MiniMax para generacion de imagenes a partir de texto. La variante WarpBit-H4 no modifica la arquitectura: aplica cuantizacion post-entrenamiento de 4 bits sobre 362 capas lineales, cubriendo el 99,75% de los parametros del modelo original. La cuantizacion emplea el modo H4-Chirp de WarpBit v0.6, que logra un factor de compresion de 3,85x respecto al checkpoint BF16 original (61,74 GiB a 16,020 GiB) con un RMSE ponderado del 10,188% (aproximadamente 20 dB de SQNR).

Una innovacion tecnica destacable es que el proceso de cuantizacion es completamente data-free: no requiere datos de calibracion ni destilacion del modelo original, lo que reduce el coste y la complejidad del proceso de compresion. Ademas, la integracion con diffusers permite usar el pipeline `MiniMaxH3ImagePipeline` de forma estandar, y el runtime de WarpBit incluye kernels CUDA optimizados que habilitan la inferencia con acumulacion BF16 y atencion SDPA o SageAttn (50 de 52 capas en modo Full-Turbo). No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con resolucion de al menos 1024x1024.
- Generacion multi-paso con scheduler PDD (6 pasos medidos en benchmark, aproximadamente 4,7 s totales).
- Soporte de acumulacion BF16 y atencion SDPA, con opcion de SageAttn en modo Full-Turbo (50 de 52 capas).
- Capacidades multilingues limitadas a ingles y chino para los prompts.
- Integracion nativa con la libreria diffusers mediante `MiniMaxH3ImagePipeline`.
- Ejecucion en GPU consumer de 24 GB sin offload (zero-offload).
- No se ha documentado soporte de tool calling, agentes, vision de entrada, audio ni modo de razonamiento extendido, ya que se trata de un modelo de generacion de imagen y no de un modelo de lenguaje.

## Casos de uso

- Generacion de imagenes en estaciones de trabajo con una unica RTX 4090 o RTX 3090: el modelo cabe en 16,056 GiB residentes (17,120 GiB de pico) con 6,87 GiB de margen en 24 GB, lo que permite generar imagenes a 1024x1024 en aproximadamente 4,7 s con 6 pasos sin necesidad de offload ni de infraestructura en la nube.
- Prototipado rapido de pipelines text-to-image en entornos de investigacion: la integracion con diffusers y la licencia Apache 2.0 de los pesos facilitan la experimentacion con el pipeline `MiniMaxH3ImagePipeline` en cuadernos y scripts locales.
- Despliegue en servidores con GPU L4 o A10 de 24 GB: el modelo cabe en una sola GPU de gama media profesional, lo que permite ofrecer un servicio de generacion de imagenes con un coste de infraestructura mucho menor que el que exigiria el checkpoint BF16 de 61,74 GiB.
- Generacion de ilustraciones y assets para aplicaciones en ingles o chino: el modelo soporta prompts en ambos idiomas, adecuado para productos dirigidos a mercados angloparlantes y sinofonos.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye telemetria verificada (JSON crudo) y una cosine similarity de 0,999806 frente a BF16, lo que lo convierte en una referencia util para estudiar el impacto de la cuantizacion 4-bit en modelos DiT de gran escala.
- Integracion en pipelines de generacion por lotes con requisitos de latencia moderados: con 0,787 s por paso en BF16-Acc + SDPA, es viable procesar lotes pequenos en entornos de produccion con SLA de segundos por imagen.
- Uso en entornos con GPU de 12 GB mediante la variante T2.5 del mismo autor (9,45 GiB, 6,53x de compresion), como alternativa cuando no se dispone de 24 GB.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la telemetria medida en una unica NVIDIA RTX 4090 de 24 GB (sm_89, CUDA 12.6, PyTorch 2.6) a 1024x1024 y sin offload:

| Metrica | Resultado medido |
|---|---|
| Tiempo de carga / lineales intercambiadas | 9,47 s (362 lineales, 99,75% cuantizado, 10,188% RMSE) |
| VRAM residente / pico (zero-offload) | 16,056 GiB / 17,120 GiB (6,87 GiB de margen en 24 GB) |
| Latencia BF16-Acc + SDPA (1024x1024) | 0,787 s por paso (6 pasos PDD: aprox. 4,72 s total) |
| Modo Full-Turbo (FP16-Acc + 50/52 SageAttn) | 0,915 s por paso, cosine 0,999806, 17,120 GiB de pico, 0 NaN |
| Similitud coseno frente a BF16 | 0,999806 |
| SQNR estimada | Aproximadamente 20 dB (RMSE ponderado 10,188%) |

No se han publicado resultados de benchmarks estandar de calidad de imagen (FID, CLIP score, etc.) en la informacion disponible. Los datos anteriores son metricas de rendimiento y fidelidad de la cuantizacion, no de calidad generativa.

## Requisitos de hardware

- VRAM estimada para inferencia: 16,056 GiB residentes y 17,120 GiB de pico en modo zero-offload (medido en RTX 4090).
- GPU recomendadas: NVIDIA RTX 4090 24 GB, RTX 3090 24 GB o L4 24 GB para ejecucion completa sin offload; para GPU de 12 GB existe la variante T2.5 (9,45 GiB).
- Cabe en GPU consumer: si, en RTX 4090 y RTX 3090 de 24 GB (con 6,87 GiB de margen). No cabe en GPU de 12 GB en la variante H4.
- Opciones de despliegue: diffusers con `MiniMaxH3ImagePipeline`, runtime WarpBit v0.6 con kernels CUDA propios (instalacion via `pip install -e .` desde el repositorio de Lishu Technologies). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo de difusion y no un LLM.
- Latencia y throughput estimados: 0,787 s por paso en BF16-Acc + SDPA y 0,915 s por paso en Full-Turbo a 1024x1024; aproximadamente 4,7 s para una generacion completa de 6 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMax-H3-Image-WarpBit-H4 | 33,13B (4,125 b/w) | 1024x1024 (medido) | Apache 2.0 (pesos) | Hugging Face, 56 descargas |
| MiniMax-H3-Image (base) | 33,13B (BF16, 61,74 GiB) | No disponible | Apache 2.0 (segun repo) | Hugging Face (MiniMaxAI) |
| MiniMax-H3-Image-WarpBit-T2.5 | 33,13B (9,45 GiB, 6,53x) | No disponible | Apache 2.0 (pesos) | Hugging Face (Jugan1996) |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de informacion sobre otros modelos comparables en la documentacion proporcionada. La diferencia clave entre las tres es el nivel de compresion y el requisito de VRAM: el base BF16 exige aproximadamente 62 GiB, la variante H4 requiere 24 GB y la variante T2.5 requiere 12 GB.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida de fidelidad medible: RMSE ponderado del 10,188% (~20 dB SQNR) y cosine similarity de 0,999806 frente a BF16, por lo que la calidad generativa puede degradarse sutilmente respecto al modelo original.
- Solo se han validado los idiomas ingles y chino; no hay garantia de calidad con prompts en otros idiomas.
- No se han publicado benchmarks estandar de calidad de imagen (FID, CLIP score, etc.), por lo que no es posible comparar objetivamente la calidad generativa con el modelo base.
- La licencia de los pesos es Apache 2.0, pero el runtime y los kernels CUDA de WarpBit estan bajo AGPL-3.0 o licencia comercial; el uso en produccion puede requerir adquirir la licencia comercial (contacto: founder@lishudijun.com).
- El modelo no es un LLM: no soporta tool calling, agentes, razonamiento multi-paso ni generacion de codigo, por lo que no debe emplearse para tareas de lenguaje.
- No se dispone de informacion sobre sesgos conocidos del modelo base, datos de entrenamiento ni restricciones de uso adicionales.
- El proyecto es una cuantizacion independiente de terceros, no afiliada ni respaldada por MiniMax, lo que implica que no hay soporte oficial del fabricante del modelo base.
- El numero de descargas (56) y likes (0) sugieren una adopcion muy temprana, por lo que la robustez del ecosistema (issues, comunidad, actualizaciones) es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/MiniMax-H3-Image-WarpBit-H4
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Variante T2.5 para GPU de 12 GB: https://huggingface.co/Jugan1996/MiniMax-H3-Image-WarpBit-T2.5
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial de WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Telemetria verificada (JSON crudo): https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/verify_24gb_h4_rtx4090_part2.json
- Espejo en ModelScope: https://modelscope.cn/models/jugan96/MiniMax-H3-Image-WarpBit-H4
