# fastforks/swin2sr

## Resumen

Swin2SR es un modelo de restauración y superresolución de imágenes basado en Swin Transformer V2, presentado por Conde et al. en ECCVW 2022. Sustituye las capas de Swin Transformer originales por Swin Transformer V2 (atención coseno escalada, sesgo de posición continuo log-espaciado y post-norm residual) dentro de grupos residuales situados entre un stem convolucional y un módulo de upsampling. El resultado es un modelo de imagen a imagen que escala una imagen RGB de entrada por un factor de 2 o 4 y devuelve la imagen restaurada en [0, 1].

Esta ficha corresponde al repositorio `fastforks/swin2sr`, que es únicamente una model card: no aloja pesos. La librería fastforks descarga los pesos originales de los autores desde las releases de GitHub, los verifica mediante SHA-256 y ofrece dos backends de ejecución (`portable` y `kernels`). Existen tres variantes: `swin2sr-x2` y `swin2sr-x4` (superresolución clásica entrenada con PSNR sobre degradaciones bicúbicas) y `swin2sr-x4-real` (superresolución de mundo real entrenada con degradaciones BSRGAN).

El modelo es relevante para pipelines de restauración de imagen donde se necesite un upscaling fiel y medible en PSNR/SSIM, con licencia Apache-2.0 en pesos y código, y con soporte de tiling para imágenes grandes. Su tier es experimental según la propia model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Swin2SR (Swin Transformer V2 en grupos residuales entre stem convolucional y upsampler) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); entrada H x W >= 32, múltiplo de 32 |
| Tipos de cuantización | fp16 (portable y kernels); fp32 (portable fp32); TensorRT fp16 |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | `.pth` (PyTorch, descargados desde las releases de mv-lab/swin2sr) |

## Arquitectura y entrenamiento

Swin2SR combina un stem convolucional, una serie de grupos residuales compuestos por bloques Swin Transformer V2 y un módulo de upsampling que produce la imagen de salida escalada. Las innovaciones de Swin V2 incorporadas son la atención coseno escalada, el sesgo de posición continuo log-espaciado y la post-normalización residual. El modelo se entrena para superresolución: las variantes `swin2sr-x2` y `swin2sr-x4` se entrenan con imágenes HR degradadas bicúbicamente y objetivo PSNR, mientras que `swin2sr-x4-real` se entrena con degradaciones BSRGAN para escenarios de mundo real.

Los datos de entrenamiento son DIV2K (1000 imágenes 2K del reto NTIRE 2017 de superresolución) y Flickr2K (2650 imágenes 2K de Flickr, usadas en EDSR), con el mismo protocolo que SwinIR. No se documenta en la información disponible el número exacto de tokens de entrenamiento ni si hubo RLHF/DPO (no aplica a un modelo de restauración). El repositorio fastforks implementa dos backends: `portable` (PyTorch, fp16) y `kernels` (kernels optimizados publicados en `fastforks/kernels`), además de soporte de `torch.compile` y TensorRT.

## Capacidades

- Superresolución de imagen x2 y x4 sobre entradas RGB.
- Restauración de imagen en el dominio real (variante `swin2sr-x4-real` con degradaciones BSRGAN).
- Procesamiento de imágenes grandes mediante tiling con solapamiento (`tile=`), al estilo de ComfyUI.
- Entrada de cualquier tamaño H x W >= 32, con padding automático a múltiplo de 32.
- Salida RGB en [0, 1] escalada por `model.scale`.
- Ejecución en dos backends (`portable` y `kernels`) y optimizaciones con `torch.compile` y TensorRT.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente de imagen a imagen).

## Casos de uso

- Restauración de fotografías históricas o de baja resolución: aplicar `swin2sr-x4-real` sobre escaneos con degradaciones reales (ruido, compresión, desenfoque) para obtener una versión x4 restaurada, con tiling para escaneos grandes.
- Upscaling de material gráfico para impresión: usar `swin2sr-x2` o `swin2sr-x4` sobre imágenes bicúbicamente reducidas para recuperar detalle fiel medido en PSNR/SSIM, adecuado cuando la degradación es conocida y controlada.
- Preprocesado en pipelines de visión por computador: aumentar la resolución de imágenes de entrada antes de detección o segmentación, con salida determinista y validada en DIV2K.
- Restauración de fotogramas de vídeo: procesar fotogramas individuales con `swin2sr-x4-real` y tiling para mantener la coherencia de detalle en material de archivo.
- Mejora de miniaturas y assets web: aplicar `swin2sr-x2` sobre imágenes pequeñas para generar versiones de mayor resolución con licencia Apache-2.0, sin restricciones de uso comercial.
- Integración en herramientas de edición (ComfyUI y similares): el soporte de tiling y los backends `portable`/`kernels` permiten incorporarlo como nodo de upscaling en flujos de trabajo gráficos.
- Evaluación comparativa de upscalers: usar las métricas PSNR/SSIM publicadas en DIV2K para comparar contra otros modelos de superresolución en condiciones controladas.

## Benchmarks y rendimiento

### Precisión en DIV2K (validación, bicubic x4, PSNR/SSIM en canal Y)

| Variante | Dataset | Original fp32 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `swin2sr-x4` | DIV2K validación (cada 2ª: 50 imágenes), bicubic x4 LR -> HR | 30.89 / 0.8420 | 30.89 / 0.8420 | 30.89 / 0.8420 | 30.88 / 0.84 (truncado en la información disponible) |

### Velocidad y memoria (restauración sintética 512x512, RTX 5060 Ti 16 GB, sm_120)

