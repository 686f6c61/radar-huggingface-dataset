# fastforks/seedvr2

## Resumen

SeedVR2 es un modelo de restauración y superresolución de imagen y vídeo desarrollado por ByteDance Seed (Wang et al., 2025). Se basa en un diffusion transformer denominado NaDiT, entrenado de forma adversarial sobre los latentes de un VAE causal 3-D, y opera en un solo paso de difusión, lo que elimina la necesidad de muestreo iterativo y reduce drásticamente el coste de inferencia frente a modelos de difusión convencionales. Existe en dos variantes de transformer, de 3 y 7 mil millones de parámetros, que comparten el mismo VAE.

El repositorio `fastforks/seedvr2` no aloja pesos: es una model card de integración que distribuye los pesos originales de los autores verificándolos mediante SHA-256, y proporciona código propio (backend `portable` y backend `kernels` con kernels optimizados) para ejecutar el modelo con un consumo de memoria muy inferior al de la implementación original. La tarea declarada es restauración de imagen: recibe una imagen RGB y devuelve la versión restaurada y reescalada por un factor `model.scale`.

Es relevante ahora porque demuestra que la restauración generativa de un solo paso es viable en GPU de consumo: la variante de 3B procesa una imagen de 512x512 en aproximadamente 2,4 segundos con un pico de 3,4 GiB en una RTX 5060 Ti de 16 GB, mientras que la implementación original tarda 13,15 segundos y consume 7,6 GiB. La licencia Apache-2.0 de los pesos permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (NaDiT) con VAE causal 3-D; restauración en un solo paso |
| Parametros totales | 3B (`seedvr2-3b`) y 7B (`seedvr2-7b`); VAE compartido de tamaño no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); entrada de cualquier H x W >= 8, con padding a múltiplo de 8 |
| Tipos de cuantizacion | bf16 (pesos publicados); ejecución en fp16 y fp32 en la implementación original; no se documentan GGUF ni INT8/INT4 |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | Apache-2.0 (código y pesos convertidos); el paquete de código original se describe como research-use |
| Formato de pesos | safetensors (bf16) para transformer y VAE |

## Arquitectura y entrenamiento

SeedVR2 combina un VAE causal 3-D, que comprime vídeo e imagen a un espacio latente temporalmente coherente, con un diffusion transformer (NaDiT) que restaura los latentes en un único paso. El transformer se somete a un post-entrenamiento adversarial sobre datos de imagen y vídeo a gran escala con degradaciones sintéticas, según el paper arXiv 2506.05301. El modelo restaura fotograma a fotograma: la variante de vídeo se obtiene aplicando el mismo restaurador de imagen a cada frame, apoyándose en la coherencia del VAE para mantener consistencia temporal.

La innovación principal es la restauración generativa de un solo paso: en lugar de un proceso de difusión iterativo, el transformer predice directamente el latente restaurado, lo que permite latencias de inferencia de segundos. La implementación de fastforks incorpora un backend `portable` y un backend `kernels` con kernels CUDA específicos, además de soporte para `torch.compile` y exportación a TensorRT (motores bf16). El procesamiento por teselas (`tile=`) permite abordar imágenes grandes con memoria acotada, de forma análoga a ComfyUI. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Restauración de imagen: eliminación de ruido, artefactos de compresión y degradaciones, con salida reescalada por el factor `model.scale`.
- Superresolución de un solo paso sobre imágenes RGB de cualquier resolución (H x W >= 8, con padding a múltiplo de 8).
- Restauración de vídeo fotograma a fotograma, con coherencia temporal proporcionada por el VAE causal 3-D.
- Procesamiento por teselas solapadas para imágenes de gran tamaño con memoria limitada.
- Ejecución en fp16, bf16 y fp32; soporte de `torch.compile` y TensorRT.
- Dos variantes de capacidad (3B y 7B) con el mismo VAE, lo que permite intercambiar calidad por velocidad y memoria.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: es un modelo puramente image-to-image.

## Casos de uso

- Restauración de archivo fotográfico: digitalización de fotografías antiguas o escaneadas con ruido y artefactos; el modelo elimina degradaciones y reescala la imagen en una sola pasada de aproximadamente 2,4 segundos a 512x512 en una GPU de consumo.
- Mejora de vídeo de baja calidad: aplicar el restaurador fotograma a fotograma a material de vigilancia, grabaciones domésticas o metraje comprimido, aprovechando la coherencia temporal del VAE causal 3-D.
- Superresolución en pipelines de edición: integración como paso de upscaling previo a la publicación de contenido, con procesamiento por teselas para imágenes de alta resolución que no caben en memoria de una sola vez.
- Restauración de imágenes comprimidas para comercio electrónico: recuperación de detalle en fotografías de producto con artefactos de compresión JPEG antes de su publicación en catálogo.
- Preprocesado para visión por computador: mejora de imágenes de entrada en pipelines de detección o segmentación donde la calidad de la imagen limita la precisión del modelo posterior.
- Restauración en local sin servicios en la nube: despliegue en una RTX 5060 Ti de 16 GB con la variante 3B (pico de 3,4 GiB), adecuado para flujos de trabajo con requisitos de privacidad de datos.
- Prototipado e investigación en restauración generativa: uso del backend `portable` o `kernels` para comparar la restauración de un solo paso frente a métodos iterativos, con métricas PSNR/SSIM reproducibles sobre DIV2K.

