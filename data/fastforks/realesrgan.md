# fastforks/realesrgan

## Resumen

Real-ESRGAN es un modelo de superresolución de imagen desarrollado por Xintao Wang y colaboradores (publicado en ICCVW 2021) que aborda el problema de la restauración de imágenes del mundo real. A diferencia de los superresolvedores clásicos entrenados sobre degradaciones bicúbicas, Real-ESRGAN se entrena con un pipeline sintético de degradaciones realistas (desenfoque, ruido, compresión JPEG y una segunda etapa de degradación), lo que le permite restaurar imágenes capturadas con cámaras reales, comprimidas o con artefactos.

La arquitectura es una red generativa adversarial basada en RRDBNet (23 bloques residuales-en-residuales densos de convoluciones 3x3, seguidos de dos upsamplings nearest x2 con convoluciones). El repositorio `fastforks/realesrgan` no aloja pesos: es una model card que documenta las variantes oficiales, sus enlaces de descarga y sus hashes SHA-256, junto con mediciones de rendimiento y precisión realizadas con el runtime fastforks.

Este paquete es relevante porque ofrece una integración práctica de Real-ESRGAN con backends `portable` y `kernels` (CUDA/PyTorch), incluyendo soporte de tiles para imágenes grandes, y publica cifras concretas de latencia, memoria y PSNR/SSIM que permiten evaluar el coste real de despliegue. Es un modelo de imagen a imagen, no de lenguaje: no procesa texto ni tiene capacidades conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RRDBNet (GAN): 23 bloques residuales-en-residuales densos de convoluciones 3x3 + dos upsamplings nearest x2 con convoluciones (variante anime: 6 bloques) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | fp16 (portable y kernels), fp32 (original); TensorRT fp16 |
| Idiomas soportados | no aplica (modelo de imagen, sin procesamiento de texto) |
| Licencia | BSD-3-Clause (codigo y pesos de las tres variantes; uso comercial permitido) |
| Formato de pesos | `.pth` (PyTorch), descargados desde los releases oficiales; no se alojan en el repo |

Variantes documentadas:

| Variante | Escala | Pesos (enlace autor) | SHA-256 (12 hex) | Uso comercial |
|---|---|---|---|---|
| `realesrgan-x2plus@1` | x2 | RealESRGAN_x2plus.pth (v0.2.1) | `49fafd45f8fd` | si |
| `realesrgan-x4plus@1` | x4 | RealESRGAN_x4plus.pth (v0.1.0) | `4fa0d38905f7` | si |
| `realesrgan-x4plus-anime-6b@1` | x4 | RealESRGAN_x4plus_anime_6B.pth (v0.2.2.4) | `f872d837d3c9` | si |

## Arquitectura y entrenamiento

Real-ESRGAN emplea RRDBNet como generador y un discriminador GAN entrenado sobre un pipeline de degradaciones sintéticas de alta orden que imita las degradaciones del mundo real: desenfoque (gaussiano, anisotrópico), ruido (gaussiano y de sensor), compresión JPEG y una segunda etapa de degradación aplicada sobre la salida de la primera. Esta estrategia de "degradación de alta orden" es la innovación central frente a ESRGAN, que solo modelaba degradaciones bicúbicas.

Los datos de entrenamiento, según la documentación del proyecto, son DF2K (DIV2K, 1000 imágenes 2K del NTIRE 2017, más Flickr2K, 2650 imágenes 2K de Flickr usadas en EDSR) junto con OST (OutdoorSceneTraining, de SFTGAN), usando únicamente las imágenes de alta resolución (HR); las degradaciones de baja resolución se generan sintéticamente. La variante anime se entrena con imágenes de anime no especificadas en la card. La variante x2 aplica un pixel-unshuffle a la entrada antes del procesamiento. No se documenta en la información disponible el uso de RLHF/DPO (no aplica a un modelo de imagen) ni el número exacto de iteraciones de entrenamiento.

## Capacidades

- Superresolución de imagen x2 y x4 sobre imágenes RGB de cualquier tamaño H x W >= 32 (con padding a múltiplo de 32).
- Restauración de imágenes con degradaciones reales: desenfoque, ruido y artefactos de compresión JPEG.
- Procesamiento por tiles solapados para imágenes grandes (parámetro `tile=`), similar a ComfyUI.
- Salida RGB en rango [0, 1] con escala `model.scale` respecto a la entrada.
- Variante específica para ilustración/anime (`realesrgan-x4plus-anime-6b`).
- Backends `portable` (PyTorch) y `kernels` (CUDA optimizado), con soporte de fp16.
- Compatibilidad con `torch.compile` y TensorRT (fp16) para aceleración.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de imagen a imagen.

