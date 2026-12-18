# MadlabOSS/Renaissance

## Resumen

Renaissance es un proyecto de código abierto desarrollado por MadlabOSS que permite ejecutar modelos de difusión y de lenguaje de última generación sobre GPUs AMD Instinct MI50 y MI60 (arquitectura gfx906, 32 GB de HBM2) bajo Windows. El proyecto no contiene pesos de modelo: actúa como repositorio de descripción, resultados de medición y salidas de ejemplo, mientras que los pesos se descargan de sus páginas originales. Resuelve un problema concreto de infraestructura: las versiones actuales de PyTorch y ROCm han dejado de dar soporte a gfx906, por lo que estas tarjetas —baratas en el mercado de segunda mano y con gran ancho de banda de memoria— quedaban inutilizables para modelos recientes.

La solución combina ZLUDA (para ejecutar PyTorch CUDA sobre AMD bajo Windows) con kernels propios para gfx906: flash attention v7 y Turbo, GEMMs int8 sobre rocBLAS y capas fusionadas. Con ello, modelos de finales de 2026 como FLUX.2 klein, FLUX 3 Image Klein, Ideogram 4.6 dev, Wan 2.2 TI2V-5B, LongCat-Video-Avatar 1.6 y el modelo de lenguaje FLUNG 8B se ejecutan entre 2,3 y 7,4 veces más rápido que el punto de partida del propio proyecto.