## Benchmarks y rendimiento

Rendimiento de inferencia medido en RTX 5060 Ti 16 GB (sm_120), restauración sintética a 512x512:

| Modelo | Tiempo original | Tiempo portable | Tiempo kernels | Aceleración vs original | Memoria pico portable (MiB) |
|---|---|---|---|---|---|
| `seedvr2-3b` | 13150 ms | 2365 ms | 2365 ms | 5,6x | 3453 / 3492 |
| `seedvr2-7b` | OOM | 2787 ms | 2781 ms | no disponible (original no ejecuta) | 3715 / 3814 |

Carga y primera llamada:

| Modelo | Carga original | Carga portable | Carga kernels | Primera llamada portable | Primera llamada kernels |
|---|---|---|---|---|---|
| `seedvr2-3b` | 96,20 s | 2,65 s | 3,27 s | 2,45 s | 2,46 s |
| `seedvr2-7b` | no disponible | 222,77 s | 118,43 s | 3,17 s | 3,18 s |

Con `torch.compile` y TensorRT a 512x512, la variante 3B pasa de 2365 ms (portable) a 1941 ms (compile) y 2280 ms (TensorRT bf16); la 7B, de 2787 ms a 2471 ms (compile del VAE) y 2696 ms (TensorRT). La preparación de TensorRT requiere 238 s (3B) y 52,2 s (7B) de compilación en frío, más 324 s y 271 s de exportación ONNX y construcción del motor respectivamente. En cuanto a fidelidad, la model card indica que se calculan PSNR y SSIM sobre recortes centrales de 512 px de DIV2K con downscaling bicúbico x2, pero los valores numéricos no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: variante 3B con pico de 3,4 GiB asignados (3,5 GiB reservados) a 512x512 en fp16; variante 7B con 3,7 GiB asignados (3,8 GiB reservados). La implementación original requiere 7,6 GiB para la 3B y no ejecuta la 7B en 16 GB.
- GPU recomendadas: RTX 5060 Ti 16 GB (probada), RTX 4090, A100 y H100 para mayores resoluciones o lotes; cualquier GPU con al menos 8 GB de VRAM debería acomodar la variante 3B a 512x512.
- Cabe en GPU de consumo: sí, ambas variantes en una RTX 5060 Ti de 16 GB; la 7B no cabe en la implementación original.
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels` (kernels CUDA propios), `torch.compile` y TensorRT. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,37 s por imagen de 512x512 con la 3B y 2,78 s con la 7B (backend kernels); 1,94 s y 2,47 s respectivamente con `torch.compile`. Para imágenes grandes, el tiempo escala con el número de teselas.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| SeedVR2 3B | 3B + VAE | Diffusion transformer de un solo paso | Apache-2.0 | Pesos en HF (repos de fastforks) |
| SeedVR2 7B | 7B + VAE | Diffusion transformer de un solo paso | Apache-2.0 | Pesos en HF (repos de fastforks) |
| Restauradores GAN clásicos (p. ej. Real-ESRGAN) | Órdenes de magnitud menores | GAN feed-forward | Varía según modelo | Amplia |
| Modelos de difusión iterativos de superresolución | Variable | Difusión con múltiples pasos | Varía según modelo | Amplia |

No se dispone en la información proporcionada de datos de benchmarks comparativos frente a alternativas concretas; la comparación anterior es cualitativa y se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un restaurador generativo: puede introducir detalle sintético no presente en la imagen original, por lo que no es adecuado para usos forenses o de documentación que exijan fidelidad estricta.
- Las métricas de fidelidad (PSNR/SSIM) se calculan sobre un subconjunto pequeño de DIV2K y no están publicadas en la información disponible; la validación cuantitativa es limitada.
- El modelo restaura vídeo fotograma a fotograma; la coherencia temporal depende del VAE y puede degradarse en secuencias con movimiento rápido o cambios de escena.
- La implementación original consume mucha memoria (7,6 GiB para la 3B) y no ejecuta la 7B en 16 GB; es necesario usar el backend de fastforks para un despliegue eficiente.
- La carga de la variante 7B con el backend portable tarda 222,77 s, lo que penaliza escenarios con arranques frecuentes.
- El paquete de código original se describe como research-use; conviene revisar los ficheros `LICENSE` y `NOTICE` antes de usos distintos de la investigación, aunque los pesos convertidos se distribuyen bajo Apache-2.0.
- No se declaran los términos ni las fuentes de los datos de entrenamiento, lo que limita la evaluación de riesgos de sesgo y de propiedad intelectual.
- No hay información sobre sesgos demográficos o culturales en la restauración; el modelo puede tratar de forma desigual rostros o materiales poco representados en el entrenamiento.
- El repositorio no aloja pesos: la disponibilidad depende de los enlaces a los repos de fastforks y de la verificación SHA-256.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/seedvr2
- Pesos 3B (bf16): https://huggingface.co/fastforks/seedvr2-3b-bf16
- Pesos 7B (bf16): https://huggingface.co/fastforks/seedvr2-7b-bf16
- VAE (bf16): https://huggingface.co/fastforks/seedvr2-vae-bf16
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de ByteDance Seed: https://github.com/ByteDance-Seed/SeedVR
- Paper (arXiv 2506.05301): https://arxiv.org/abs/2506.05301
- Repo original en Hugging Face: https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero de definición de variantes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/restoration/models/seedvr2/card.toml
