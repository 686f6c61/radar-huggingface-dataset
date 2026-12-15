# fastforks/ben2

## Resumen

BEN2 es una red de eliminación de fondo ("background erase network") desarrollada por Prama LLC (2025) para segmentación dicotómica de imágenes y matting. El repositorio `fastforks/ben2` es una ficha de integración mantenida por el proyecto fastforks que no aloja los pesos: descarga los ficheros originales del autor desde `PramaLLC/BEN2` y los valida contra un SHA-256 registrado en la propia ficha.

El modelo emplea un encoder Swin Transformer v1 Base que procesa la imagen a media resolución y como cuatro parches a resolución completa (cuartos de la imagen); un módulo de atención cruzada multivista al estilo MVANet fusiona las cinco vistas y una cabeza convolucional genera una máscara alfa `[H, W]` en el rango [0, 1] a la resolución de entrada. La tarea objetivo es el matting (recorte de primer plano / eliminación de fondo), con salida de un único canal alfa.

Es relevante porque ofrece una alternativa open source (licencia MIT en los pesos) a soluciones propietarias de eliminación de fondo, con soporte de entradas de tamaño arbitrario (múltiplos de 32) y un backend de kernels CUDA propio que acelera la inferencia y reduce el consumo de memoria respecto al código original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer v1 Base (encoder) + atención cruzada multivista (MVANet-style) + cabeza convolucional de upsampling |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de cualquier H x W >= 32, rellenada a múltiplo de 32) |
| Tipos de cuantizacion | fp16 (por defecto en GPU), fp32; no se documentan cuantizaciones de menor precisión |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | MIT (pesos y código) |
| Formato de pesos | safetensors |
| Pipeline | image-segmentation (matting) |
| Entrada | una imagen RGB (los modelos con trimap admiten además una trimap: fondo / desconocido / primer plano) |
| Salida | máscara alfa `[H, W]` en [0, 1] a la resolución de entrada (1 = primer plano) |
| Backends | `portable`, `kernels` (kernels CUDA propios: `cudnn_hacc`, `igev`, `cutlass_conv`) |
| Librería | fastforks |

## Arquitectura y entrenamiento

El encoder es un Swin Transformer v1 Base que ve la imagen en dos escalas simultáneas: una vista a media resolución y cuatro vistas a resolución completa correspondientes a los cuatro cuadrantes de la imagen. Un módulo de atención cruzada multivista (inspirado en MVANet) fusiona la información de las cinco vistas, y una cabeza convolucional realiza el upsampling hasta producir una máscara alfa binaria (matting) por imagen. La entrada puede ser de cualquier tamaño H x W >= 32, rellenada a múltiplo de 32; se ha probado hasta 3000x4000 en fp16 con 1,8 GiB de memoria pico asignada (2,7 GiB reservada) en una RTX 5060 Ti de 16 GB.

Según la model card original de BEN2, el entrenamiento se realizó sobre DIS5K (segmentación dicotómica de imágenes) y un conjunto propietario de 22.000 imágenes de segmentación de Prama LLC. La ficha indica que DIS-VD (validación de DIS5K) quedó fuera del entrenamiento, ya que RMBG 2.0 no preservó ese conjunto de validación. No se documentan detalles sobre RLHF, DPO ni número total de tokens de entrenamiento.

La integración de fastforks añade un backend de kernels CUDA propios que, según las mediciones del proyecto, reduce el tiempo de inferencia y la memoria pico frente al código original. La paridad numérica con el código original se verifica en CPU float32 (diferencia máxima <= 3,5e-06) y en GPU float16 (diferencia media <= 2,4e-05, p99 <= 0,00026).

## Capacidades

- Eliminación de fondo y matting de imágenes RGB con salida de máscara alfa a la resolución de entrada.
- Segmentación dicotómica de imágenes (DIS) y segmentación de objetos salientes.
- Procesamiento de entradas de tamaño arbitrario (H x W >= 32, rellenadas a múltiplo de 32); probado hasta 3000x4000.
- Soporte opcional de trimap para modelos guiados por trimap (fondo / desconocido / primer plano).
- Dos backends de ejecución: `portable` (PyTorch) y `kernels` (kernels CUDA propios con `cudnn_hacc`, `igev`, `cutlass_conv`).
- Aceleración opcional mediante `torch.compile` y TensorRT (fp16).
- No dispone de capacidades de texto, tool calling, agentes, visión general (VQA) ni audio; es un modelo específico de segmentación.

## Casos de uso

