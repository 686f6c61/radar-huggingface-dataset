# fastforks/restormer

## Resumen

Restormer es una arquitectura de restauración de imágenes publicada por Zamir et al. en CVPR 2022, diseñada para tareas de restauración de alta resolución como eliminación de desenfoque de movimiento, eliminación de lluvia y eliminación de ruido de sensor. El repositorio `fastforks/restormer` es una ficha de modelo (model card) que no aloja pesos: actúa como manifiesto para descargar los checkpoints originales de los autores desde sus enlaces oficiales y verificarlos mediante SHA-256.

La arquitectura combina una U-Net de bloques transformer con atención de canal (MDTA, "transposed" self-attention) cuyo coste crece linealmente con el número de píxeles, junto con una feed-forward con convolución depthwise con compuerta (GDFN). Dispone de cuatro niveles de down/up sampling 2x más bloques de refinamiento. El repositorio expone tres variantes: `restormer-deblur` (GoPro), `restormer-derain` (Rain13K) y `restormer-sidd` (SIDD).

Es relevante para desarrolladores que necesitan integrar restauración de imágenes en pipelines de producción con requisitos de rendimiento medidos: la ficha documenta tiempos, memoria y precisión (PSNR/SSIM) de cada variante en backends `portable` y `kernels`, con soporte de `torch.compile` y TensorRT. La licencia es MIT y el uso comercial está permitido en las tres variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de bloques transformer con MDTA (channel self-attention) y GDFN (gated depthwise-conv feed-forward), 4 niveles down/up 2x |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa imágenes de cualquier H x W >= 32, padding a múltiplo de 32) |
| Tipos de cuantizacion | fp16 (portable), fp32 (original); no se documentan otras cuantizaciones |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT (código y pesos); uso comercial permitido en las tres variantes |
| Formato de pesos | `.pth` (checkpoints PyTorch de los autores, descargados externamente) |

## Arquitectura y entrenamiento

Restormer es una U-Net jerárquica de cuatro niveles con operaciones de down/up sampling 2x y bloques de refinamiento. Cada bloque transformer emplea MDTA (Multi-Dconv Head Transposed Attention), una atención de canal cuyo coste computacional crece linealmente con los píxeles en lugar de cuadráticamente, lo que permite procesar imágenes de alta resolución. La feed-forward es GDFN (Gated-Dconv Feed-forward Network), que aplica una convolución depthwise con compuerta para modelar contexto local.

El entrenamiento se realizó por tarea con datasets específicos. La variante `restormer-deblur` usa GoPro (GOPRO_Large, Nah et al. 2017): 3214 pares de fotogramas desenfocados/nítidos, con 2103 pares de entrenamiento y parches progresivos de 128 a 384 píxeles. `restormer-derain` emplea Rain13K y `restormer-sidd` usa SIDD para ruido de sensor de smartphone. No se documenta en la información disponible el uso de RLHF/DPO, el número total de tokens (no aplica) ni innovaciones adicionales como decodificación especulativa.

## Capacidades

- Restauración de imágenes RGB: eliminación de desenfoque de movimiento (`restormer-deblur`).
- Eliminación de rayas de lluvia (`restormer-derain`).
- Eliminación de ruido de sensor de smartphone (`restormer-sidd`).
- Super-resolución y upscaling: la salida es `model.scale` veces el tamaño de entrada.
- Procesamiento por tiles con solapamiento (`tile=`) para imágenes grandes, al estilo de ComfyUI.
- Entrada de cualquier H x W >= 32 (padding interno a múltiplo de 32).
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües (es un modelo de imagen).
- Sin modo thinking, visión general, audio ni otras capacidades especiales.

## Casos de uso

- Restauración de fotografía de acción y deporte: `restormer-deblur` elimina el desenfoque de movimiento en capturas con velocidad de obturación alta, adecuado por su entrenamiento específico en GoPro y su PSNR de 32,85 en el conjunto de test.
- Limpieza de imágenes de vigilancia con lluvia: `restormer-derain` elimina rayas de lluvia en fotogramas de cámaras exteriores, útil para preprocesar antes de detección de objetos o reconocimiento.
- Preprocesado en pipelines de visión por computador: `restormer-sidd` reduce el ruido de sensor de móvil antes de tareas downstream (OCR, segmentación), con salida RGB en [0, 1].
- Mejora de imágenes médicas o de inspección: el modelo acepta cualquier resolución >= 32 y usa tiles solapados para imágenes grandes, lo que permite procesar capturas de alta resolución sin recortes.
- Integración en aplicaciones de edición fotográfica: el backend `portable` con fp16 procesa 512x512 en 183 ms en una RTX 5060 Ti, viable para previsualización interactiva.
- Despliegue en producción con TensorRT: la ficha documenta 162 ms por imagen 512x512 con TensorRT fp16 y un tiempo de build de 58,3 s, adecuado para servicios de restauración por lotes.
- Procesamiento por lotes en GPU de consumo: con 6,0 GiB de pico asignado para 1024x2048, cabe en GPUs de 8-16 GB, lo que permite restaurar imágenes grandes en hardware asequible.

