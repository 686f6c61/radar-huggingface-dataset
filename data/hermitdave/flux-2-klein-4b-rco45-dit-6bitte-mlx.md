# hermitdave/FLUX.2-klein-4B-RCO45-DiT-6bitTE-MLX

## Resumen

FLUX.2-klein-4B-RCO45-DiT-6bitTE-MLX es una cuantizacion mixta en formato MLX del modelo de generacion de imagenes black-forest-labs/FLUX.2-klein-4B (version destilada, Apache-2.0). La publica el usuario hermitdave mediante su pipeline rco-mlx, un asignador de precision por componente basado en programacion dinamica sobre una base de datos de error RTN por tensor. El objetivo es reducir el peso del modelo de 14,87 GiB en BF16 a 5,07 GiB manteniendo la mayor fidelidad posible frente a la pipeline original.

El modelo no es un modelo nuevo: es un artefacto de compresion listo para inferencia con mflux y MLX-Serve en Apple Silicon. La innovacion principal es la asignacion heterogenea de bits: el transformer DiT se cuantiza a 4 bits con globals en BF16, el text encoder a 6 bits salvo las capas 27-35, que se llevan a 2 bits porque Flux2 solo lee los hidden states 9, 18 y 27 y esas capas tienen efecto nulo aguas abajo. El VAE se mantiene en BF16.