## Casos de uso

- Restauración de fotografías antiguas o escaneadas: el modelo elimina ruido de sensor y artefactos de compresión JPEG típicos de escaneos, y aumenta la resolución x4 con `realesrgan-x4plus`, adecuado porque fue entrenado con degradaciones realistas y no solo bicúbicas.
- Mejora de imágenes de cámaras de vigilancia o baja calidad: `realesrgan-x2plus` procesa imágenes de hasta 1988x2880 en 16 GB de VRAM (11,9 GiB pico), útil para lotes de frames con resolución moderada.
- Reescalado de ilustraciones y arte digital: la variante `realesrgan-x4plus-anime-6b` está especializada en anime y es más ligera (6 bloques), con 129 ms por imagen 512x512 en backend kernels.
- Preparación de datasets de visión por computador: aumentar la resolución de imágenes de entrenamiento antes de pasarlas a detectores o clasificadores, usando el modo `tile` para no exceder memoria en imágenes grandes.
- Restauración en pipelines de edición fotográfica: integración como paso de preprocesado en flujos de ComfyUI o scripts PyTorch, con latencias de 81-390 ms por imagen 512x512 según variante y backend.
- Procesamiento por lotes en servidores con GPU consumer: con 200-324 MiB de memoria pico en modo portable/kernels para 512x512, cabe holgadamente en GPUs de 8-16 GB y permite alta concurrencia.
- Mejora de miniaturas y assets web: el modelo x2 con 97 ms por imagen 512x512 (portable) es viable para generación de thumbnails en tiempo casi interactivo.

## Benchmarks y rendimiento

### Restauración sintética, 512x512 (RTX 5060 Ti 16 GB, sm_120)

| Modelo | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB alloc/reserved) | Memoria pico kernels (MiB alloc/reserved) |
|---|---|---|---|---|---|---|
| `realesrgan-x2plus` | 128 | 97,2 | 81,4 | 1,6x | 200 / 234 | 200 / 234 |
| `realesrgan-x4plus` | 631 | 473 | 390 | 1,6x | 292 / 354 | 324 / 374 |
| `realesrgan-x4plus-anime-6b` | 205 | 156 | 129 | 1,6x | 269 / 330 | 301 / 350 |

### Carga y primera llamada

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `realesrgan-x2plus` | 1,54 | 0,25 | 1,26 | 0,42 | 0,26 | 0,11 |
| `realesrgan-x4plus` | 1,62 | 0,20 | 2,43 | 1,64 | 0,62 | 0,43 |
| `realesrgan-x4plus-anime-6b` | 1,30 | 0,10 | 1,30 | 0,50 | 0,23 | 0,15 |

### torch.compile y TensorRT (512x512)

| Modelo | Portable (ms) | torch.compile (ms) | TensorRT fp16 (ms) | Kernels (ms) | Compilación en frío (s) | Construcción ONNX+engine (s) |
|---|---|---|---|---|---|---|
| `realesrgan-x2plus` | 97,2 | 85,2 | 59,7 | 81,4 | 33,2 | 40,3 |
| `realesrgan-x4plus` | 473 | 354 | 273 | 390 | 29,9 | 55,2 |
| `realesrgan-x4plus-anime-6b` | 156 | 114 | 83,1 | 129 | 10,0 | 36,7 |

### Precisión en DIV2K (validación, imágenes HR y LR bicúbicas oficiales)

La model card indica que Real-ESRGAN está entrenado para degradaciones reales, no bicúbicas, por lo que su PSNR es bajo y las cifras sirven para comparar los modos de ejecución con el código original, no con superresolvedores orientados a PSNR. Los valores numéricos concretos de PSNR/SSIM no se incluyen en la información disponible.

## Requisitos de hardware

