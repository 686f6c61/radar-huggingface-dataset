# fastforks/rife

## Resumen

RIFE (Real-Time Intermediate Flow Estimation) es un modelo de interpolación de fotogramas de vídeo desarrollado originalmente por Huang et al. (ECCV 2022) y empaquetado aquí por el proyecto fastforks en sus versiones Practical-RIFE 4.25 y 4.26. Resuelve el problema de generar fotogramas intermedios entre dos imágenes consecutivas de un vídeo, estimando el flujo óptico desde un fotograma intermedio hacia ambos extremos y fusionando los resultados mediante una máscara. Es relevante porque permite interpolación en tiempo real con calidad competitiva y coste computacional reducido.

La arquitectura es una red convolucional pequeña: un codificador genera características de 4 canales de ambos fotogramas y cinco bloques IFBlock estiman el flujo y la máscara de fusión de forma jerárquica, de 1/16 del tamaño de imagen hasta resolución completa. Acepta cualquier tiempo en el intervalo [0, 1] y cualquier resolución H x W mayor o igual a 128 píxeles (con relleno a múltiplo de 128).

Este repositorio de Hugging Face es únicamente una model card: no aloja los pesos. La librería fastforks descarga los pesos originales de los autores y los verifica mediante SHA-256. Existen tres variantes: `rife-4.25` (recomendada por los autores), `rife-4.26` (siguiente versión) y `rife-4.25-lite` (bloque final más estrecho y menor coste).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red convolucional con codificador y cinco IFBlocks (dos convoluciones stride-2, ocho convoluciones residuales y una convolución transpuesta) para estimación de flujo y máscara de fusión |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a imagen) |
| Tipos de cuantización | fp16 y fp32 (según el protocolo de benchmarks); no se documentan otras cuantizaciones |
| Idiomas soportados | no aplica (procesamiento de vídeo, sin componente lingüístico) |
| Licencia | MIT (código y pesos de las tres variantes; uso comercial permitido) |
| Formato de pesos | `.pkl` (checkpoints PyTorch de los autores, no alojados en el repositorio) |

## Arquitectura y entrenamiento

RIFE estima el flujo óptico hacia un fotograma intermedio en lugar de calcular directamente el flujo entre los dos fotogramas de entrada. Un codificador convolucional extrae características de 4 canales de cada imagen; cinco IFBlocks, organizados de grueso a fino (desde 1/16 de la resolución hasta resolución completa), predicen el flujo desde el instante intermedio hacia ambos fotogramas y una máscara de fusión. El fotograma de salida se obtiene deformando (warping) ambas entradas al tiempo solicitado y mezclándolas con la máscara. El parámetro `timestep` admite cualquier valor en [0, 1], con 0.5 por defecto.

El paper original (arXiv:2011.06294) entrena sobre Vimeo-90K (septuplets y triplets para interpolación de fotogramas). Las versiones 4.x añaden datos no especificados en el README, incluyendo escenas de anime según la nota de la versión 4.25. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de visión. La innovación principal es la estimación de flujo intermedio con una arquitectura ligera que permite inferencia en tiempo real.

## Capacidades

- Interpolación de fotogramas de vídeo entre dos imágenes RGB consecutivas.
- Generación del fotograma intermedio en cualquier instante del intervalo [0, 1] mediante el parámetro `timestep`.
- Procesamiento de resoluciones arbitrarias H x W mayores o iguales a 128, con relleno a múltiplo de 128.
- Tres variantes con distintos compromisos de coste y calidad: `rife-4.25`, `rife-4.26` y `rife-4.25-lite`.
- Dos backends de ejecución: `portable` y `kernels` (este último con kernels CUDA optimizados).
- Aceleración mediante `torch.compile` y exportación a TensorRT (fp16).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Conversión de vídeo de 24 a 60 fps: el modelo genera los fotogramas intermedios necesarios entre cada par de fotogramas originales, con tiempos de 6,23 ms por fotograma a 1080x1920 usando el backend `kernels`, lo que permite procesar en tiempo real.
- Cámara lenta de alta calidad: a partir de vídeo grabado a 30 fps se pueden sintetizar fotogramas intermedios en cualquier instante (`timestep` arbitrario en [0, 1]) para obtener reproducciones a 120 fps o superiores.
- Restauración de vídeo antiguo o de baja tasa de fotogramas: se interpola entre fotogramas existentes para suavizar el movimiento antes de reescalar o codificar.
- Postproducción y efectos visuales: generación de fotogramas intermedios en secuencias renderizadas a baja tasa para reducir el coste de render sin pérdida perceptible de fluidez.
- Streaming y videollamadas: el bajo coste (6,23 ms y 386 MiB asignados a 1080x1920 con `kernels`) permite integrar la interpolación en pipelines de captura y transmisión en tiempo real.
- Procesamiento por lotes en GPU de consumo: con 5,5 GiB de pico asignado a 3000x4000 en fp16 sobre una RTX 5060 Ti de 16 GB, es viable procesar vídeo de alta resolución en equipos de gama media.
- Integración en pipelines de visión por computador: como etapa de preprocesado para aumentar la densidad temporal de secuencias antes de tareas de seguimiento o detección.

## Benchmarks y rendimiento

### Velocidad y memoria (interpolación sintética, 1080x1920)

| Modelo | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB, asignada/reservada) | Memoria pico kernels (MiB, asignada/reservada) |
|---|---|---|---|---|---|---|
| `rife-4.25` | 24,5 | 23,0 | 6,23 | 3,9x | 589 / 676 | 386 / 414 |
| `rife-4.25-lite` | 21,3 | 18,6 | 5,09 | 4,2x | 573 / 636 | 385 / 438 |
| `rife-4.26` | 24,2 | 23,0 | 6,24 | 3,9x | 589 / 676 | 386 / 414 |

