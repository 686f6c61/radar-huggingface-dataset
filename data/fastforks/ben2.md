# fastforks/ben2

## Resumen

BEN2 es un modelo de red de eliminación de fondo (*background erase network*) desarrollado por Prama LLC (2025) para segmentación dicotómica de imágenes y *matting*. Este repositorio, `fastforks/ben2`, no aloja pesos: actúa como *model card* de integración para la librería `fastforks`, que descarga los pesos originales de Prama y los verifica mediante SHA-256.

El modelo emplea un codificador Swin Transformer v1 Base que procesa la imagen a media resolución y como cuatro parches de cuarto de resolución; una atención cruzada multi-vista de estilo MVANet fusiona las vistas y una cabeza convolucional genera una máscara de primer plano (alpha matte) en el rango [0, 1] a la resolución de entrada. Está orientado a eliminar fondos, segmentar objetos salientes y generar máscaras binarias.

Su relevancia actual radica en que combina precisión (MAE 0.0403 y max F-beta 0.9000 en DIS5K validation) con un despliegue optimizado en GPU de consumo: 42,1 ms por imagen 1080x1920 con el backend `kernels` en una RTX 5060 Ti de 16 GB, y 1,8 GiB de memoria pico asignada con fp16 a 3000x4000.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Swin Transformer v1 Base (encoder) + atención cruzada multi-vista MVANet + cabeza convolucional |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada H x W >= 32, múltiplo de 32; probado hasta 3000x4000 |
| Tipos de cuantización | no disponible; la librería opera en fp16 por defecto (fp32 en CPU o donde fp16 no sea soportado) |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT (pesos y código) |
| Formato de pesos | safetensors |
| Tarea | image-segmentation / matting (salida `alpha` [H, W] en [0, 1]) |
| Backends soportados | `portable`, `kernels` |
| Modelo base | PramaLLC/BEN2 |
| Librería | fastforks |

## Arquitectura y entrenamiento

El modelo sigue un esquema de segmentación multi-vista: un codificador Swin Transformer v1 Base procesa la imagen en dos vías (a media resolución y como cuatro parches de cuarto de resolución), y un módulo de atención cruzada multi-vista de estilo MVANet integra las representaciones. Una cabeza convolucional reduce y reconstruye la salida hasta una única máscara de primer plano por imagen, con valores continuos `alpha` en [0, 1] a la resolución original. El modelo acepta entradas de cualquier tamaño H x W >= 32, calculadas en múltiplos de 32.

Según la model card original, BEN2 fue entrenado sobre el dataset DIS5K (segmentación dicotómica de imágenes) y un conjunto propietario de Prama LLC de 22K imágenes. La validación de DIS5K (DIS-VD) presumiblemente quedó fuera del entrenamiento, ya que se indica que RMBG 2.0 no preservó ese conjunto de validación. No se dispone de información sobre número de tokens, composición detallada del dataset ni si se aplicó RLHF/DPO, al no ser un modelo de lenguaje.

## Capacidades

- Eliminación de fondo (background removal): genera un canal alfa con 1 = primer plano y 0 = fondo.
- Segmentación dicotómica y de objetos salientes con máscaras continuas.
- Matting guiado por trimap (background / unknown / foreground) según la especificación de la librería.
- Entrada RGB de tamaño arbitrario (múltiplo de 32, mínimo 32x32), con salida a la resolución de entrada.
- Inferencia en fp16 por defecto, con fp32 en CPU y donde fp16 no sea viable.
- Paralelismo de backends `portable` (PyTorch) y `kernels` (optimizado), con paridad numérica frente al código original: en GPU fp16, error absoluto medio <= 2,4e-05 y p99 <= 0.00026.
- No dispone de capacidades de texto, tool calling, agentes, idiomas ni visión general; es exclusivamente un modelo de segmentación.

## Casos de uso

- Eliminación de fondo de fotos de producto en comercio electrónico: a 1080x1920, el backend `kernels` procesa una imagen en 42,1 ms con 654 MiB asignados en una RTX 5060 Ti, lo que permite procesar catálogos grandes por lotes en GPU de consumo.
- Generación de retratos con fondo transparente para aplicaciones de diseño: la salida alfa a la resolución de entrada (sin reescalado) evita pérdida de bordes en cabello y detalles finos.
- Segmentación de objetos salientes en imágenes de alta resolución: soporta hasta 3000x4000 con 1,8 GiB pico asignada, útil para fotografía, cartelería o impresión.
- Pipelines de preprocesado para visión por computador: la máscara `alpha` puede alimentar directamente modelos de clasificación o detección al eliminar fondo irrelevante, ejecutable en modo `portable` (PyTorch) o `kernels` según el hardware disponible.
- Herramientas de edición y compsición de imagen en escritorio o servidor: la API de la librería (`matting.load("ben2")`) devuelve `alpha` como array float32 en [0, 1], fácil de integrar en flujos OpenCV/PIL.
- Procesado por lotes con aceleración de inferencia: `torch.compile` (103 ms) y TensorRT fp16 (58,2 ms) ofrecen alternativas al backend `kernels` (42,1 ms) con preparaciones de 70,8 s y 140 s respectivamente, adecuado para despliegues con muchos volúmenes.

## Benchmarks y rendimiento

Precisión en el dataset público DIS5K validation (DIS-VD), imagen a su tamaño original frente a su máscara binaria, con MAE del alpha y max F-beta (beta^2 = 0.3) sobre 256 umbrales:

