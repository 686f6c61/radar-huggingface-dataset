# fastforks/swinir

## Resumen

SwinIR es un modelo de restauracion de imagen basado en una arquitectura de transformer con ventanas desplazadas (Swin Transformer) y publicado originalmente por Liang et al. en ICCVW 2021. Este repositorio, `fastforks/swinir`, es una ficha de modelo (model card) sin pesos alojados: el cargador `fastforks` descarga los pesos originales de los autores desde las releases de GitHub y los verifica mediante SHA-256.

El modelo resuelve tareas de super-resolucion y restauracion de imagen (reales y clasicas), incluyendo escalados x2 y x4. Se ofrecen cuatro variantes: dos modelos clasicos entrenados con perdida PSNR sobre DF2K (`swinir-m-x2`, `swinir-m-x4`) y dos modelos GAN para super-resolucion en el mundo real con degradaciones BSRGAN (`swinir-m-x4-real` y `swinir-l-x4-real`), donde la variante L usa 9 grupos y 240 canales.

Su relevancia actual reside en el rendimiento medido por el autor del wrapper: frente a la implementacion original en PyTorch, el backend `kernels` logra aceleraciones de entre 7,8x y 14,8x en imagenes de 512x512, con picos de memoria reducidos a entre 716 y 531 MiB. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer con residual groups (atencion por ventanas de 8x8, desplazada cada dos capas) entre un conv stem y un upsampler |
| Parametros totales | No disponible (variantes M y L; la L usa 9 grupos y 240 canales) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica: entrada de imagen de cualquier H x W >= 32, con relleno a multiplo de 32 |
| Tipos de cuantizacion | No disponible (inferencia fp16 documentada; no se citan formatos cuantizados) |
| Idiomas soportados | No disponible (modelo de vision) |
| Licencia | Apache-2.0 (codigo y pesos, segun evidencia de licencia recogida en la ficha) |
| Formato de pesos | `.pth` (PyTorch), alojados por los autores originales en GitHub Releases |

## Arquitectura y entrenamiento

SwinIR combina un stem convolucional con una pila de residual groups formados por capas Swin Transformer. La atencion se calcula dentro de ventanas de 8x8 con desplazamiento cada segunda capa, lo que reduce el coste cuadratico de la auto-atencion y permite procesar imagenes de mayor resolucion. Tras los residual groups, un upsampler convolucional produce la salida a la escala `model.scale` (x2 o x4). Las variantes M y L difieren en profundidad y anchura; la L emplea 9 grupos y 240 canales.

El entrenamiento de las variantes clasicas (`swinir-m-x2`, `swinir-m-x4`) se realizo sobre DF2K (DIV2K, 1000 imagenes 2K de NTIRE 2017, mas Flickr2K, 2650 imagenes 2K) con imagenes de alta resolucion degradadas mediante submuestreo bicubico y optimizacion de PSNR. Las variantes reales (`swinir-m-x4-real`, `swinir-l-x4-real`) se entrenaron con un objetivo GAN sobre degradaciones BSRGAN (DFO: DIV2K, Flickr2K y otros conjuntos), orientadas a reconstruir imagenes con degradaciones complejas del mundo real. No se documentan etapas de RLHF/DPO, al no tratarse de un modelo de lenguaje.

El wrapper `fastforks` proporciona dos backends: `portable` (implementacion PyTorch) y `kernels` (kernels optimizados propios), con soporte de `tile` para procesar imagenes grandes por mosaicos solapados al estilo de ComfyUI.

## Capacidades

- Super-resolucion de imagen x2 y x4.
- Restauracion de imagen con degradaciones reales (BSRGAN) en las variantes `*-real`.
- Restauracion clasica bicubica con optimizacion PSNR (variantes M).
- Procesamiento de imagenes de cualquier resolucion H x W >= 32, con relleno a multiplo de 32.
- Procesamiento por mosaicos (`tile=`) para imagenes grandes sin agotar memoria.
- Ejecucion en dos backends: `portable` y `kernels`.
- No dispone de generacion de texto, tool calling, capacidades de agente ni vision de proposito general.

## Casos de uso

