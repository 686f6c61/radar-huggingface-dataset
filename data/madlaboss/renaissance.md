# MadlabOSS/Renaissance

## Resumen

Renaissance es un proyecto de ingeniería de software, no un modelo de pesos entrenado por sus autores. Desarrollado por MadlabOSS, su objetivo es devolver la capacidad de ejecutar modelos de difusión de imagen y vídeo recientes en las GPU AMD Instinct MI50 y MI60 (arquitectura gfx906, 32 GB de HBM2), que las versiones actuales de ROCm y PyTorch han dejado de soportar. Para ello combina ZLUDA (que permite ejecutar PyTorch CUDA sobre hardware AMD bajo Windows) con kernels propios optimizados para gfx906: flash attention v7 y Turbo, GEMMs int8 sobre rocBLAS y capas fusionadas.

El repositorio de Hugging Face no contiene pesos: es la cara pública del proyecto, con descripciones, resultados de medición y salidas de ejemplo. Los pesos se descargan de las páginas originales de cada modelo soportado (FLUX.2 klein, FLUX 3 Image Klein, Wan 2.2 TI2V-5B, LongCat-Video-Avatar 1.6). El proyecto declara aceleraciones de entre 2,3 y 2,8 veces sobre su propio punto de partida en tareas de imagen, vídeo y avatares parlantes, y de hasta 6 veces en entrenamiento de LoRA.

Es relevante ahora porque las MI50/MI60 de 32 GB se encuentran baratas en el mercado de segunda mano y conservan un ancho de banda de memoria considerable, lo que las convierte en una alternativa de bajo coste para inferencia de difusión, siempre que se acepte la ruta de compatibilidad que propone el proyecto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo único: capa de ejecución y kernels para modelos de difusión (FLUX.2 klein, FLUX 3 Image Klein, Wan 2.2 TI2V-5B, LongCat-Video-Avatar 1.6) sobre gfx906 vía ZLUDA |
| Parámetros totales | No disponible (depende del modelo cargado; el repo no contiene pesos) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (en vídeo se miden secuencias de hasta 27k tokens en atención) |
| Tipos de cuantización | int8 W8A8 (activaciones por token, pesos por canal), fp16, fp32 (etapa de referencia "gold") |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica (el repositorio no incluye pesos; se descargan de las páginas originales de cada modelo) |

## Arquitectura y entrenamiento

Renaissance no entrena un modelo de difusión propio. Es una pila de software que adapta modelos existentes a gfx906: ejecuta PyTorch CUDA sobre Windows mediante ZLUDA y añade kernels específicos para la arquitectura. Entre ellos destacan flash attention v7 y Turbo (con Q·Kᵀ en int8 usando `v_dot4_i32_i8`, desarrollado a partir del kernel gfx906 de La Ruota, licencia BSD-3), GEMMs W8A8 sobre `rocblas_gemm_ex` y kernels fusionados (QK norm + RoPE, LayerNorm + modulación + cuantización, dequant + gate + residual y sus equivalentes para Wan).

Como gfx906 carece de unidades bf16, el proyecto mantiene el flujo residual en fp32 donde los modelos entrenados en bf16 desbordarían fp16, y decodifica el VAE por franjas o teselas. Para dos tarjetas, Wan reparte el CFG entre ambas (resultado idéntico bit a bit al de una sola) y LongCat usa paralelismo de contexto (Ulysses) con el intercambio enrutado por memoria de host fijada, ya que ZLUDA no dispone de NCCL. El proyecto define cinco etapas de ejecución (hd, hdfast, quality, speed, superspeed) que intercambian fidelidad numérica por velocidad.

## Capacidades

- Generación de imágenes texto-a-imagen con FLUX.2 klein (4B y 9B, base y destilado) y FLUX 3 Image Klein, hasta 2048 px.
- Generación de vídeo texto-a-vídeo e imagen-a-vídeo con Wan 2.2 TI2V-5B en 720p, hasta 121 fotogramas (unos 5 segundos).
- Generación de avatares parlantes a partir de una foto y un audio con LongCat-Video-Avatar 1.6 (13,6B).
- Entrenamiento de LoRA sobre FLUX.2 klein base 4B a 512 px.
- Cuantización int8 W8A8 por etapas, con control explícito del compromiso entre velocidad y fidelidad.
- Ejecución en una o dos GPU MI60, con reparto de CFG o paralelismo de contexto según el modelo.
- Servidor HTTP con API y cola de trabajos sobre ambas tarjetas, más interfaz gráfica con pestañas Create y Models.
- Soporte de Windows sobre hardware AMD gfx906 mediante ZLUDA.