### Arranque y primera llamada

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `rife-4.25` | 1,42 | 0,15 | 0,24 | 0,27 | 0,29 | 0,05 |
| `rife-4.25-lite` | 0,18 | 0,15 | 0,16 | 0,12 | 0,30 | 0,12 |
| `rife-4.26` | 0,18 | 0,15 | 0,16 | 0,05 | 0,28 | 0,11 |

### torch.compile y TensorRT (1080x1920)

| Modelo | Portable (ms) | Compile (ms) | TensorRT fp16 (ms) | Kernels (ms) | Preparación compile (s) | Construcción ONNX + engine (s) | Memoria pico portable (MiB) | Memoria pico compile (MiB) | Memoria pico kernels (MiB) | Memoria pico TensorRT (MiB) |
|---|---|---|---|---|---|---|---|---|---|---|
| `rife-4.25` | 23,0 | 44,9 | 17,6 | 6,23 | 36,1 | 56,3 | 589 / 676 | 1094 / 1234 | 386 / 414 | 696 / 714 |
| `rife-4.25-lite` | 18,6 | 42,3 | 14,1 | 5,09 | 34,9 | 49,5 | 573 / 636 | 1061 / 1374 | 385 / 438 | 696 / 714 |
| `rife-4.26` | 23,0 | 44,5 | 17,6 | 6,24 | 34,9 | 54,9 | 589 / 676 | 1094 / 1234 | 386 / 414 | 696 / 714 |

Los datos de precisión (PSNR y SSIM sobre DAVIS 2017) están truncados en la información proporcionada: la tabla de la model card se corta en la columna `portable`, por lo que no se dispone de los valores numéricos completos. El protocolo descrito compara 180 triplets de DAVIS 2017 trainval 480p (JPEG), con PSNR y SSIM (Gaussiana 11x11, sigma 1,5) sobre salida redondeada a uint8 en RGB [0, 1]. No se han publicado en la información disponible resultados de benchmarks adicionales.

## Requisitos de hardware

- VRAM estimada: 386-414 MiB de pico asignado/reservado a 1080x1920 con el backend `kernels`; 589-676 MiB con `portable`; 5,5 GiB de pico asignado a 3000x4000 en fp16.
- GPU recomendadas: los benchmarks se realizaron sobre una RTX 5060 Ti de 16 GB (sm_120). Por el reducido consumo de memoria, cualquier GPU NVIDIA con soporte CUDA y al menos 2 GB de VRAM es suficiente para resoluciones 1080p.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con CUDA (RTX 30xx, 40xx, 50xx).
- Opciones de despliegue: librería fastforks con backends `portable` (PyTorch) y `kernels` (kernels CUDA optimizados, alojados en `fastforks/kernel-libs`); exportación a ONNX y TensorRT; `torch.compile`.
- Latencia y throughput: 6,23 ms por fotograma a 1080x1920 con `kernels` en RTX 5060 Ti (aproximadamente 160 fps de interpolación); 17,6 ms con TensorRT fp16; 23,0 ms con `portable`. A 3000x4000 el consumo es de 5,5 GiB de pico asignado.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RIFE 4.25 / 4.26 (este) | Interpolación de fotogramas, CNN con estimación de flujo | no disponible | Cualquier H x W >= 128 (múltiplo de 128) | MIT (código y pesos) | Pesos en enlaces de los autores; verificación SHA-256 en fastforks |
| DAIN | Interpolación de fotogramas con profundidad | no disponible | no disponible | no disponible | Repositorio público de los autores |
| FILM | Interpolación de fotogramas basada en flujo y oclusión | no disponible | no disponible | no disponible | Repositorio público de Google Research |
| Super SloMo | Interpolación de fotogramas con estimación de flujo bidireccional | no disponible | no disponible | no disponible | Repositorio público de los autores |

No se dispone en la información proporcionada de datos comparativos de parámetros, contexto ni rendimiento frente a estas alternativas; la comparativa se limita a la categoría y a la disponibilidad.

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene los pesos: es solo una model card. La descarga y verificación de los pesos depende de enlaces externos de los autores y de la librería fastforks.
- Los datos de precisión (PSNR/SSIM) de la model card están truncados en la información disponible, por lo que no se puede confirmar la calidad numérica de las variantes frente al código original.
- La versión 4.x añade datos de entrenamiento no especificados (escenas de anime según la nota de la versión 4.25); no se documenta la composición completa del dataset.
- Los benchmarks se han medido en una única GPU (RTX 5060 Ti 16 GB, sm_120); el rendimiento en otras arquitecturas puede variar.
- Riesgo de artefactos en oclusiones, movimientos rápidos o cambios de iluminación bruscos, propios de los métodos de estimación de flujo; no se documentan análisis específicos de fallos.
- El modelo no procesa texto ni audio: no tiene capacidades lingüísticas, de razonamiento ni de agentes.
- Uso comercial permitido según la licencia MIT tanto del código como de los pesos de las tres variantes, pero la model card advierte que las cadenas del código original se registran tal cual y conviene revisarlas antes de otros usos.
- El modelo está marcado como "experimental" en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/rife
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original Practical-RIFE: https://github.com/hzwer/Practical-RIFE (commit `bbfd2ea90910`)
- Paper RIFE (arXiv:2011.06294): https://arxiv.org/abs/2011.06294
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Metadatos de variantes y hashes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/interpolation/models/rife/card.toml
- Licencia del código original: https://github.com/hzwer/Practical-RIFE/blob/bbfd2ea90910789a860ea3e2b32a240cd577b75e/LICENSE