- VRAM estimada: 200-324 MiB pico para imágenes 512x512 en modo portable/kernels; 476-500 MiB con TensorRT (incluye motor y torch).
- Imágenes grandes medidas en RTX 5060 Ti 16 GB: `realesrgan-x2plus` hasta 1988x2880 con 11,9 GiB pico asignados (14,6 reservados); `realesrgan-x4plus` y la variante anime hasta 1024x2048 con 12,7 GiB pico (14,9 reservados).
- GPU recomendadas: RTX 5060 Ti 16 GB (medida de referencia), así como cualquier GPU consumer de 8-16 GB (RTX 3060/4070/4090) para imágenes moderadas; A100/H100 no son necesarias para este modelo por su bajo consumo.
- Cabe en GPU consumer: sí, holgadamente para 512x512 (menos de 350 MiB) y con 16 GB para imágenes de hasta ~2K x 3K en x2.
- Opciones de despliegue: runtime fastforks (backends `portable` y `kernels`), PyTorch nativo, `torch.compile`, TensorRT fp16 vía ONNX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen).
- Latencia y throughput: 81-473 ms por imagen 512x512 según variante y backend; TensorRT reduce a 60-273 ms. Con kernels, `realesrgan-x2plus` alcanza ~12 imágenes/s en 512x512 en la GPU de referencia.

## Comparativa con modelos similares

| Modelo | Tipo | Escala | Licencia | Uso comercial | Notas |
|---|---|---|---|---|---|
| Real-ESRGAN (este paquete) | GAN RRDBNet, degradaciones reales | x2, x4 | BSD-3-Clause | si | Variantes general y anime; 81-473 ms por 512x512 |
| ESRGAN (original) | GAN RRDBNet, degradaciones bicúbicas | x4 | Apache-2.0 (código BasicSR) | si (verificar) | Base de Real-ESRGAN; peor en degradaciones reales |
| SwinIR | Transformer (Swin) | x2, x4 | Apache-2.0 | si | Orientado a PSNR; más lento y pesado que RRDBNet |
| BSRGAN | GAN con degradaciones sintéticas | x4 | Apache-2.0 | si (verificar) | Enfoque similar de degradación realista; menos popularizado |

No se dispone de comparativas numéricas de PSNR/SSIM entre estos modelos en la información proporcionada; las cifras de esta ficha corresponden únicamente a los modos de ejecución del paquete fastforks frente al código original.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no tiene contexto conversacional ni capacidades de razonamiento, tool calling o agentes.
- El repositorio no aloja pesos: la descarga depende de los releases de GitHub del proyecto original; si esos enlaces cambian o desaparecen, el paquete deja de ser funcional.
- PSNR bajo en datasets bicúbicos (DIV2K): el modelo prioriza percepción visual sobre fidelidad pixel a pixel, por lo que no es adecuado si se requiere máxima similitud métrica con la referencia.
- Riesgo de artefactos y alucinación visual: los modelos GAN pueden generar texturas plausibles pero inexistentes en zonas muy degradadas; no debe usarse en contextos forenses o médicos sin validación.
- Tamaño de entrada limitado en la práctica por VRAM: imágenes superiores a ~2K x 3K requieren modo `tile` o GPUs con más de 16 GB.
- La variante anime se entrenó con un conjunto de imágenes no especificado, lo que limita la reproducibilidad y la evaluación de sesgos.
- Licencia BSD-3-Clause permite uso comercial, pero la model card advierte que el paquete es de "research-use" y recomienda revisar las licencias (`LICENSE`, `LICENSE-BasicSR`) antes de otros usos.
- No se documentan sesgos demográficos ni de contenido; al ser un modelo de imagen, los sesgos provendrían de los datasets DIV2K/Flickr2K/OST, no evaluados en la card.
- El backend `kernels` requiere compilación CUDA específica (sm_120 en la referencia) y puede no estar disponible en todas las GPUs.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/realesrgan
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN (commit `a4abfb2979a7`)
- Pesos x2plus: https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.1/RealESRGAN_x2plus.pth
- Pesos x4plus: https://github.com/xinntao/Real-ESRGAN/releases/download/v0.1.0/RealESRGAN_x4plus.pth
- Pesos x4plus anime 6B: https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.2.4/RealESRGAN_x4plus_anime_6B.pth
- Licencia Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN/blob/a4abfb2979a7bbff3f69f58f58ae324608821e27/LICENSE
- Licencia BasicSR: https://github.com/XPixelGroup/BasicSR/blob/8d56e3a045f9fb3e1d8872f92ee4a4f07f886b0a/LICENSE.txt
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Paper Real-ESRGAN (Wang et al., ICCVW 2021): no disponible en la información proporcionada
