# loom-fun/xinntao-Real-ESRGAN-x4plus-loom

## Resumen

Real-ESRGAN x4plus para AMD Loom es un paquete de despliegue (programas `.loom` y una tarjeta `model.json`) que empaqueta la red `RealESRGAN_x4plus` original de Xinntao para ser servida mediante `loom-serve` sobre GPUs AMD. No se trata de un modelo nuevo: los pesos son el checkpoint F32 original de Real-ESRGAN, leídos desde el repositorio Comfy-Org/Real-ESRGAN en una revisión fijada. El autor del paquete es `loom-fun`, y su aportación es la portabilidad y el rendimiento del grafo de inferencia en el stack Loom (ROCm/hrx-system).

El modelo base es un generador RRDBNet con 23 bloques residuales-en-residuales densos que aplica un factor de escala de 4x en cada dirección (una entrada de 256×256 produce una salida de 1024×1024). La innovación del paquete es de implementación: las convoluciones se ejecutan como WMMA en BF16 con acumulación y activaciones en F32, lo que permite superar a PyTorch ROCm en fp16 y fp32 en el mismo flujo de trabajo, según los datos del autor.

Es relevante ahora porque demuestra que tareas de superresolución pueden servirse en hardware AMD de consumo profesional (Ryzen AI Max+ 395 "Strix Halo", gfx1151) con latencias de 0,216 s por imagen de 256×256 a 1024×1024 en servidor caliente, sin depender de CUDA. El paquete se propone además como tarjeta para ROCm/hrx-loom-library.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RRDBNet (generador con 23 bloques residual-in-residual dense) |
| Parametros totales | no disponible (checkpoint original F32 de RealESRGAN_x4plus) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | pesos F32; convoluciones en BF16 con acumulacion F32 y activaciones F32 |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | BSD-3-Clause |
| Formato de pesos | paquete Loom (`.loom` + `model.json`); pesos originales F32 desde Comfy-Org/Real-ESRGAN |
| Entrada | imagen RGB de 8 bits, ancho multiplo de 64 (max. 1024), alto multiplo de 4 (max. 1024) |
| Salida | PNG RGBA (alfa 255), 4x ancho y alto de la entrada |
| Hardware probado | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

El modelo base es Real-ESRGAN `RealESRGAN_x4plus`, un generador RRDBNet que combina 23 bloques residual-in-residual dense (RDB) para reconstruir imágenes de alta resolución a partir de una entrada de baja resolución con factor 4x. El entrenamiento original de Real-ESRGAN, descrito en el paper arXiv:2107.10833, emplea una degradación de alta orden que simula artefactos del mundo real (ruido, desenfoque, compresión JPEG, ringing) para mejorar la generalización fuera de distribución. Esta ficha no reproduce detalles del dataset ni del número de tokens de entrenamiento porque no están en la información proporcionada.

El paquete Loom no reentrena ni modifica los pesos: los lee del checkpoint F32 original y ejecuta el grafo de inferencia con convoluciones WMMA en BF16 y acumulación/activaciones en F32. No hay muestreo estocástico, por lo que la inferencia es determinista (el parámetro `seed` se acepta y se ignora). La entrada se canaliza por la ruta `/v1/images/generations` de `loom-serve`, transportando la imagen como base64 de píxeles RGB crudos de 8 bits.

## Capacidades

- Superresolución de imágenes con factor de escala 4x en cada eje (por ejemplo, 256×256 a 1024×1024).
- Restauración de imágenes degradadas del mundo real (ruido, desenfoque, artefactos de compresión), según el diseño de Real-ESRGAN.
- Inferencia determinista: misma entrada produce misma salida.
- Servicio HTTP mediante `loom-serve` con rutas `/v1/status`, `/v1/models` y `/v1/images/generations`.
- Soporte de base64 estándar (`+/`) y URL-safe (`-_`) para el prompt de entrada.
- Salida en PNG RGBA con canal alfa a 255.
- Sin soporte de tool calling, agentes, texto, audio ni razonamiento multi-paso (no es un modelo de lenguaje).
- Sin capacidades multilingües (modelo puramente visual).

## Casos de uso

