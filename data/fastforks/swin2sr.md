# fastforks/swin2sr

## Resumen

Swin2SR es un modelo de restauracion y super-resolucion de imagenes basado en Swin Transformer V2, publicado originalmente por Conde et al. en ECCVW 2022. El repositorio `fastforks/swin2sr` es una tarjeta de modelo del proyecto fastforks que no aloja los pesos, sino que descarga las comprobaciones originales de los autores (verificadas por SHA-256) y ofrece implementaciones optimizadas con backends `portable` y `kernels`.

El modelo resuelve dos tareas: super-resolucion clasica (entrenado con degradaciones bicubicas sobre DIV2K y Flickr2K) y restauracion en condiciones reales (entrenado con degradaciones BSRGAN). Se ofrece en tres variantes: `swin2sr-x2` (escalado x2), `swin2sr-x4` (escalado x4) y `swin2sr-x4-real` (escalado x4 para imagenes reales degradadas).

Es relevante por su rendimiento en GPU de consumo: el backend `kernels` alcanza entre 10 y 12 veces la velocidad del codigo original en fp32, procesando una imagen de 512x512 en 239-250 ms con una GPU RTX 5060 Ti de 16 GB. La licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer V2 (atencion coseno escalada, sesgo de posicion continuo log-espaciado, post-norm residual) en grupos residuales entre un stem convolucional y un upsampler |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada de cualquier H x W >= 32, con padding a multiplo de 32 |
| Tipos de cuantizacion | no disponible (fp16 y fp32 en los benchmarks) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | Apache-2.0 (codigo y pesos de los autores) |
| Formato de pesos | `.pth` (PyTorch); no se alojan en el repositorio, se descargan desde los releases de mv-lab/swin2sr |

## Arquitectura y entrenamiento

Swin2SR sustituye las capas de Swin Transformer originales por capas de Swin Transformer V2, que incorporan atencion coseno escalada, sesgo de posicion continuo log-espaciado y post-norm residual. Estas capas se organizan en grupos residuales entre un stem convolucional y un modulo de upsampling. Esta combinacion permite modelar dependencias de largo alcance en imagen sin el coste cuadratico de la atencion global.

El entrenamiento se realizo principalmente sobre DIV2K (1000 imagenes 2K del NTIRE 2017) y Flickr2K (2650 imagenes 2K de Flickr, del proyecto EDSR). Las variantes `swin2sr-x2` y `swin2sr-x4` se entrenaron para PSNR con degradaciones bicubicas; la variante `swin2sr-x4-real` se entrenó con degradaciones del tipo BSRGAN para restauracion de imagenes reales. No se ha documentado el numero total de tokens ni el uso de RLHF/DPO (no aplica a modelos de vision de este tipo).

## Capacidades

- Super-resolucion clasica x2 e x4 de imagenes RGB.
- Restauracion de imagenes reales degradadas a x4 (variante `swin2sr-x4-real`).
- Procesamiento por tiles con solapamiento (`tile=`) para imagenes de gran tamano, al estilo de ComfyUI.
- Entrada de cualquier resolucion H x W >= 32 (con padding a multiplo de 32).
- Salida como imagen RGB en rango [0, 1], de tamano `model.scale` veces la entrada.
- Ejecucion en dos backends: `portable` y `kernels` (kernel optimizados CUDA).
- Compatible con `torch.compile` y exportacion a ONNX/TensorRT.
- No dispone de tool calling, agentes, capacidades multilingues ni modo de razonamiento: es un modelo puramente image-to-image.

## Casos de uso

- Restauracion de fotografias historicas o de baja resolucion: el modelo `swin2sr-x4-real` esta entrenado con degradaciones BSRGAN y recupera detalle en imagenes reales degradadas, manteniendo coherencia estructural gracias a la atencion Swin V2.
- Escalado x2 de imagenes para impresion o pantallas de alta densidad: `swin2sr-x2` procesa 512x512 en 239 ms con el backend `kernels`, adecuado para lotes de imagenes en produccion.
- Mejora de miniaturas y assets web: la entrada acepta cualquier H x W >= 32, lo que permite escalar iconos y miniaturas de forma directa dentro de un pipeline de CDN.
- Reconstruccion de frames de video de baja resolucion: el modo de tiles con solapamiento permite procesar resoluciones 1080p (6947 ms en portable para x2) sin agotar memoria.
- Pipeline de restauracion por lotes en GPU de consumo: con 10-12x de aceleracion frente al codigo original en fp32, es viable desplegar en una RTX 5060 Ti de 16 GB (probado hasta 1024x2048).
- Preprocesado para modelos de vision descendentes: ampliar y limpiar imagenes antes de pasarlas a clasificadores, detectores u OCR que se benefician de mayor resolucion.
- Integracion en flujos de ComfyUI: el autor documenta el procesamiento por tiles "como ComfyUI", lo que facilita su uso en nodos de restauracion dentro de esas interfaces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (solo se documentan mediciones de tiempo y memoria).

### Tiempo y memoria en restauracion sintetica, 512x512 (RTX 5060 Ti 16 GB)