El proyecto es relevante ahora porque demuestra que hardware descatalogado por los fabricantes puede seguir siendo competitivo para inferencia y entrenamiento de LoRA mediante optimizaciones a nivel de kernel, con cinco niveles de calidad/velocidad configurables por trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo único: proyecto de runtime y kernels para gfx906 que soporta modelos de difusión (FLUX.2 klein, FLUX 3 Image Klein, Ideogram 4.6 dev, Wan 2.2, LongCat-Video-Avatar) y un language flow model (FLUNG 8B) |
| Parametros totales | No disponible (depende del modelo soportado: 4B, 9B, 9.3B, 5B, 13.6B, 8B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (W8A8 con rotación Hadamard), fp16, fp32 (referencia "Gold") |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | El repositorio no contiene pesos (0.0 GB); los pesos se descargan de las páginas originales de cada modelo |

## Arquitectura y entrenamiento

Renaissance no entrena un modelo propio, sino que proporciona la capa de ejecución y optimización para modelos de terceros sobre gfx906. La pila técnica se apoya en ZLUDA para traducir llamadas CUDA de PyTorch a AMD bajo Windows, complementada con kernels específicos para gfx906: flash attention v7 y Turbo (con Q·Kᵀ en int8 mediante `v_dot4_i32_i8`), GEMMs int8 sobre rocBLAS y capas fusionadas. El proyecto define cinco etapas de ejecución seleccionables por trabajo: `hd` (flash attention v7), `hdfast` (añade pesos fp16, LoRA fusionado y kernels fusionados), `quality` (hdfast en el 40 % inicial de pasos y luego int8), `speed` (int8 W8A8 en todos los lineales de bloque con rotación Hadamard) y `superspeed` (speed más Q·Kᵀ en int8 en la atención).

Las distancias de calidad respecto a la referencia fp32 ("Gold") se miden en PSNR: `quality` queda a unos 31 dB (28 dB antes de la rotación) y `speed` a unos 29 dB (25 dB antes de la rotación), conservando composición, pose y colores y alterando solo detalles pequeños como un botón o un mechón de pelo. Para FLUNG 8B, el modelo de lenguaje con arquitectura language flow model, se reporta un 90,0 % en GSM8K (200 problemas) con 64 pasos de denoising y un 88,0 % con 32 pasos, frente al 87,9 % que Black Forest Labs reporta en bf16.

## Capacidades

- Generación de texto a imagen con FLUX.2 klein (4B y 9B, base y destilado), FLUX 3 Image Klein e Ideogram 4.6 dev.
- Edición de imagen con Ideogram 4.6 dev (12 pasos, 1024 y 2048 px).
- Generación de texto a vídeo e imagen a vídeo con Wan 2.2 TI2V-5B (720p, hasta 121 frames, 5 segundos).
- Generación de avatares parlantes (talking avatar) a partir de una foto y un clip de audio con LongCat-Video-Avatar 1.6 (13.6B).
- Chat y generación de texto con FLUNG 8B (language flow model), incluyendo razonamiento matemático (GSM8K).
- Entrenamiento de LoRA sobre FLUX.2 klein base 4B a 512 px, con precisión mixta e int8 en la base (6× más rápido que bf16).
- Ejecución multi-GPU con parallelismo de contexto (hasta 4,5× de aceleración en dos tarjetas para vídeo y avatar).
- Cinco etapas de calidad/velocidad configurables por trabajo (`hd`, `hdfast`, `quality`, `speed`, `superspeed`).

## Casos de uso

- Generación de imágenes en producción con FLUX 3 Image Klein: en una sola MI60, 1024 px y 16 pasos se completan en 23,7 s en etapa `superspeed` (frente a 59,2 s de la línea base), lo que permite integrar el modelo en pipelines de generación bajo demanda con GPUs de segunda mano.
- Edición de imágenes con Ideogram 4.6 dev: una edición a 1024 px con una imagen de referencia de 1 megapíxel consume unos 47 s de denoising en etapa `speed`, adecuado para herramientas de edición asistida por lotes.
- Generación de vídeo corto con Wan 2.2 TI2V-5B: clips de 5 s en 720p (121 frames) en dos MI60 requieren unos 20 minutos de denoising (unos 26 minutos por clip), viable para producción de contenido de formato corto en infraestructura de bajo coste.
- Avatares parlantes con LongCat-Video-Avatar 1.6: un vídeo de 71 s a partir de una foto y un audio se genera en 5 h 55 min en una MI60 en etapa `superspeed`, útil para creación de contenido formativo o presentaciones personalizadas sin GPUs de gama alta.
- Chat y asistencia matemática con FLUNG 8B: el modelo alcanza 57,5 tok/s y 90,0 % en GSM8K con 64 pasos (73 tok/s y 88,0 % con 32 pasos), lo que permite desplegar un asistente de razonamiento sobre tarjetas MI50/MI60 de 32 GB.
- Entrenamiento de LoRA para personalización de estilo: FLUX.2 klein base 4B se entrena a 512 px, batch 1, en 1,60 s por paso (6× más rápido que bf16), lo que hace viable el ajuste fino iterativo en una única tarjeta.
- Reutilización de infraestructura descatalogada: organizaciones con racks de MI50/MI60 que han quedado fuera de ROCm pueden recuperar capacidad de inferencia generativa sin migrar a GPUs nuevas, gracias a ZLUDA y a los kernels gfx906 del proyecto.

## Benchmarks y rendimiento

Todas las mediciones se realizan en una MI60 (32 GB HBM2) y cubren solo el denoising (sin text encoder ni VAE), salvo indicación contraria.

| Modelo | Tarea | Linea base | Renaissance `superspeed` | Aceleracion |
|---|---|---|---|---|
| FLUX.2 klein base 4B + LoRA | imagen, 20 pasos, CFG, 1024 / 2048 px | 128 s / 814 s | 50 s / 326 s | 2,6× / 2,5× |
| FLUX.2 klein 4B (destilado) | imagen, 8 pasos, 1024 / 2048 px | 26,2 s / 163 s | 10,7 s / 66 s | 2,4× / 2,5× |
| FLUX.2 klein 9B (destilado) | imagen, 8 pasos, 1024 / 2048 px | 59,2 s / 397 s | 23,1 s / 143 s | 2,6× / 2,8× |
| FLUX 3 Image Klein | imagen, 16 pasos, 1024 / 2048 px | 59,2 s / 416 s | 23,7 s / 167 s | 2,5× / 2,5× |
| Ideogram 4.6 dev (9,3B) | imagen y edicion, 12 pasos, 1024 / 2048 px | 79 s / no medido | 33 s / 224 s | 2,4× |
| Wan 2.2 TI2V-5B | video 720p, 33 frames, 50 pasos, CFG | 799 s | 355 s (1 tarjeta) / 180 s (2 tarjetas) | 2,3× / 4,4× |
| Wan 2.2 TI2V-5B | video 720p, 121 frames (5 s), 2 tarjetas | no disponible | 20 min denoising (~26 min por clip) | no disponible |
| LongCat-Video-Avatar 1.6 (13,6B) | avatar parlante, 736×544, por paso | 276 s (proyectado) | 109 s (1 tarjeta) / 60 s (2 tarjetas, context parallel) | 2,5× / 4,5× |
| FLUX.2 klein base 4B LoRA | entrenamiento, 512 px, batch 1, por paso | 9,75 s (bf16) | 1,60 s (mixto + int8) | 6× |
| FLUNG 8B | chat, GSM8K (200 problemas), velocidad de salida | 9,9 tok/s, 88,0 % (fp16) | 57,5 tok/s, 90,0 % (64 pasos); 73 tok/s, 88,0 % (32 pasos) | 5,8× / 7,4× |

Notas: LongCat no cabe en una tarjeta de 32 GB en fp16, por lo que la línea base se proyectó a partir de un bloque transformer (multiplicado por 48); la misma proyección da 112 s para `superspeed`, un 3 % por encima de los 109 s medidos. Para FLUNG 8B, la línea base es el código de referencia en la misma tarjeta en fp16 con flujo residual fp32 (gfx906 no tiene bf16); la velocidad depende del texto: las respuestas a problemas matemáticos necesitan menos pasos de denoising por bloque que la prosa libre (unos 25-30 tok/s). En Ideogram 4.6 dev la línea base a 2048 px no se midió; la etapa `hd` tarda 430 s a esa resolución.

## Requisitos de hardware

- GPU objetivo: AMD Instinct MI50 y MI60 (gfx906), 32 GB de HBM2. No se soportan otras arquitecturas según la información disponible.
- VRAM: los modelos de 4B a 9,3B caben en una tarjeta de 32 GB; LongCat-Video-Avatar 1.6 (13,6B) no cabe en una tarjeta en fp16 y requiere dos tarjetas para el modo completo.
- Sistema operativo: Windows (la pila se apoya en ZLUDA para ejecutar PyTorch CUDA sobre AMD).
- Despliegue: ZLUDA más kernels propios de gfx906 (flash attention v7 y Turbo, GEMMs int8 sobre rocBLAS). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Multi-GPU: soportado con parallelismo de contexto para Wan 2.2 y LongCat-Video-Avatar, con aceleraciones de hasta 4,5× en dos tarjetas.
- Latencia y throughput: ver la tabla de benchmarks; en FLUNG 8B se alcanzan 57,5 tok/s con 64 pasos y 73 tok/s con 32 pasos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos comparativos frente a otras soluciones de ejecución (por ejemplo, stacks ROCm oficiales, vLLM o llama.cpp sobre otras GPUs), más allá de las referencias internas al punto de partida del propio proyecto y al resultado de Black Forest Labs en GSM8K en bf16 (87,9 % frente al 90,0 % de FLUNG 8B en gfx906 con 64 pasos).

## Limitaciones y advertencias

- El repositorio no contiene pesos: es necesario descargarlos de las páginas originales de cada modelo, con las licencias y restricciones que cada uno imponga.
- Las etapas `quality`, `speed` y `superspeed` introducen pérdida medible de calidad (31 dB y 29 dB de PSNR respecto a fp32, respectivamente); los detalles pequeños pueden cambiar.
- gfx906 no soporta bf16, lo que obliga a usar fp16 con flujo residual fp32 en FLUNG 8B y afecta a la línea base de comparación.
- LongCat-Video-Avatar 1.6 no cabe en una sola tarjeta de 32 GB en fp16; los tiempos de la línea base son proyecciones, no mediciones directas.
- Los tiempos de generación de vídeo y avatar son elevados (hasta 5 h 55 min para un vídeo de 71 s en una MI60), lo que limita su uso interactivo.
- La velocidad de FLUNG 8B depende del tipo de texto: la prosa libre rinde a unos 25-30 tok/s, por debajo de los 57,5 tok/s reportados en GSM8K.
- La información disponible no detalla sesgos, idiomas soportados ni riesgos de alucinación específicos del proyecto.
- La licencia Apache 2.0 del repositorio cubre el código y la documentación del proyecto, no necesariamente los pesos de los modelos de terceros que se descargan.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MadlabOSS/Renaissance
- Código, guía de instalación y informes de medición: https://github.com/Archimedes1618/renaissance
- ZLUDA: https://github.com/lshqqytiger/ZLUDA
- Salida de ejemplo Wan 2.2 TI2V-5B: https://huggingface.co/MadlabOSS/Renaissance/resolve/main/media/wan5b_katzen_121f_superspeed.mp4
- Salida de ejemplo LongCat-Video-Avatar 1.6: https://huggingface.co/MadlabOSS/Renaissance/resolve/main/media/avatar_showcase_superspeed.mp4
