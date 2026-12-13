# fastforks/realplksr

## Resumen

RealPLKSR es una red neuronal convolucional (CNN) de superresolución de imágenes en el mundo real, desarrollada originalmente por Philip Hofmann sobre la arquitectura PLKSR de Lee et al. (2024) y empaquetada para su uso práctico en la librería `fastforks` de kleinicke. El modelo resuelve la restauración y el reescalado de fotografías degradadas por ruido real, desenfoque de lente y compresión JPEG o WebP, tareas en las que los upscalers orientados a degradaciones bicúbicas rinden peor. La variante publicada, `realplksr-nomoswebphoto-x4`, aplica un factor de escala 4x.

La arquitectura combina bloques convolucionales de kernel grande parcial (un mezclador de canales de 3x3, una convolución de 17x17 aplicada a un cuarto de los canales, atención elemento a elemento y GroupNorm) con un muestreador de píxeles (pixel-shuffle) para el upsampling. Está entrenada sobre el conjunto Nomos-v2 (6000 imágenes) con degradaciones realistas y parte de un preentrenamiento GAN (`4x_realplksr_gan_pretrain`).

El repositorio de Hugging Face es únicamente una model card: no aloja pesos. `fastforks` descarga los pesos del autor original y los verifica contra el SHA-256 registrado. Es un modelo experimental, orientado a inferencia en GPU con PyTorch, con backends `portable` y `kernels` optimizados, y con licencia de pesos CC-BY-4.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con bloques PLKSR (partial large-kernel), atención elemento a elemento, GroupNorm y pixel-shuffle |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | fp32 y fp16 (según los benchmarks publicados) |
| Idiomas soportados | no disponible (modelo de imagen, independiente del idioma) |
| Licencia | CC-BY-4.0 (pesos); Apache-2.0 (código) |
| Formato de pesos | safetensors |
| Pipeline | image-to-image |
| Factor de escala | 4x |
| Entrada | una imagen RGB, cualquier H x W >= 1 |
| Salida | imagen RGB en [0, 1], escala 4x respecto a la entrada |
| Backends | `portable`, `kernels` |
| Hardware de referencia | RTX 5060 Ti 16 GB (sm_120) |

## Arquitectura y entrenamiento

RealPLKSR es una CNN de superresolución construida sobre bloques PLKSR (Lee et al., 2024). Cada bloque incorpora un mezclador de canales de 3x3, una convolución de 17x17 que opera solo sobre un cuarto de los canales (de ahí "partial large-kernel"), atención elemento a elemento y normalización GroupNorm. La reconstrucción de la imagen se realiza mediante un upsampler pixel-shuffle, lo que permite escalas arbitrarias. El cargador `load(path)` acepta otros checkpoints RealPLKSR con este upsampler para cualquier escala, anchura y profundidad.

El entrenamiento parte del checkpoint `4x_realplksr_gan_pretrain` de neosr y se afina sobre el conjunto Nomos-v2 (6000 imágenes de propósito general de neosr), con degradaciones que incluyen ruido realista, desenfoque de lente y compresión JPEG y WebP. No se documenta en la información disponible el número de tokens ni el uso explícito de RLHF o DPO (no aplica a un modelo de imagen). La innovación técnica destacable es el uso de convoluciones de kernel grande aplicadas de forma parcial, que amplían el campo receptivo con un coste computacional contenido, y la verificación de paridad numérica frente al código original (diferencia máxima de 1,4e-06 en CPU fp32 y error absoluto medio <= 0,00047 en GPU fp16).

## Capacidades

- Restauración y superresolución de imágenes fotográficas con factor 4x.
- Eliminación o atenuación de ruido real, desenfoque de lente y artefactos de compresión JPEG y WebP.
- Procesado de imágenes de cualquier tamaño mediante ejecución por teselas solapadas (`tile=`), al estilo de ComfyUI.
- Inferencia en fp32 y fp16, con backends `portable` y `kernels` optimizados.
- Compatibilidad con `torch.compile` y TensorRT (exportación a ONNX y construcción de motor).
- Carga de otros checkpoints RealPLKSR con pixel-shuffle para distintas escalas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de imagen a imagen.

## Casos de uso

- Restauración de fotografías antiguas o de baja calidad: el modelo corrige ruido y desenfoque reales y multiplica por cuatro la resolución, adecuado por su entrenamiento específico sobre degradaciones fotográficas reales.
- Mejora de imágenes de archivo y patrimonio digital: permite recuperar detalle en escaneos con compresión JPEG o WebP, usando el modo por teselas para imágenes de gran tamaño.
- Preprocesado en pipelines de visión por computador: como paso previo a detección o segmentación, el reescalado 4x con restauración mejora la resolución efectiva de las entradas.
- Limpieza de capturas y material web: elimina artefactos de compresión típicos de imágenes descargadas de la web antes de su reutilización.
- Integración en herramientas de edición gráfica: la API `restoration.load(...)` y el procesado por teselas permiten incorporarlo a flujos de trabajo de retoque por lotes.
- Prototipado e investigación en superresolución: la paridad numérica verificada frente al código original y los benchmarks de latencia y memoria facilitan la comparación reproducible de variantes.
- Despliegue en producción con aceleración: la exportación a TensorRT y el backend `kernels` permiten reducir la latencia en servidores con GPU.