- Eliminación de fondo en fotografía de producto: el modelo genera una máscara alfa a la resolución original de la imagen, lo que permite recortar el producto sin pérdida de resolución y sustituir el fondo por blanco, color corporativo o escena virtual en pipelines de e-commerce.
- Procesado por lotes de retratos para aplicaciones de videollamada o avatares: con 115 ms por imagen 1080x1920 en el backend `portable` (105 ms en `kernels`) sobre una RTX 5060 Ti, es viable procesar lotes de cientos de imágenes en minutos.
- Segmentación de objetos salientes en datasets de investigación: la evaluación sobre DIS5K (MAE 0,0403 y max F-beta 0,9000 sobre las 470 imágenes de DIS-VD) lo hace adecuado como línea base en experimentos de segmentación dicotómica.
- Integración en herramientas de edición de imagen o vídeo: el modelo acepta entradas de tamaño arbitrario (hasta 3000x4000 probado), por lo que puede aplicarse a fotogramas de vídeo o imágenes de alta resolución sin redimensionar.
- Pipeline de generación de máscaras para entrenamiento de otros modelos: la salida alfa a resolución completa sirve como pseudoetiqueta para modelos de segmentación o de generación condicionada por máscara.
- Despliegue en producción con TensorRT: el backend TensorRT en fp16 reduce el tiempo de inferencia a 58,2 ms por imagen 1080x1920 (frente a 115 ms en `portable`), adecuado para servicios de recorte en tiempo real.
- Recorte automático de fondos en catálogos de moda o inmobiliaria: la máscara alfa permite componer el sujeto sobre fondos neutros o escenas generadas sin intervención manual.

## Benchmarks y rendimiento

### Precisión en DIS5K validation (DIS-VD)

Evaluación con cada imagen a su tamaño original contra su máscara binaria: MAE del alfa y max F-beta (beta^2 = 0,3) sobre 256 umbrales (protocolo de evaluación de BiRefNet).

| Variante | Dataset | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels | Nota |
|---|---|---|---|---|---|---|---|
| `ben2` | DIS-VD, 470 imágenes, MAE / max F-beta | no disponible | no disponible | no disponible | no disponible | 0,0403 / 0,9000 | — |
| `ben2` | DIS-VD, cada 2ª imagen (235), MAE / max F-beta | 0,0421 / 0,8919 | 0,0421 / 0,8919 | 0,0421 / 0,8919 | 0,0421 / 0,8919 | 0,0421 / 0,8919 | — |

### Velocidad y memoria (matting sintético, 1080x1920, RTX 5060 Ti 16 GB, sm_120)

| Modelo | Tiempo original (ms) | Tiempo portable (ms) | Tiempo kernels (ms) | Aceleración kernels vs original | Aceleración kernels vs portable | Memoria pico original (MiB asignada / reservada) | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|---|---|
| `ben2` | 201 | 115 | 105 | 1,9x | 1,1x | 2466 / 2772 | 1296 / 1376 | 1046 / 1118 |

### Arranque y primera llamada

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `ben2` | 2,29 | 13,95 | 1,12 | 0,93 | 0,92 | 0,43 |

### torch.compile y TensorRT (entrada 1080x1920)

| Modelo | Tiempo portable | Tiempo compile | Tiempo TensorRT (fp16) | Tiempo kernels | Preparación compile (primera llamada en frío) | Preparación ONNX + engine | Memoria pico portable (MiB asignada / reservada) | Memoria pico compile (MiB) | Memoria pico kernels (MiB) | Memoria pico TensorRT (MiB) |
|---|---|---|---|---|---|---|---|---|---|---|
| `ben2` | 115 ms | 103 ms | 58,2 ms | 105 ms | 70,8 s | 140 s | 1296 / 1376 | 813 / 916 | 1046 / 1118 | 1280 / 1326 |

### Paridad numérica con el código original

| Modo | Diferencia máxima | Diferencia media | p99 |
|---|---|---|---|
| CPU, float32 | <= 3,5e-06 | no disponible | no disponible |
| GPU, float16 (portable y kernels) | no disponible | <= 2,4e-05 | <= 0,00026 |