| Variante | Dataset | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|---|
| `ben2` | DIS-VD, 470 imágenes (MAE / max F-beta) | no disponible | no disponible | no disponible | no disponible | 0.0403 / 0.9000 |
| `ben2` | DIS-VD, cada 2.ª imagen (MAE / max F-beta) | 0.0421 / 0.8919 | 0.0421 / 0.8919 | 0.0421 / 0.8919 | 0.0421 / 0.8919 | 0.0421 / 0.8919 |

Rendimiento y memoria en RTX 5060 Ti 16 GB (sm_120), imagen sintética 1080x1920:

| Modelo | Original | Portable | Kernels | Aceleración kernels vs original / vs portable | Memoria pico (MiB, asignada / reservada) original / portable / kernels |
|---|---|---|---|---|---|
| `ben2` | 201 ms | 105 ms | 42,1 ms | 4,8x / 2,5x | 2466 / 2772 – 923 / 1036 – 654 / 792 |

Arranque y primera llamada: carga 2,29 s / 0,30 s / 0,65 s (original / portable / kernels); primera inferencia 0,93 s / 0,45 s / 0,14 s.

Otras aceleraciones a 1080x1920: `torch.compile` 103 ms (70,8 s de preparación, 813 MiB asignados); TensorRT fp16 58,2 ms (140 s de compilación ONNX + engine, 1280 MiB).

Tamaños fijos (portable / kernels): 480x640 108,5 ms (1157/1814 MiB) / 70,4 ms (937/1092 MiB); 1080x1920 108,9 ms (1177/1822 MiB) / 70,6 ms (958/1124 MiB). Mediciones con torch 2.14.1+cu130 y fastforks a49aaba7 (2026-11-12).

## Requisitos de hardware

- VRAM estimada: 654 MiB asignados (792 MiB reservados) a 1080x1920 con `kernels`; 923 MiB (1036 reservados) con `portable`; hasta 1,8 GiB pico asignada a 3000x4000 en fp16.
- GPU recomendada: NVIDIA GeForce RTX 5060 Ti 16 GB como referencia de las mediciones; cabe holgadamente en cualquier GPU de consumo con >= 4 GB (p. ej. RTX 3060, RTX 4060, RTX 4090) por el consumo inferior a 1 GiB a 1080x1920.
- Cabe en GPU de consumo: sí, según los datos de memoria precedentes.
- Despliegue: librería `fastforks` (`pip install fastforks`), backends `portable` (PyTorch) y `kernels`, además de `torch.compile` y TensorRT (fp16) mediante exportación ONNX más engine. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 42,1 ms por imagen 1080x1920 con `kernels`; 105 ms con `portable`; 58,2 ms con TensorRT fp16; 70,4-70,6 ms en 480x640 y 1080x1920 en modo `kernels` con tamaños fijos. El throughput exacto por lotes no está disponible.
- Preparación adicional: 70,8 s para la primera llamada con `torch.compile` y 140 s para compilar ONNX + engine de TensorRT.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos alternativos de segmentación dicotómica/matting (parámetros, contexto, benchmarks o licencias) para comparar. Los únicos datos comparativos disponibles son frente al código original de BEN2 (mismo checkpoint), tabla incluida en la sección de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el modelo se entrenó con DIS5K y datos propietarios de Prama LLC, cuya composición no se detalla.
- Riesgo de alucinación: no aplica como tal al ser un modelo de segmentación, pero sí existe riesgo de máscaras incorrectas en escenas ambiguas o con objetos poco definidos; no hay tasas de error por dominio publicadas.
- Solo devuelve un canal `alpha`; no detecta categorías, objetos individuales separados ni relaciones entre ellos.
- Marco jurídico: el código es MIT y los pesos originales declaran licencia MIT, con uso comercial permitido según la evidencia recogida en la model card; no obstante, la model card advierte de que el paquete original es de "research-use" y de que conviene revisar los textos de licencia antes de otros usos.
- Este repositorio no contiene pesos: requiere descargar los archivos de PramaLLC/BEN2 y verificar su SHA-256; sin ese paso no es funcional.
- Tamaño mínimo de entrada 32x32 y obligación de redondear a múltiplos de 32, lo que exige relleno/recorte.
- Los benchmarks se han medido en una única RTX 5060 Ti; el rendimiento en sm_120 frente a arquitecturas anteriores no está cuantificado en la información disponible.
- Datos ausentes que conviene confirmar con el autor: número de parámetros, cuantizaciones adicionales, composición del dataset propietario y evaluación en datasets distintos de DIS-VD.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/ben2
- Pesos originales: https://huggingface.co/PramaLLC/BEN2
- Pesos (archivo safetensors): https://huggingface.co/PramaLLC/BEN2/resolve/e48a20765fb421d19dcdb0bf3cc61e802ca5ec8f/model.safetensors
- Código de fastforks: https://github.com/kleinicke/fastforks
- Model card en TOML: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/matting/models/ben2/card.toml
- Kernels: https://huggingface.co/fastforks/kernel-libs
- Código original de BEN2: https://github.com/PramaLLC/BEN2 (commit `2c99a5da477b5523585bfa5c893888a6e818a8f6`)
- Licencia original: https://github.com/PramaLLC/BEN2/blob/2c99a5da477b5523585bfa5c893888a6e818a8f6/LICENSE
- Metodología de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