Es relevante para desarrolladores que quieran ejecutar generacion texto-a-imagen de la familia FLUX.2 en hardware Apple con memoria unificada limitada, a costa de una perdida de fidelidad medible (18,33 dB PSNR frente a BF16). El repo ocupa 5,5 GB y acumula 171 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) destilado con text encoder y VAE; empaquetado MLX |
| Parametros totales | no disponible (checkpoint base de 4B, segun el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; sin ventana de contexto de texto) |
| Tipos de cuantizacion | DiT 4-bit affine grupo 64 (4,50 bpw efectivos); text encoder 6-bit affine grupo 64 en embeddings y capas 0-26, 2-bit en capas 27-35; globals del DiT, normas y VAE en BF16 |
| Idiomas soportados | no disponible (prompts en lenguaje natural; el autor no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en layout de paquete mflux (MLX) |

## Arquitectura y entrenamiento

El modelo base FLUX.2-klein-4B es un transformer de difusion (DiT) destilado para generacion texto-a-imagen con un text encoder tipo Qwen3 y un VAE. Esta ficha describe una cuantizacion, no un reentrenamiento: no hay datos de entrenamiento nuevos ni proceso de RLHF/DPO asociado al artefacto. La model card solo documenta el esquema de compresion.

El pipeline rco-mlx construye una base de datos de error RTN por tensor (relMSE a 2, 3, 4, 6 y 8 bits, grupo 64) y resuelve una asignacion de presupuesto mediante programacion dinamica. En el objetivo de 4,5 bpw la asignacion del DiT resulta uniforme a 4 bits; el autor reconoce que la asignacion por tensor apenas aporto frente a la cuantizacion uniforme. Lo que si resulto determinante fue que componentes se mantienen en BF16 (globals del DiT y bitwidth del text encoder) y el recorte estructural de capas muertas: las 63 matrices lineales de las capas 27-35 del text encoder se cuantizan a 2 bits porque Flux2 solo consume los hidden states 9, 18 y 27, y la ablacion de esas capas mide efecto aguas abajo nulo tanto en mflux como en diffusers.

El pack incluye metadatos de shard con niveles nominales (transformer 4, text encoder 6) como solucion provisional hasta que se fusione mflux-community/mflux#1033; la precision real por capa se infiere de las formas almacenadas al cargar.

## Capacidades

- Generacion texto-a-imagen con el schedule destilado de 4 pasos.
- Resoluciones de 512x512 y 1024x1024 (el backend FLUX de MLX-Serve esta fijado a 1024x1024).
- Soporte de semilla fija para reproducibilidad (los ejemplos usan seed 42).
- Inferencia en Apple Silicon mediante mflux y MLX-Serve.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de audio o video.
- Capacidad multilingue de prompts no documentada por el autor.

## Casos de uso

- Prototipado rapido de imagenes en un Mac: con ~4,4 s por imagen a 512x512 en Apple Silicon de 64 GB, sirve para iterar sobre prompts y composiciones sin depender de GPU dedicada.
- Generacion de ilustraciones a 1024x1024 en local: ~22 s por imagen con 4 pasos, adecuado para lotes pequenos de material grafico donde la privacidad del prompt importa.
- Integracion en herramientas de escritorio para macOS: al cargarse en MLX-Serve mediante `POST /v1/load-model` y `POST /v1/images/generations`, se puede exponer como servicio local para plugins de diseno.
- Evaluacion comparativa de tecnicas de cuantizacion: el repo publica datos por muestra en `validation/`, util para investigadores que estudien el compromiso fidelidad/tamano en modelos de difusion.
- Generacion de variaciones controladas por semilla en pipelines de contenido: la reproducibilidad con seed fija permite regenerar exactamente una imagen aprobada.
- Despliegue en entornos con memoria unificada limitada: 5,07 GiB frente a 14,87 GiB en BF16 permite ejecutar el modelo en equipos donde la version completa no cabria junto al resto del sistema.

## Benchmarks y rendimiento

Evaluacion del autor: 100 prompts de DiffusionDB disjuntos del conjunto de calibracion, seed 42, 4 pasos, frente a la pipeline BF16 con el mismo prompt y semilla. 512x512 como medida principal y 1024x1024 sobre un subconjunto de 20 prompts.

| Pack a 512² (n=100) | PSNR vs BF16 | LPIPS | Tamano |
|---|---|---|---|
| Este pack (RCO45 DiT + TE 6-bit) | 18,33 ± 5,78 dB | 0,253 ± 0,084 | 5,07 GiB |
| mlx-community 4-bit | 16,38 ± 5,41 dB | 0,331 ± 0,099 | 4,30 GiB |
| mlx-community 6-bit | 20,16 ± 6,14 dB | 0,190 ± 0,080 | 6,14 GiB |
| Mismo DiT + text encoder BF16 | 19,40 ± 5,87 dB | 0,217 ± 0,083 | ~9,9 GiB |

Comparacion pareada: +1,95 ± 0,39 dB frente a mlx-community 4-bit (90 de 100 victorias) y -1,84 dB frente a mlx-community 6-bit. A 1024² (n=20) el pack mide 16,16 dB y LPIPS 0,320, con el mismo orden. Los embeddings de prompt del text encoder frente a BF16 dan un relRMSE de 0,050 (frente a 0,122 del TE de 4 bits de mlx-community).

## Requisitos de hardware

- VRAM o memoria unificada: 5,07 GiB de pesos; el autor reporta ejecucion en Apple Silicon con 64 GB de memoria unificada.
- GPU: el formato MLX esta pensado para chips Apple (series M); no es compatible con CUDA de forma nativa.
- GPU consumer: cabe en equipos Apple Silicon con memoria unificada suficiente; no hay datos publicados para GPUs NVIDIA de consumo.
- Despliegue: mflux (`mflux-generate-flux2`) y MLX-Serve; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos por el autor: ~4,4 s por imagen a 512x512 y ~22 s por imagen a 1024x1024 en Apple Silicon de 64 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad (PSNR a 512²) | Licencia | Formato |
|---|---|---|---|---|---|
| Este pack (RCO45) | base 4B | no aplica | 18,33 dB | Apache-2.0 | MLX safetensors, 5,07 GiB |
| mlx-community flux2-klein-4b-4bit | base 4B | no aplica | 16,38 dB | Apache-2.0 (heredada) | MLX, 4,30 GiB |
| mlx-community FLUX.2-Klein-4B-6bit | base 4B | no aplica | 20,16 dB | Apache-2.0 (heredada) | MLX, 6,14 GiB |
| FLUX.2-klein-4B BF16 (base) | base 4B | no aplica | referencia | Apache-2.0 | safetensors, 14,87 GiB |

## Limitaciones y advertencias

- Compresion con perdida: la fidelidad frente a BF16 es de 18,33 dB PSNR, con diferencias visibles en detalles finos.
- Solo texto-a-imagen; no admite otras tareas ni modalidades.
- Los metadatos de shard llevan niveles nominales (4 en transformer, 6 en text encoder) como solucion provisional; la precision real se infiere de las formas al cargar y depende de la version de mflux.
- El tratamiento a 2 bits de las capas 27-35 asume que el consumidor lee los hidden states 9, 18 y 27. No debe reutilizarse el text encoder como encoder Qwen3 de proposito general leyendo el hidden state final.
- Las cifras de fidelidad son de una sola semilla (42) y del schedule destilado de 4 pasos.
- El autor no documenta sesgos, riesgos de alucinacion visual ni lista de idiomas soportados.
- Licencia Apache-2.0 heredada del modelo base; verificar los terminos del checkpoint original antes de uso comercial.
- Sin resultados publicados de benchmarks estandar de generacion (FID, CLIP score); las unicas metricas son PSNR y LPIPS frente a BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hermitdave/FLUX.2-klein-4B-RCO45-DiT-6bitTE-MLX
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Pipeline de cuantizacion rco-mlx: https://github.com/hermitdave/rco-mlx
- Pull request con metodo y mediciones: https://github.com/hermitdave/rco-mlx/pull/3
- Dataset de calibracion y ablacion: https://huggingface.co/datasets/hermitdave/flux2-klein-4b-rco-calibration
- Runtime mflux: https://github.com/mflux-community/mflux
- Issue de mflux sobre metadatos de shard: https://github.com/mflux-community/mflux/issues/1033
- Packs de comparacion: https://huggingface.co/mlx-community