Mediciones realizadas en NVIDIA GeForce RTX 5060 Ti, torch 2.14.1+cu130, fastforks a49aaba7, 2026-11-12.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16 (1080x1920): 1296 MiB asignados / 1376 MiB reservados en el backend `portable`; 1046 / 1118 MiB en el backend `kernels`; 1280 / 1326 MiB con TensorRT.
- Entrada grande probada: 3000x4000 en fp16 con 1,8 GiB de memoria pico asignada (2,7 GiB reservada) en una RTX 5060 Ti de 16 GB.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; los benchmarks se tomaron en una RTX 5060 Ti 16 GB (sm_120). Para el backend `kernels` se requiere un kernel precompilado para la arquitectura de la GPU, descargado desde `fastforks/kernels` en el primer uso.
- Cabe en GPUs de consumo: sí, con 2-3 GiB de VRAM para entradas de 1080x1920 en fp16, y hasta 1,8 GiB asignados para entradas de 3000x4000.
- Opciones de despliegue: librería `fastforks` (`pip install fastforks`) con backends `portable` y `kernels`; exportación a ONNX y TensorRT; `torch.compile`; código original en PyTorch.
- Latencia y throughput: 201 ms (original), 115 ms (`portable`), 105 ms (`kernels`) y 58,2 ms (TensorRT fp16) por imagen 1080x1920 en RTX 5060 Ti. La primera llamada en frío tarda 0,43 s con `kernels` y 0,92 s con `portable`. La preparación de TensorRT requiere 140 s (ONNX + engine build) y `torch.compile` 70,8 s en la primera llamada en frío.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (DIS-VD, MAE / max F-beta) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEN2 (Prama LLC, vía fastforks) | Swin v1 Base (número no disponible) | H x W >= 32, múltiplo de 32; probado hasta 3000x4000 | 0,0403 / 0,9000 (470 imágenes, kernels); 0,0421 / 0,8919 (235 imágenes) | MIT (pesos y código) | Hugging Face (`PramaLLC/BEN2`) y GitHub (`PramaLLC/BEN2`); integración en `fastforks` |
| RMBG 2.0 (BRIA) | no disponible | no disponible | no disponible | no disponible (modelo propietario de BRIA) | no disponible en la información proporcionada |
| BiRefNet | no disponible | no disponible | no disponible (su protocolo de evaluación es el usado aquí: max F-beta con beta^2 = 0,3 sobre 256 umbrales) | no disponible | no disponible en la información proporcionada |

Nota: los datos de los modelos comparables no están incluidos en la información proporcionada; la tabla refleja únicamente lo que consta en la ficha de `fastforks/ben2`.

## Limitaciones y advertencias

- Es un modelo específico de matting/segmentación dicotómica; no realiza descripción de imágenes, VQA, generación de texto ni otras tareas de visión.
- La ficha indica que el paquete original es de uso de investigación ("research-use package"); conviene revisar las cadenas de licencia originales antes de usos distintos. La licencia de los pesos es MIT y la ficha marca el uso comercial como permitido, pero la evidencia de licencia debe verificarse en el repositorio original.
- El repositorio `fastforks/ben2` no aloja los pesos: la descarga depende de los enlaces a `PramaLLC/BEN2` y de la validación SHA-256; si el autor cambia o retira los ficheros, la integración puede fallar.
- El backend `kernels` requiere un kernel precompilado para la arquitectura de la GPU; si no existe para la GPU objetivo, no podrá usarse.
- El rendimiento reportado se midió en una única GPU (RTX 5060 Ti 16 GB, sm_120) con versiones concretas de torch y fastforks; los tiempos pueden variar en otro hardware.
- La evaluación de DIS-VD con las 470 imágenes solo está disponible para el backend `kernels`; el resto de variantes solo reporta resultados sobre el subconjunto de 235 imágenes.
- La salida es una máscara alfa binaria/dicotómica; en escenarios con transparencias reales (pelo, cristal, movimiento) la calidad puede degradarse respecto a modelos de matting con trimap.
- No se documentan sesgos, idiomas (no aplica) ni riesgos de alucinación en el sentido de modelos de lenguaje; el riesgo principal es la calidad del recorte en imágenes con fondos complejos o sujetos poco contrastados.
- La model card original no detalla la composición completa del conjunto propietario de 22.000 imágenes de Prama LLC, por lo que la cobertura de dominios (personas, productos, escenas) no está documentada.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/fastforks/ben2
- Pesos originales (PramaLLC/BEN2): https://huggingface.co/PramaLLC/BEN2
- Fichero de pesos: https://huggingface.co/PramaLLC/BEN2/resolve/e48a20765fb421d19dcdb0bf3cc61e802ca5ec8f/model.safetensors
- Código original de BEN2: https://github.com/PramaLLC/BEN2 (commit `2c99a5da477b`)
- Licencia original: https://github.com/PramaLLC/BEN2/blob/2c99a5da477b5523585bfa5c893888a6e818a8f6/LICENSE
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels CUDA de fastforks: https://huggingface.co/fastforks/kernels
- Ficha de variantes y hashes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/matting/models/ben2/card.toml
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- README original (evidencia de licencia): https://huggingface.co/PramaLLC/BEN2/blob/e48a20765fb421d19dcdb0bf3cc61e802ca5ec8f/README.md
