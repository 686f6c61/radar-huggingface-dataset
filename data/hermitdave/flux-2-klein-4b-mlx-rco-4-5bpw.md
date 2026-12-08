# hermitdave/FLUX.2-klein-4B-MLX-RCO-4.5bpw

## Resumen

FLUX.2-klein-4B-MLX-RCO-4.5bpw es una cuantizacion mixta de precision del modelo de generacion de imagenes black-forest-labs/FLUX.2-klein-4B, un checkpoint destilado de 4B parametros de la familia FLUX.2. Lo publica hermitdave, autor del pipeline de cuantizacion rco-mlx, y esta empaquetado en formato MLX para ejecutarse en Apple Silicon mediante la libreria mflux. El objetivo es reducir el peso del modelo de 14,87 GiB en BF16 a 5,07 GiB manteniendo la mayor fidelidad posible frente a la pipeline original.

El modelo resuelve el problema de desplegar generacion de imagenes de calidad en hardware de consumo con memoria unificada limitada (equipos Apple Silicon). Frente a las cuantizaciones uniformes de mlx-community (4-bit y 6-bit), este pack aplica una asignacion no uniforme: el transformer DiT va a 4 bits con globals en BF16, el text encoder a 6 bits con las capas 27-35 a 2 bits (consideradas muertas para el condicionamiento de FLUX.2), y el VAE se mantiene en BF16.

Es relevante ahora porque demuestra una estrategia de cuantizacion consciente de la estructura del modelo: en lugar de repartir bits uniformemente, identifica que componentes deben permanecer en alta precision y que capas pueden degradarse sin efecto medible en la salida. El resultado es un pack de 5,07 GiB que supera a la cuantizacion 4-bit de referencia en PSNR y LPIPS, aunque queda por debajo de la de 6 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer DiT (diffusion transformer) con text encoder y VAE; checkpoint destilado de FLUX.2-klein-4B |
| Parametros totales | 4B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | DiT 4-bit affine (group 64) con globals BF16; text encoder 6-bit (capas 0-26) y 2-bit (capas 27-35), group 64; VAE BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mflux) |

## Arquitectura y entrenamiento

El modelo base es un checkpoint destilado de FLUX.2-klein-4B, un diffusion transformer (DiT) de 4B parametros para generacion texto-a-imagen que opera con un schedule destilado de 4 pasos. La pipeline completa incluye el transformer DiT, un text encoder y un VAE. La cuantizacion se ha realizado con el asignador RCO (presupuesto de precision por componente) sobre una base de datos de error RTN por tensor, aunque en el objetivo de 4,5 bpw la asignacion del DiT resulta uniforme a 4 bits.

La innovacion principal reside en el tratamiento estructural del text encoder: las capas 27-35 se cuantizan a 2 bits porque el condicionamiento de FLUX.2 solo lee los hidden states 9, 18 y 27 (salidas de las capas 8, 17 y 26), de modo que la ablacion de esas capas mide efecto nulo aguas abajo tanto en mflux como en diffusers. Ademas, los globals del DiT (embedders, modulaciones, norm_out, proj_out) y todas las normas se mantienen en BF16. El autor documenta que la asignacion por tensor individual (RTN, ponderada por Hessiana o por ablacion) apenas aporto frente a la cuantizacion uniforme; lo determinante fue que componentes permanecen en BF16 y el recorte de capas muertas.

## Capacidades

- Generacion de imagenes a partir de prompts de texto (text-to-image).
- Inferencia con schedule destilado de 4 pasos, lo que reduce el coste computacional por imagen.
- Generacion a 512x512 y 1024x1024 (esta ultima fijada en el backend FLUX de MLX-Serve).
- Ejecucion en Apple Silicon mediante mflux y MLX-Serve.
- No soporta tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de difusion para imagenes.
- Capacidades multilingues: no disponibles (dependen del text encoder subyacente, no documentadas en esta ficha).
- No dispone de modo thinking, vision de entrada ni audio.

## Casos de uso

- Generacion de imagenes en local en equipos Apple Silicon: el pack de 5,07 GiB permite ejecutar FLUX.2-klein-4B en Macs con memoria unificada de 16-32 GB, donde el checkpoint BF16 de 14,87 GiB no cabria con holgura.
- Prototipado rapido de ilustraciones: con ~4,4 s/imagen a 512x512 en un equipo de 64 GB, es adecuado para iterar sobre prompts y composiciones en un flujo de trabajo de diseno.
- Generacion de assets para entornos de desarrollo: integrable via MLX-Serve con `POST /v1/images/generations` para producir imagenes de prueba en pipelines de CI o demos internas.
- Creacion de contenido a 1024x1024: a ~22 s/imagen, sirve para generar ilustraciones de mayor resolucion en un portatil Apple sin GPU dedicada.
- Experimentacion con cuantizacion mixta: el pack y sus artefactos de calibracion publicados permiten reproducir y comparar estrategias de asignacion de bits en modelos de difusion.
- Banque de pruebas de fidelidad: util para investigadores que necesitan medir el impacto de la cuantizacion (PSNR, LPIPS) frente a BF16 con datos de validacion publicados.

