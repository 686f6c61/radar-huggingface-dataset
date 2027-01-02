# MR-kartoshki/AniRes-v2.1

## Resumen

AniRes v2.1 es una familia de modelos de superresolucion (upscaling) especializada en anime, desarrollada por MR-kartoshki. Incluye tres variantes con factores de escala especificos (`2x`, `3x` y `4x`) basadas en una arquitectura propia denominada `WSR-Exp` (polyphase inverted-expansion, `p=2`), disenada para restaurar y ampliar fotogramas de anime manteniendo la fidelidad perceptual y la supresion de ruido.

La version `v2.1.0` mantiene exactamente las arquitecturas, el numero de parametros y el coste de inferencia de `v2.0.0`, pero mejora la fidelidad en anime moderno, la calidad perceptual (LPIPS-VGG y DISTS), la supresion de ruido en zonas planas y limpias, el error en bordes de bloque y la restauracion de grano de pelicula. Los modelos son extremadamente ligeros (entre 625.000 y 2,66 millones de parametros) y se distribuyen en formatos nativos `ASR2` (FP16) y Safetensors (FP32 y FP16).

El proyecto se acompana de codigo fuente y un motor C++20/CUDA publicado en GitHub, lo que permite integrar los pesos en pipelines de video con aceleracion por tensor cores. Su licencia MIT y su reducido tamano lo hacen especialmente atractivo para procesado de video en produccion, restauracion de archivos antiguos y herramientas de escritorio con GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `WSR-Exp` (`p=2` polyphase inverted-expansion), especifica por escala: `WSR-Exp64/128-B4-NoGate` (`2x`), `WSR-Exp128/192-B3` (`3x`), `WSR-Exp128/256-B4` (`4x`) |
| Parametros totales | `2x`: 625.000; `3x`: 1,52 millones; `4x`: 2,66 millones |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision/superresolucion, no de texto) |
| Tipos de cuantizacion | FP16 y FP32 (pesos en `ASR2` nativo FP16 y Safetensors FP32/FP16) |
| Idiomas soportados | No disponible (procesa imagen/video, sin componentes linguisticos) |
| Licencia | MIT |
| Formato de pesos | `ASR2` nativo (FP16) y Safetensors (FP32 y FP16) |
| Factor de escala | `2x`, `3x`, `4x` (modelos independientes por escala) |
| Libreria | `anires` |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

AniRes v2.1 emplea una arquitectura `WSR-Exp` basada en una expansion invertida polifasica con `p=2`, disenada de forma especifica para cada factor de escala. Las tres variantes difieren en la configuracion de canales y bloques: `WSR-Exp64/128-B4-NoGate` para `2x`, `WSR-Exp128/192-B3` para `3x` y `WSR-Exp128/256-B4` para `4x`. La variante `2x` omite el mecanismo de gate (`NoGate`), mientras que las variantes `3x` y `4x` emplean 4 y 3 bloques respectivamente.

Los pesos son "model soups" que combinan checkpoints de refinamiento de `v2.0.0` y `v2.1`: proporcion 50/50 en `2x` y `3x`, y 75/25 entre `v2.0` y `v2.1` en `4x`. La informacion disponible no detalla el numero de tokens o fotogramas de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF/DPO (no procede en un modelo de vision). El autor indica que `v2.1.0` preserva arquitecturas, parametros y coste computacional de `v2.0.0`, mejorando la fidelidad en anime moderno, la calidad perceptual, la supresion de ruido en zonas limpias, el error en bordes de bloque y la restauracion de grano.

La paridad de exportacion entre formatos esta verificada: los `.safetensors` en FP32 son identicos bit a bit a la referencia, y las versiones nativas `ASR2` FP16 y Safetensors FP16 presentan diferencias maximas del orden de 3e-3 a 7e-4 (66,72-65,20 dB en `ASR2` y 83,83-79,22 dB en Safetensors FP16 segun escala).

## Capacidades

- Superresolucion de imagen y video con factores de escala `2x`, `3x` y `4x` mediante modelos independientes por escala.
- Restauracion y mejora de fotogramas de anime: fidelidad en trazos y lineas, zonas planas y colores solidos.
- Supresion de ruido en zonas planas y limpias (mejora medida en "Clean Flat Noise").
- Reduccion del error en bordes de bloque (block-boundary error), relevante en contenido comprimido.
- Restauracion de grano de pelicula (grain ratio controlado).
- Estabilidad temporal: mantenimiento de MAE temporal en fotogramas estaticos.
- Ejecucion acelerada por tensor cores CUDA mediante el motor C++20/CUDA propio.
- No soporta generacion de texto, tool calling, agentes ni capacidades linguisticas: es exclusivamente un modelo de vision para upscaling.