- Escalado de fotografias de usuario en una aplicacion web: las variantes `swinir-m-x4-real` o `swinir-l-x4-real` reconstruyen detalles de imagenes con degradaciones reales (compresion, ruido) con 237-478 ms por imagen de 512x512 en backend `kernels`.
- Restauracion de archivo fotografico digitalizado: las variantes `*-real` tratan degradaciones mixtas de escaneos y compresiones antiguas.
- Pipeline de mejora de miniaturas para e-commerce: `swinir-m-x2` o `swinir-m-x4` amplian imagenes de producto con una perdida de fidelidad medible por PSNR, adecuada cuando se prioriza fidelidad sobre textura generada.
- Reescalado de fotogramas en pipelines de video por lotes: el coste fijo de ~226-236 ms por fotograma de 512x512 en `kernels` para los modelos M hace viable el procesamiento fuera de linea.
- Preprocesamiento para modelos de vision: ampliacion de imagenes de baja resolucion antes de tareas de deteccion o segmentacion donde se requiere una resolucion minima de entrada.
- Integracion en flujos de ComfyUI: el wrapper admite `tile=`, replicando el modo de procesamiento por mosaicos que usa ComfyUI para imagenes grandes.
- Procesamiento de imagenes de 12 MP (3000x4000): con `kernels`, `swinir-m-x2` tarda 3,3 s y usa ~4,5 GiB pico, frente a 5,2 s y ~8,8 GiB en `portable`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (PSNR/SSIM, DIV2K, RealSR) en la informacion disponible. Si se documentan mediciones de velocidad y memoria del wrapper `fastforks` en una RTX 5060 Ti de 16 GB con fp16:

### Restauracion, sintetica, 512x512

| Modelo | Tiempo (ms) portable | Tiempo (ms) kernels | Aceleracion vs original | Memoria pico (MiB, alloc/reserved) portable | Memoria pico (MiB) kernels |
|---|---|---|---|---|---|
| `swinir-l-x4-real` | 1072 | 478 | 7,8x | 1600 / 1914 | 716 / 832 |
| `swinir-m-x2` | 655 | 226 | 14,4x | 1191 / 1336 | 530 / 658 |
| `swinir-m-x4` | 679 | 236 | 14,8x | 1191 / 1336 | 531 / 660 |
| `swinir-m-x4-real` | 691 | 237 | 10,4x | 1191 / 1336 | 531 / 660 |

### Tamanos de entrada probados (portable, fp16, RTX 5060 Ti 16 GB)

| Modelo | Entrada maxima probada | Memoria pico (GiB, alloc/reserved) |
|---|---|---|
| `swinir-l-x4-real` | 512x512 | 4,0 / 5,8 |
| `swinir-m-x2` | 1024x1024 | 11,0 / 12,3 |
| `swinir-m-x4` | 1024x1024 | 11,0 / 14,4 |
| `swinir-m-x4-real` | 512x512 | 3,1 / 5,6 |

### Comparacion de estrategias de ejecucion

| Modelo | portable (ms) | torch.compile (ms) | TensorRT fp16 (ms) | kernels (ms) |
|---|---|---|---|---|
| `swinir-l-x4-real` | 1072 | 1426 | 1118 | 478 |
| `swinir-m-x2` | 655 | 781 | 719 | 226 |
| `swinir-m-x4` | 679 | 795 | 727 | 236 |
| `swinir-m-x4-real` | 691 | 807 | 733 | 237 |

`torch.compile` y TensorRT resultan mas lentos que `portable` en inferencia y multiplican la memoria (8-9 GiB pico en TensorRT), ademas de 60-193 s de preparacion. `kernels` es la opcion mas rapida y ligera.

## Requisitos de hardware