- Restauración de fotografías antiguas o escaneadas: el modelo corrige artefactos de compresión y desenfoque típicos de digitalizaciones, ampliando 4x la resolución para impresión o archivo.
- Mejora de miniaturas y material gráfico web: dado que la latencia en servidor caliente es de 0,216 s para 256×256 a 1024×1024, se puede integrar en un pipeline de generación de thumbnails con respuesta casi interactiva.
- Preparación de imágenes para impresión: entradas de 512×512 se convierten en 2048×2048 en 0,827 s en servidor caliente, suficiente para lotes moderados en hardware AMD de gama alta de consumo.
- Despliegue en estaciones AMD sin CUDA: el paquete está probado en Strix Halo (gfx1151) y permite servir superresolución en equipos con GPU integrada AMD, evitando dependencias de NVIDIA.
- Integración en herramientas de edición o visores: al exponer una API HTTP compatible con la ruta de generación de imágenes, se puede conectar a clientes existentes que ya consuman endpoints de imagen.
- Procesamiento por lotes con arranque en frío controlado: aunque el arranque en frío es más lento (0,569 s para 256×256), sigue siendo 4,5x más rápido que upscayl-ncnn y 7,1x más rápido que stable-diffusion.cpp (Vulkan) en el mismo flujo, según los datos del autor.
- Prototipado de investigación en superresolución: al ser determinista y con licencia BSD-3-Clause, es adecuado para experimentos reproducibles y comparaciones de calidad.

## Benchmarks y rendimiento

Datos del autor para Strix Halo (gfx1151), servidor caliente, una petición por imagen, 256×256 → 1024×1024:

| Backend | Pesos | s/imagen | Aceleración Loom | PSNR vs PyTorch fp32 | max abs diff (0–255) | Píxeles con error >1 |
|---|---|---|---|---|---|---|
| Loom (este paquete) | F32, conv. BF16 | 0,216 | — | 54,79 | 12 | 0,51 % |
| PyTorch ROCm | fp16 | 0,234 | 1,08x | 56,32 | 10 | 0,12 % |
| PyTorch ROCm | fp32 | 0,408 | 1,89x | referencia | 0 | 0 % |
| thenoise (PyTorch, tiled) | F32 | 0,438 | 2,03x | 93,31 | 1 | 0,00 % |

512×512 → 2048×2048:

| Backend | Pesos | s/imagen | Aceleración Loom | PSNR vs PyTorch fp32 | max abs diff (0–255) | Píxeles con error >1 |
|---|---|---|---|---|---|---|
| Loom (este paquete) | F32, conv. BF16 | 0,827 | — | 54,89 | 20 | 0,46 % |
| PyTorch ROCm | fp16 | 0,989 | 1,20x | 56,96 | 18 | 0,17 % |
| PyTorch ROCm | fp32 | 1,701 | 2,06x | referencia | 0 | 0 % |
| thenoise (PyTorch, tiled) | F32 | 1,824 | 2,21x | 95,46 | 1 | 0,00 % |

Arranque en frío (proceso nuevo, carga de modelo y una imagen), 256×256 → 1024×1024:

| Backend | Pesos | s/imagen | Aceleración Loom | PSNR vs PyTorch fp32 | max abs diff (0–255) | Píxeles con error >1 |
|---|---|---|---|---|---|---|
| Loom (este paquete) | F32, conv. BF16 | 0,569 | — | 54,79 | 12 | 0,51 % |
| upscayl-ncnn (Vulkan) | ncnn | 2,553 | 4,5x | 42,01 | 218 | 14,75 % |
| stable-diffusion.cpp (Vulkan, vía Lemonade) | F32 | 4,012 | 7,1x | 50,55 | 40 | 4,08 % |
| PyTorch ROCm | fp32 | 5,655 | 9,9x | referencia | 0 | 0 % |
| stable-diffusion.cpp (ROCm, vía Lemonade) | F32 | 5,743 | 1... (dato truncado en la model card) | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks de calidad de imagen (PSNR/SSIM frente a referencias de alta resolución) en la información disponible; los PSNR de la tabla miden desviación respecto a PyTorch fp32, no calidad perceptual.

## Requisitos de hardware