| Modelo | Original fp32 (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs original | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|
| `swin2sr-x2` | – | 844 | 239 | 10.7x | 547 / 692 |
| `swin2sr-x4` | – | 874 | 249 | 11.7x | 1166 / 1594 |
| `swin2sr-x4-real` | – | 882 | 250 | 10.1x | 547 / 754 |

### Arranque y primera llamada (segundos)

| Modelo | Carga original | Carga portable | Carga kernels | Primera llamada original | Primera llamada portable | Primera llamada kernels |
|---|---|---|---|---|---|---|
| `swin2sr-x2` | 1.81 | 0.35 | 0.64 | 4.12 | 1.15 | 0.31 |
| `swin2sr-x4` | 1.63 | 0.34 | 0.62 | 3.58 | 1.16 | 0.31 |
| `swin2sr-x4-real` | 1.89 | 0.34 | 0.71 | 3.75 | 1.17 | 0.31 |

### `torch.compile` y TensorRT (512x512)

| Modelo | Portable | Compile | TensorRT fp16 | Kernels |
|---|---|---|---|---|
| `swin2sr-x2` | 844 ms | 482 ms | 547 ms | 239 ms |
| `swin2sr-x4` | 874 ms | 496 ms | 556 ms | 249 ms |
| `swin2sr-x4-real` | 882 ms | 508 ms | 562 ms | 250 ms |

### Velocidad y memoria a resoluciones fijas

| Modelo | Modo | 480x640 | 1080x1920 |
|---|---|---|---|
| `swin2sr-x2` | portable | 986.9 ms / 1697 / 2002 | 6947.8 ms / 10872 / 12932 |
| `swin2sr-x2` | kernels | 572.2 ms / 1357 / 1796 | 3645.4 ms / 4503 / 5740 |
| `swin2sr-x4` | kernels | 598.0 ms / 1421 / 3032 | 3840.1 ms / 8794 / 13936 |
| `swin2sr-x4-real` | kernels | 610.2 ms / 1357 / 1796 | 3940.2 ms / 4503 / 4714 |

Celdas con formato tiempo (ms) / memoria pico asignada / memoria reservada (MiB).

## Requisitos de hardware

- Memoria probada en portable con fp16: hasta 1024x2048 con 10.9 GiB asignados (13.3-13.7 GiB reservados) para `swin2sr-x2` y `swin2sr-x4`; 13.1 GiB asignados (15.2 GiB reservados) para `swin2sr-x4-real`.
- GPU de referencia: RTX 5060 Ti de 16 GB (sm_120). No se documentan pruebas con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: 512x512 requiere 1459 MiB asignados (1636 MiB reservados) en portable y 547-1166 MiB con kernels.
- Opciones de despliegue: backend `portable`, backend `kernels` (CUDA), `torch.compile`, exportacion ONNX y TensorRT fp16.
- Throughput: 512x512 en 239-250 ms con kernels; 1080x1920 entre 3645 ms (`swin2sr-x2`) y 3940 ms (`swin2sr-x4-real`).
- Preparacion: `torch.compile` cuesta 41.7-45.8 s de primera llamada; ONNX + engine TensorRT, 112-128 s y 4.9-5.4 GiB extra de memoria.

## Comparativa con modelos similares

| Modelo | Tipo | Escalado | Licencia | Uso comercial | Disponibilidad |
|---|---|---|---|---|---|
| `swin2sr-x2` | Swin Transformer V2 | x2 | Apache-2.0 | Si | Pesos en releases de mv-lab/swin2sr |
| `swin2sr-x4` | Swin Transformer V2 | x4 | Apache-2.0 | Si | Pesos en releases de mv-lab/swin2sr |
| `swin2sr-x4-real` | Swin Transformer V2 | x4 | Apache-2.0 | Si | Pesos en releases de mv-lab/swin2sr |
| Otros modelos comparables | no disponible | | | | |

## Limitaciones y advertencias

- La tarjeta no aloja pesos: el repositorio descarga los archivos `.pth` de los autores, verificados por SHA-256. Es necesario acceso a red al primer uso.
- La implementacion original se etiqueta como paquete de uso de investigacion; la tarjeta recuerda que hay que revisar las cadenas de licencia del codigo original antes de otros usos, aunque los pesos figuran como Apache-2.0 y permiten uso comercial.
- Solo acepta imagenes RGB de una sola imagen por llamada (no procesa video nativo ni mapas de profundidad).
- La resolucion de entrada debe ser multiplo de 32 (el modelo aplica padding automatico); imagenes muy grandes exigen usar `tile=` para no agotar memoria.
- El modelo no tiene capacidades de razonamiento, dialogo ni tool calling; cualquier espera de esas funciones es incorrecta.
- El backend `kernels` es CUDA-especifico y depende de los kernel de `fastforks/kernel-libs`.
- Las mediciones de rendimiento se han realizado con un protocolo concreto (RTX 5060 Ti 16 GB, sm_120) y pueden variar en otras GPU.
- Riesgo de artefactos o alucinacion de detalle en imagenes reales muy degradadas: el modelo es de restauracion determinista, pero puede inventar texturas plausibles no presentes en la imagen original.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/swin2sr
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernel para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Codigo original de Swin2SR: https://github.com/mv-lab/swin2sr
- Tarjeta del modelo (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/restoration/models/swin2sr/card.toml
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Release de pesos v0.0.1: https://github.com/mv-lab/swin2sr/releases/tag/v0.0.1
- Paper (Conde et al., ECCVW 2022): no disponible en la informacion proporcionada