## Casos de uso

- Generación de imágenes por lotes en estudios con hardware de segunda mano: un MI60 de 32 GB ejecuta FLUX.2 klein 9B destilado a 1024 px en 23,1 s de denoising con la etapa superspeed, lo que permite producir cientos de imágenes al día por tarjeta.
- Producción de vídeo corto para redes sociales: Wan 2.2 TI2V-5B genera clips de 5 segundos en 720p en unos 26 minutos por clip con dos MI60, adecuado para piezas de catálogo o previsualizaciones.
- Avatares parlantes para formación o marketing: LongCat-Video-Avatar 1.6 produce un vídeo de 71 segundos desde una foto y un audio en 5 h 55 min con una MI60, útil para contenido pregrabado donde la latencia no es crítica.
- Ajuste fino de estilos con LoRA: el entrenamiento a 512 px con lote 1 tarda 1,60 s por paso en la configuración mixta con base int8, frente a 9,75 s en bf16, lo que hace viable iterar estilos propios en hardware económico.
- Prototipado e investigación en difusión: la existencia de una referencia fp32 ("gold") y de etapas intermedias permite medir el impacto numérico de la cuantización con distancias de 22 a 30 dB según etapa.
- Despliegue interno de un servicio de generación multimodal: la API HTTP y la cola de trabajos sobre dos tarjetas permiten montar un servicio de imágenes, vídeo y avatares con una única instalación.
- Reutilización de parques de GPU heredadas: organizaciones con MI50/MI60 retiradas de soporte oficial pueden seguir ejecutando modelos de finales de 2026 sin migrar de hardware.

## Benchmarks y rendimiento

Todas las mediciones corresponden a una MI60 y cubren solo el denoising, salvo que se indique lo contrario. La línea base es el punto de partida del proyecto: kernel flash gfx906 original de La Ruota con precisión mixta fp16.

| Modelo | Tarea | Línea base | Renaissance superspeed | Aceleración |
|---|---|---|---|---|
| FLUX.2 klein base 4B + LoRA | imagen, 20 pasos, CFG, 1024 / 2048 px | 128 s / 814 s | 50 s / 326 s | 2,6× / 2,5× |
| FLUX.2 klein 4B (destilado) | imagen, 8 pasos, 1024 / 2048 px | 26,2 s / 163 s | 10,7 s / 66 s | 2,4× / 2,5× |
| FLUX.2 klein 9B (destilado) | imagen, 8 pasos, 1024 / 2048 px | 59,2 s / 397 s | 23,1 s / 143 s | 2,6× / 2,8× |
| FLUX 3 Image Klein | imagen, 16 pasos, 1024 / 2048 px | 59,2 s / 416 s | 23,7 s / 167 s | 2,5× / 2,5× |
| Wan 2.2 TI2V-5B | vídeo 720p, 33 fotogramas, 50 pasos, CFG | 799 s | 355 s (una tarjeta) / 180 s (dos) | 2,3× / 4,4× |
| Wan 2.2 TI2V-5B | vídeo 720p, 121 fotogramas, dos tarjetas | no disponible | 20 min de denoising, unos 26 min por clip | no disponible |
| LongCat-Video-Avatar 1.6 (13,6B) | vídeo parlante desde foto + audio, 736×544, por paso | 276 s (proyección) | 109 s (una tarjeta) / 60 s (dos, contexto paralelo) | 2,5× / 4,5× |
| FLUX.2 klein base 4B LoRA | entrenamiento, 512 px, lote 1, por paso | 9,75 s (bf16) | 1,60 s (mixta + base int8) | 6× |

Datos adicionales de kernels en una MI60 con secuencias de vídeo (27k tokens): 13,9 TF en fp16 y 17,1 TF con Q·Kᵀ int8, frente a 7,1 TF del kernel original y 4,7 TF de la atención de PyTorch. Los GEMMs W8A8 alcanzan 34–38 TOPS frente a 9–10 TF en fp16.