- VRAM recomendada: entre 1,3 y 2,8 GiB para 512x512 con los modelos M en backend portable; 4,0 GiB pico con el modelo L en 512x512. En backend `kernels` el pico baja a ~531-716 MiB en 512x512.
- Para imagenes de 1024x1024, los modelos M requieren hasta 11-14 GiB en portable (no documentado en `kernels` para esa resolucion).
- Cabe en GPU de consumo: si. Mediciones realizadas en una RTX 5060 Ti de 16 GB; el modelo L a 512x512 en `kernels` usa ~832 MiB reservados.
- Imagenes grandes (12 MP, 3000x4000): `swinir-m-x2` con `kernels` aproximadamente 4,5 GiB pico y 3,3 s; `swinir-l-x4-real` con `kernels` ~5 GiB pico y 6,4 s; en portable se duplica a ~8,8-11,7 GiB.
- Backends de despliegue: `fastforks` (portable y kernels); no se documenta soporte oficial para vLLM, Ollama, llama.cpp o TGI (no aplican a modelos de vision). El autor cita exportacion a ONNX y TensorRT, con mayor uso de memoria y preparacion de 102-193 s.
- Latencia medida en RTX 5060 Ti (512x512, `kernels`): 226-478 ms; primera llamada 0,25-0,53 s. Carga: 0,64-0,71 s.
- Throughput estimado: aproximadamente 2-4 imagenes por segundo en 512x512 con `kernels` en el hardware citado.

## Comparativa con modelos similares

| Modelo | Familia | Escala | Licencia | Pesos alojados | Notas |
|---|---|---|---|---|---|
| `fastforks/swinir` | SwinIR (transformer Swin) | x2, x4 clasico y real | Apache-2.0 | No (descarga de GitHub Releases con verificacion SHA-256) | Wrapper con kernels optimizados y `tile=` |
| SwinIR original (JingyunLiang/SwinIR) | SwinIR | x2, x4 (varias tareas) | Apache-2.0 | Si, en repos GitHub releases | Codigo de referencia sin wrapper |
| Swin2SR | SwinIR v2 con mejoras de entrenamiento | x2, x4 | SPDX en el repositorio original (consultar) | Si | Evolucion del mismo grupo |
| Real-ESRGAN | RRDB con GAN | x2, x4 | BSD-3-Clause (codigo); pesos con licencia propia | Si | Alternativa GAN no transformer para SR real |

No hay datos de calidad (PSNR/SSIM) en la informacion disponible para comparar numericamente con estos modelos.

## Limitaciones y advertencias

- El repositorio no aloja pesos: el cargador los descarga de GitHub Releases de los autores originales, lo que introduce dependencia de red y de disponibilidad de los enlaces.
- La model card indica "research-use package; check them before any other use" para las cadenas de licencia, aunque la evidencia recogida apunta a Apache-2.0 y uso comercial permitido en las cuatro variantes.
- Los modelos clasicos (`swinir-m-x2`, `swinir-m-x4`) estan optimizados para degradaciones bicubicas; no deben usarse para restaurar compresiones reales o ruido de camara.
- Las variantes GAN pueden introducir texturas alucinadas o artefactos en zonas con detalles ausentes, ya que el objetivo GAN prioriza percepcion sobre fidelidad PSNR.
- La entrada debe ser una imagen RGB de al menos 32x32; el relleno a multiplo de 32 puede dejar bordes no procesados si no se recorta la salida.
- La inferencia en fp16 con TensorRT o `torch.compile` no aporta mejoras de velocidad segun las mediciones y aumenta mucho la memoria; en produccion conviene preferir `kernels`.
- No se documentan sesgos ni comportamiento multilingue, al no ser un modelo de texto.
- La licencia del codigo original debe verificarse antes de redistribuir pesos; la licencia Apache-2.0 aplica segun la evidencia enlazada, pero conviene revisar los archivos `LICENSE` del repositorio original.
- El repositorio tiene 28 descargas y 0 likes; es un proyecto experimental con escaso historial de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/swinir
- Repositorio del wrapper: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernel-libs
- Codigo original de SwinIR: https://github.com/JingyunLiang/SwinIR (commit `6545850fbf8d`)
- Pesos originales: https://github.com/JingyunLiang/SwinIR/releases/tag/v0.0
- Licencia original: https://github.com/JingyunLiang/SwinIR/blob/6545850fbf8df298df73d81f3e8cba638787c8bd/LICENSE
- Ficha de configuracion de variantes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/restoration/models/swinir/card.toml
- Articulo de SwinIR: Liang et al., ICCVW 2021 (no se incluye enlace directo en la informacion disponibles; consultar el repositorio original)