## Benchmarks y rendimiento

Precisión sobre DIV2K (validación, cada segunda imagen: 50 imágenes, LR bicúbico x4, PSNR/SSIM en canal Y):

| Variante | original fp32 | portable | portable fp32 | kernels |
|---|---|---|---|---|
| `realplksr-nomoswebphoto-x4` | 26.99 / 0.7481 | 26.99 / 0.7481 | 26.99 / 0.7481 | 26.99 / 0.7481 |

Latencia y memoria (restauración sintética 512x512, RTX 5060 Ti 16 GB):

| Modelo | original (ms) | portable (ms) | kernels (ms) | Aceleración kernels vs original | Memoria pico (MiB, alloc/reserved) portable |
|---|---|---|---|---|---|
| `realplksr-nomoswebphoto-x4` | 267 | 182 | 130 | 2,1x | 179 / 216 |

Arranque y primera llamada:

| Modelo | carga (s) original / portable / kernels | primera llamada (s) original / portable / kernels |
|---|---|---|
| `realplksr-nomoswebphoto-x4` | 0,21 / 0,18 / 0,56 | 0,76 / 0,41 / 0,25 |

`torch.compile` y TensorRT (512x512):

| Modelo | portable | compile | TensorRT (fp16) | kernels | Preparación compile (primera llamada en frío) | Preparación ONNX + motor |
|---|---|---|---|---|---|---|
| `realplksr-nomoswebphoto-x4` | 182 ms | 154 ms | 247 ms | 130 ms | 15,2 s | 26,2 s |

## Requisitos de hardware

- VRAM estimada: muy baja; el pico medido es de 179 MiB asignados y 216 MiB reservados para 512x512 en fp16 con el backend portable.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; los benchmarks se realizaron en una RTX 5060 Ti 16 GB (sm_120).
- Cabe holgadamente en GPU de consumo: con menos de 1 GiB de memoria pico, funciona en tarjetas de gama baja y media.
- Opciones de despliegue: librería `fastforks` (backends `portable` y `kernels`), `torch.compile`, TensorRT (vía ONNX) y ejecución por teselas para imágenes grandes.
- Latencia: 130 ms con backend `kernels` y 182 ms con `portable` para 512x512; primera llamada entre 0,25 y 0,76 s según backend.
- Memoria en CPU: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Escala | Licencia | Contexto de uso |
|---|---|---|---|---|
| RealPLKSR (`realplksr-nomoswebphoto-x4`) | CNN PLKSR | 4x | CC-BY-4.0 (pesos) | Restauración fotográfica real, uso comercial permitido |
| Real-ESRGAN | GAN | 4x | no disponible en la información | Entrenado para degradaciones reales; PSNR bajo sobre bicúbico según la model card |
| 4x_realplksr_gan_pretrain (neosr) | CNN PLKSR preentrenada | 4x | no disponible en la información | Checkpoint base del que parte este modelo |

No se dispone en la información proporcionada de una comparativa cuantitativa frente a Real-ESRGAN u otros upscalers; la model card advierte que las cifras de PSNR sobre bicúbico no son comparables con upscalers orientados a PSNR.

## Limitaciones y advertencias

- El repositorio no contiene pesos: solo la model card. Es necesario descargar los pesos del autor original y verificar el SHA-256.
- Modelo marcado como "experimental" por el propio autor del empaquetado.
- La licencia del código original se registra como "research-use package"; conviene revisar los ficheros de licencia antes de cualquier uso distinto de la investigación, aunque los pesos son CC-BY-4.0 y permiten uso comercial.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el modelo puede inventar detalle plausible en zonas muy degradadas.
- El rendimiento sobre degradaciones bicúbicas es bajo (PSNR 26.99) por diseño; está optimizado para degradaciones reales.
- El procesado de imágenes muy grandes requiere el modo por teselas para evitar picos de memoria.
- No hay datos publicados sobre idiomas (no aplica) ni sobre composición detallada del dataset más allá de Nomos-v2.
- Compatibilidad verificada en una única GPU (RTX 5060 Ti, sm_120); el rendimiento en otras arquitecturas puede variar.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/realplksr
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original (neosr): https://github.com/neosr-project/neosr
- Pesos del autor (4xNomosWebPhoto_RealPLKSR): https://github.com/Phhofm/models/releases/tag/4xNomosWebPhoto_RealPLKSR
- Fichero de pesos: https://github.com/Phhofm/models/releases/download/4xNomosWebPhoto_RealPLKSR/4xNomosWebPhoto_RealPLKSR.safetensors
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Licencia del código original: https://github.com/neosr-project/neosr/blob/31c7022620c682cf0961c8634d60787179145c5b/license.txt