- GPU probada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). Otras GPUs AMD soportadas por hrx-loom 0.2.0 pueden ejecutar el paquete, pero no han sido probadas.
- VRAM estimada: no disponible en la información proporcionada.
- GPU recomendadas: no disponible; el único hardware validado es Strix Halo.
- Compatibilidad con GPU de consumo: sí, al menos en la iGPU de Strix Halo; no hay datos para RTX 4090, A100 ni H100 (el stack es ROCm/AMD).
- Despliegue: `hrx-loom[hf]==0.2.0` con `loom-fetch` y `loom-serve --device=amdgpu --listen=127.0.0.1:8080 --model=.../model.json`.
- Latencia: 0,216 s (256×256→1024×1024) y 0,827 s (512×512→2048×2048) en servidor caliente; 0,569 s en arranque en frío para 256×256.
- Throughput: no disponible (no se publican imágenes por segundo en lote).

## Comparativa con modelos similares

| Modelo / backend | Tipo | Escala | Licencia | Hardware | Latencia 256→1024 (caliente) |
|---|---|---|---|---|---|
| Loom Real-ESRGAN x4plus (esta ficha) | Paquete Loom de Real-ESRGAN | 4x | BSD-3-Clause | AMD gfx1151 | 0,216 s |
| PyTorch ROCm Real-ESRGAN | Implementación de referencia | 4x | BSD-3-Clause (Real-ESRGAN) | AMD ROCm | 0,408 s (fp32) / 0,234 s (fp16) |
| thenoise (PyTorch, tiled) | Implementación alternativa RRDBNet | 4x | no disponible | AMD ROCm | 0,438 s |
| upscayl-ncnn | Implementación ncnn/Vulkan | 4x | no disponible | Vulkan | 2,553 s (arranque en frío) |
| stable-diffusion.cpp (Vulkan/ROCm) | Backend de inferencia | 4x | no disponible | Vulkan / ROCm | 4,012 s / 5,743 s (arranque en frío) |

La comparativa se limita a backends del mismo modelo base; no se dispone de datos de otros modelos de superresolución (por ejemplo, SwinIR o ESRGAN clásico) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: la calidad de imagen es la de Real-ESRGAN x4plus original; el paquete solo cambia el backend de ejecución.
- Las convoluciones en BF16 introducen una desviación medible frente a PyTorch fp32 (PSNR 54,79 y hasta 0,51 % de píxeles con error >1 en 256×256), mayor que la de PyTorch fp16.
- Restricciones de tamaño de entrada: ancho múltiplo de 64 y máximo 1024; alto múltiplo de 4 y máximo 1024. Otras dimensiones deben recortarse o rellenarse.
- La ruta de entrada es un workaround: `loom-serve` 0.2.0 no tiene ruta nativa de imagen y se usa `/v1/images/generations` con píxeles RGB crudos en base64, lo que limita la interoperabilidad con clientes estándar.
- El parámetro `seed` se acepta pero se ignora; no hay variabilidad controlada.
- Solo se ha validado en Strix Halo (gfx1151); el rendimiento en otras GPUs AMD es desconocido.
- Riesgo de alucinación no aplica (modelo determinista de reconstrucción), pero puede generar texturas plausibles pero inexistentes en zonas muy degradadas, limitación inherente a la superresolución.
- Licencia BSD-3-Clause permite uso comercial con atribución y sin endoso; conviene revisar también la licencia del checkpoint original de Real-ESRGAN.
- El paquete depende de `hrx-loom` 0.2.0 y de una revisión fijada de Comfy-Org/Real-ESRGAN; cambios en esos artefactos pueden romper la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/loom-fun/xinntao-Real-ESRGAN-x4plus-loom
- Modelo base: https://huggingface.co/xinntao/Real-ESRGAN
- Pesos de origen: https://huggingface.co/Comfy-Org/Real-ESRGAN
- Repositorio Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Paper: https://arxiv.org/abs/2107.10833
- Stack Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Propuesta de tarjeta en hrx-loom-library: https://github.com/ROCm/hrx-loom-library/pull/126
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- thenoise (Lemonade SDK): https://github.com/lemonade-sdk/thenoise
- upscayl-ncnn: https://github.com/upscayl/upscayl-ncnn
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
