# jcartu/WARMIND-1214-MLX-oQ4e-ngram-mtp

## Resumen

WARMIND-1214-MLX-oQ4e-ngram-mtp es un checkpoint cuantizado en formato MLX del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario jcartu bajo el proyecto WARMIND. Se trata de una variante "abliterated" y sin censura ("uncensored") del modelo base de DeepSeek, con pesos reescritos para ejecutarse en Apple Silicon mediante la librería oMLX. El repositorio ocupa 98,6 GB en disco (el model card indica 476,75 GiB repartidos en 82 shards, lo que sugiere una discrepancia entre el tamaño declarado por la plataforma y el detalle técnico del autor).

El modelo está pensado para un Mac Studio con 512 GB de memoria unificada y se sirve con oMLX v0.8.5. La arquitectura subyacente es de tipo Mixture-of-Experts (MoE) con capas de atención y expertos enrutados, más un encoder de visión y cabeceras MTP (multi-token prediction) de tres capas DSpark. El checkpoint incorpora 132 tensores WARMIND-1214 sobre el repack oQ4e de mlx-community, con cuantización mixta MXFP4/MXFP8/FP8 E4M3 y tablas Engram de gran tamaño (188,8 GiB) que se mapean desde SSD.

Su relevancia radica en que permite ejecutar un modelo de gran escala (variante de DeepSeek-V4.1-Flash) en hardware de escritorio Apple Silicon con memoria unificada, algo que normalmente requiere clústeres de GPU. La licencia MIT y el soporte multimodal (image-text-to-text) amplían su interés para prototipado local y experimentación con modelos sin restricciones de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con encoder de visión y cabeceras MTP DSpark; formato MLX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e, MXFP4, MXFP8, FP8 E4M3 (bytes almacenados como U32), escalas UE8M0 por bloques 32x32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), 82 shards, 476,75 GiB en disco segun model card |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 y jcartu/WARMIND-1214 |
| Libreria | mlx (oMLX v0.8.5) |
| Pipeline | image-text-to-text |
| Tamano del repo (HF) | 98,6 GB |

## Arquitectura y entrenamiento

El modelo deriva de DeepSeek-V4.1-Flash-1214, un transformer de tipo Mixture-of-Experts con expertos enrutados cuantizados en MXFP4, capas de atención con pesos FP8 E4M3 y un encoder de visión integrado. El checkpoint WARMIND-1214-MLX-oQ4e-ngram-mtp es un repack oQ4e (quantizer de oMLX) al que se le han sustituido 132 tensores concretos: los pesos `attn.wo_b` y `ffn.shared_experts.w2` junto con sus escalas de bloque de las capas de decoder 4 a 36, tomados de jcartu/WARMIND-1214. Los bytes FP8 E4M3 se conservan sin cambios como `U32[rows, cols/4]` y las escalas UE8M0 se replican 32 veces por fila en `U8[rows, cols]`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El model card menciona que la variante es "abliterated" y "uncensored", lo que implica un proceso de modificación de pesos para eliminar mecanismos de rechazo, aunque no se detalla la metodología. La cuantización oQ4e combina precisión MXFP4 para expertos enrutados, MXFP8 y FP8 para otras capas, y los shards incluyen dos tablas Engram de 188,8 GiB que se leen por filas desde SSD mediante `deepseek_v41_engram_ssd_offload`.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base DeepSeek-V4.1-Flash-1214.
- Capacidad multimodal image-text-to-text: el checkpoint incluye el encoder de visión, por lo que puede procesar imágenes junto con texto.
- Cabeceras MTP (multi-token prediction) de tres capas DSpark, orientadas a acelerar la decodificación.
- Variante "abliterated" y "uncensored": el model card indica que se han eliminado mecanismos de rechazo, aunque no se especifica el alcance.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (el campo de idiomas no está informado).
- Modo thinking y etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac Studio de 512 GB: el checkpoint está diseñado para servirse con oMLX v0.8.5 en un Mac Studio con 512 GB de memoria unificada, usando `omlx serve --model-dir ~/models`. Es adecuado porque el modelo completo (476,75 GiB) no cabe en GPUs de consumo convencionales pero sí en la memoria unificada de este hardware.
- Prototipado de aplicaciones multimodales: al incluir encoder de visión y pipeline image-text-to-text, permite experimentar con descripción de imágenes, VQA y diálogo sobre imágenes en local, sin depender de APIs externas.
- Investigación sobre modelos sin censura: la variante abliterated/uncensored resulta útil para estudiar el comportamiento de modelos sin mecanismos de rechazo, analizar sesgos o evaluar la eficacia de técnicas de abliteration.
- Servicio de inferencia con offload de Engram a SSD: la opción `deepseek_v41_engram_ssd_offload` reduce la memoria residente a unos 302 GiB, permitiendo servir el modelo en configuraciones con menos RAM unificada que el modelo completo requiere (500,6 GiB sin offload).
- Despliegue con gateway y steering por petición: el modo "duo" permite usar un sidecar de 668 KiB para interpolar entre el modelo stock y el WARMIND-1214 con un parámetro `steering_scale` de 0.0 a 1.0, útil para A/B testing de comportamientos en producción.
- Conversión reproducible a partir de un checkpoint stock: el script `convert_mlx_1214_to_warmind.py` descarga los 132 tensores por HTTP Range, reescribe los shards y verifica SHA-256, lo que permite reproducir el checkpoint en 52,9 s sobre CPU y auditar su procedencia.
- Evaluación comparativa de cuantizaciones: al ser un repack oQ4e con cuantización mixta MXFP4/MXFP8/FP8, sirve para medir el impacto de distintas precisiones en calidad y latencia frente al modelo base sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 302 GiB residentes con `deepseek_v41_engram_ssd_offload` activado (tensores no-Engram x 1,05 + 32 MiB); 500,6 GiB sin offload.
- Almacenamiento: 476,75 GiB en disco para los 82 shards (el repositorio HF declara 98,6 GB, discrepancia no explicada en la información).
- GPU recomendadas: Apple Silicon Mac Studio con 512 GB de memoria unificada; no se mencionan GPUs NVIDIA ni AMD.
- Límite de memoria cableada en Metal: `sudo sysctl iogpu.wired_limit_mb=458752` (448 GiB), dejando 64 GiB para macOS y la caché de páginas que sirve las filas Engram.
- Cabe en GPU de consumo: no. El modelo requiere 512 GB de memoria unificada en Apple Silicon; no se indica compatibilidad con RTX 4090, A100 ni H100.
- Opciones de despliegue: oMLX v0.8.5 (`omlx serve`), con `mlx==0.32.5` y macOS 15 o superior. También existe un modo "duo" con `serve/omlx_warmind_duo.py` y `serve/warmind_gateway.py`, y un modo "convert" con `tools/convert_mlx_1214_to_warmind.py`.
- Latencia y throughput: no disponibles. El model card menciona que la conversión de los 33 shards reales tarda 52,9 s en CPU, pero no ofrece cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WARMIND-1214-MLX-oQ4e-ngram-mtp | no disponible | no disponible | MIT | Hugging Face (jcartu) | Repack oQ4e MLX con tensores WARMIND-1214, 82 shards, 476,75 GiB |
| mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp | no disponible | no disponible | no disponible | Hugging Face (mlx-community) | Checkpoint stock del que deriva; 49 shards byte-idénticos |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | Hugging Face (deepseek-ai) | Modelo base original sin cuantizar en MLX |
| jcartu/WARMIND-1214 | no disponible | no disponible | MIT | Hugging Face (jcartu) | Variante safetensors de la que se extraen los 132 tensores |