## Benchmarks y rendimiento

Fidelidad medida frente a la pipeline BF16 pura, seed 42, 4 pasos, 100 prompts de DiffusionDB (subconjunto de 20 a 1024x1024):

| Pack @512² (n=100) | PSNR vs BF16 | LPIPS | Tamano |
|---|---|---|---|
| Este pack (RCO45 DiT + TE 6-bit) | 18,33 ± 5,78 dB | 0,253 ± 0,084 | 5,07 GiB |
| mlx-community 4-bit | 16,38 ± 5,41 dB | 0,331 ± 0,099 | 4,30 GiB |
| mlx-community 6-bit | 20,16 ± 6,14 dB | 0,190 ± 0,080 | 6,14 GiB |
| Mismo DiT + text encoder BF16 | 19,40 ± 5,87 dB | 0,217 ± 0,083 | ~9,9 GiB |

Comparaciones pareadas: +1,95 ± 0,39 dB frente a mlx-community 4-bit (90/100 victorias); −1,84 dB frente a mlx-community 6-bit. A 1024² (n=20): 16,16 dB / LPIPS 0,320, mismo orden. Los embeddings de prompt del text encoder frente a BF16 dan relRMSE 0,050 (frente a 0,122 del TE 4-bit de mlx-community).

## Requisitos de hardware

- VRAM/memoria estimada: 5,07 GiB de pesos; con overhead de runtime, se recomienda al menos 8-12 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (MLX). El autor mide en un equipo con 64 GB de memoria unificada.
- No esta pensado para GPU NVIDIA/AMD: el formato es MLX y las librerias de despliegue son mflux y MLX-Serve.
- Cabe en equipos de consumo Apple con 16 GB o mas de memoria unificada.
- Despliegue: mflux (`mflux-generate-flux2`) y MLX-Serve (registro del directorio local y endpoint `/v1/images/generations`).
- Latencia medida: ~4,4 s/imagen a 512x512 y ~22 s/imagen a 1024x1024 en Apple Silicon de 64 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | PSNR vs BF16 @512² | Licencia |
|---|---|---|---|---|---|
| Este pack (RCO45) | 4B | Mixta (4-bit DiT, 6/2-bit TE) | 5,07 GiB | 18,33 dB | Apache-2.0 |
| mlx-community flux2-klein-4b-4bit | 4B | Uniforme 4-bit | 4,30 GiB | 16,38 dB | Apache-2.0 |
| mlx-community FLUX.2-Klein-4B-6bit | 4B | Uniforme 6-bit | 6,14 GiB | 20,16 dB | Apache-2.0 |
| FLUX.2-klein-4B (BF16) | 4B | Sin cuantizar | 14,87 GiB | referencia | Apache-2.0 |

## Limitaciones y advertencias

- Compresion con perdida: la fidelidad no es identica a la pipeline BF16 (18,33 dB de PSNR medio frente a la referencia).
- Solo genera imagenes; el checkpoint destilado de 4B no sirve para tareas de texto, codigo o razonamiento.
- Los metadatos de los shards llevan niveles nominales (transformer 4, text encoder 6) como solucion provisional hasta que se fusione mflux-community/mflux#1033; la precision por capa se infiere de las formas almacenadas al cargar.
- El tratamiento a 2 bits de las capas 27-35 asume que el consumidor lee los hidden states 9/18/27 (cierto en mflux, diffusers y MLX-Serve). No reutilizar este text encoder como encoder Qwen3 de proposito general que lea el hidden state final.
- Las cifras de fidelidad son de una sola semilla (42) con el schedule destilado de 4 pasos.
- Dependencia del ecosistema MLX: no es portable a otros runtimes sin reconversion.
- Sesgos y riesgos de alucinacion visual: no documentados en la informacion disponible; son los heredados del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes del text encoder subyacente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hermitdave/FLUX.2-klein-4B-MLX-RCO-4.5bpw
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Pipeline de cuantizacion rco-mlx: https://github.com/hermitdave/rco-mlx
- Pull request con metodo y mediciones: https://github.com/hermitdave/rco-mlx/pull/3
- Artefactos de calibracion y ablacion: https://huggingface.co/datasets/hermitdave/flux2-klein-4b-rco-calibration
- Runtime mflux: https://github.com/mflux-community/mflux
- Issue de mflux sobre metadatos de shards: https://github.com/mflux-community/mflux/issues/1033
- Packs de comparacion: https://huggingface.co/mlx-community (flux2-klein-4b-4bit, FLUX.2-Klein-4B-6bit)