## Casos de uso

- Restauracion de anime clasico o de baja resolucion: aplicar la variante `2x` o `4x` a fotogramas de archivo para recuperar detalle en lineas y fondos, aprovechando la supresion de ruido en zonas planas y la mejora en error de bloque.
- Reescalado de video en produccion de streaming: integrar el motor C++20/CUDA en pipelines de transcodificacion para ampliar contenido `480p`/`720p` a `1080p`/`4K` con consumo de VRAM minimo (pesos de 1,2 a 10,2 MB).
- Herramientas de escritorio para usuarios: los modelos caben en cualquier GPU de consumo y en CPU, por lo que pueden embeberse en aplicaciones de upscaling local sin dependencias pesadas.
- Procesado por lotes con `fresh20` y contenido CRF: las mejoras de PSNR y LPIPS frente a `v2.0` en subconjuntos CRF 22 y Dark CRF 28 lo hacen adecuado para limpiar material con compresion visible.
- Restauracion de grano cinematografico: el control de "Grain Ratio" permite conservar la textura de grano de pelicula en anime con estetica de celuloide sin perder nitidez.
- Integracion en pipelines de compilacion de video: los `.safetensors` en FP32/FP16 y `ASR2` con checksums SHA-256 permiten verificacion de integridad en despliegues automatizados y reprodutibilidad.
- Uso en investigacion de superresolucion de anime: pesos ligeros (hasta 2,66 M de parametros) utiles como baseline reproducible bajo licencia MIT.

## Benchmarks y rendimiento

Resultados publicados por el autor en subconjuntos held-out (LPIPS-VGG y DISTS, menor es mejor). Se comparan `v2.0` frente a `v2.1`.

### Escala `2x`

| Subconjunto | Modelo | RGB PSNR | Y-SSIM | LPIPS-VGG | DISTS | Grain Ratio | Clean Flat Noise | Block Err |
|---|---|---|---|---|---|---|---|---|
| CRF 22 (n=24) | v2.0 | 34,549 | 0,9312 | 0,2736 | 0,1529 | 0,7953 | 0,001876 | 0,007260 |
| CRF 22 (n=24) | v2.1 | 34,661 | 0,9320 | 0,2720 | 0,1500 | 0,7830 | 0,001714 | 0,007232 |
| Dark CRF 28 (n=8) | v2.0 | 33,387 | 0,8844 | 0,3716 | 0,2326 | 0,6585 | 0,001774 | 0,006987 |
| Dark CRF 28 (n=8) | v2.1 | 33,438 | 0,8848 | 0,3707 | 0,2301 | 0,6423 | 0,001550 | 0,006974 |
| fresh20 (n=20) | v2.0 | 37,540 | 0,9575 | 0,2202 | 0,1190 | 0,9017 | 0,002420 | 0,005106 |
| fresh20 (n=20) | v2.1 | 37,691 | 0,9584 | 0,2113 | 0,1120 | 0,8863 | 0,002304 | 0,005039 |
| Berserk (n=100) | v2.0 | 30,696 | 0,8908 | 0,3306 | 0,1672 | 0,5877 | 0,002324 | 0,009144 |
| Berserk (n=100) | v2.1 | 30,675 | 0,8893 | 0,3192 | 0,1555 | 0,6070 | 0,002328 | 0,009101 |
| CelAnime (n=228) | v2.0 | 30,271 | 0,9350 | 0,1879 | 0,1231 | 0,9227 | 0,002655 | 0,008609 |
| CelAnime (n=228) | v2.1 | 30,237 | 0,9345 | 0,1881 | 0,1238 | 0,9212 | 0,002628 | 0,008648 |

MAE temporal estatico (n=10): `v2.0` 0,005953 frente a `v2.1` 0,005951.

### Escala `3x`

| Subconjunto | Modelo | RGB PSNR | Y-SSIM | LPIPS-VGG | DISTS | Grain Ratio | Clean Flat Noise | Block Err |
|---|---|---|---|---|---|---|---|---|
| CRF 22 (n=24) | v2.0 | 32,648 | 0,8973 | 0,3161 | 0,1833 | 0,7658 | 0,002367 | 0,008331 |
| CRF 22 (n=24) | v2.1 | 32,748 | 0,8984 | 0,3139 | 0,1806 | 0,7556 | 0,002157 | 0,008246 |
| Dark CRF 28 (n=8) | v2.0 | 31,715 | 0,8464 | 0,3877 | 0,2496 | 0,6331 | 0,002252 | 0,007784 |
| Dark CRF 28 (n=8) | v2.1 | 31,712 | 0,8469 | 0,3835 | 0,2477 | 0,6206 | 0,001965 | 0,007744 |
| fresh20 (n=20) | v2.0 | 35,471 | 0,9343 | 0,2827 | 0,1537 | 0,8975 | 0,002878 | 0,005807 |
| fresh20 (n=20) | v2.1 | 35,622 | 0,9355 | 0,2675 | 0,1444 | 0,8872 | 0,002709 | 0,005674 |