No se dispone de datos de parámetros, contexto ni benchmarks para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser una variante abliterated/uncensored, es probable que los mecanismos de seguridad estén reducidos, aunque no se documenta el alcance.
- Riesgo de alucinación: no evaluado en la información proporcionada; no hay benchmarks que cuantifiquen la fiabilidad.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están informados.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el modelo base DeepSeek-V4.1-Flash-1214 tiene su propia licencia no detallada aquí; conviene verificar la compatibilidad antes de uso comercial.
- Caveat de producción: el modelo requiere hardware muy específico (Mac Studio 512 GB con memoria unificada) y un límite de memoria cableada de 448 GiB; no es desplegable en GPUs convencionales.
- Las tablas Engram (188,8 GiB) se leen por filas desde SSD; el model card recomienda mantener la carpeta del modelo en el SSD interno y excluirla de Spotlight y Time Machine.
- Discrepancia de tamaño: el repositorio HF declara 98,6 GB mientras el model card indica 476,75 GiB; no se explica la diferencia.
- No se documentan datos de entrenamiento, RLHF/DPO ni metodología de abliteration, lo que dificulta auditar el comportamiento del modelo.
- El checkpoint depende de oMLX v0.8.5 y `mlx==0.32.5`; versiones distintas pueden no ser compatibles.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-1214-MLX-oQ4e-ngram-mtp
- Colección HF: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Guía Mac Studio 512 GB: https://github.com/jcartu/WARMIND/blob/main/docs/WARMIND-1214-MAC-STUDIO-512GB-GUIDE.md
- WARMIND-1214 Safetensors: https://huggingface.co/jcartu/WARMIND-1214
- Steering Sidecar: https://huggingface.co/jcartu/WARMIND-1214-Steering-Sidecar
- WARMIND-1214 DUO Core: https://huggingface.co/jcartu/WARMIND-1214-DUO-FLARE-gb202
- GitHub Hub & DUO Stack: https://github.com/jcartu/WARMIND
- Discord LiL: https://discord.gg/localinferencelab
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint stock mlx-community: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp
- oMLX: https://github.com/jundot/omlx
