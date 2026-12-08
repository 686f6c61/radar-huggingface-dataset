# hermitdave/FLUX.2-klein-4B-RCO45-DiT-6bitTE-MLX

## Resumen

FLUX.2-klein-4B-RCO45-DiT-6bitTE-MLX es una cuantizacion mixta en formato MLX del modelo de generacion de imagenes black-forest-labs/FLUX.2-klein-4B, un checkpoint destilado de 4B parametros de la familia FLUX.2 de Black Forest Labs. La publica el usuario hermitdave mediante su pipeline rco-mlx, un asignador de precision mixta basado en programacion dinamica (DP) sobre un banco de errores RTN por tensor. El paquete reduce el modelo de 14,87 GiB en BF16 a 5,07 GiB, lo que permite ejecutar generacion de imagenes en Apple Silicon con memoria unificada moderada.

La innovacion principal no es la cuantizacion por tensor (que segun el autor apenas aporta frente a la uniforme), sino la decision estructural de que componentes permanecen en BF16 y el recorte de capas muertas del text encoder. El DiT se cuantiza a 4 bits con globales y normas en BF16, el text encoder a 6 bits en embeddings y capas 0-26, y a 2 bits en las capas 27-35, que solo afectan a estados ocultos que el condicionamiento de Flux2 no lee. El VAE se mantiene integro en BF16.