## Requisitos de hardware

- GPU objetivo: AMD Instinct MI50 o MI60 (gfx906) con 32 GB de HBM2. No se documenta soporte para otras arquitecturas.
- Sistema operativo: Windows, con ZLUDA como capa de traducción de CUDA.
- VRAM: LongCat-Video-Avatar 1.6 (13,6B) no cabe en una tarjeta de 32 GB en fp16; requiere dos GPU o proyecciones por bloques. Los modelos FLUX caben en una MI60.
- Configuración multi-GPU: dos MI60 para Wan (reparto de CFG) y LongCat (paralelismo de contexto Ulysses).
- No cabe en GPU de consumo convencionales (NVIDIA/AMD domésticas): el proyecto está atado a gfx906 y a ZLUDA.
- Despliegue: servidor HTTP propio del proyecto con cola de trabajos, más interfaz gráfica. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el denoising de una imagen de 1024 px con FLUX.2 klein 4B destilado tarda 10,7 s en superspeed.

## Comparativa con modelos similares

No disponible. Renaissance no es un modelo comparable en parámetros o contexto con otros modelos de difusión: es una capa de ejecución y optimización sobre modelos de terceros. Como referencia de los modelos que ejecuta:

| Modelo soportado | Tarea | Parámetros | Licencia del modelo | Disponibilidad |
|---|---|---|---|---|
| FLUX.2 klein 4B / 9B | imagen | 4B / 9B | no disponible en la información | página original del modelo |
| FLUX 3 Image Klein | imagen | no disponible | no disponible en la información | página original del modelo |
| Wan 2.2 TI2V-5B | vídeo | 5B | no disponible en la información | página original del modelo |
| LongCat-Video-Avatar 1.6 | avatar parlante | 13,6B | no disponible en la información | página original del modelo |

## Limitaciones y advertencias

- El repositorio no contiene pesos: cualquiera que espere descargar un modelo listo para usar encontrará solo documentación, resultados y ejemplos.
- Dependencia de ZLUDA bajo Windows: no hay soporte de NCCL, por lo que la comunicación entre tarjetas se enruta por memoria de host fijada.
- gfx906 carece de unidades bf16; el proyecto debe mantener el flujo residual en fp32 para evitar desbordamientos en fp16, lo que condiciona la fidelidad numérica.
- Las etapas int8 introducen pérdida medible: 22–26 dB de distancia a la referencia fp32 en `speed` y `superspeed`, con cambios en detalles pequeños (botones, mechones de pelo) aunque se conservan composición, pose y colores.
- Las aceleraciones publicadas son sobre el propio punto de partida del proyecto, no sobre implementaciones optimizadas de referencia en otras plataformas.
- La línea base de LongCat por paso es una proyección a partir de un bloque del transformer, no una medición completa (el modelo no cabe en una tarjeta).
- El proyecto está atado a hardware descatalogado y a una capa de compatibilidad no oficial; la continuidad depende de ZLUDA y de que no cambien las versiones de PyTorch.
- La licencia Apache 2.0 cubre el repositorio del proyecto, pero no necesariamente los pesos de los modelos de terceros que descarga; conviene revisar la licencia de cada modelo original antes de un uso comercial.
- No se documentan sesgos, cobertura idiomática ni tasas de alucinación, al no ser un modelo de lenguaje.
- El repositorio figura con 0 descargas y 0 likes, y un tamaño de 0,0 GB en el momento de la consulta: no hay evidencia de adopción pública.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MadlabOSS/Renaissance
- Código, guía de instalación e informes de medición: https://github.com/Archimedes1618/renaissance
- ZLUDA: https://github.com/lshqqytiger/ZLUDA
- La Ruota (kernel gfx906 de origen, BSD-3): https://github.com/2S-2Solution/la-ruota
- Muestras de vídeo: https://huggingface.co/MadlabOSS/Renaissance/resolve/main/media/wan5b_katzen_121f_superspeed.mp4 y https://huggingface.co/MadlabOSS/Renaissance/resolve/main/media/avatar_showcase_superspeed.mp4