| Modelo | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB alloc/reserved) |
|---|---|---|---|---|---|
| `swin2sr-x2` | 2565 | 909 | 721 | 3.6x | 1459 / 1554 |
| `swin2sr-x4` | 2922 | 932 | 745 | 3.9x | 1463 / 2276 |
| `swin2sr-x4-real` | 2527 | 960 | 751 | 3.4x | 1459 / 1556 |

### Arranque y primera llamada

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `swin2sr-x2` | 1.81 | 0.49 | 0.62 | 4.12 | 1.15 | 0.86 |
| `swin2sr-x4` | 1.63 | 0.48 | 0.57 | 3.58 | 1.16 | 1.02 |
| `swin2sr-x4-real` | 1.89 | 0.47 | 0.57 | 3.75 | 1.18 | 0.88 |

### torch.compile y TensorRT (512x512)

| Modelo | Portable (ms) | Compile (ms) | TensorRT fp16 (ms) | Kernels (ms) | Compilación en frío (s) | Construcción ONNX + engine (s) |
|---|---|---|---|---|---|---|
| `swin2sr-x2` | 909 | 482 | 547 | 721 | 43.7 | 112 |
| `swin2sr-x4` | 932 | 496 | 556 | 745 | 45.8 | 113 |
| `swin2sr-x4-real` | 960 | 508 | 562 | 751 | 41.7 | 128 |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,5 GiB de memoria asignada pico para 512x512 en cualquiera de las tres variantes (portable), y hasta 13,1 GiB asignados pico para entradas de 1024x2048 en `swin2sr-x4-real`.
- GPU recomendadas: RTX 5060 Ti 16 GB es la hardware de referencia de los benchmarks; cualquier GPU con al menos 16 GB de VRAM permite entradas de 1024x2048 con tiling. Para 512x512 basta con GPUs de 4-6 GB.
- Cabe en GPU de consumo: sí, en todas las variantes para resoluciones moderadas; para imágenes muy grandes conviene usar `tile=`.
- Opciones de despliegue: backends `portable` (PyTorch fp16) y `kernels` de fastforks; soporte de `torch.compile` y exportación a ONNX + TensorRT fp16.
- Latencia y throughput: en 512x512, entre 721 y 960 ms con los backends de fastforks; `torch.compile` reduce a 482-508 ms y TensorRT fp16 a 547-562 ms. La compilación en frío tarda 42-46 s y la construcción de ONNX + engine 112-128 s.

## Comparativa con modelos similares

| Modelo | Tipo | Escala | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swin2SR (este repo) | Swin Transformer V2 para restauración | x2, x4, x4 real | H x W >= 32, múltiplo de 32 | Apache-2.0 | Pesos en releases de mv-lab/swin2sr |
| SwinIR (referencia de arquitectura) | Swin Transformer V1 | x2, x3, x4, x8 | H x W variable | Apache-2.0 | Pesos en releases de JingyunLiang/SwinIR |
| Real-ESRGAN | GAN para restauración real | x2, x4 | H x W variable | BSD-3-Clause | Pesos en releases de xinntao/Real-ESRGAN |

La model card menciona que Real-ESRGAN está entrenado para degradaciones reales y no para bicúbicas, por lo que su PSNR en DIV2K bicubic no es comparable directamente. No se han publicado en la información disponible resultados de benchmarks comparativos adicionales frente a SwinIR o Real-ESRGAN.

## Limitaciones y advertencias

- El repositorio `fastforks/swin2sr` no aloja pesos: la disponibilidad depende de las releases de GitHub de mv-lab/swin2sr y de la verificación SHA-256.
- Tier experimental según la propia model card; no se garantiza estabilidad de API ni de resultados en producción.
- Las variantes clásicas (`x2`, `x4`) están entrenadas para degradaciones bicúbicas y pueden dar resultados subóptimos sobre degradaciones reales; para ello existe `swin2sr-x4-real`.
- Riesgo de artefactos y alucinación de detalle en superresolución: el modelo puede generar texturas plausibles pero no presentes en la imagen original.
- No soporta texto, tool calling, agentes ni capacidades multilingües.
- La licencia Apache-2.0 se aplica a código y pesos según la model card, pero esta indica que se trata de un paquete de uso de investigación y recomienda revisar las licencias antes de otros usos.
- El rendimiento medido corresponde a una RTX 5060 Ti 16 GB (sm_120); en otras GPU los tiempos y la memoria pueden variar.
- Para imágenes grandes es necesario usar tiling para evitar picos de memoria (hasta 13,1 GiB asignados en 1024x2048 con `x4-real`).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/swin2sr
- Código fastforks: https://github.com/kleinicke/fastforks
- Kernels fastforks: https://huggingface.co/fastforks/kernels
- Código original Swin2SR: https://github.com/mv-lab/swin2sr (commit `6f25d7689813`)
- Pesos `swin2sr-x2`: https://github.com/mv-lab/swin2sr/releases/download/v0.0.1/Swin2SR_ClassicalSR_X2_64.pth
- Pesos `swin2sr-x4`: https://github.com/mv-lab/swin2sr/releases/download/v0.0.1/Swin2SR_ClassicalSR_X4_64.pth
- Pesos `swin2sr-x4-real`: https://github.com/mv-lab/swin2sr/releases/download/v0.0.1/Swin2SR_RealworldSR_X4_64_BSRGAN_PSNR.pth
- Release v0.0.1: https://github.com/mv-lab/swin2sr/releases/tag/v0.0.1
- Licencia original: https://github.com/mv-lab/swin2sr/blob/6f25d7689813f7dd12c5a212b638066fa71bc9e6/LICENSE
- Benchmarks fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- card.toml con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/restoration/models/swin2sr/card.toml