Es relevante para desarrolladores que quieran desplegar FLUX.2-klein-4B en Macs con 32-64 GB de memoria unificada, con latencias medidas de aproximadamente 4,4 s por imagen a 512x512 y 22 s a 1024x1024 en un equipo Apple Silicon de 64 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) destilado + text encoder + VAE, cuantizacion mixta MLX |
| Parametros totales | 4B (checkpoint base FLUX.2-klein-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | DiT 4-bit affine grupo 64 (4,50 bpw efectivos); text encoder 6-bit affine grupo 64 en embeddings y capas 0-26, 2-bit affine grupo 64 en capas 27-35; globales, normas y VAE en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en layout mflux (MLX) |

## Arquitectura y entrenamiento

El modelo base es un Diffusion Transformer destilado de 4B parametros de la familia FLUX.2, disenado para generar imagenes en 4 pasos de muestreo. Esta publicacion no entrena ni afina el modelo: es exclusivamente una reempaquetacion cuantizada para el runtime mflux sobre MLX. La cuantizacion se realizo con el asignador RCO (rco-mlx), que resuelve una asignacion de bits por tensor mediante programacion dinamica sobre un banco de errores RTN medido a 2, 3, 4, 6 y 8 bits con grupo 64. Curiosamente, para este modelo el resultado de la DP a 4,5 bpw objetivo fue una asignacion uniforme de 4 bits en el DiT, que el autor conservo en lugar de forzar una asignacion no uniforme.

La decision tecnica mas relevante es el tratamiento de las capas 27-35 del text encoder: el condicionamiento de Flux2 solo lee los estados ocultos 9, 18 y 27 (salidas de las capas 8, 17 y 26), de modo que las 63 matrices lineales de las capas 27-35 pueden cuantizarse a 2 bits sin efecto medible downstream, tanto en mflux como en diffusers. El autor documenta que las tecnicas de asignacion por tensor (RTN, ponderacion por Hessiano, ranking por ablacion) apenas mejoraron sobre la cuantizacion uniforme; lo que realmente importo fue mantener en BF16 los globales del DiT y elegir bien el ancho de bits del text encoder.

## Capacidades

- Generacion de imagenes texto-a-imagen con el pipeline text-to-image de FLUX.2-klein-4B.
- Muestreo destilado en 4 pasos, apto para generacion rapida.
- Resoluciones de 512x512 y 1024x1024 (el backend FLUX de MLX-Serve esta fijado a 1024x1024).
- Control de semilla para reproducibilidad.
- Integracion con mflux mediante el comando mflux-generate-flux2.
- Integracion con MLX-Serve mediante los endpoints /v1/load-model y /v1/images/generations.
- No soporta tool calling, agentes, vision de entrada ni audio: es un modelo puramente generativo de imagenes.

## Casos de uso

- Prototipado rapido en Mac: generar imagenes de prueba a 512x512 en unos 4,4 s permite iterar prompts y semillas en local sin GPU dedicada, usando memoria unificada de un Apple Silicon de 64 GB.
- Generacion de ilustraciones para documentacion tecnica: el paquete ocupa 5,07 GiB, por lo que puede convivir con otras aplicaciones en un portatil Apple Silicon sin agotar la memoria.
- Servicio de generacion de imagenes en local con MLX-Serve: exponer un endpoint HTTP compatible con el formato de MLX-Serve para que una aplicacion web solicite imagenes a 1024x1024 con latencias de unos 22 s.
- Creacion de assets para videojuegos o prototipos: generar variaciones de conceptos visuales con semilla fija para mantener consistencia entre iteraciones.
- Evaluacion comparativa de cuantizaciones: usar el paquete como referencia de 4-6 bits frente a los packs de mlx-community (4, 6 y 8 bits) para medir el equilibrio entre calidad y tamano en un pipeline propio.
- Generacion por lotes en CI o scripts: el modelo cabe en un repo de 5,5 GB y se carga con mflux, lo que facilita automatizar la produccion de imagenes de prueba en pipelines de integracion.
- Investigacion sobre cuantizacion: el paquete y sus artefactos de calibracion y validacion publicados aparte sirven para reproducir los experimentos de ablacion de capas muertas del text encoder.

## Benchmarks y rendimiento

Fidelidad medida por el autor frente al pipeline BF16 puro, con 100 prompts de DiffusionDB disjuntos de la calibracion, semilla 42 y 4 pasos, a 512x512 (n=100) y 1024x1024 (n=20):

| Pack @512² | PSNR vs BF16 | LPIPS | Tamano |
|---|---|---|---|
| Este pack (RCO45 DiT + TE 6-bit) | 18,33 ± 5,78 dB | 0,253 ± 0,084 | 5,07 GiB |
| mlx-community 4-bit | 16,38 ± 5,41 dB | 0,331 ± 0,099 | 4,30 GiB |
| mlx-community 6-bit | 20,16 ± 6,14 dB | 0,190 ± 0,080 | 6,14 GiB |
| mlx-community 8-bit | 22,32 ± 6,14 dB | 0,130 ± 0,062 | 7,98 GiB |
| Mismo DiT + text encoder BF16 | 19,40 ± 5,87 dB | 0,217 ± 0,083 | ~9,9 GiB |

Comparaciones pareadas: +1,95 ± 0,39 dB frente a mlx-community 4-bit (90 de 100 victorias) y -1,84 dB frente a mlx-community 6-bit. A 1024x1024 (n=20) el pack mide 16,16 dB y LPIPS 0,320, manteniendo el mismo orden. Los embeddings del text encoder frente a BF16 dan un relRMSE de 0,050, frente a 0,122 del text encoder de mlx-community 4-bit.

Rendimiento de generacion medido en Apple Silicon con 64 GB: aproximadamente 4,4 s por imagen a 512x512 y 22 s por imagen a 1024x1024.

## Requisitos de hardware

- VRAM/memoria unificada: el pack ocupa 5,07 GiB de pesos; con activaciones y buffers de inferencia conviene disponer de al menos 8-12 GB de memoria unificada.
- Hardware objetivo: Apple Silicon con MLX (el autor midio en un equipo de 64 GB). No esta pensado para CUDA ni para GPUs NVIDIA.
- GPUs recomendadas: no aplica; el formato MLX no se ejecuta en A100, H100 ni RTX 4090. En Mac, se recomienda un chip de la familia M-series con 16 GB o mas de memoria unificada.
- Cabe en consumer: si, en Macs consumer con memoria unificada suficiente.
- Despliegue: mflux (comando mflux-generate-flux2) y MLX-Serve. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~4,4 s/imagen a 512x512 y ~22 s/imagen a 1024x1024 en Apple Silicon de 64 GB, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (PSNR @512²) | Tamano | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Este pack (RCO45 DiT + TE 6-bit) | 4B | no disponible | 18,33 dB | 5,07 GiB | Apache-2.0 | MLX (mflux, MLX-Serve) |
| mlx-community flux2-klein-4b-4bit | 4B | no disponible | 16,38 dB | 4,30 GiB | Apache-2.0 (base) | MLX |
| mlx-community FLUX.2-Klein-4B-6bit | 4B | no disponible | 20,16 dB | 6,14 GiB | Apache-2.0 (base) | MLX |
| mlx-community flux2-klein-4b-8bit | 4B | no disponible | 22,32 dB | 7,98 GiB | Apache-2.0 (base) | MLX |

## Limitaciones y advertencias

- Compresion con perdida: la fidelidad frente a BF16 es de 18,33 dB de PSNR y LPIPS 0,253, inferior a los packs de 6 y 8 bits de mlx-community.
- Solo texto-a-imagen: no admite entradas de imagen, audio ni texto conversacional.
- Los metadatos de los shards llevan niveles nominales (transformer 4, text encoder 6) como solucion provisional hasta que se fusione mflux-community/mflux#1033; la precision por capa se infiere de las formas almacenadas al cargar. El archivo RESTAMP_NOTE.md del repo lo explica.
- El tratamiento a 2 bits de las capas 27-35 asume que el consumidor lee los estados ocultos 9, 18 y 27. No debe reutilizarse el text encoder como encoder Qwen3 de proposito general que lea el estado oculto final.
- Los numeros de fidelidad son de una sola semilla (42) y del calendario destilado de 4 pasos; no cubren otras semillas ni mas pasos.
- Licencia Apache-2.0 heredada del modelo base, sin restricciones adicionales conocidas para uso comercial.
- No se han publicado datos sobre sesgos, alucinacion o cobertura idiomatica en la informacion disponible.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hermitdave/FLUX.2-klein-4B-RCO45-DiT-6bitTE-MLX
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Pipeline de cuantizacion rco-mlx: https://github.com/hermitdave/rco-mlx
- Pull request con detalles y mediciones: https://github.com/hermitdave/rco-mlx/pull/3
- Artefactos de calibracion y ablacion: https://huggingface.co/datasets/hermitdave/flux2-klein-4b-rco-calibration
- Runtime mflux: https://github.com/mflux-community/mflux
- Issue de mflux sobre metadatos de shards: https://github.com/mflux-community/mflux/issues/1033
- Packs de comparacion: https://huggingface.co/mlx-community
