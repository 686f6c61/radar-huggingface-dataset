# Jugan1996/FLUX.2-dev-WarpBit-H4

## Resumen

FLUX.2-dev-WarpBit-H4 es una version cuantizada del modelo de generacion de imagenes FLUX.2-dev de Black Forest Labs (32.200 millones de parametros, arquitectura MMDiT), publicada por el usuario Jugan1996. Se trata de una build de cuantizacion de 4,125 bits por peso mediante la tecnica WarpBit v0.6 en su variante H4-Chirp, que reduce el transformer original de 60,02 GiB en BF16 a 15,72 GiB, un factor de compresion de 3,82x, manteniendo un 99,47 % de linealidades cuantizadas y un RMSE ponderado del 10,12 %.

El proposito de esta ficha es hacer viable la inferencia de FLUX.2-dev en una unica GPU de consumo de 24 GB (RTX 3090, 4090 o 5090) sin offload, cuando el modelo original requiere GPUs de 80 GB o configuraciones multi-GPU. La cuantizacion es 100 % data-free: no requiere datos de calibracion ni destilacion. El repositorio ocupa 16,9 GB y se distribuye en formato diffusers con soporte para el runtime WarpBit, que incluye kernels CUDA propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MMDiT (DiT multimodal) |
| Parametros totales | 32.200 millones (32,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4,125 bits por peso (H4-Chirp, F2-Chirp + 4-bit); build companion T2.5 de 2,391 bits |
| Idiomas soportados | en, zh |
| Licencia | other (pesos derivados de FLUX.2-dev no comercial; runtime WarpBit AGPL-3.0 o comercial) |
| Formato de pesos | diffusers (transformer en 4 shards; runtime WarpBit) |

## Arquitectura y entrenamiento

El modelo base es FLUX.2-dev, un transformer de difusion multimodal (MMDiT) de 32,2B parametros para generacion de imagenes texto-a-imagen. Esta version no reentrena el modelo: aplica una cuantizacion post-entrenamiento con el metodo WarpBit v0.6 en formato H4-Chirp, que combina una transformacion F2-Chirp con cuantizacion de 4 bits. La cuantizacion cubre 199 capas lineales (99,47 % del transformer), con 132 capas protegidas, y no emplea datos de calibracion ni destilacion (100 % data-free).

El resultado son 15,72 GiB de pesos del transformer repartidos en 4 shards, frente a los 60,02 GiB en BF16 del modelo original. El RMSE ponderado de los pesos es del 10,12 %, lo que el autor describe como near-lossless. La inferencia requiere el runtime WarpBit (kernels CUDA propios, con opciones como `set_dit_fast_fp16_acc` y `warpbit_sage_sdpa_context`) integrado sobre `Flux2Transformer2DModel` de diffusers.

## Capacidades

- Generacion de imagenes texto-a-imagen mediante difusion (pipeline text-to-image).
- Soporte multilingue limitado a ingles y chino (en, zh).
- Inferencia sin offload en GPU de 24 GB, con aceleracion fp16 y atencion SDPA via runtime WarpBit.
- Integracion con diffusers mediante `Flux2Transformer2DModel` y cargador especifico `load_warpbit_dit_into_module`.
- No dispone de tool calling, agentes, modo thinking, vision de entrada ni audio: es un modelo exclusivamente de generacion de imagenes.

## Casos de uso

- Generacion de imagenes en estaciones de trabajo con una RTX 3090 o 4090: el modelo cabe completo en 24 GB sin offload, lo que permite iterar prompts en local con latencia de un solo pase.
- Prototipado de pipelines texto-a-imagen en investigacion: al mantener un RMSE de pesos del 10,12 %, sirve para validar prompts y composiciones antes de escalar a la version BF16 en hardware de 80 GB.
- Creacion de assets visuales para entornos con requisitos de privacidad: al ejecutarse en local, evita enviar prompts a APIs externas.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio documenta metricas de compresion y RMSE, util para estudiar el compromiso calidad/tamano en modelos de difusion de gran escala.
- Demostraciones y docencia sobre modelos de difusion: la build companion T2.5 (8,97 GiB) permite ejecutar FLUX.2-dev en GPUs de 12 GB como la RTX 3060, con 11,35 s por pase segun el autor.
- Integracion en aplicaciones de generacion de imagenes bajo demanda en chino o ingles, aprovechando el soporte bilingue del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la informacion disponible. Los unicos datos numericos proporcionados son metricas de compresion y fidelidad de pesos:

| Metrica | FLUX.2-dev BF16 | WarpBit H4 (24 GB) | WarpBit T2.5 (12 GB) |
|---|---|---|---|
| Bits por peso | 16,0 | 4,125 | 2,391 |
| Tamano del transformer | 60,02 GiB | 15,72 GiB | 8,97 GiB |
| Factor de compresion | 1x | 3,82x | 6,69x |
| Cobertura cuantizada | 0 % | 99,47 % (199 lineales) | 99,47 % (199 lineales) |
| RMSE ponderado de pesos | 0 % | 10,12 % | 25,05 % |
| GPU objetivo | 80 GB H100 / multi-GPU | 24 GB (RTX 3090/4090/5090) | 12 GB (RTX 3060/4070) |

El autor indica 11,35 s por pase en RTX 3060 para la build T2.5; no se proporciona latencia para la build H4.

## Requisitos de hardware

- VRAM estimada: 15,72 GiB solo para los pesos del transformer; con activaciones y el resto del pipeline se recomienda una GPU de 24 GB.
- GPU recomendadas: RTX 3090, RTX 4090 o RTX 5090 (24 GB); RX 7900 XTX segun el autor. El modelo original BF16 requiere H100 de 80 GB o multi-GPU.
- Cabe en GPU de consumo: si, en GPUs de 24 GB sin offload. Para 12 GB existe la build companion T2.5 (8,97 GiB).
- Opciones de despliegue: runtime WarpBit sobre diffusers (`Flux2Transformer2DModel`); no se mencionan vLLM, llama.cpp ni Ollama (no aplican a un modelo de difusion).
- Latencia y throughput: no disponible para la build H4; 11,35 s por pase en RTX 3060 para la build T2.5.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano pesos | GPU objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2-dev (BF16) | 32,2B | 60,02 GiB | 80 GB H100 / multi-GPU | no comercial (FLUX.2-dev) | Hugging Face |
| FLUX.2-dev-WarpBit-H4 | 32,2B | 15,72 GiB | 24 GB | other (derivada, no comercial) | Hugging Face, ModelScope |
| FLUX.2-dev-WarpBit-T2.5 | 32,2B | 8,97 GiB | 12 GB | other (derivada, no comercial) | Hugging Face |

No se dispone de datos para comparar con otras familias de modelos de generacion de imagenes (por ejemplo, SDXL o FLUX.1) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce un RMSE de pesos del 10,12 %; no hay evaluaciones publicadas de la degradacion perceptual de las imagenes generadas.
- Los pesos derivan de FLUX.2-dev, cuya licencia es no comercial; el uso comercial de los pesos requiere atencion a los terminos de Black Forest Labs.
- El runtime WarpBit y sus kernels CUDA estan bajo AGPL-3.0 o licencia comercial separada; el uso en produccion puede exigir adquirir la licencia comercial.
- El modelo solo soporta ingles y chino; no hay soporte documentado de otros idiomas.
- Requiere instalar el runtime WarpBit desde GitHub; no es un checkpoint diffusers estandar cargable sin ese runtime.
- Riesgo de sesgos y alucinaciones visuales heredado del modelo base; no se documentan analisis especificos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion comunitaria.
- No se proporcionan datos de contexto, resolucion de salida ni numero de pasos de muestreo recomendados.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/FLUX.2-dev-WarpBit-H4
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-dev
- Build companion T2.5 (12 GB): https://huggingface.co/Jugan1996/FLUX.2-dev-WarpBit-T2.5
- GitHub WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Documentacion de arquitectura v6: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/ARCHITECTURE_V6.md
- Licencia comercial WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Mirror en ModelScope: https://modelscope.cn/models/jugan96/FLUX.2-dev-WarpBit-H4