MAE temporal estatico (n=10): `v2.0` 0,006881 frente a `v2.1` 0,006915.

### Escala `4x`

| Subconjunto | Modelo | RGB PSNR | Y-SSIM | LPIPS-VGG | DISTS | Grain Ratio | Clean Flat Noise | Block Err |
|---|---|---|---|---|---|---|---|---|
| CRF 22 (n=24) | v2.0 | 31,413 | 0,8652 | 0,3395 | 0,2175 | 0,7169 | 0,002351 | 0,009709 |
| CRF 22 (n=24) | v2.1 | 31,461 | 0,8658 | 0,3385 | 0,2161 | 0,7122 | 0,002285 | 0,009680 |
| Dark CRF 28 (n=8) | v2.0 | 30,616 | 0,8229 | 0,3966 | 0,2654 | 0,6038 | 0,002519 | 0,009407 |

El resto de filas de `4x` no esta disponible en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: muy reducida. Los pesos ocupan entre 1,2 MB (`2x` FP16) y 10,2 MB (`4x` FP32); el consumo dominante sera el de los buffers de activaciones y fotogramas, no los pesos.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; se aprovechan tensor cores en arquitecturas modernas (Ampere, Ada, Hopper y posteriores).
- GPU de consumo: cabe sin problemas en cualquier GPU de consumo, incluso integradas o con poca VRAM, dado el tamano de los pesos.
- Opciones de despliegue: motor nativo C++20/CUDA del repositorio AniRes; los `.safetensors` pueden cargarse en PyTorch. No consta soporte oficial en vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM, no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del factor de escala, la resolucion de entrada y la GPU.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de superresolucion de anime (parametros, contexto, rendimiento o licencia), por lo que la comparativa con alternativas externas queda como "no disponible". La unica comparacion disponible es interna, frente a `v2.0.0` (ver tabla de benchmarks), donde `v2.1` mejora sobre todo LPIPS-VGG, DISTS, ruido en zonas planas y error de bloque, con retrocesos minimos en algunos subconjuntos (por ejemplo, PSNR en `Berserk` y `CelAnime` a `2x`).

## Limitaciones y advertencias

- Especializacion exclusiva en anime: no es un modelo de proposito general; su rendimiento en fotografia real o video no anime no esta documentado.
- Modelos independientes por escala: es necesario elegir el fichero correcto (`2x`, `3x` o `4x`); no hay un unico modelo que cubra todos los factores.
- Riesgo de artefactos en contenido fuera de dominio: la informacion disponible no detalla el comportamiento en escenas no vistas ni en material muy degradado.
- Sesgos conocidos: no disponibles; no se documenta composicion del dataset de entrenamiento.
- Licencia MIT: permite uso comercial y modificacion, pero se recomienda conservar la atribucion y revisar los terminos exactos del motor C++20/CUDA del repositorio, que puede tener condiciones propias.
- Dependencia de CUDA para aceleracion: sin motor CUDA, el rendimiento puede degradarse sustancialmente.
- Efecto de "model soup": los pesos combinan checkpoints `v2.0` y `v2.1`; algunas metricas (por ejemplo PSNR en `Berserk` a `2x` y `CelAnime` a `2x`) retroceden ligeramente frente a `v2.0`, por lo que conviene validar en el dominio concreto antes de desplegar.
- Compatibilidad: la libreria `anires` es propia y de nicho; la integracion en frameworks genericos requiere convertir desde Safetensors y gestionar la carga por escala.

## Enlaces

- Hugging Face: https://huggingface.co/MR-kartoshki/AniRes-v2.1
- Repositorio GitHub (codigo y motor C++20/CUDA): https://github.com/MR-kartoshki/AniRes
- Release GitHub v2.1.0: https://github.com/MR-kartoshki/AniRes/releases/tag/v2.1.0
- Version anterior v2.0.0: https://huggingface.co/MR-kartoshki/AniRes-v2
- Version inicial v1.0.0: https://huggingface.co/MR-kartoshki/AniRes-v1