## Benchmarks y rendimiento

Precisión en datasets públicos (PSNR / SSIM, salida redondeada a uint8, sin recorte de borde):

| Variante | Dataset | Original fp32 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `restormer-deblur` | GoPro test (75 frames) | 32,85 / 0,9405 | 32,85 / 0,9405 | 32,85 / 0,9405 | 32,85 / 0,9405 |
| `restormer-derain` | Rain100L test (100 imágenes) | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |
| `restormer-sidd` | SIDD | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

Velocidad y memoria en 512x512 (RTX 5060 Ti 16 GB, sm_120):

| Modelo | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB asignada/reservada) |
|---|---|---|---|---|---|
| `restormer-deblur` | 234 | 183 | 132 | 1,8x | 724 / 740 |
| `restormer-derain` | 234 | 228 | 133 | 1,8x | 850 / 1000 |
| `restormer-sidd` | 218 | 181 | 133 | 1,6x | 850 / 920 |

`torch.compile` y TensorRT (512x512):

| Modelo | Portable (ms) | Compile (ms) | TensorRT fp16 (ms) | Kernels (ms) | Build ONNX+engine (s) |
|---|---|---|---|---|---|
| `restormer-deblur` | 183 | 143 | 162 | 132 | 58,3 |
| `restormer-derain` | 228 | 144 | 162 | 133 | 55,3 |
| `restormer-sidd` | 181 | 142 | 162 | 133 | 59,7 |

## Requisitos de hardware

- VRAM estimada: 6,0 GiB de pico asignado para 1024x2048 en fp16 con el backend `portable` (8,5 GiB reservados); 724-892 MiB asignados para 512x512 según variante.
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware de referencia de los benchmarks); cualquier GPU con >= 8 GB para imágenes grandes; >= 2 GB para 512x512.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, etc.
- Opciones de despliegue: backends `portable` y `kernels` de fastforks, `torch.compile`, TensorRT (ONNX + engine), y el código original de los autores.
- Latencia: 132-133 ms por imagen 512x512 con `kernels`; 142-144 ms con `torch.compile`; 162 ms con TensorRT fp16.
- Throughput: no disponible de forma agregada; se puede estimar a partir de la latencia por imagen (~7,5 imágenes/s con `kernels` en 512x512).
- Tiempo de carga: 0,28-0,60 s según backend; primera llamada 0,53-0,90 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Precisión (GoPro PSNR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Restormer (fastforks) | no disponible | cualquier H x W >= 32 | 32,85 | MIT | Hugging Face (ficha) + pesos en GitHub |
| Modelos alternativos de deblurring | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de modelos comparables de la misma categoría (restauración de imágenes con transformer) para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El repositorio no aloja pesos: requiere descargar los checkpoints de los enlaces de los autores y verificar el SHA-256; un fallo de red o un enlace caído impide el uso.
- Tier experimental: la ficha advierte que es un paquete de uso en investigación; conviene revisar las cadenas de licencia antes de otros usos.
- Cada variante está especializada en una única degradación (desenfoque, lluvia o ruido); no es un modelo generalista de restauración.
- Riesgo de artefactos y alucinación visual en imágenes muy degradadas o fuera de la distribución de entrenamiento (GoPro, Rain13K, SIDD).
- Sin datos publicados de sesgos; al ser un modelo de imagen, los sesgos provienen de los datasets de entrenamiento (escenas, cámaras y condiciones concretas).
- El extracto de benchmarks no incluye los resultados de `restormer-derain` ni `restormer-sidd` en sus datasets, por lo que no se puede verificar su precisión completa.
- Los tiempos y la memoria se midieron en una única GPU (RTX 5060 Ti 16 GB, sm_120); en otras arquitecturas pueden variar.
- No soporta texto, herramientas ni agentes: no es adecuado para tareas de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/restormer
- Código fastforks: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernels
- Código original Restormer: https://github.com/swz30/Restormer
- Pesos deblur: https://github.com/swz30/Restormer/releases/download/v1.0/motion_deblurring.pth
- Pesos derain: https://github.com/swz30/Restormer/releases/download/v1.0/deraining.pth
- Pesos SIDD: https://github.com/swz30/Restormer/releases/download/v1.0/real_denoising.pth
- Licencia original: https://github.com/swz30/Restormer/blob/68dc6ac472db26f16361150cb7a96a1bc87da93f/LICENSE.md
- Release v1.0: https://github.com/swz30/Restormer/releases/tag/v1.0
- Benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- card.toml: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/restoration/models/restormer/card.toml
